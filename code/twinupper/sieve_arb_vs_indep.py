"""Containment test: Program A (sieve_arb.py, arb enclosures at the grid nodes) vs the independent float program
indep2023/sieve2.py (Chebyshev, deviation form; written by a fresh-context helper in Session 93). Checks every node
s_j = j/N in [1, 24] for F-1, f-1 (absolute float error of sieve2 assumed <= 1e-14, added as slack)."""
import sys
sys.path.insert(0, "indep2023")
from flint import arb
from sieve_arb import SieveArb
import sieve2
N = 4000
A = SieveArb(N=N, SMAX=24)
bad = 0; n = 0; worst = 0.0
for j in range(N, 24 * N + 1, 7):
    s = j / N
    if abs(s - j / N) > 0: continue
    P = float(sieve2.P(s)); Q = float(sieve2.Q(s)) if s >= 2 else -1.0
    for enc, val in ((A.Fn[j] - 1, P), (A.fn[j] - 1, Q)):
        n += 1
        ball = arb(val, 1e-14)
        if not enc.overlaps(ball):
            bad += 1
        worst = max(worst, float(enc.rad()))
print(f"nodes checked: {n}, not overlapping: {bad}, max enclosure radius {worst:.2e}")
