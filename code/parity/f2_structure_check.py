#!/usr/bin/env python3
"""Numerical sanity checks for notes/parity-attempts/2026-12-01-f2-structure.md.

Run: /usr/bin/python3 -I code/parity/f2_structure_check.py > code/parity/f2_structure_check.out
Standard library only.  Nothing here proves anything asymptotic; the checks are
(a) exact identities (integers / floats to rounding), (b) the unconditional
lower bound of Lemma 2(c), and (c) illustrative sizes with controls.

Notation (h = 2 throughout unless stated):
  S_d(f) = sum_{1<=n<=x, n = -h mod d} f(n)                      (fixed-residue Type I sums)
  sup over C_I(D) of |sum_n f(n) f2(n+h)| = sum_{d<=D} |S_d(f)|   (Lemma 2(a), real f)
  Lemma 4:  sum_n f(n) Lambda(n+2) = -sum_{d<=D} mu(d) log d S_d(f) - T_D(f)
            T_D(f) = sum_{d>D} mu(d) log d sum_{e: 3<=de<=x+2} f(de-2)
Controls: f = lambda; f = rnd (seeded random signs); f = fake(n) = -lambda(n+2)
(Selberg-type fake, Lemma 5).
"""
import math, random, time

T0 = time.time()
X = 400000
H = 2
N = X + H + 2

# smallest-prime-factor sieve -> Omega, mu, Lambda
spf = list(range(N + 1))
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == p:
        for m in range(p * p, N + 1, p):
            if spf[m] == m:
                spf[m] = p
lam = [0] * (N + 1)
mu = [0] * (N + 1)
Lam = [0.0] * (N + 1)
lam[1] = 1
mu[1] = 1
for n in range(2, N + 1):
    p = spf[n]
    m = n // p
    lam[n] = -lam[m]
    mu[n] = 0 if m % p == 0 else -mu[m]
    q = n
    while q % p == 0:
        q //= p
    Lam[n] = math.log(p) if q == 1 else 0.0

rng = random.Random(20261201)
rnd = [0] + [rng.choice((-1, 1)) for _ in range(N)]
fake = [0] * (N + 1)
for n in range(1, N - H + 1):
    fake[n] = -lam[n + H]

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

def S_all(f, x, h):
    """S[d] = sum_{1<=n<=x, n = -h mod d} f(n), for 1<=d<=x+h."""
    S = [0] * (x + h + 1)
    for d in range(1, x + h + 1):
        s = 0
        n = d - h
        while n < 1:
            n += d
        while n <= x:
            s += f[n]
            n += d
        S[d] = s
    return S

Ss = {}
for name, f in (("lambda", lam), ("rnd", rnd), ("fake=-lambda(n+2)", fake)):
    Ss[name] = S_all(f, X, H)
print("x = %d, h = %d; sieve and S_d computed in %.1f s" % (X, H, time.time() - T0))

# ---- Lemma 2(a): exact duality on a small instance ----------------------------
x0, D0 = 20000, 500
S0 = S_all(lam, x0, H)
a = [0] + [rng.uniform(-1, 1) for _ in range(D0)]
f2 = [0.0] * (x0 + H + 1)
for d in range(1, D0 + 1):
    for m in range(d, x0 + H + 1, d):
        f2[m] += a[d]
lhs = sum(lam[n] * f2[n + H] for n in range(1, x0 + 1))
rhs = sum(a[d] * S0[d] for d in range(1, D0 + 1))
check("Lemma 2(a) identity sum lam(n) f2(n+h) = sum a_d S_d  (x=%d, D=%d): %.6f vs %.6f" % (x0, D0, lhs, rhs),
      abs(lhs - rhs) < 1e-6 * max(1, abs(lhs)))
a_opt = [0] + [(1 if S0[d] > 0 else -1 if S0[d] < 0 else 0) for d in range(1, D0 + 1)]
f2o = [0] * (x0 + H + 1)
for d in range(1, D0 + 1):
    if a_opt[d]:
        for m in range(d, x0 + H + 1, d):
            f2o[m] += a_opt[d]
