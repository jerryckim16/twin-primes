"""Interval enclosures of I_9..I_15 of Lichtman, arXiv:2309.08522v1 (7.1), parameters (7.12), in the form used by
code/twinupper/lichtman_In.py / lichtman2023_In.py (Program 1, float):
    I = int int int omega((1 - t - u - v)/u) dt du dv / (t u^2 v),
        tlo < t < thi, ulo < u < uhi, vlo < v < vhi, t < u < v,
omega = Buchstab's function (omega = 0 on (0,1), omega(s) = 1/s on [1,2], (s omega(s))' = omega(s-1)).
Session 96 (research run, 10 Dec 2026). Program B (main session, python-flint arb). The float Program 1 values
(run23_In.log) are the comparison; until now the I's had only that one float program.

Method (every number an enclosure).
 1. Omega table (class OmegaArb): with Om(x) = int_1^x omega (Om = 0 for x <= 1) one has, for s >= 2,
    s omega(s) = 2 omega(2) + int_2^s omega(y-1) dy = 1 + Om(s-1)   (exact). Grid s_j = j/N (integers are nodes).
    omega at nodes: 1/s_j on [1,2], (1 + Om(s_j - 1))/s_j beyond. Om at nodes: trapezoid rule with exact remainder
    -h^3/12 omega''(xi) per cell (omega is C^2 inside every cell: its kinks are at 1, 2, 3 = nodes). omega', omega''
    on cells from the delay equations omega' = (omega(s-1) - omega(s))/s, omega'' = (omega'(s-1) - 2 omega'(s))/s
    (omega(y) = omega'(y) = 0 for y < 1); cell ranges of omega from (1 + Om(cell - 1))/cell, tightened by the
    mean-value form omega(s_j) + [0,h] omega'(cell).
 2. u exactly: with B = 1 - t - v and X = B/u - 1 (du/u^2 = -dX/B),
        int_{ua}^{ub} omega(X) du/u^2 = [Om(B/ua - 1) - Om(B/ub - 1)] / B,  ua = max(ulo, t), ub = min(uhi, v),
    so I = int int G(t,v) dt dv,  G = [Om(Xa) - Om(Xb)] / (B t v)  where ua < ub, and 0 elsewhere.
 3. (t,v) domain: the box cut by the lines where the formula changes: t = ulo, v = uhi, t = v, t = uhi, v = ulo,
    and Xa = k, Xb = k (k = 1..5) in each of the forms ua in {ulo, t}, ub in {uhi, v} (all affine in (t,v)). On each
    cell of the arrangement the structure (ua, ub choice, emptiness, Xa <= 1) is constant (read exactly at the
    centroid, verified by exact signs at the vertices; KMAX = 5 suffices since Xa <= 4.13 on every domain, and
    extra cut lines would only split cells further), and G is C^1 with a.e.-bounded second derivatives (Om'' =
    omega' is bounded; omega has its jump at 1 only on a cut line).
 4. On each convex cell: midpoint rule at the centroid with remainder bounded by the interval Hessian of the formula
    (second-order jets) over the cell's bounding box and the exact second moments (as in certify_R_2023.py,
    Session 94, audited); cells over budget are bisected.
"""
import sys, time, math, json
from fractions import Fraction as Fr
from flint import arb, ctx
from sieve_arb import hull, intersect
from certify_R_2023 import J, farb, poly_moments, cut, bbox, bisect, A, aval

ctx.prec = 128
rho, t3, t2, t1, rhop = (Fr(x) for x in ("0.275", "0.24589", "0.211", "0.163", "0.12313"))
D3 = {9: (t1, t3, t1, t3, t1, t3), 10: (t1, t2, t1, t2, t2, rho), 11: (t1, t2, t2, t3, t2, t3),
      12: (rhop, t1, rhop, t1, t3, rho), 13: (rhop, t1, t1, t2, t2, rho), 14: (rhop, t1, t2, rho, t2, rho),
      15: (t1, t2, t2, t3, t3, rho)}
P1 = {9: 0.033029555238, 10: 0.024784925410, 11: 0.008467029430, 12: 0.016753526600, 13: 0.056682755245,
      14: 0.026445921487, 15: 0.013608829285}   # run23_In.log (12 decimals)
NB = {9: 0.03302946361237290, 10: 0.02478468883695257, 11: 0.00846702943501183, 12: 0.01675350300679948,
      13: 0.05668271226232162, 14: 0.02644591610152882, 15: 0.01360882928201226}
KMAX = 5


