"""Nested Gauss-Legendre integration over polytopes with affine bounds, splitting
every level at exactly computed breakpoints (no adaptivity).

Variables x_0 (outermost) ... x_{d-1} (innermost).  An affine function is a vector
c of length d+1:  c[0] + sum_j c[j+1] x_j.
Integrand non-smoothness is declared by a list of affine 'planes'.  Breakpoints for
outer levels are obtained by eliminating the inner variable from every pair of
inner breakpoint/bound functions (coincidence loci), recursively.
Planes not cutting the (projected) region of interest are pruned by a vertex test.
"""
import itertools
import numpy as np

def _norm(c):
    c = np.array(c, float)
    k = np.argmax(np.abs(c[1:])) + 1 if np.any(c[1:] != 0) else 0
    if c[k] == 0:
        return None
    c = c / c[k]
    c[np.abs(c) < 1e-14] = 0.0
    return c

def _dedupe(planes):
    seen, out = set(), []
    for c in planes:
        n = _norm(c)
        if n is None:
            continue
        key = tuple(np.round(n, 11))
        if key not in seen:
            seen.add(key); out.append(n)
    return out

def vertices(ineqs, d):
    """vertices of {x : c[0]+c[1:].x >= 0 for c in ineqs}"""
    V = []
    A = np.array(ineqs)
    for S in itertools.combinations(range(len(ineqs)), d):
        M = A[list(S), 1:]
        if abs(np.linalg.det(M)) < 1e-14:
            continue
        x = np.linalg.solve(M, -A[list(S), 0])
        if np.all(A[:, 0] + A[:, 1:] @ x >= -1e-12):
            V.append(x)
    return np.array(V)

class Nested:
    def __init__(self, d, lo, hi, planes, integrand, extra_ineqs=(), m=10):
        """lo[i], hi[i]: affine vectors (len d+1) depending on x_0..x_{i-1} only.
        extra_ineqs: affine c with c.x>=0 describing the region where integrand may be
        nonzero (used only for pruning)."""
        self.d, self.lo, self.hi, self.f = d, [np.array(a, float) for a in lo], [np.array(a, float) for a in hi], integrand
        ineqs = []
        for i in range(d):
            e = np.zeros(d + 1); e[i + 1] = 1
            ineqs.append(e - self.lo[i]); ineqs.append(self.hi[i] - e)
        ineqs += [np.array(c, float) for c in extra_ineqs]
        self.V = vertices(ineqs, d)
        self.levels = [None] * d
        cur = [np.array(p, float) for p in planes]
        for i in range(d - 1, -1, -1):
            e = np.zeros(d + 1); e[i + 1] = 1
            cur = self._prune(_dedupe(cur), i)
            cur = _dedupe(cur + [e - self.lo[i], e - self.hi[i]])
            act = [c for c in cur if c[i + 1] != 0]
            pas = [c for c in cur if c[i + 1] == 0]
            self.levels[i] = np.array(act) if act else np.zeros((0, d + 1))
            new = []
            # solved forms x_i = g(x') ; g = -(c - c_i e_i)/c_i
            G = [-(c - c[i + 1] * e) / c[i + 1] for c in act]
            for a, b in itertools.combinations(G, 2):
                new.append(a - b)
            cur = pas + new
        self.x, self.w = np.polynomial.legendre.leggauss(m)
        self.counts = [len(L) for L in self.levels]

    def _prune(self, planes, i):
        if len(self.V) == 0:
            return planes
        P = self.V[:, :i + 1]
        keep = []
        for c in planes:
            val = c[0] + P @ c[1:i + 2]
            if val.max() > 1e-12 and val.min() < -1e-12:
                keep.append(c)
        # always keep bounds (they are needed even if they only touch)
        return keep

    def _nodes(self, i, pre):
        lo = self.lo[i][0] + self.lo[i][1:i + 1] @ pre
        hi = self.hi[i][0] + self.hi[i][1:i + 1] @ pre
        if hi <= lo:
            return None, None
        L = self.levels[i]
        if len(L):
            r = -(L[:, 0] + L[:, 1:i + 1] @ pre) / L[:, i + 1]
            r = r[(r > lo) & (r < hi)]
            br = np.unique(np.concatenate(([lo], r, [hi])))
        else:
            br = np.array([lo, hi])
        a, b = br[:-1], br[1:]
        keep = b - a > 1e-15
        a, b = a[keep], b[keep]
        X = (0.5 * (a + b)[:, None] + 0.5 * (b - a)[:, None] * self.x[None, :]).ravel()
        W = (0.5 * (b - a)[:, None] * self.w[None, :]).ravel()
        return X, W

    def integrate(self, i=0, pre=np.zeros(0)):
        X, W = self._nodes(i, pre)
        if X is None:
            return 0.0
        if i == self.d - 1:
            pts = np.empty((len(X), self.d))
            pts[:, :i] = pre; pts[:, i] = X
            return float(W @ self.f(pts))
        tot = 0.0
        for xv, wv in zip(X, W):
            tot += wv * self.integrate(i + 1, np.append(pre, xv))
        return tot


