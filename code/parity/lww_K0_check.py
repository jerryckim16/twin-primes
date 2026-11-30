#!/usr/bin/env python3
"""Exponent bookkeeping for the number K of auxiliary prime sets in Lu-Wang-Wu
(arXiv:2610.20242v2, CLAIMED), and the Session 39/40 transfer.  Route card:
notes/parity-attempts/2026-11-30-lww-minimal-K.md.  Exact rational arithmetic.

Chain (pages of LWW v2):
  (a) T_3 << sum_{segments} (X/Y * L^{2*cs} * Q_Y)^{1/2}            (4.6)-(4.8), p.16, (5.32) p.70
      -> need Q_Y - Q_Y^maj << XY L^{-A_Q},  A_Q > 2*(seg + cs)
  (b) Prop 4.3 (p.27, (4.66) p.30): sum_d0 <f,A f>/d0 << XY L^{-E0 + Cf + d0}
      -> need E0 > A_Q + Cf + d0
  (c) Prop 4.6 proof (p.53, (4.147) p.57): need ||O_j|| <= L^{-A_op}, A_op > E0 + slack
  (d) (4.132) p.52: ||O_j^ind|| << sqrt(eps_K) = L^{1 - (theta/2) K}, J+1 ~ L^theta (p.18: theta = 1/100)
      -> need K > (A_op + 1) / (theta/2)
"""
from fractions import Fraction as F
import math

def K0(seg, cs, Cf, d0, slack, theta, lww_margin=False, AQ=None):
    """Smallest integer K satisfying the strict inequalities above (exact)."""
    if AQ is None:
        AQ = 2 * (seg + cs)                 # strict: A_Q must exceed this
    E0 = AQ + Cf + d0                       # strict
    Aop = E0 + slack                        # strict
    if theta == 0:
        return None, AQ, E0, Aop            # no fixed K works (negative control)
    extra = 3 if lww_margin else 1          # LWW write K > 200(A+3); (4.135) needs only 200(A+1)
    bound = (Aop + extra) / (theta / 2)     # strict
    return math.floor(bound) + 1, AQ, E0, Aop

th = F(1, 100)
rows = [
 # label,                                   seg,      cs,      Cf, d0,         slack, theta, margin, AQ override
 ("Thm 1, LWW constants as written",       F(3),     F(0),    F(4), F(2)-F(0), F(5), th, True,  F(8)),
 ("Thm 1, honest",                         F(6,5),   F(0),    F(2), F(21,100), F(0), th, False, None),
 ("transfer S39/S40, LWW constants",       F(3),     F(1,2),  F(4), F(2),      F(5), th, True,  F(9)),  # LWW-style A_Q = 2(3+1/2)+2 (audit S67: was 7, gave 4201)
 ("transfer S39/S40, honest",              F(6,5),   F(1,2),  F(2), F(21,100), F(0), th, False, None),
 ("transfer, honest, J ~ L^0.049 (p.45)",  F(6,5),   F(1,2),  F(2), F(21,100)+F(39,1000), F(0), F(49,1000), False, None),
 ("transfer, J ~ L^0.79 (Heuristic, not a floor)",F(6,5),  F(1,2),  F(2), F(99,100), F(0), F(79,100), False, None),
]
print("K_0 bookkeeping (strict thresholds; exponents of L)")
print(f"{'case':42s} {'A_Q>':>6s} {'E0>':>6s} {'A_op>':>6s} {'K_0':>6s}")
for lab, seg, cs, Cf, d0, slack, theta, margin, AQ in rows:
    k, aq, e0, aop = K0(seg, cs, Cf, d0, slack, theta, margin, AQ)
    print(f"{lab:42s} {float(aq):6.2f} {float(e0):6.2f} {float(aop):6.2f} {k:6d}")