class OmegaArb:
    def __init__(self, N=2000, SMAX=7):
        self.N, self.SMAX = N, SMAX
        h = arb(1) / N
        self.h = h
        Jn = SMAX * N
        s_ = lambda j: arb(j) / N
        cell = lambda j: arb(j).union(arb(j + 1)) / N
        wn = [None] * (Jn + 1); On = [None] * (Jn + 1)
        wr = [None] * Jn; d1 = [None] * Jn; d2 = [None] * Jn
        zero = arb(0)
        w_r = lambda j: wr[j] if j >= N else zero      # omega cell range, 0 below 1
        d1_r = lambda j: d1[j] if j >= N else zero
        On[N] = arb(0)
        for j in range(N, 2 * N + 1):
            wn[j] = 1 / s_(j)
        for j in range(N, Jn):
            c = cell(j)
            if j < 2 * N:
                wr[j] = 1 / c
                wr[j] = intersect(wr[j], hull(wn[j], wn[j + 1]))   # 1/s decreasing
            else:
                wr[j] = (1 + On[j - N] + h.union(arb(0)) * w_r(j - N)) / c
            # derivative ranges (delay equations)
            for _ in range(2):
                d1[j] = (w_r(j - N) - wr[j]) / c
                wr[j] = intersect(wr[j], wn[j] + h.union(arb(0)) * d1[j])
            d1[j] = (w_r(j - N) - wr[j]) / c
            d2[j] = (d1_r(j - N) - 2 * d1[j]) / c
            if j + 1 > 2 * N:
                wn[j + 1] = (1 + On[j + 1 - N]) / s_(j + 1)
            On[j + 1] = On[j] + h * (wn[j] + wn[j + 1]) / 2 - h ** 3 / 12 * d2[j]
        self.wn, self.On, self.wr, self.d1, self.d2 = wn, On, wr, d1, d2

    def _table(self, lo, hi):
        N = self.N
        j = math.floor(float(lo) * N)
        while not (arb(j) / N <= lo):
            j -= 1
        j = max(j, N)
        k = math.floor(float(hi) * N) + 1
        if k >= self.SMAX * N:
            raise ValueError("omega table: argument beyond SMAX")
        w = self.wr[j]; dw = self.d1[j]
        for i in range(j + 1, k + 1):
            w = hull(w, self.wr[i]); dw = hull(dw, self.d1[i])
        d = arb(lo).union(arb(hi)) - arb(j) / N
        # Om(x) = Om(s_j) + d omega(s_j) + int_{s_j}^x (x-y) omega'(y) dy  (omega abs. continuous on [1, oo))
        return self.On[j] + d * self.wn[j] + d * d / 2 * dw, w, dw

    def vals(self, x):
        """enclosures of Om(x), omega(x), omega'(x) for a real ball x."""
        xl, xh = x.lower(), x.upper()
        parts = []
        if xl < 1:
            parts.append((arb(0), arb(0), arb(0)))
        if xh >= 1:
            lo = xl if xl > 1 else arb(1)
            parts.append(self._table(lo, xh))
        out = parts[0]
        for p in parts[1:]:
            out = tuple(hull(a_, b_) for a_, b_ in zip(out, p))
        return out


# affine forms in (t, v): A(c0, ct, cv)  [certify_R_2023's (t,u) slots, second slot = v here]
def forms(tlo, thi, ulo, uhi, vlo, vhi):
    L = [A(-ulo, 1, 0), A(-uhi, 0, 1), A(0, 1, -1), A(-uhi, 1, 0), A(-ulo, 0, 1)]
    for k in range(1, KMAX + 1):
        L.append(A(1 - (k + 1) * ulo, -1, -1))     # Xa = k with ua = ulo:  1 - t - v = (k+1) ulo
        L.append(A(1, -(k + 2), -1))               # Xa = k with ua = t:    1 - v = (k+2) t
        L.append(A(1 - (k + 1) * uhi, -1, -1))     # Xb = k with ub = uhi
        L.append(A(1, -1, -(k + 2)))               # Xb = k with ub = v:    1 - t = (k+2) v
    return L


def structure(t, v, ulo, uhi):
    """exact structure at an interior point: (ua is t?, ub is v?) or None if the u-range is empty or Xa <= 1."""
    ua_t = t > ulo
    ub_v = v < uhi
    ua = t if ua_t else ulo
    ub = v if ub_v else uhi
    if not ua < ub:
        return None
    B = 1 - t - v
    if B / ua - 1 <= 1:
        return None
    return (ua_t, ub_v)


