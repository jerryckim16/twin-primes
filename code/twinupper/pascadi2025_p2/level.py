"""Level functions of Lichtman arXiv:2309.08522v1, (6.2) and (6.4)/(7.3), alpha = 0.

Points are (t,u,v) with t >= u >= v (t1 >= t2 >= t3).  Every quantity is
piecewise affine: an affine function is a vector c = [c0, ct, cu, cv].

  vt(x)  = min{ (1+x)/2, (1-(3/2-2th)x)/(1+th), 1 - (al*th+3x)/2 }          (6.2)
  vt(t,u,v) = max{ vt(t), vt(u), vt(t+u), vt(t+u+v), w(t,u,v), w(t,v,u),
                   psi(vt(t+v), t+2u+v), psi(vt(u+v), 2t+u+v) }              (6.4)
  w(t,u,v)  = psi( min{ ((5-4th)-(3-4th)v)/(8-6th), (5-al*th-3v)/8, 1-2u }, (1+t)/2 )
  psi(x,y)  = x * 1_{x>=y}

VARIANT selects the second w-term:
  'printed' : w(t,v,u)                 (as printed in (6.4), (6.10), (7.3))
  'derived' : psi(min{A(v),B(v),1-2t}, (1+u)/2)   (= w(u,t,v); what case (iv) of the
              proof of Prop. 6.1 / Lemma 6.4 gives: t2 <= v and 2 t1 <= 1 - theta)
  'none'    : second w-term dropped
"""
import numpy as np

TH = 0.0   # Pascadi 2025 (arXiv:2505.00653v2, proof of Cor. 1.4): theta = 0 instead of 7/32
AL = 0.0

def aff(c0=0.0, ct=0.0, cu=0.0, cv=0.0):
    return np.array([c0, ct, cu, cv], float)

def vt_affines(a):
    """the three affines of vt(x) for x = a.(t,u,v)"""
    a = np.asarray(a, float)
    return [aff(0.5, *(0.5 * a)),
            aff(1.0 / (1 + TH), *(-(1.5 - 2 * TH) / (1 + TH) * a)),
            aff(1.0 - AL * TH / 2, *(-1.5 * a))]

def w_affines(x_first, x_v, x_u):
    """min-part of w with 't'-slot x_first, 'u'-slot x_u, 'v'-slot x_v (unit vectors)"""
    xv = np.asarray(x_v, float); xu = np.asarray(x_u, float); xt = np.asarray(x_first, float)
    A = aff((5 - 4 * TH) / (8 - 6 * TH), *(-(3 - 4 * TH) / (8 - 6 * TH) * xv))
    B = aff((5 - AL * TH) / 8, *(-3.0 / 8 * xv))
    Cc = aff(1.0, *(-2 * xu))
    thr = aff(0.5, *(0.5 * xt))
    return [A, B, Cc], thr

T_, U_, V_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)

def build_terms(variant="printed"):
    if variant.startswith("drop"):          # diagnostic: printed (6.4) with term k removed
        k = int(variant[4:])
        terms = build_terms("printed")
        return terms[:k] + terms[k + 1:]
    terms = []   # list of (list of affines, threshold affine or None)
    for a in [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 1)]:
        terms.append((vt_affines(a), None))
    terms.append(w_affines(T_, V_, U_))                 # w(t,u,v)
    if variant == "printed":
        terms.append(w_affines(T_, U_, V_))             # w(t,v,u): v-slot u, u-slot v
    elif variant == "derived":
        terms.append(w_affines(U_, V_, T_))             # w(u,t,v)
    elif variant != "none":
        raise ValueError(variant)
    terms.append((vt_affines((1, 0, 1)), aff(0, 1, 2, 1)))   # psi(vt(t+v), t+2u+v)
    terms.append((vt_affines((0, 1, 1)), aff(0, 2, 1, 1)))   # psi(vt(u+v), 2t+u+v)
    return terms