val = sum(lam[n] * f2o[n + H] for n in range(1, x0 + 1))
check("Lemma 2(a) sup attained by a_d = sgn S_d: %d = sum|S_d| = %d" % (val, sum(abs(S0[d]) for d in range(1, D0 + 1))),
      val == sum(abs(S0[d]) for d in range(1, D0 + 1)))

# ---- Lemma 1: trivial example inside C_I(x+h) ---------------------------------
# a_d = lam(d-h) for d in ((x+h)/2, x+h], else 0  => f2(m) = lam(m-h) on that range, 0 below.
# [audit S69] build f2 from the coefficients a_d (not from its closed form), so the
# divisor claim "a divisor d > (x+h)/2 of m <= x+h equals m" is actually tested.
xs = 20000
f2b = [0] * (xs + H + 1)
for d in range(1, xs + H + 1):
    if 2 * d > xs + H:
        for m in range(d, xs + H + 1, d):
            f2b[m] += lam[d - H]
check("Lemma 1(b): f2 built from a_d equals lam(m-h) on ((x+h)/2, x+h] and 0 below",
      all(f2b[m] == (lam[m - H] if 2 * m > xs + H else 0) for m in range(1, xs + H + 1)))
corr = sum(lam[n] * f2b[n + H] for n in range(1, xs + 1))
expected = sum(1 for n in range(1, xs + 1) if 2 * (n + H) > xs + H)
check("Lemma 1(b): correlation with the C_I(x+h) element = #{n: n+h > (x+h)/2} = %d" % expected, corr == expected)

# ---- Lemma 2(c): unconditional lower bound at D = (x+h)/K, all +-1 f -----------
print("\nsum_{d<=D}|S_d| (sup over C_I(D)), x = %d.  Lower bound (Lemma 2(c)) x/(2K+2) - 4 sqrt(x) at D = (x+h)/K." % X)
print("%-12s %10s | %12s %12s %12s | %10s %10s" % ("D", "log D/log x", "lambda", "rnd", "fake", "sqrt(xD)", "LB"))
pref = {k: [0] * (X + H + 1) for k in Ss}
for k in Ss:
    acc = 0
    for d in range(1, X + H + 1):
        acc += abs(Ss[k][d])
        pref[k][d] = acc
