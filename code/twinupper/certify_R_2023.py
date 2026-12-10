"""Interval enclosure of the triple integrals R0 and R(mu) of Lichtman arXiv:2309.08522v1 Sec. 7 (theta = 7/32,
alpha = 0, parameters (7.12)); Program A (Session 94, research run, 9 Dec 2026). They give G0 = -A/rho' + R0 and
G(mu) = 1/mu + R(mu) (exact reductions of code/twinupper/lichtman2023_Gn.py, docstring), the two G's where the
author's notebook differs from our float Programs 1 and 2 (notes/twin-upper-lichtman-pilot.md Sec. 9).

    R = int int int (1 - f(s)) dv/v^2 du/u dt/t,  s = (th(t,u,v) - t - u - v)/v,
    R0: rho' < t < mu, eps < u < rho', eps < v < u;     R(mu): eps < v < u < t < mu.
    S95 adds R(tau1), R7, R8 (same v-range eps < v < u) and R5 (eps < v < rho', via VUP); regions in __main__.
th(t,u,v) is the level function of (6.4) as transcribed in lichtman2023_Gn.py (theta3, NB = False): the max of eight
components, each a min of lines in v (slopes constant, intercepts affine in (t,u) with rational coefficients), two
gated by psi (value 0 below a threshold line) and two gated by the w-threshold (1+t)/2.

Method.
 1. v exactly: on a v-interval where th = alpha + beta v (alpha affine in (t,u)), with c = alpha - t - u,
    s = c/v + beta - 1 and int (1 - f(s)) dv/v^2 = [Phi(s(z_a)) - Phi(s(z_b))]/c, Phi(x) = int_2^x (1 - f);
    if s <= 2 on the interval (certified) this is 1/z_a - 1/z_b exactly (f = 0 there).
 2. (t,u) polygons on which the v-structure (breakpoints z_k: affine forms in (t,u); active line on each interval)
    is CERTIFIED constant: the structure is PROPOSED at the polygon's centroid (floats; exact-rational fallbacks) and verified
    on the whole polygon by sign checks of affine forms at the vertices (exact): breakpoints ordered; on each interval
    the active line is <= the other lines of its component and >= its gate threshold, and every other component has a
    line <= the active line, at both endpoints (lines are affine in v, so this covers the interval); active line >= 0.
    A failing affine form is used to cut the polygon (convex pieces), and we recurse.
 3. On a certified convex polygon P, g(t,u) = V(t,u)/(t u) is given by one formula, C^1 with Lipschitz gradient
    (Phi'' = -f' jumps only at s = 2), and
        int_P g = |P| g(c) + R,  R in (1/2)[H_tt] M_tt + (1/2)[H_uu] M_uu + [-1,1] max|H_tu| sqrt(M_tt M_uu),
    c = centroid, M = exact second central moments of P, [H] = interval enclosure of the Hessian of the formula over
    the bounding box of P (second-order jets in arb). Polygons whose remainder is above budget are bisected.
F, f, Phi and their derivatives come from sieve_arb.py (certified enclosures; tail |1-f| <= delta beyond SMAX-1 by the
invariance lemma of notes/twin-upper-lichtman-pilot.md Sec. 10).
"""
import sys, time, math
from fractions import Fraction as Fr
from flint import arb, ctx
from sieve_arb import SieveArb, hull

ctx.prec = 128
PROG = 5000
TH = Fr(7, 32)
rho, t3, t2, mu, t1, rhop, eps = (Fr(x) for x in ("0.275", "0.24589", "0.211", "0.210", "0.163", "0.12313", "0.002"))
THL = [(Fr(1, 2), Fr(1, 2)), (1 / (1 + TH), -(Fr(3, 2) - 2 * TH) / (1 + TH)), (Fr(1), Fr(-3, 2))]
WL = [((5 - 4 * TH) / (8 - 6 * TH), -(3 - 4 * TH) / (8 - 6 * TH)), (Fr(5, 8), Fr(-3, 8))]


# ---------------- affine forms in (t,u): (c0, ct, cu) ----------------
def A(c0=0, ct=0, cu=0):
    return (Fr(c0), Fr(ct), Fr(cu))


def aadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def asub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def ascale(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def aval(a, t, u):
    return a[0] + a[1] * t + a[2] * u


T_ = A(0, 1, 0)
U_ = A(0, 0, 1)
VUP = U_   # upper v-limit (affine in (t,u)); u for all R-terms except R5 (S95: VUP = rho')


def components():
    """list of (lines, thr): lines = [(alpha_aff, beta)], thr = None or (alpha_aff, beta)."""
    C = []
    C.append(([(A(a) if False else aadd(A(a), ascale(T_, b)), Fr(0)) for a, b in THL], None))            # th(t)
    C.append(([(aadd(A(a), ascale(U_, b)), Fr(0)) for a, b in THL], None))                                # th(u)
    C.append(([(aadd(A(a), ascale(aadd(T_, U_), b)), Fr(0)) for a, b in THL], None))                      # th(t+u)
    C.append(([(aadd(A(a), ascale(aadd(T_, U_), b)), b) for a, b in THL], None))                          # th(t+u+v)
    half1t = (Fr(1, 2), Fr(1, 2), Fr(0))
    C.append(([(A(p), q) for p, q in WL] + [(A(1, 0, -2), Fr(0))], (half1t, Fr(0))))                     # w(t,u,v)
    C.append(([(aadd(A(p), ascale(U_, q)), Fr(0)) for p, q in WL] + [(A(1), Fr(-2))], (half1t, Fr(0))))  # w(t,v,u)
    C.append(([(aadd(A(a), ascale(T_, b)), b) for a, b in THL], (A(0, 1, 2), Fr(1))))                    # psi(th(t+v), t+2u+v)
    C.append(([(aadd(A(a), ascale(U_, b)), b) for a, b in THL], (A(0, 2, 1), Fr(1))))                    # psi(th(u+v), 2t+u+v)
    return C


COMP = components()
ALL_LINES = []  # (comp index, line index or -1 for threshold, (alpha, beta))
for ci, (lines, thr) in enumerate(COMP):
    for li, L in enumerate(lines):
        ALL_LINES.append((ci, li, L))
    if thr is not None:
        ALL_LINES.append((ci, -1, thr))


def crossing(L1, L2):
    (a1, b1), (a2, b2) = L1, L2
    if b1 == b2:
        return None
    return ascale(asub(a2, a1), 1 / (b1 - b2))


EVENTS = []   # (label, aff)
for i in range(len(ALL_LINES)):
    for j in range(i):
        z = crossing(ALL_LINES[i][2], ALL_LINES[j][2])
        if z is not None:
            EVENTS.append(((i, j), z))


def theta_at(t, u, v):
    """exact th(t,u,v) and the active (comp, line) at a point (Fractions)."""
    best, arg = None, None
    for ci, (lines, thr) in enumerate(COMP):
        vals = [(aval(a, t, u) + b * v, li) for li, (a, b) in enumerate(lines)]
        m, li = min(vals)
        if thr is not None and m < aval(thr[0], t, u) + thr[1] * v:
            m, li = Fr(0), None
        if best is None or m > best:
            best, arg = m, (ci, li)
    return best, arg


import numpy as np
EV_C = np.array([[float(z[0]), float(z[1]), float(z[2])] for _, z in EVENTS])
LN = [(ci, li, float(L[0][0]), float(L[0][1]), float(L[0][2]), float(L[1])) for ci, li, L in ALL_LINES]


def theta_at_f(t, u, v):
    best, arg = None, None
    for ci, (lines, thr) in enumerate(COMPF):
        m, li = min((a0 + a1 * t + a2 * u + b * v, k) for k, (a0, a1, a2, b) in enumerate(lines))
        if thr is not None and m < thr[0] + thr[1] * t + thr[2] * u + thr[3] * v:
            m, li = 0.0, None
        if best is None or m > best:
            best, arg = m, (ci, li)
    return best, arg


COMPF = [([(float(a[0]), float(a[1]), float(a[2]), float(b)) for a, b in lines],
          None if thr is None else (float(thr[0][0]), float(thr[0][1]), float(thr[0][2]), float(thr[1])))
         for lines, thr in COMP]


def structure_at(t, u):
    """PROPOSED v-structure at (t,u) (floats; only a proposal: certify() checks it exactly on the polygon)."""
    tf, uf = float(t), float(u)
    lo, hi = float(eps), float(aval(VUP, t, u))
    x = EV_C[:, 0] + EV_C[:, 1] * tf + EV_C[:, 2] * uf
    idx = np.nonzero((x > lo) & (x < hi))[0]
    idx = idx[np.argsort(x[idx], kind="stable")]
    xs = [lo] + [x[i] for i in idx] + [hi]
    zs = [A(eps)] + [EVENTS[i][1] for i in idx] + [VUP]
    Z, ACT = [zs[0]], []
    for k in range(len(xs) - 1):
        a_, b_ = xs[k], xs[k + 1]
        if b_ - a_ <= 1e-13:
            continue
        _, act = theta_at_f(tf, uf, (a_ + b_) / 2)
        if ACT and ACT[-1] == act:
            Z[-1] = zs[k + 1]
        else:
            ACT.append(act)
            Z.append(zs[k + 1])
    if Z[-1] != VUP:   # a dropped last interval: extend the last one to VUP (certify checks it; S94 audit fix 1)
        Z[-1] = VUP
    return Z, ACT


_VF = {}


def VF(V):
    k = id(V)
    r = _VF.get(k)
    if r is None or r[0] is not V:
        r = (V, [(float(t), float(u)) for t, u in V])
        _VF[k] = r
    return r[1]


def structure_exact(t, u, merge=True):
    """the same proposal in exact rational arithmetic (fallback near degenerate points)."""
    lo, hi = eps, aval(VUP, t, u)
    pts = sorted(((aval(z, t, u), i) for i, (_, z) in enumerate(EVENTS) if lo < aval(z, t, u) < hi))
    xs = [lo] + [p[0] for p in pts] + [hi]
    zs = [A(eps)] + [EVENTS[i][1] for _, i in pts] + [VUP]
    Z, ACT, KEYS = [zs[0]], [], []
    for k in range(len(xs) - 1):
        a_, b_ = xs[k], xs[k + 1]
        if b_ == a_:
            continue
        vm = (a_ + b_) / 2
        _, act = theta_at(t, u, vm)
        key = act if merge else (act, comp_state(t, u, vm))
        if KEYS and KEYS[-1] == key:
            Z[-1] = zs[k + 1]
        else:
            ACT.append(act)
            KEYS.append(key)
            Z.append(zs[k + 1])
    return Z, ACT


def comp_state(t, u, v):
    """per component: index of its active (minimal) line, or None if gated off (exact)."""
    st = []
    for lines, thr in COMP:
        m, li = min((aval(a, t, u) + b * v, k) for k, (a, b) in enumerate(lines))
        if thr is not None and m < aval(thr[0], t, u) + thr[1] * v:
            li = None
        st.append(li)
    return tuple(st)


class Fail(Exception):
    def __init__(self, aff):
        self.aff = aff


def check_nonneg(aff, V):
    """aff >= 0 at all vertices V (exact), else raise Fail(aff) if sign changes; return False if aff < 0 somewhere and
    <= 0 everywhere (certified nonpositive)."""
    c0, c1, c2 = float(aff[0]), float(aff[1]), float(aff[2])
    err = 1e-12 * (abs(c0) + abs(c1) + abs(c2) + 1)
    fv = [c0 + c1 * tf + c2 * uf for tf, uf in VF(V)]
    if min(fv) > err:
        return True
    if max(fv) < -err:
        return False
    vals = [aval(aff, t, u) for t, u in V]
    if min(vals) >= 0:
        return True
    if max(vals) <= 0:
        return False
    raise Fail(aff)


def line_at(L, z):  # value of line L = (alpha, beta) at v = z (affine) -> affine
    return aadd(L[0], ascale(z, L[1]))


def certify(Z, ACT, V):
    """verify the structure on polygon with vertices V; returns list of per-interval kinds ('phi' or 'lin')."""
    K = len(ACT)
    # S94 audit fix 1: the structure must cover exactly v in [eps, VUP] (VUP = u, or rho' for R5)
    if Z[0] != A(eps):
        raise Fail(asub(Z[0], A(eps)))
    if Z[-1] != VUP:
        raise Fail(asub(VUP, Z[-1]))
    for k in range(K):
        if not check_nonneg(asub(Z[k + 1], Z[k]), V):
            raise Fail(asub(Z[k + 1], Z[k]))
    kinds = []
    for k in range(K):
        ci, li = ACT[k]
        lines, thr = COMP[ci]
        if li is None:
            # gated-off component being the max (value 0): never expected here
            raise RuntimeError("zero max")
        Lk = lines[li]
        for z in (Z[k], Z[k + 1]):
            vk = line_at(Lk, z)
            if not check_nonneg(vk, V):
                raise Fail(vk)
            for lj, L in enumerate(lines):
                if lj != li:
                    d = asub(line_at(L, z), vk)
                    if not check_nonneg(d, V):
                        raise Fail(d)
            if thr is not None:
                d = asub(vk, line_at(thr, z))
                if not check_nonneg(d, V):
                    raise Fail(d)
        for cj, (lines2, thr2) in enumerate(COMP):
            if cj == ci:
                continue
            ok = False
            cand = None
            for L in lines2:
                ds = [asub(vk_, line_at(L, z)) for vk_, z in ((line_at(Lk, Z[k]), Z[k]), (line_at(Lk, Z[k + 1]), Z[k + 1]))]
                try:
                    if all(check_nonneg(d, V) for d in ds):
                        ok = True
                        break
                except Fail as e:
                    cand = cand or e.aff
            if not ok and thr2 is not None:
                # gate certified off on the interval: some line L of the component is <= its threshold at both
                # endpoints (then min <= thr; equality only on a null set of v, which does not affect the integral)
                for L in lines2:
                    ds = [asub(line_at(thr2, z), line_at(L, z)) for z in (Z[k], Z[k + 1])]
                    try:
                        if all(check_nonneg(d, V) for d in ds):
                            ok = True
                            break
                    except Fail as e:
                        cand = cand or e.aff
            if not ok:
                raise Fail(cand if cand is not None else asub(line_at(Lk, Z[k]), line_at(lines2[0], Z[k])))
        # kind: s <= 2 at an endpoint z  <=>  e(z) = c + (beta - 3) z <= 0 (z > 0); e >= 0 forces c >= (3-beta) z > 0
        c = asub(Lk[0], aadd(T_, U_))
        lin = True
        for z in (Z[k], Z[k + 1]):
            e = aadd(c, ascale(z, Lk[1] - 3))
            if not check_nonneg(ascale(e, -1), V):     # e > 0 somewhere and e >= 0 everywhere
                lin = False
        if not lin:
            if not check_nonneg(c, V) or min(aval(c, t, u) for t, u in V) <= 0:
                raise Fail(c)
        kinds.append("lin" if lin else "phi")
    return kinds


# ---------------- second-order jets in (t,u) over arb ----------------
class J:
    __slots__ = ("v", "t", "u", "tt", "tu", "uu")

    def __init__(self, v, t=0, u=0, tt=0, tu=0, uu=0):
        self.v, self.t, self.u, self.tt, self.tu, self.uu = v, t, u, tt, tu, uu

    def __add__(s, o):
        if not isinstance(o, J):
            return J(s.v + o, s.t, s.u, s.tt, s.tu, s.uu)
        return J(s.v + o.v, s.t + o.t, s.u + o.u, s.tt + o.tt, s.tu + o.tu, s.uu + o.uu)

    def __neg__(s):
        return J(-s.v, -s.t, -s.u, -s.tt, -s.tu, -s.uu)

    def __sub__(s, o):
        return s + (-o)

    def __mul__(s, o):
        if not isinstance(o, J):
            return J(s.v * o, s.t * o, s.u * o, s.tt * o, s.tu * o, s.uu * o)
        return J(s.v * o.v, s.t * o.v + s.v * o.t, s.u * o.v + s.v * o.u,
                 s.tt * o.v + 2 * s.t * o.t + s.v * o.tt, s.tu * o.v + s.t * o.u + s.u * o.t + s.v * o.tu,
                 s.uu * o.v + 2 * s.u * o.u + s.v * o.uu)

    def apply(s, f0, f1, f2):  # g(s) with g, g', g'' values at s.v (ranges)
        return J(f0, f1 * s.t, f1 * s.u, f2 * s.t * s.t + f1 * s.tt, f2 * s.t * s.u + f1 * s.tu, f2 * s.u * s.u + f1 * s.uu)

    def inv(s):
        r = 1 / s.v
        return s.apply(r, -r * r, 2 * r * r * r)


def jet_aff(a, T, Uv):
    return J(arb(a[0].numerator) / a[0].denominator + arb(a[1].numerator) / a[1].denominator * T
             + arb(a[2].numerator) / a[2].denominator * Uv,
             arb(a[1].numerator) / a[1].denominator, arb(a[2].numerator) / a[2].denominator)


def farb(q):
    return arb(q.numerator) / q.denominator


class PhiFun:
    def __init__(self, S):
        self.S = S
        N = S.N
        self.N = N
        self.Smax = S.SMAX - 1
        Sn = self.Smax * N
        self.PhiS = S.Phi[Sn]
        lo = (S.SMAX - 2) * N
        d = arb(0)
        for j in range(lo, lo + N):
            for R in (S.Fr[j], S.fr[j]):
                x = R - 1
                for e in (x.upper(), -x.lower()):
                    if e > d:
                        d = e
        self.delta = d

    def vals(self, x):
        """enclosures of Phi(x), Phi'(x) = 1-f(x), Phi''(x) = -f'(x) for a ball x (any real)."""
        xl, xh = x.lower(), x.upper()          # exact endpoints (arb)
        parts = []
        if xl < 2:
            seg = arb(xl).union(arb(2)) if xh >= 2 else x
            parts.append((seg - 2, arb(1), arb(0)))        # f = 0 on (-oo, 2]: Phi = x - 2
        if xh > self.Smax:
            seg = arb(self.Smax).union(arb(xh)) if xl <= self.Smax else x
            dl = arb(0, float(self.delta.upper()) * 1.0000001)
            parts.append((self.PhiS + (seg - self.Smax) * dl, dl, 2 * dl / arb(self.Smax)))
        lo = xl if xl > 2 else arb(2)
        hi = xh if xh < self.Smax else arb(self.Smax)
        if hi >= lo:
            parts.append(self._table(lo, hi))
        out = parts[0]
        for p in parts[1:]:
            out = tuple(hull(a_, b_) for a_, b_ in zip(out, p))
        return out

    def _table(self, lo, hi):
        """2 <= lo <= hi <= Smax (exact arb endpoints)."""
        S, N = self.S, self.N
        j = math.floor(float(lo) * N)
        while not (arb(j) / N <= lo):   # S94 audit fix 5
            j -= 1
        j = max(j, 2 * N)
        k = min(math.floor(float(hi) * N) + 1, S.SMAX * N - 1)
        dfr = S.range_hull("df", j, k)
        frr = S.range_hull("f", j, k)
        d = arb(lo).union(arb(hi)) - arb(j) / N
        phi = S.Phi[j] + d * (1 - S.fn[j]) - d * d / 2 * dfr
        return phi, 1 - frr, -dfr


def g_jet(Z, ACT, kinds, T, Uv, PF):
    """jet of g = V/(t u) at (T, Uv) (balls)."""
    V = J(arb(0))
    for k, (ci, li) in enumerate(ACT):
        al, be = COMP[ci][0][li]
        za, zb = jet_aff(Z[k], T, Uv), jet_aff(Z[k + 1], T, Uv)
        if kinds[k] == "lin":
            V = V + za.inv() - zb.inv()
        else:
            c = jet_aff(asub(al, aadd(T_, U_)), T, Uv)
            b1 = farb(be) - 1
            sa = c * za.inv() + b1
            sb = c * zb.inv() + b1
            Pa = sa.apply(*PF.vals(sa.v))
            Pb = sb.apply(*PF.vals(sb.v))
            V = V + (Pa - Pb) * c.inv()
    tj = J(T, arb(1), arb(0))
    uj = J(Uv, arb(0), arb(1))
    return V * (tj * uj).inv()


# ---------------- polygons ----------------
def poly_moments(V):
    """area, centroid, second central moments M_tt, M_uu (exact Fractions) of a convex polygon (ccw or cw)."""
    A2 = Fr(0); Ct = Fr(0); Cu = Fr(0); Itt = Fr(0); Iuu = Fr(0)
    n = len(V)
    for i in range(n):
        x0, y0 = V[i]; x1, y1 = V[(i + 1) % n]
        cr = x0 * y1 - x1 * y0
        A2 += cr
        Ct += (x0 + x1) * cr
        Cu += (y0 + y1) * cr
        Itt += (x0 * x0 + x0 * x1 + x1 * x1) * cr
        Iuu += (y0 * y0 + y0 * y1 + y1 * y1) * cr
    area = A2 / 2
    ct = Ct / (6 * area); cu = Cu / (6 * area)
    Itt = Itt / 12; Iuu = Iuu / 12
    if area < 0:
        area, Itt, Iuu = -area, -Itt, -Iuu
    return area, (ct, cu), Itt - area * ct * ct, Iuu - area * cu * cu


def cut(V, aff):
    """split convex polygon V by the line aff = 0 into (neg side, pos side) polygons (possibly empty)."""
    vals = [aval(aff, t, u) for t, u in V]
    P, Q = [], []
    n = len(V)
    for i in range(n):
        a, b = V[i], V[(i + 1) % n]
        fa, fb = vals[i], vals[(i + 1) % n]
        if fa <= 0:
            P.append(a)
        if fa >= 0:
            Q.append(a)
        if (fa < 0 < fb) or (fb < 0 < fa):
            lam = fa / (fa - fb)
            x = (a[0] + lam * (b[0] - a[0]), a[1] + lam * (b[1] - a[1]))
            P.append(x); Q.append(x)
    def clean(W):
        out = []
        for p in W:
            if not out or out[-1] != p:
                out.append(p)
        if len(out) > 1 and out[0] == out[-1]:
            out.pop()
        return out if len(out) >= 3 else []
    return clean(P), clean(Q)


def bbox(V):
    ts = [p[0] for p in V]; us = [p[1] for p in V]
    return (min(ts), max(ts)), (min(us), max(us))


def bisect(V):
    (t0, t1_), (u0, u1) = bbox(V)
    if t1_ - t0 >= u1 - u0:
        return cut(V, A(-(t0 + t1_) / 2, 1, 0))
    return cut(V, A(-(u0 + u1) / 2, 0, 1))


def integrate(V0, PF, budget_density, min_area=Fr(1, 10 ** 22), log=None):
    total = arb(0)
    stack = [V0]
    stats = dict(cert=0, cuts=0, bis=0, tiny=0)
    tiny_area = Fr(0)
    done_area = Fr(0)
    total_area = poly_moments(V0)[0]
    it = 0
    T0 = time.time()
    while stack:
        it += 1
        if it % PROG == 0:
            print(f"  progress: it {it} done-area {float(done_area / total_area):.4f} stack {len(stack)} {stats} "
                  f"rad {float(total.rad()):.2e} ({time.time() - T0:.0f}s)", flush=True)
        V = stack.pop()
        _VF.clear()
        area, (ct, cu), Mtt, Muu = poly_moments(V)
        if area == 0:
            continue
        if area < min_area:
            stats["tiny"] += 1
            tiny_area += area
            # crude bound for a tiny polygon: |g| <= sup over bbox of the ORIGINAL integrand bound, see crude_bound
            total += crude_bound(V, area)
            continue
        Z, ACT = structure_at(ct, cu)
        try:
            kinds = certify(Z, ACT, V)
        except Fail as e:
            P, Q = cut(V, e.aff)
            if not P or not Q:
                for merge in (True, False):
                    try:
                        Z, ACT = structure_exact(ct, cu, merge)
                        kinds = certify(Z, ACT, V)
                        P = None
                        break
                    except Fail as e2:
                        P, Q = cut(V, e2.aff)
                        if P and Q:
                            break
                if P is not None and P and Q:
                    stats["cuts"] += 1
                    stack += [P, Q]
                    continue
                if P is not None:
                    P, Q = [], []
            if P is not None:
                if not P or not Q:
                    # the failing form does not split V (certified one-sided): bisect instead
                    P, Q = bisect(V)
                    stats["bis"] += 1
                else:
                    stats["cuts"] += 1
                stack += [W for W in (P, Q) if W]
                continue
            stats["exact"] = stats.get("exact", 0) + 1
        (ta, tb), (ua, ub) = bbox(V)
        Tb = farb(ta).union(farb(tb)); Ub = farb(ua).union(farb(ub))
        H = g_jet(Z, ACT, kinds, Tb, Ub, PF)
        g0 = g_jet(Z, ACT, kinds, farb(ct), farb(cu), PF).v
        Mt, Mu = farb(Mtt), farb(Muu)
        htu = max(abs(float(H.tu.lower())), abs(float(H.tu.upper()))) * 1.000001
        mix = (Mt * Mu).sqrt()
        rem = H.tt * Mt / 2 + H.uu * Mu / 2 + arb(0, htu) * mix
        if not rem.is_finite() or float(rem.rad()) > float(budget_density) * float(area):
            P, Q = bisect(V)
            stats["bis"] += 1
            stack += [W for W in (P, Q) if W]
            continue
        stats["cert"] += 1
        done_area += area
        total += farb(area) * g0 + rem
    return total, stats, tiny_area


def crude_bound(V, area):
    """|g| <= (1/(t u)) * int_eps^VUP dv/v^2 <= 1/(t u eps) (VUP = u or rho'), since 0 <= 1 - f <= 1 on [0, 11.9] and |1-f| <= 1 always
    (f in [0, 1+delta]); used only on polygons of negligible area."""
    (ta, tb), (ua, ub) = bbox(V)
    b = 1 / (farb(ta) * farb(ua) * farb(eps))
    return arb(0, float((farb(area) * b * (1 + arb(2) ** -10)).upper()))


if __name__ == "__main__":
    which = sys.argv[1]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    budget = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-4   # remainder radius per unit area
    t0 = time.time()
    S = SieveArb(N=N, SMAX=24)
    PF = PhiFun(S)
    print(f"# tables N={N} in {time.time()-t0:.1f}s; delta = {PF.delta}; budget density {budget}", flush=True)
    if which == "R0":
        V0 = [(rhop, eps), (mu, eps), (mu, rhop), (rhop, rhop)]
        fl = 0.26096742817298474
    elif which == "Rmu":
        V0 = [(eps, eps), (mu, eps), (mu, mu)]
        fl = 1.138752494639231
    elif which == "Rrhop":
        V0 = [(eps, eps), (rhop, eps), (rhop, rhop)]
        fl = 0.016796739275150935
    elif which == "Rtau1":     # S95: eps < v < u < t < tau1
        V0 = [(eps, eps), (t1, eps), (t1, t1)]
        fl = 0.2333042434088167
    elif which == "R7":        # S95: rho' < u < t < tau1, eps < v < u
        V0 = [(rhop, rhop), (t1, rhop), (t1, t1)]
        fl = 0.1371699213357833
    elif which == "R8":        # S95: tau1 < t < mu, rho' < u < tau1, eps < v < u
        V0 = [(t1, rhop), (mu, rhop), (mu, t1), (t1, t1)]
        fl = 0.40655026098925345
    elif which == "R5":        # S95: rho' < u < t < mu, eps < v < rho' (constant upper v-limit)
        VUP = A(rhop)
        V0 = [(rhop, rhop), (mu, rhop), (mu, mu)]
        fl = 0.6798242236806636
    else:
        raise SystemExit("R0 | Rmu | Rrhop | Rtau1 | R7 | R8 | R5")
    K = int(sys.argv[4]) if len(sys.argv) > 4 else 1      # optional strip split in t: strip k of K
    k = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    if K > 1:
        ts = [p[0] for p in V0]
        ta, tb = min(ts), max(ts)
        a_, b_ = ta + (tb - ta) * Fr(k, K), ta + (tb - ta) * Fr(k + 1, K)
        if k > 0:
            V0 = cut(V0, A(-a_, 1, 0))[1]
        if k < K - 1:
            V0 = cut(V0, A(-b_, 1, 0))[0]
        print(f"# strip {k}/{K}: t in [{float(a_)}, {float(b_)}], area {float(poly_moments(V0)[0]):.6e}", flush=True)
    t0 = time.time()
    tot, st, tiny = integrate(V0, PF, Fr(budget))
    print(f"# RESULT {which} strip {k}/{K}: mid {tot.mid()} rad {tot.rad()}", flush=True)
    print(f"{which} in {tot.str(12, radius=True)}  rad {float(tot.rad()):.3e}  float(P1) {fl!r}  contained: "
          f"{tot.contains(arb(repr(fl)))}  stats {st} tiny-area {float(tiny):.2e}  ({time.time()-t0:.0f}s)", flush=True)