class Level:
    def __init__(self, variant="printed"):
        self.variant = variant
        terms = build_terms(variant)
        # dedupe affines
        A, keys = [], {}
        def idx(c):
            k = tuple(np.round(c, 13))
            if k not in keys:
                keys[k] = len(A); A.append(c)
            return keys[k]
        self.terms = [([idx(c) for c in cs], thr) for cs, thr in terms]
        self.A = np.array(A)                   # (nA, 4)
        self.nA = len(A)

    def value(self, X):
        """X: (N,3). returns (theta, id of attained affine)"""
        X = np.atleast_2d(X)
        vals = self.A[:, 0][None, :] + X @ self.A[:, 1:].T          # (N, nA)
        best = np.full(len(X), -np.inf); bid = np.full(len(X), -1)
        for ids, thr in self.terms:
            sub = vals[:, ids]
            j = np.argmin(sub, axis=1)
            tv = sub[np.arange(len(X)), j]
            if thr is not None:
                y = thr[0] + X @ thr[1:]
                tv = np.where(tv >= y, tv, -np.inf)
            better = tv > best
            best = np.where(better, tv, best)
            bid = np.where(better, np.asarray(ids)[j], bid)
        return best, bid

    def theta(self, X):
        return self.value(X)[0]

    def planes(self, S_list):
        """candidate planes where the integrand (f(s)-1)/(tuv^2), s=(theta-t-u-v)/v,
        can be non-smooth: equalities of affines, psi-indicator switches, s = S."""
        P = []
        n = self.nA
        for i in range(n):
            for j in range(i + 1, n):
                P.append(self.A[i] - self.A[j])
        for ids, thr in self.terms:
            if thr is not None:
                for i in ids:
                    P.append(self.A[i] - thr)
        for i in range(n):
            for S in S_list:
                P.append(self.A[i] - aff(0, 1, 1, 1 + S))
        P = np.array(P)
        # normalise & dedupe
        sc = np.abs(P[:, 1:]).max(axis=1)
        keep = sc > 1e-14
        P = P[keep] / sc[keep][:, None]
        _, ui = np.unique(np.round(P, 12), axis=0, return_index=True)
        return P[np.sort(ui)]

# --- single-variable level (6.2)
def vt1(x):
    x = np.asarray(x, float)
    return np.minimum.reduce([(1 + x) / 2, (1 - (1.5 - 2 * TH) * x) / (1 + TH), 1 - (AL * TH + 3 * x) / 2])

MU0 = (1 - TH) / (4 - 3 * TH)          # = 25/107, kink of vt1 between pieces 1 and 2
X23 = ((1 - 1 / (1 + TH)) / (1.5 - (1.5 - 2 * TH) / (1 + TH))) if TH else float('nan')   # kink between pieces 2 and 3 (none at TH = 0: the pieces coincide; nan drops out of every 'ta < x < tb' test)

if __name__ == "__main__":
    L = Level()
    print("nA =", L.nA, " MU0 =", MU0, "=25/107:", 25 / 107, " X23 =", X23)
    print("candidate planes:", len(L.planes([2, 4, 6, 8])))
    rng = np.random.default_rng(1)
    X = np.sort(rng.random((5, 3)) * 0.2, axis=1)[:, ::-1]
    # brute-force reference implementation written directly from the formula
    def ref(t, u, v, variant="printed"):
        th = TH
        vt = lambda x: float(vt1(x))
        psi = lambda x, y: x if x >= y else 0.0
        def w(a, b, c):
            return psi(min(((5 - 4 * th) - (3 - 4 * th) * c) / (8 - 6 * th), (5 - 3 * c) / 8, 1 - 2 * b), (1 + a) / 2)
        cand = [vt(t), vt(u), vt(t + u), vt(t + u + v), w(t, u, v),
                psi(vt(t + v), t + 2 * u + v), psi(vt(u + v), 2 * t + u + v)]
        if variant == "printed": cand.append(w(t, v, u))
        if variant == "derived": cand.append(w(u, t, v))
        return max(cand)
    for var in ["printed", "derived", "none"]:
        Lv = Level(var)
        Y = np.sort(rng.random((20000, 3)) * 0.25, axis=1)[:, ::-1]
        a = Lv.theta(Y); b = np.array([ref(*y, variant=var) for y in Y])
        print(var, "max diff vs direct formula:", np.abs(a - b).max(),
              " frac where 2nd w attains max:", None)
