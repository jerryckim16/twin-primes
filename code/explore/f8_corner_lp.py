"""F8 (Session 102): which level of distribution does the factorisation step of
Lichtman arXiv:2309.08522v1 actually give in the mu-corner (t, u in [1/5, mu],
p1 p2^2 > D)?

Requirement (Lichtman 2023, Prop. 5.2 with a = -2 fixed, i.e. alpha = 0, and
the use of Prop. 6.1 in §5 with A = N x^-delta, N in [x^eps, x^(1/3+eps)]):
for EVERY lam in [0, 1/3] the modulus d = p1 p2 m (m x^eps-smooth, continuously
splittable) has a factorisation d = a b c with exponents (al, be, ga):
     al <= lam
     2 lam + be + 2 ga <= 1
     lam + al + 5 be + 2 ga <= 2                    (alpha*theta = 0)
     2 th (lam + ga - be) + lam + al + 5 be + 2 ga <= 2
     al + be + ga = level.
p1 = x^t, p2 = x^u (and optionally p3 = x^v) are indivisible.  The smooth
mass is level - t - u (- v).  (Strict inequalities and the epsilons are
dropped: we compute the supremum.)

Output: max level theta*(t, u) by bisection, against the level (1+t)/2 that
(6.4)/(7.3) assigns via subsum t1 (Prop. 6.5 (i), b = p1), which needs
p1 p2^2 <= D.

Heuristic / exploratory (float LP).  Exact re-derivation in the card.
"""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np


def feasible_lams(level, primes, th, lams):
    """boolean array over lams: is there a factorisation?  Exact elimination:
    gamma = L - al - be; for each placement the constraints are affine bounds
    on be with coefficients affine in al; the feasible al-set is an interval
    obtained from all (lower, upper) pairs."""
    L = level
    s = L - sum(primes)
    ok = np.zeros(len(lams), bool)
    if s < -1e-15:
        return ok
    lam = np.asarray(lams, float)
    for place in itertools.product(range(3), repeat=len(primes)):
        B = [0.0, 0.0, 0.0]
        for p, k in zip(primes, place):
            B[k] += p
        # al in [B0, min(lam, B0+s)]
        alo = np.full_like(lam, B[0]); ahi = np.minimum(lam, B[0] + s)
        # be >= c0 + c1*al  (lower), be <= d0 + d1*al (upper); c0,d0 arrays over lam
        lows = [(np.full_like(lam, B[1]), 0.0),
                (np.full_like(lam, B[0] + B[1]), -1.0),
                (2 * L - 1 + 2 * lam, -2.0)]
        ups = [(np.full_like(lam, B[1] + s), 0.0),
               (np.full_like(lam, L - B[2]), -1.0),
               ((2 - 2 * L - lam) / 3, 1.0 / 3),
               ((2 - lam - 2 * L - 2 * th * (lam + L)) / (3 - 4 * th), (1 + 2 * th) / (3 - 4 * th))]
        lo_al, hi_al = alo.copy(), ahi.copy()
        for c0, c1 in lows:
            for d0, d1 in ups:
                # c0 + c1 al <= d0 + d1 al  <=>  (c1-d1) al <= d0 - c0
                k = c1 - d1; r = d0 - c0
                if abs(k) < 1e-15:
                    lo_al = np.where(r < -1e-12, np.inf, lo_al)
                elif k > 0:
                    hi_al = np.minimum(hi_al, r / k)
                else:
                    lo_al = np.maximum(lo_al, r / k)
        ok |= lo_al <= hi_al + 1e-12
    return ok


def ok_all_lam(level, primes, th, lams):
    return bool(feasible_lams(level, primes, th, lams).all())


def max_level(primes, th, lams, lo=None, hi=0.7, it=30):
    lo = sum(primes) if lo is None else lo
    if not ok_all_lam(lo, primes, th, lams):
        return None
    for _ in range(it):
        mid = (lo + hi) / 2
        if ok_all_lam(mid, primes, th, lams):
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    th = float(Fr(sys.argv[1])) if len(sys.argv) > 1 else 0.0
    lams = np.linspace(0, 1 / 3, 20001)
    for t, u in [(0.18, 0.17), (0.2, 0.2), (0.201, 0.2), (0.203, 0.2), (0.203, 0.201),
                 (0.203, 0.203), (0.21, 0.205), (0.21, 0.21)]:
        m = max_level([t, u], th, lams)
        print(f"t={t} u={u}  maxlevel={m:.6f}  (1+t)/2={(1+t)/2:.6f}  t+2u={t+2*u:.4f}  1-2u={1-2*u:.4f}")