class NestedActive(Nested):
    """Like Nested, but each plane carries an 'activity' predicate (where the integrand
    is genuinely non-smooth across it).  Planes (base or derived by elimination) are
    kept only if they are active at some sampled point of the domain."""
    def __init__(self, d, lo, hi, planes, acts, integrand, m=10, nsamp=40000, seed=0):
        self.d, self.lo, self.hi, self.f = d, [np.array(a, float) for a in lo], [np.array(a, float) for a in hi], integrand
        rng = np.random.default_rng(seed)
        # domain samples (nested uniform), plus Sobol-like stratification in first coord
        S = np.zeros((nsamp, d))
        for i in range(d):
            a = self.lo[i][0] + S[:, :i] @ self.lo[i][1:i + 1]
            b = self.hi[i][0] + S[:, :i] @ self.hi[i][1:i + 1]
            S[:, i] = a + (b - a) * rng.random(nsamp)
        self.S = S
        cur = [(np.array(c, float), a) for c, a in zip(planes, acts)]
        self.levels = [None] * d
        self.counts = []
        for i in range(d - 1, -1, -1):
            e = np.zeros(d + 1); e[i + 1] = 1
            kept = []
            for c, a in cur:
                if c[i + 1] == 0:
                    kept.append((c, a)); continue   # passes down unchanged
                if self._active(c, a, i):
                    kept.append((c, a))
            act = [(c, a) for c, a in kept if c[i + 1] != 0]
            pas = [(c, a) for c, a in kept if c[i + 1] == 0]
            act = self._dedupe_pairs(act)
            self.levels[i] = np.array([c for c, a in act]) if act else np.zeros((0, d + 1))
            always = lambda P: np.ones(len(P), bool)
            full = act + [(e - self.lo[i], always), (e - self.hi[i], always)]
            new = []
            for (c1, a1), (c2, a2) in itertools.combinations(full, 2):
                g1 = -(c1 - c1[i + 1] * e) / c1[i + 1]
                g2 = -(c2 - c2[i + 1] * e) / c2[i + 1]
                cn = g1 - g2
                if np.all(np.abs(cn[1:]) < 1e-14):
                    continue
                new.append((cn, self._derived(g1, a1, a2, i)))
            cur = pas + new
        self.counts = [len(L) for L in self.levels]
        self.x, self.w = np.polynomial.legendre.leggauss(m)

    def _derived(self, g1, a1, a2, i):
        lo, hi = self.lo[i], self.hi[i]
        def act(P):
            P = P.copy()
            xi = g1[0] + P[:, :i] @ g1[1:i + 1]
            l = lo[0] + P[:, :i] @ lo[1:i + 1]; h = hi[0] + P[:, :i] @ hi[1:i + 1]
            P[:, i] = xi
            ok = (xi >= l - 1e-12) & (xi <= h + 1e-12)
            return ok & a1(P) & a2(P)
        return act

    def _active(self, c, a, i):
        # sample: take domain samples' first i coords, solve plane for x_i
        P = self.S.copy()
        P[:, i] = -(c[0] + P[:, :i] @ c[1:i + 1]) / c[i + 1]
        l = self.lo[i][0] + P[:, :i] @ self.lo[i][1:i + 1]
        h = self.hi[i][0] + P[:, :i] @ self.hi[i][1:i + 1]
        ok = (P[:, i] > l) & (P[:, i] < h)
        if i == 0:
            # a single point: test it directly
            x0 = -c[0] / c[1]
            if not (self.lo[0][0] < x0 < self.hi[0][0]):
                return False
            P0 = np.zeros((1, self.d)); P0[0, 0] = x0
            return bool(a(P0)[0])
        if not ok.any():
            return False
        return bool(a(P[ok]).any())

    def _dedupe_pairs(self, lst):
        seen, out = set(), []
        for c, a in lst:
            n = _norm(c)
            key = tuple(np.round(n, 11))
            if key not in seen:
                seen.add(key); out.append((c, a))
        return out
