#!/usr/bin/env python3
"""Twin part (section D) of route card J at larger x, single pass with checkpoints at several x.

Run: /usr/bin/python3 -I code/parity/exponent_extrapolation_twins.py 100000000 > code/parity/exponent_extrapolation_twins.out
Needs numpy.  ~10 min at 1e8.  Prints, for z in {1, 1.5, 2, 3}:
  T_z(a) = sum_{n<=x} Lambda_z(n) Lambda(n+2) / (z 2C_2 x L^(z-1)),
  D_z = sum lambda(n) Lambda_z(n) Lambda(n+2), D_z / x and the relative twist 2 D_z / (z 2C_2 x L^(z-1)) = T_z(a+) - T_z(a-).
Computed (finite-x illustration).  Independent of exponent_extrapolation_check.py except for the definition of Lambda_z.
"""
import math, sys, time
import numpy as np

X = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 8
C2 = 0.66016181584686957
H = 2 * C2
t0 = time.time()
N = X + 3
spf = np.zeros(N + 1, dtype=np.int32)
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == 0:
        blk = spf[p * p::p]
        blk[blk == 0] = p
        spf[p * p::p] = blk
primes = np.nonzero(spf[5:N + 1] == 0)[0] + 5   # primes >= 5 (n = p - 2 >= 3)
print(f"# sieve to {N}: {time.time() - t0:.1f}s, {len(primes)} primes p in [5, {N}]")
zs = (1.0, 1.5, 2.0, 3.0)
checkpoints = [10 ** j for j in range(6, 20) if 10 ** j <= X]
if checkpoints[-1] != X:
    checkpoints.append(X)
S = {z: 0.0 for z in zs}
D = {z: 0.0 for z in zs}
ci = 0
spf_l = spf  # local
for p in primes.tolist():
    n = p - 2
    while ci < len(checkpoints) and n > checkpoints[ci]:
        x = checkpoints[ci]
        L = math.log(x)
        print(f"x={x:.0e} ({time.time() - t0:.0f}s)")
        for z in zs:
            sc = z * H * x * L ** (z - 1)
            print(f"   z={z}: T_z(a)={S[z] / sc:.5f}  D_z/x={D[z] / x:+.4f}  2D_z/(z H x L^(z-1))={2 * D[z] / sc:+.5f}")
        sys.stdout.flush()
        ci += 1
    if n > X:
        break
    # factor n
    ps = []
    Om = 0
    m = n
    while m > 1:
        q = int(spf_l[m]) or m
        ps.append(q)
        while m % q == 0:
            m //= q
            Om += 1
    lam = -1 if Om & 1 else 1
    r = len(ps)
    lp = math.log(p)
    vals = {z: 0.0 for z in zs}
    for mask in range(1 << r):
        d = 1
        sg = 1
        for i in range(r):
            if mask >> i & 1:
                d *= ps[i]
                sg = -sg
        e = n // d
        if e > 1:
            le = math.log(e)
            for z in zs:
                vals[z] += sg * le ** z
    for z in zs:
        v = vals[z] * lp
        S[z] += v
        D[z] += lam * v
x = X
L = math.log(x)
if ci < len(checkpoints):
    print(f"x={x:.0e} ({time.time() - t0:.0f}s)")
    for z in zs:
        sc = z * H * x * L ** (z - 1)
        print(f"   z={z}: T_z(a)={S[z] / sc:.5f}  D_z/x={D[z] / x:+.4f}  2D_z/(z H x L^(z-1))={2 * D[z] / sc:+.5f}")
print(f"# done {time.time() - t0:.0f}s")
