#!/usr/bin/env python3
"""Local-model comparison for route card J, section D: is the slow decay of the lambda-twisted twin sums a
local (small-prime) secondary-term effect?

Run: /usr/bin/python3 -I code/parity/exponent_extrapolation_model.py > code/parity/exponent_extrapolation_model.out
Needs numpy; ~1 min.  Heuristic / Computed.
Model (Cramer-Granville type, sieve level y): Lambda(n+2) is replaced by E_y(n) = prod_{q<y} q/(q-1) * 1[(n+2, P(y)) = 1].
Lambda_k for k = 1, 2, 3 via Lambda_{k+1} = Lambda_k log + Lambda * Lambda_k (exact, all n <= x).
Prints T_k^model = sum Lambda_k E_y / (k 2C_2 x L^(k-1)) and the twist 2 sum lambda Lambda_k E_y / (k 2C_2 x L^(k-1)),
next to the true values from exponent_extrapolation_twins.out.  The model's own normaliser should be the model's
singular series, not 2C_2; we print both.
"""
import math, time
import numpy as np

t0 = time.time()
X = 10 ** 7
N = X + 3
spf = np.zeros(N + 1, dtype=np.int32)
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == 0:
        blk = spf[p * p::p]
        blk[blk == 0] = p
        spf[p * p::p] = blk
isprime = spf == 0
isprime[:2] = False
primes = np.nonzero(isprime)[0]
Om = np.zeros(N + 1, dtype=np.int8)
Lam = np.zeros(N + 1)
pp = []  # prime powers (q, log p)
for p in primes.tolist():
    pk = p
    while pk <= N:
        Om[pk::pk] += 1
        Lam[pk] = math.log(p)
        pp.append((pk, math.log(p)))
        pk *= p
lam = np.where(Om % 2 == 0, 1.0, -1.0)
logs = np.zeros(N + 1)
logs[1:] = np.log(np.arange(1, N + 1))


def conv_Lambda(f):
    out = np.zeros(N + 1)
    for q, lp in pp:
        J = N // q
        out[q:q * J + 1:q] += lp * f[1:J + 1]
    return out


L1 = Lam.copy()
L2 = L1 * logs + conv_Lambda(L1)
L3 = L2 * logs + conv_Lambda(L2)
print(f"# Lambda_1..3 to {N}: {time.time() - t0:.1f}s")
# sanity: Lambda_2(pq) = 2 log p log q, Lambda_2(p) = log^2 p
assert abs(L2[15] - 2 * math.log(3) * math.log(5)) < 1e-9 and abs(L2[7] - math.log(7) ** 2) < 1e-9
assert abs(L3[30] - 6 * math.log(2) * math.log(3) * math.log(5)) < 1e-9
Lk = {1: L1, 2: L2, 3: L3}
C2 = 0.66016181584686957
H = 2 * C2
for y in (30, 1000):
    qs = [q for q in primes.tolist() if q < y]
    E = np.full(N + 1, math.prod(q / (q - 1) for q in qs))
    for q in qs:
        E[(q - 2) % q::q] = 0.0   # n + 2 divisible by q
    # model singular series of the pair (n, n+2) at level y: mean of E over n coprime to P(y), times prod q/(q-1)
    Hm = math.prod(q / (q - 1) for q in qs) * math.prod((q - 2) / (q - 1) if q > 2 else 1.0 for q in qs)
    print(f"\nmodel level y={y}: pair singular series H_y = {Hm:.5f} (2C_2 = {H:.5f})")
    for x in (10 ** 6, 10 ** 7):
        L = math.log(x)
        for k in (1, 2, 3):
            s = float(np.sum(Lk[k][3:x + 1] * E[3:x + 1]))
            d = float(np.sum(lam[3:x + 1] * Lk[k][3:x + 1] * E[3:x + 1]))
            sc = k * H * x * L ** (k - 1)
            print(f"   x={x:.0e} k={k}: T_k^model (2C2-norm)={s / sc:.5f}  (H_y-norm)={s / (sc / H * Hm):.5f}  "
                  f"twist 2D/(k 2C2 x L^(k-1))={2 * d / sc:+.5f}  D/x={d / x:+.4f}")
print(f"# done {time.time() - t0:.0f}s")
