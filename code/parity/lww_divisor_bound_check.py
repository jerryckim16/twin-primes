#!/usr/bin/env python3
"""Exact checks for the elementary replacement of LWW (4.9) (route card
notes/parity-attempts/2026-11-29-lww-divisor-bound.md).  Run: /usr/bin/python3 -I code/parity/lww_divisor_bound_check.py

(A) pointwise lemma: tau(n) <= 2^(2k-1) * max_{d|n, d<=n^(1/k)} tau(d)^(2k), all n <= NMAX, k = 1..4
    (+ negative control: tau(n) <= max tau(d) (constant 1, exponent 1) must fail).
(B) (j+1)^m <= binom(j + 2^m - 1, 2^m - 1), j <= 300, m <= 8, i.e. tau^m <= tau_{2^m} at prime powers
    (+ control: 2^m replaced by 2^m - 1 must fail).
(C) the final bound  S(l,H) := sum_{h<=H, lh>2} tau(lh-2)^2 <= 192 H (1+log H)^256  for l <= H (trivially true
    numerically; recorded with the ratio S/(H (log H)^3) to show the true size) and the intermediate
    S <= 64 * sum_{d <= sqrt(lH)} tau(d)^8 * #{h<=H : d | lh-2}, checked exactly.
"""
import math, time, random
from math import comb, gcd
t0 = time.time()
NMAX = 300000
# smallest-prime-factor sieve and tau
spf = list(range(NMAX + 1))
for p in range(2, int(NMAX ** 0.5) + 1):
    if spf[p] == p:
        for q in range(p * p, NMAX + 1, p):
            if spf[q] == q: spf[q] = p
def fact(n):
    f = {}
    while n > 1:
        p = spf[n]; f[p] = f.get(p, 0) + 1; n //= p
    return f
def divisors(n):
    ds = [1]
    for p, a in fact(n).items():
        ds = [d * p ** e for d in ds for e in range(a + 1)]
    return ds
tau = [0] * (NMAX + 1)
for d in range(1, NMAX + 1):
    for q in range(d, NMAX + 1, d): tau[q] += 1
def iroot_le(d, n, k):  # d <= n^(1/k) exactly
    return d ** k <= n
fails = 0; controls_caught = 0
# (A)
for k in range(1, 5):
    worst = 0.0; ctrl = False
    for n in range(1, NMAX + 1):
        m = max(tau[d] for d in divisors(n) if iroot_le(d, n, k))
        if tau[n] > 2 ** (2 * k - 1) * m ** (2 * k): fails += 1
        if tau[n] > m: ctrl = True  # control: tau(n) <= max tau(d), d<=n^(1/k), must fail
        worst = max(worst, tau[n] / (2 ** (2 * k - 1) * m ** (2 * k)))
    if k >= 2: controls_caught += ctrl  # k = 1 control is vacuous (d = n allowed)
    print(f"(A) k={k}: max ratio tau(n)/bound = {worst:.4f} (n<={NMAX}); control tau(n)<=max tau(d) fails: {ctrl}")
# (B)
ctrlB = False
for m in range(1, 9):
    M = 2 ** m
    for j in range(0, 301):
        if (j + 1) ** m > comb(j + M - 1, M - 1): fails += 1
        if (j + 1) ** m > comb(j + M - 2, M - 2): ctrlB = True
controls_caught += ctrlB
print(f"(B) (j+1)^m <= C(j+2^m-1, 2^m-1) for j<=300, m<=8; control with 2^m-1 fails: {ctrlB}")
# (C)
ctrlC = False
ctrlG = False
random.seed(1)
cases = [(3, 1000), (5, 2000), (7, 5000), (101, 2000), (1, 100000), (999, 299), (15, 19000), (2, 50000)]
cases += [(random.randrange(1, 300), random.randrange(300, 1000)) for _ in range(20)]
for l, H in cases:
    if l > H or l * H > NMAX: continue
    S = sum(tau[l * h - 2] ** 2 for h in range(1, H + 1) if l * h > 2)
    # intermediate bound, exactly
    N = l * H
    inter = 0
    for d in range(1, math.isqrt(N) + 1):
        cnt = sum(1 for h in range(1, H + 1) if l * h > 2 and (l * h - 2) % d == 0)
        g = gcd(l, d)
        if cnt > g * H / d + 1: fails += 1
        if cnt > H / d: ctrlC = True  # control: count <= H/d without +1 must fail somewhere
        if cnt > H / d + 1: ctrlG = True  # control: dropping g (count <= H/d + 1) must fail for even l
        if g > 2 and cnt > 0: fails += 1  # solvability needs g | 2
        inter += tau[d] ** 8 * cnt
    if S > 64 * inter: fails += 1
    final = 192 * H * (1 + math.log(H)) ** 256
    if S > final: fails += 1
    print(f"(C) l={l:4d} H={H:6d}: S={S:9d}  S/(H log^3 H)={S/(H*math.log(H)**3):.4f}  S/(64*inter)={S/(64*inter):.2e}")
controls_caught += ctrlC + ctrlG
print(f"(C) control count <= H/d + 1 (g dropped) fails: {ctrlG}")
print(f"(C) control count <= H/d fails: {ctrlC}")
print(f"failures: {fails}; negative controls caught: {controls_caught}/6 (k=1 control in (A) vacuous, not counted); time {time.time()-t0:.1f} s")