Ds = [int(X ** t) for t in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)]
Ks = [100, 10, 4, 2, 1]
for D in Ds + [(X + H) // K for K in Ks]:
    # [audit S69] smallest integer K with floor((x+h)/K) <= D, i.e. every integer d <= (x+h)/K is <= D
    # (was K = floor((x+h)/D), for which the hypothesis of Lemma 2(c) fails on the x^theta rows)
    K = (X + H) // (D + 1) + 1 if D >= (X + H) // 100 else None
    lb = X / (2 * K + 2) - 4 * math.sqrt(X) if K else float("nan")
    print("%-12d %10.3f | %12d %12d %12d | %10.0f %10.0f" % (
        D, math.log(D) / math.log(X), pref["lambda"][D], pref["rnd"][D], pref["fake=-lambda(n+2)"][D],
        math.sqrt(X * D), lb))
for K in Ks:
    D = (X + H) // K
    lb = X / (2 * K + 2) - 4 * math.sqrt(X)
    for k in Ss:
        check("Lemma 2(c) LB at K=%d for %s: %d >= %.0f" % (K, k, pref[k][D], lb), pref[k][D] >= lb)

# ---- Lemma 4: exact split of sum f(n) Lambda(n+2) ------------------------------
print("\nLemma 4 split: total = -TypeI(D) - T_D, with TypeI(D) = sum_{d<=D} mu(d) log d S_d")
logs = [0.0] + [math.log(d) for d in range(1, N + 1)]
for name, f in (("lambda", lam), ("rnd", rnd), ("fake=-lambda(n+2)", fake)):
    S = Ss[name]
    total = sum(f[n] * Lam[n + H] for n in range(1, X + 1))
    print("  f = %s: sum_{n<=x} f(n) Lambda(n+2) = %.1f  (x = %d)" % (name, total, X))
    for D in (int(X ** 0.25), int(X ** 0.5), int(X ** 0.75), X // 10):
        typeI = sum(mu[d] * logs[d] * S[d] for d in range(2, D + 1))
        # inner sum over e with 3 <= de <= x+2 of f(de-2) is S_d (n = de-2 runs over n = -2 mod d, 1<=n<=x)
        TD = sum(mu[d] * logs[d] * S[d] for d in range(D + 1, X + H + 1))
        ok = abs(total - (-typeI - TD)) < 1e-6 * X
        print("     D=%-7d  -TypeI = %12.1f   -T_D = %12.1f   sum = %12.1f   %s" % (
            D, -typeI, -TD, -typeI - TD, "PASS" if ok else "FAIL"))
        if not ok:
            fails += 1

# [audit S69] the (e, d) double-sum form of T_D in Lemma 4, checked for f = lambda at D = x^(1/2)
Dq = int(X ** 0.5)
TD_ed = sum(mu[d] * logs[d] * lam[d * e - 2]
            for e in range(1, (X + 2) // (Dq + 1) + 1) for d in range(Dq + 1, (X + 2) // e + 1))
TD_S = sum(mu[d] * logs[d] * Ss["lambda"][d] for d in range(Dq + 1, X + H + 1))
check("Lemma 4: T_D (e,d)-form = sum_{d>D} mu(d) log d S_d for lambda, D=%d: %.3f vs %.3f" % (Dq, TD_ed, TD_S),
      abs(TD_ed - TD_S) < 1e-6 * X)

# ---- Lemma 5 numbers: the fake's correlation ~ x; its Type I sums tiny ----------
tot_fake = sum(fake[n] * Lam[n + H] for n in range(1, X + 1))
check("Lemma 5(b): sum fake(n)Lambda(n+2) = -sum_{3<=m<=x+2} lam(m)Lambda(m) exactly: %.3f" % tot_fake,
      abs(tot_fake + sum(lam[m] * Lam[m] for m in range(3, X + H + 1))) < 1e-6)
print("  ratio sum fake*Lambda(n+2) / x = %.4f (expected -> 1)" % (tot_fake / X))

# ---- Lemma 6: C_II specialisation identity -------------------------------------
xs, M, h = 30000, 60, 2
lhs = 0
for d in range(M + 1, 2 * M + 1):
    for m in range(1, (xs + h) // d + 1):
        k = d * m
        if k - h >= 1:
            lhs += lam[d] * lam[m] * lam[k - h]
rhs = 0
for n in range(1, xs + 1):
    k = n + h
    tM = sum(1 for d in range(M + 1, 2 * M + 1) if k % d == 0)
    rhs += lam[n] * lam[k] * tM
check("Lemma 6 identity sum_{d~M,m} lam(d)lam(m)lam(dm-h) = sum_n lam(n)lam(n+h)tau_M(n+h): %d = %d" % (lhs, rhs), lhs == rhs)

# ---- Remark 4.3: the high part, per e: mu(d) vs lambda(ed-2) (lambda) and lambda(ed) (fake) ----
print("\nHigh part per e (D = x^(1/2)): A_e = sum_{D<d<=(x+2)/e} mu(d) log d lam(ed-2)  vs  B_e = same with lam(ed)")
D = int(X ** 0.5)
for e in (1, 2, 3, 5, 10, 30):
    A_e = sum(mu[d] * logs[d] * lam[e * d - 2] for d in range(D + 1, (X + 2) // e + 1))
    B_e = sum(mu[d] * logs[d] * lam[e * d] for d in range(D + 1, (X + 2) // e + 1))
    triv = sum(abs(mu[d]) * logs[d] for d in range(D + 1, (X + 2) // e + 1))
    print("  e=%-3d A_e/triv = %+.4f   B_e/triv = %+.4f  (B_e = lam(e)*triv exactly: %s)" % (
        e, A_e / triv, B_e / triv, "yes" if abs(B_e - lam[e] * triv) < 1e-6 * triv else "NO"))

print("\n%d failures; runtime %.1f s" % (fails, time.time() - T0))
