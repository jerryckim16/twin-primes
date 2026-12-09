"""Audit: SieveArb.range_hull block lookup. Blocks are built at b0 = N + 64k (key b0//64) but looked up at j with
j % 64 == 0 under key j//64; unless 64 | N the block used covers cells j+(N%64) .. j+(N%64)+63, not j .. j+63.
Compare range_hull with the brute-force hull of the per-cell ranges; also measure the effect on PhiFun._table."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from flint import arb, ctx
from sieve_arb import SieveArb, hull

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
S = SieveArb(N=N, SMAX=24)
print("N =", N, " N % 64 =", N % 64)
rng = random.Random(0)
bad = 0; worst = 0.0; ex = None
for trial in range(1500):
    j0 = rng.randrange(2 * N, 22 * N)
    j1 = min(j0 + rng.randrange(64, 3 * N), 23 * N - 1)
    for which, R in (("df", S.df), ("f", S.fr)):
        fast = S.range_hull(which, j0, j1)
        # exact extreme endpoints (no repeated hulls: arb's 30-bit radius rounding would widen a long hull chain)
        slo = min(R[j].lower() for j in range(j0, j1 + 1)); shi = max(R[j].upper() for j in range(j0, j1 + 1))
        slow = arb(slo).union(arb(shi))
        lo_miss = float(fast.lower() - slo); hi_miss = float(shi - fast.upper())
        m = max(lo_miss, hi_miss)
        if m > 0:
            bad += 1
            if m > worst:
                worst, ex = m, (which, j0, j1, j0 / N, j1 / N, fast.str(10, radius=True), slow.str(10, radius=True))
print("queries where range_hull misses part of the true hull:", bad, "of", 2 * 3000)
print("worst miss:", worst, ex)
