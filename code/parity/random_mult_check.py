"""Route card K (2026-12-03): random completely multiplicative functions and the vertex lambda.

Run:  /usr/bin/python3 -I code/parity/random_mult_check.py > code/parity/random_mult_check.out

Completely multiplicative f: N -> {+-1} is a vertex eps = (f(p))_p of the cube {+-1}^P.
P_x(f) = sum_{n<=x} f(n) f(n+2) = sum_n f(core(n(n+2))), core = product of primes dividing to an odd power.

Checks (deterministic seeds; numpy only):
  A  core / Pell identity, exhaustive n <= 1e5 (independent squarefree sieve + exact integer arithmetic)
  B  Pell-orbit structure of the classes r_x(c) at x = 1e6; max r_x(c); bound r <= log(2(x+1))/log eps_c
  C  Var P = sum_c r_x(c)^2 (exact) against 2000 Rademacher vertices at x = 1e5 (z-tests)
  D  P_x at the vertices lambda, +1, chi_{-4}-type, real-character vertices chi_d, random vertices; x = 1e4, 1e5, 1e6
  E  biased-random mean E P_x(t) = sum_n (-t)^{omega(core(n(n+2)))}, exact, t = 0.25, 0.5, 0.75, 1; Monte Carlo check
Negative controls are marked NEG and are expected to FAIL (printed as 'NEG ... fails as expected').
"""
import math
import time

import numpy as np

T0 = time.time()
XMAX = 10**6
N = XMAX + 3  # arrays indexed 0..N-1 cover n+2 <= XMAX+2
npass = 0
nfail = 0


def report(ok, name, detail=""):
    global npass, nfail
    if ok:
        npass += 1
        print(f"PASS {name} {detail}")
    else:
        nfail += 1
        print(f"FAIL {name} {detail}")


def neg(failed, name, detail=""):
    # a negative control: the check is expected to fail
    global npass, nfail
    if failed:
        npass += 1
        print(f"PASS NEG {name} fails as expected {detail}")
    else:
        nfail += 1
        print(f"FAIL NEG {name} did NOT fail {detail}")


# ---------- sieve: smallest prime factor, primes ----------
spf = np.zeros(N, dtype=np.int64)
spf[1] = 1
for p in range(2, N):
    if p * p >= N:
        break
    if spf[p] == 0:
        idx = np.arange(p, N, p)
        sel = spf[idx] == 0
        spf[idx[sel]] = p
rest = np.nonzero(spf == 0)[0]
rest = rest[rest >= 2]
spf[rest] = rest
primes = np.nonzero(spf == np.arange(N))[0]
primes = primes[primes >= 2]
NP = len(primes)
pidx = np.full(N, NP, dtype=np.int64)  # index NP = sentinel (value +1)
pidx[primes] = np.arange(NP)