# Reproduce LWW's own statement: A_op = E0+5, K > 200(A_op+3), E0 > A_Q + 4C + 2 (C=1).
k, *_ = K0(F(3), F(0), F(4), F(2), F(5), th, True, F(8))
assert k == 200 * (8 + 4 + 2 + 5 + 3) + 1, k
print("check: LWW-as-written Thm 1 gives K_0 = 200*(A_Q+4C+10)+1 with A_Q=8, C=1:", k)

print("\nNegative controls")
# NC1: K = 0 gives operator bound L^{1}: no saving at all.
for K in (0, 1, 2, 100, 200, 1322, 1323):
    expo = 1 - th / 2 * K
    print(f"  K={K:5d}: ||O^ind|| << L^({float(expo):+.3f})")
# NC2: J fixed (theta = 0): gain per prime is a constant factor; no fixed K reaches L^{-A}.
k, *_ = K0(F(6,5), F(1,2), F(2), F(21,100), F(0), F(0))
assert k is None
print("  theta=0 (J fixed): no fixed K works; K must grow like (A_op+1) log L / log(J+1)")
# NC3: K = 1 or 2 would need J+1 >= L^{2(A_op+1)} ~ L^13, i.e. D >= exp(L^13 * L^0.1) > x.
k, aq, e0, aop = K0(F(6,5), F(1,2), F(2), F(21,100), F(0), th)
print(f"  K=1 would need J+1 >= L^{float(2*(aop+1)):.2f}; K=2 needs L^{float(aop+1):.2f}; "
      "while LWW's other constraints keep J <= about L^{0.9} (audit S67: retunes up to a_K ~ 1/10)")

# Control (Heath-Brown / Mobius-log split of Lambda): an auxiliary prime p | N lands in a
# Mobius variable for a positive fraction of the factorisation slots (measured below: about 1/3), so no fixed sign.
def divisors(n):
    ds = [1]
    m, q = n, 2
    while q * q <= m:
        if m % q == 0:
            e = 0
            while m % q == 0:
                m //= q; e += 1
            ds = [d * q**i for d in ds for i in range(e + 1)]
        q += 1
    if m > 1:
        ds = ds + [d * m for d in ds]
    return sorted(ds)

def mu(n):
    r, m, q = 1, n, 2
    while q * q <= m:
        if m % q == 0:
            m //= q
            if m % q == 0:
                return 0
            r = -r
        q += 1
    return -r if m > 1 else r

def hb2_slots(N, p, z):
    """Heath-Brown k=2: N = m1 m2 n1 n2 with m_i <= z (and the k=1 term N = m n).
    Return (weighted count with p in a Mobius slot, total weighted count)."""
    inmu = tot = 0
    for d in divisors(N):                       # k = 1 term: N = m*n, m <= z, weight |2 mu(m) log n|
        if d <= z and mu(d) != 0:
            w = 2 * math.log(N // d) if N // d > 1 else 0
            tot += w; inmu += w if d % p == 0 else 0
    for m1 in divisors(N):
        if m1 > z or mu(m1) == 0: continue
        for m2 in divisors(N // m1):
            if m2 > z or mu(m2) == 0: continue
            r = N // (m1 * m2)
            for n1 in divisors(r):
                w = math.log(n1) if n1 > 1 else 0
                tot += w
                if m1 % p == 0 or m2 % p == 0: inmu += w
    return inmu, tot

import random
random.seed(1)
fr = []
for _ in range(40):
    N0 = random.randrange(10**4, 10**5)
    p = 101
    if N0 % p == 0: continue
    a, t = hb2_slots(p * N0, p, z=int((p * N0) ** 0.5))
    if t > 0: fr.append(a / t)
print(f"\nControl: weighted fraction with aux prime p=101 in a Mobius slot (HB k<=2, 40 random N):"
      f" mean {sum(fr)/len(fr):.3f}, min {min(fr):.3f}, max {max(fr):.3f}")
# Negative control: a prime p > z can never be in a Mobius slot (m_i <= z): fraction 0.
a, t = hb2_slots(10007 * 12, 10007, z=50)
print(f"Negative control: p=10007 > z=50: fraction {a/t:.3f} (must be 0)")
