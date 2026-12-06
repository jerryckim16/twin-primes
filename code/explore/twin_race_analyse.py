"""Analyse twin-prime races in residue classes (exploration, Session 84, 6 Dec 2026).
Input: the TSV of twin_race.c. Adds the prime-power pairs (n, n+2) with Lambda(n)Lambda(n+2) != 0 and one of n, n+2 a
proper prime power (computed here with sympy.isprime), and compares, on a logarithmic scale of x, the mean deviation of
each admissible class from the class average, for (i) the prime-only weighted count T(x;q,a) = sum log p log(p+2) and
(ii) the full Lambda-weighted sum. Hypothesis tested ('Chebyshev-type bias from prime powers'): (ii) shows no bias, and
the bias of (i) equals minus the prime-power contribution. Usage: python3 -I twin_race_analyse.py file.tsv"""
import sys, math
from sympy import isprime, primerange
import numpy as np
rows = {}
for line in open(sys.argv[1]):
    f = line.split('\t'); x = int(f[0]); q = int(f[1])
    rows.setdefault(q, []).append((x, [float(t.split(':')[1]) for t in f[2:]], [int(t.split(':')[0]) for t in f[2:]]))
N = max(r[0] for r in rows[5])
# prime-power pairs: (m, m+2) with m or m+2 = p^k, k >= 2, both Lambda != 0, m >= 5
def lam(t):
    """von Mangoldt Lambda(t) for t >= 2 (trial division beyond the primality test)."""
    if isprime(t): return math.log(t)
    for r in primerange(2, int(t ** 0.5) + 2):
        if t % r == 0:
            while t % r == 0: t //= r
            return math.log(r) if t == 1 else 0.0
    return 0.0
pp = {}
for p in primerange(2, int(N ** 0.5) + 3):
    m = p * p
    while m <= N + 2:
        if 5 <= m <= N:            # pair (m, m+2)
            w = lam(m + 2)
            if w > 0: pp[m] = math.log(p) * w
        if 5 <= m - 2 <= N:        # pair (m-2, m)
            w = lam(m - 2)
            if w > 0: pp[m - 2] = math.log(p) * w
        m *= p
pp = sorted(pp.items())

print(f"N = {N:.3e}; prime-power pairs (n, n+2), n <= N, n >= 5: {len(pp)} (first: {pp[:6]})")
for q in sorted(rows):
    adm = [a for a in range(q) if math.gcd(a, q) == 1 and math.gcd(a + 2, q) == 1]
    if len(adm) < 2: continue
    data = rows[q]; xs = np.array([r[0] for r in data], float)
    T = np.array([[r[1][a] for a in adm] for r in data])
    C = np.array([[r[2][a] for a in adm] for r in data], float)
    P = np.zeros_like(T)
    for i, x in enumerate(xs):
        for (n, w) in pp:
            if n <= x and n % q in adm: P[i, adm.index(n % q)] += w
    sel = xs >= 1e6
    norm = np.sqrt(xs)[:, None]
    def dev(M): return (M - M.mean(axis=1, keepdims=True)) / norm
    d_prime, d_full, d_pp = dev(T)[sel], dev(T + P)[sel], dev(P)[sel]
    print(f"\nq = {q}, admissible classes {adm}; {sel.sum()} log-spaced checkpoints 1e6..{N:.0e}")
    print("  class | mean dev prime-only /sqrt(x) | sd | mean dev Lambda-full | predicted (-pp dev) | share of x with lead (count)")
    Cd = (C - C.mean(axis=1, keepdims=True))[sel]
    for j, a in enumerate(adm):
        print(f"  {a:5d} | {d_prime[:, j].mean():+.4f} | {d_prime[:, j].std():.4f} | {d_full[:, j].mean():+.4f} | {-d_pp[:, j].mean():+.4f} | {np.mean(Cd[:, j] > 0):.2f}")
    print(f"  final counts at x = {xs[-1]:.0e}: " + ", ".join(f"{a}: {int(C[-1, j])}" for j, a in enumerate(adm)))
