"""Diagnostic (Session 97): does Pascadi's G1 = 38.8989 come from keeping the 2023 kink mu0 = 25/107 in the
piecewise form (7.11) of the level, theta_0(t) = (1+t)/2 (t <= mu0), 1-(3/2-2 theta)t/(1+theta) (t > mu0), with
theta = 0 but mu0 not updated to (1-theta)/(4-3theta) = 1/4?  Program 1 with th1 and comp_th overridden.
Usage: python3 pascadi2025_diag_mu0.py <mu0> <names>."""
import sys, json, time
import pascadi2025_Gn as W
P = W.P
MU0 = eval(sys.argv[1])


def th1(s):
    return (1 + s) / 2 if s <= MU0 else 1 - 1.5 * s


def comp_th(s0, lo, hi):  # v -> th1(s0 + v), piecewise (not a min of affines when MU0 < 1/4)
    x = MU0 - s0
    if x <= lo:
        return [(1 - 1.5 * s0, -1.5, lo, hi)]
    if x >= hi:
        return [(0.5 + 0.5 * s0, 0.5, lo, hi)]
    return [(0.5 + 0.5 * s0, 0.5, lo, x), (1 - 1.5 * s0, -1.5, x, hi)]


P.th1 = th1; P.comp_th = comp_th
P.TOL = dict(epsabs=1e-8, epsrel=1e-8, limit=400)   # diagnostic: 1e-4 accuracy on G1 suffices
from scipy.integrate import quad


def R_triple(tlo, thi, ulo, uhi_fn, vhi_fn):   # as in lichtman2023_Gn, plus the u-break t + u = MU0 (jump of th1)
    def ft(t):
        a, b = ulo, uhi_fn(t)
        pts = [x for x in (MU0 - t,) if a < x < b]
        return quad(lambda u: P.inner_v(P.eps, vhi_fn(t, u), t, u) / u, a, b, points=pts or None, **P.TOL)[0] / t
    return quad(ft, tlo, thi, points=[MU0 / 2], **P.TOL)[0]


P.R_triple = R_triple
if __name__ == "__main__":
    print("segment check:", W.check_segments(), flush=True)
    for name in sys.argv[2:]:
        T = time.time(); v = P.JOBS[name]()
        print(name, repr(v), round(time.time() - T, 1), flush=True)