# ---------- odd-exponent primes of every m < N:  K[m, :] (prime indices, sentinel padded) ----------
KW = 8
K = np.full((N, KW), NP, dtype=np.int64)
kcnt = np.zeros(N, dtype=np.int64)
rem = np.arange(N, dtype=np.int64)
rem[0] = 1
core = np.ones(N, dtype=np.int64)
active = np.nonzero(rem > 1)[0]
while active.size:
    p = spf[rem[active]]
    e = np.zeros(active.size, dtype=np.int64)
    r = rem[active]
    while True:
        d = (r % p) == 0
        if not d.any():
            break
        r = np.where(d, r // p, r)
        e += d
    rem[active] = r
    odd = (e % 2) == 1
    a_odd = active[odd]
    K[a_odd, kcnt[a_odd]] = pidx[p[odd]]
    kcnt[a_odd] += 1
    core[a_odd] *= p[odd]
    active = active[rem[active] > 1]
core[0] = 0
print(f"# sieve and factorisation to {N-1}: {time.time()-T0:.1f}s; {NP} primes; max odd-exponent primes per m = {kcnt.max()}")

# ---------- c_n = core(n(n+2)) and w_n = omega(core(n(n+2))) for n = 1..XMAX ----------
n_all = np.arange(1, XMAX + 1, dtype=np.int64)
odd_n = (n_all % 2) == 1
a_half = n_all // 2
c_n = np.where(odd_n, core[n_all] * core[np.minimum(n_all + 2, N - 1)], core[a_half] * core[a_half + 1])
w_n = np.where(odd_n, kcnt[n_all] + kcnt[np.minimum(n_all + 2, N - 1)], kcnt[a_half] + kcnt[a_half + 1])

# ---------- A: core / Pell identity, exhaustive n <= 1e5 ----------
XA = 10**5
mu2 = np.ones(N, dtype=bool)  # independent squarefree sieve
for p in primes:
    if p * p >= N:
        break
    mu2[p * p::p * p] = False
badA = 0
badPell = 0
for n in range(1, XA + 1):
    c = int(c_n[n - 1])
    m = n * (n + 2)
    if c < 1 or m % c:
        badA += 1
        continue
    k2 = m // c
    k = math.isqrt(k2)
    # squarefree c: odd n -> core(n), core(n+2) coprime squarefree; even n -> core(a), core(a+1)
    if n % 2:
        u, v = int(core[n]), int(core[n + 2])
    else:
        u, v = int(core[n // 2]), int(core[n // 2 + 1])
    sqf = mu2[u] and mu2[v] and math.gcd(u, v) == 1 and u * v == c
    if k * k != k2 or not sqf:
        badA += 1
    if (n + 1) ** 2 - c * k * k != 1:
        badPell += 1
report(badA == 0, "A1 core(n(n+2)) is squarefree and n(n+2)/core is a square, all n<=1e5", f"(failures {badA})")
report(badPell == 0, "A2 (n+1)^2 - c k^2 = 1 with c = core(n(n+2)), all n<=1e5", f"(failures {badPell})")
report(int(np.sum(c_n[:XA] == 1)) == 0, "A3 n(n+2) is never a square (so E P = 0 under Rademacher)", "")
# NEG: for even n use core(n)core(n+2) (forgets that the two factors 2 combine)
badneg = 0
for n in range(2, XA + 1, 2):
    if int(core[n]) * int(core[n + 2]) != int(c_n[n - 1]):
        badneg += 1
neg(badneg > 0, "A-neg core(n)core(n+2) for even n", f"(wrong at {badneg} of {XA//2} even n)")

# ---------- B: classes r_x(c), Pell orbits, bound ----------
def classes(x):
    cs = c_n[:x]
    order = np.argsort(cs, kind="stable")
    cs_sorted = cs[order]
    uniq, start, counts = np.unique(cs_sorted, return_index=True, return_counts=True)
    return uniq, start, counts, order


for x in (10**4, 10**5, 10**6):
    uniq, start, counts, order = classes(x)
    j = int(np.argmax(counts))
    print(f"# x={x}: distinct cores {len(uniq)}, max r_x(c) = {counts[j]} at c = {uniq[j]}, "
          f"#classes with r>=2: {int(np.sum(counts >= 2))}, sum r^2 = {int(np.sum(counts**2))}, "
          f"sum r(r-1) = {int(np.sum(counts*(counts-1)))}")

x = XMAX
uniq, start, counts, order = classes(x)
u1 = (order[start] + 1) + 1  # smallest n in class, u = n+1 (order is 0-based index n-1)
# every class is a truncated Pell orbit: u_j = T_j(u1) (Chebyshev), all T_j(u1) <= x+1 present
badorb = 0
for ci in np.nonzero(counts >= 2)[0]:
    us = sorted(int(order[i]) + 2 for i in range(start[ci], start[ci] + counts[ci]))
    a = us[0]
    orbit = [a]
    prev, cur = 1, a
    while True:
        prev, cur = cur, 2 * a * cur - prev
        if cur > x + 1:
            break
        orbit.append(cur)
    if orbit != us:
        badorb += 1
single = counts == 1
second = 2 * u1[single].astype(np.float64) ** 2 - 1
badorb += int(np.sum(second <= x + 1))
report(badorb == 0, "B1 each class {n<=1e6: core(n(n+2))=c} is exactly {T_j(u1)-1 <= x}, u1 = fundamental Pell solution",
       f"(classes with r>=2: {int(np.sum(counts>=2))}; failures {badorb})")
eps = u1 + np.sqrt(u1.astype(np.float64) ** 2 - 1)
bound = np.floor(np.log(2 * (x + 1)) / np.log(eps) + 1e-9)
report(bool(np.all(counts <= bound)), "B2 r_x(c) <= floor(log(2(x+1))/log eps_c) for every c, x=1e6",
       f"(max slack {int((bound-counts).min())})")
neg(bool(np.any(counts > np.floor(np.log(2 * (x + 1)) / np.log(eps ** 2)))), "B2-neg same bound with eps_c^2", "")
nclass2 = int(np.sum(counts >= 2))
R = int(counts.max())
lhs = int(np.sum(counts * (counts - 1)))
rhs = (math.isqrt((x + 2) // 2) + 1) * R * (R - 1)
report(nclass2 <= math.isqrt((x + 2) // 2) + 1 and lhs <= rhs,
       "B3 #{c: r>=2} <= sqrt((x+2)/2)+1 and sum r(r-1) <= that * R(R-1)", f"({nclass2}, {lhs} <= {rhs})")


# ---------- vertex evaluation ----------
def f_values(bvec, M):
    """bvec: (B, NP+1) int8 with bvec[:, NP] = 1; returns (B, M) values f(m), m = 0..M-1 (f(0) meaningless)."""
    out = np.ones((bvec.shape[0], M), dtype=np.int8)
    for j in range(KW):
        col = K[:M, j]
        if np.all(col == NP):
            break
        out *= bvec[:, col]
    return out


def P_of(fv, x):
    return (fv[:, 1:x + 1].astype(np.int64) * fv[:, 3:x + 3]).sum(axis=1)


# ---------- C: variance under Rademacher at x = 1e5 ----------
XC = 10**5
uC, sC, cC, oC = classes(XC)
V = int(np.sum(cC.astype(np.int64) ** 2))
rng = np.random.default_rng(20261203)
B = 2000
Ps = []
for _ in range(B // 100):
    b = rng.choice(np.array([-1, 1], dtype=np.int8), size=(100, NP + 1))
    b[:, NP] = 1
    fv = f_values(b, XC + 3)
    Ps.append(P_of(fv, XC))
Ps = np.concatenate(Ps).astype(np.float64)
m1 = Ps.mean()
s2 = np.mean(Ps ** 2)  # E P = 0 exactly, so use the raw second moment
m4 = np.mean(Ps ** 4)
z_mean = m1 / math.sqrt(V / B)
sd_s2 = math.sqrt(max(m4 - s2 ** 2, 1e-9) / B)
z_var = (s2 - V) / sd_s2
print(f"# C: x=1e5, V = sum r^2 = {V} (diagonal {XC}, off-diagonal {V-XC}); empirical mean {m1:.2f}, "
      f"mean square {s2:.1f}, fourth moment / V^2 = {m4/V**2:.3f} (Gaussian 3)")
report(abs(z_mean) < 4, "C1 empirical mean of P over 2000 Rademacher vertices is 0", f"(z = {z_mean:.2f})")
report(abs(z_var) < 4, "C2 empirical E P^2 = sum_c r(c)^2", f"(z = {z_var:.2f})")
neg(abs((s2 - 2 * XC) / sd_s2) >= 4, "C2-neg against Var = 2x", f"(z = {(s2-2*XC)/sd_s2:.1f})")
# replication with three further seeds (the first seed gave z near -2.9; check that this is a fluctuation)
zs = []
for seed in (1, 2, 3):
    rr = np.random.default_rng(seed)
    Q = []
    for _ in range(B // 100):
        b = rr.choice(np.array([-1, 1], dtype=np.int8), size=(100, NP + 1))
        b[:, NP] = 1
        Q.append(P_of(f_values(b, XC + 3), XC))
    Q = np.concatenate(Q).astype(np.float64)
    q2, q4 = np.mean(Q ** 2), np.mean(Q ** 4)
    zs.append((q2 - V) / math.sqrt((q4 - q2 ** 2) / B))
    Ps = np.concatenate([Ps, Q])
zpool = (np.mean(Ps ** 2) - V) / math.sqrt((np.mean(Ps ** 4) - np.mean(Ps ** 2) ** 2) / Ps.size)
report(all(abs(z) < 4 for z in zs) and abs(zpool) < 4, "C3 replication, seeds 1,2,3 and pooled 8000 vertices",
       f"(z = {', '.join(f'{z:.2f}' for z in zs)}; pooled z = {zpool:.2f}; pooled E P^4/V^2 = {np.mean(Ps**4)/V**2:.3f})")


# ---------- D: named vertices ----------
def kron(d, p):
    if d % p == 0:
        return 1  # convention: f(p) = +1 at ramified primes
    if p == 2:
        return 1 if d % 8 in (1, 7) else -1
    return 1 if pow(d % p, (p - 1) // 2, p) == 1 else -1


pr_list = primes.tolist()
vert = {}
vert["lambda"] = np.full(NP + 1, -1, dtype=np.int8)
vert["one"] = np.ones(NP + 1, dtype=np.int8)
chi4 = np.array([1 if p == 2 else (1 if p % 4 == 1 else -1) for p in pr_list] + [1], dtype=np.int8)
vert["chi_-4 (f(2)=+1)"] = chi4
for d in (-3, 5, -7, -8, 8, 12, 13):
    vert[f"chi_{d}"] = np.array([kron(d, p) for p in pr_list] + [1], dtype=np.int8)
rng2 = np.random.default_rng(7)
for i in range(3):
    b = rng2.choice(np.array([-1, 1], dtype=np.int8), size=NP + 1)
    b[NP] = 1
    vert[f"random#{i}"] = b
vert["lambda"][NP] = 1

xs = (10**4, 10**5, 10**6)
fv_cache = {}
print("# D: P_x(f)/x at vertices")
for name, b in vert.items():
    fv = f_values(b[None, :], XMAX + 3)
    fv_cache[name] = fv[0]
    vals = [int(P_of(fv, x)[0]) for x in xs]
    print(f"#   {name:18s} " + "  ".join(f"x={x:>7d}: P={v:>8d} P/x={v/x:+.5f} P/sqrt(x)={v/math.sqrt(x):+8.2f}" for x, v in zip(xs, vals)))
report(all(int(P_of(fv_cache['one'][None, :], x)[0]) == x for x in xs), "D1 P_x(+1) = x", "")
# chi_{-4}-type: exact formula P_x = -ceil(x/2) + S(floor(x/2)), S(y) = 0 (y even), f(y)f(y+1) (y odd); every x <= 1e6
f4 = fv_cache["chi_-4 (f(2)=+1)"].astype(np.int64)
cum = np.cumsum(f4[1:XMAX + 1] * f4[3:XMAX + 3])
xx = np.arange(1, XMAX + 1)
y = xx // 2
Sy = np.where(y % 2 == 0, 0, f4[y] * f4[np.minimum(y + 1, N - 1)])
Sy = np.where(y == 0, 0, Sy)
pred = -((xx + 1) // 2) + Sy
report(bool(np.all(cum == pred)), "D2 chi_-4 vertex: P_x = -ceil(x/2) + S(floor(x/2)), |S|<=1, every x<=1e6", "")
neg(bool(np.any(cum != -(xx // 2))), "D2-neg formula -floor(x/2) without the boundary term", "")
plam = [int(P_of(fv_cache['lambda'][None, :], x)[0]) for x in xs]
report(all(abs(v) < 0.05 * x for v, x in zip(plam, xs)), "D3 |P_x(lambda)| < 0.05 x at x=1e4,1e5,1e6 (numerics only)", f"{plam}")

# ---------- E: biased random mean ----------
print("# E: exact E P_x(t) = sum_n (-t)^{w_n}, w_n = omega(core(n(n+2))); A_x(t) = sum_n t^{w_n} (trivial bound)")
wmax = int(w_n.max())
for x in xs:
    hist = np.bincount(w_n[:x], minlength=wmax + 1).astype(np.float64)
    ks = np.arange(wmax + 1)
    row = []
    for t in (0.25, 0.5, 0.75, 1.0):
        E = float(np.sum(hist * (-t) ** ks))
        A = float(np.sum(hist * t ** ks))
        L = math.log(x)
        row.append(f"t={t}: E/x={E/x:+.3e} A/x={A/x:.3e} E/(x L^(-2-2t))={E/(x*L**(-2-2*t)):+.3f}")
    print(f"#   x={x:>7d} mean w = {np.sum(hist*ks)/x:.3f}  " + " | ".join(row))
    if x == XMAX:
        E1 = float(np.sum(hist * (-1.0) ** ks))
        report(int(round(E1)) == plam[-1], "E1 E P_x(1) = P_x(lambda) at x=1e6", f"({int(round(E1))} = {plam[-1]})")
# A_x(t)/x decreasing in x (trivial o(x) bound, numerics only)
Aseq = {t: [float(np.sum(np.bincount(w_n[:x], minlength=wmax + 1) * t ** np.arange(wmax + 1))) / x for x in xs] for t in (0.25, 0.5, 0.75)}
report(all(a[0] > a[1] > a[2] for a in Aseq.values()), "E2 A_x(t)/x = (1/x) sum t^{w_n} decreases in x for t<1 (numerics only)",
       str({t: [f"{v:.4f}" for v in a] for t, a in Aseq.items()}))
# Monte Carlo check of the biased mean at x = 1e5, t = 0.5
XE, t, BE = 10**5, 0.5, 2000
exact = float(np.sum((-t) ** w_n[:XE].astype(np.float64)))
# NEG uses omega(n(n+2)) (all primes) instead of omega(core): omega via distinct prime count of n, n+2 (or a, a+1)
dist = np.zeros(N, dtype=np.int64)
r_ = np.arange(N, dtype=np.int64); r_[0] = 1
act = np.nonzero(r_ > 1)[0]
while act.size:
    p = spf[r_[act]]
    dist[act] += 1
    r = r_[act]
    while True:
        d = (r % p) == 0
        if not d.any():
            break
        r = np.where(d, r // p, r)
    r_[act] = r
    act = act[r_[act] > 1]
nn = np.arange(1, XE + 1)
# omega(n(n+2)): n odd -> omega(n)+omega(n+2); n = 2a -> omega(4a(a+1)) = omega(a)+omega(a+1) (2 divides a or a+1)
om = np.where(nn % 2 == 1, dist[nn] + dist[nn + 2], dist[nn // 2] + dist[nn // 2 + 1])
wrong = float(np.sum((-t) ** om.astype(np.float64)))
rng3 = np.random.default_rng(99)
PE = []
for _ in range(BE // 100):
    b = np.where(rng3.random((100, NP + 1)) < (1 + t) / 2, -1, 1).astype(np.int8)
    b[:, NP] = 1
    PE.append(P_of(f_values(b, XE + 3), XE))
PE = np.concatenate(PE).astype(np.float64)
se = PE.std(ddof=1) / math.sqrt(BE)
zE = (PE.mean() - exact) / se
print(f"# E MC: x=1e5 t=0.5: exact E P = {exact:.2f}, MC mean = {PE.mean():.2f} (se {se:.2f}); omega(n(n+2)) version = {wrong:.2f}")
report(abs(zE) < 4, "E3 Monte Carlo mean of P over 2000 biased vertices (t=0.5) = exact formula", f"(z = {zE:.2f})")
neg(abs((PE.mean() - wrong) / se) >= 4, "E3-neg same test with omega(n(n+2)) in place of omega(core)", f"(z = {(PE.mean()-wrong)/se:.1f})")

print(f"# runtime {time.time()-T0:.1f}s")
print(f"SUMMARY {npass} PASS, {nfail} FAIL (negative controls counted as PASS when they fail as expected)")