def G_jet(st, T, Vv, ulo, uhi, OM):
    ua_t, ub_v = st
    tj = J(T, arb(1), arb(0)); vj = J(Vv, arb(0), arb(1))
    Bj = (tj + vj) * -1 + 1
    ua = tj if ua_t else J(farb(ulo))
    ub = vj if ub_v else J(farb(uhi))
    Xa = Bj * ua.inv() + (-1)
    Xb = Bj * ub.inv() + (-1)
    Oa = Xa.apply(*OM.vals(Xa.v))
    Ob = Xb.apply(*OM.vals(Xb.v))
    return (Oa - Ob) * (Bj * tj * vj).inv()


def integrate_cell(V, st, ulo, uhi, OM, budget):
    total = arb(0); n = 0
    stack = [V]
    while stack:
        W = stack.pop()
        area, (ct, cv), Mtt, Mvv = poly_moments(W)
        if area == 0:
            continue
        (ta, tb), (va, vb) = bbox(W)
        Tb = farb(ta).union(farb(tb)); Vb = farb(va).union(farb(vb))
        H = G_jet(st, Tb, Vb, ulo, uhi, OM)
        g0 = G_jet(st, farb(ct), farb(cv), ulo, uhi, OM).v
        Mt, Mv = farb(Mtt), farb(Mvv)
        htv = max(abs(float(H.tu.lower())), abs(float(H.tu.upper()))) * 1.000001
        rem = H.tt * Mt / 2 + H.uu * Mv / 2 + arb(0, htv) * (Mt * Mv).sqrt()
        if not rem.is_finite() or float(rem.rad()) > budget * float(area):
            if area < Fr(1, 10 ** 24):
                raise RuntimeError("cell too small without meeting budget")
            P, Q = bisect(W)
            stack += [X for X in (P, Q) if X]
            continue
        total += farb(area) * g0 + rem
        n += 1
    return total, n


def run(n, OM, budget):
    tlo, thi, ulo, uhi, vlo, vhi = D3[n]
    V0 = [(tlo, vlo), (thi, vlo), (thi, vhi), (tlo, vhi)]
    cells = [V0]
    for f in forms(*D3[n]):
        nxt = []
        for W in cells:
            P, Q = cut(W, f)
            nxt += [X for X in (P, Q) if X]
        cells = nxt
    total = arb(0); npoly = 0; nz = 0
    FL = forms(*D3[n])
    for W in cells:
        area, (ct, cv), _, _ = poly_moments(W)
        if area == 0:
            continue
        # exact check: every form has one sign on the cell (all vertices >= 0 or all <= 0)
        for f in FL:
            vals = [aval(f, a, b) for a, b in W]
            if not (all(x >= 0 for x in vals) or all(x <= 0 for x in vals)):   # S96 audit style: raise, not assert
                raise RuntimeError("cell not on one side of a form")
        st = structure(ct, cv, ulo, uhi)
        if st is None:
            nz += 1
            continue
        v, k = integrate_cell(W, st, ulo, uhi, OM, budget)
        total += v; npoly += k
    return total, len(cells), nz, npoly


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-4
    which = [int(a) for a in sys.argv[3:]] or list(D3)
    t0 = time.time()
    OM = OmegaArb(N=N, SMAX=7)
    print(f"# omega table N={N} in {time.time()-t0:.1f}s; budget density {budget}", flush=True)
    for s in (2, 3, 4, 5, 6):
        print(f"#   omega({s}) in {OM.wn[s * N].str(15, radius=True)}  Om({s}) in {OM.On[s * N].str(15, radius=True)}")
    tot = arb(0)
    out = {}
    for n in which:
        t0 = time.time()
        v, nc, nz, npoly = run(n, OM, budget)
        tot += v
        out[n] = v
        print(f"# RESULT I{n}: mid {v.mid()} rad {v.rad()}", flush=True)
        print(f"I{n:<2d} in {v.str(12, radius=True)}  rad {float(v.rad()):.2e}  P1 {P1[n]} inside: "
              f"{v.contains(arb(repr(P1[n])))}  notebook {NB[n]} inside: {v.contains(arb(repr(NB[n])))}  "
              f"cells {nc} (zero {nz}) polys {npoly}  ({time.time()-t0:.0f}s)", flush=True)
    if len(which) == len(D3):
        print(f"sum I9..I15 in {tot.str(12, radius=True)}  rad {float(tot.rad()):.2e}  P1 sum 0.179772542693  "
              f"notebook sum 0.179772142537", flush=True)
