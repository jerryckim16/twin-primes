#!/usr/bin/env python3
"""Numerical and exact checks for notes/parity-attempts/2026-12-03-exponent-extrapolation.md (route card J).

Run: /usr/bin/python3 -I code/parity/exponent_extrapolation_check.py > code/parity/exponent_extrapolation_check.out
     (python3.13 -I also works).  Needs numpy and mpmath.  About 1-2 minutes.
Nothing here proves an asymptotic.  Exact identities and exact rational checks are "Computed (exact)"; the rest is
"Computed" (finite-x illustration with controls).

Notation.  Lambda_z(n) = sum_{d | n} mu(d) log^z(n/d) for real z > 0 (Ford (1.2) for integer z = k).
           lambda = Liouville, G(s) = zeta(2s)/zeta(s) = sum lambda(m) m^-s, M_k = sum lambda(m) log^k m / m = (-1)^k G^(k)(1).
Sections
  A  Selberg's example a = 1 + lambda: exact identity sum_{n<=x} lambda(n)Lambda_z(n) = sum_{m<=x} lambda(m) log^z(m) Q(x/m)
     (Q = squarefree counting function), checked against a direct divisor-sum program; the order-x law
     sum lambda Lambda_k ~ (6/pi^2) M_k x (integer k, M_k from Stieltjes constants); T_z(1+lambda) for real z.
  B  the dipole: the order-x part of sum lambda Lambda_z comes from small m (beta = log m / log x -> 0);
     total variation of the difference measure grows like L^2.
  C  Muntz-type extrapolation lemma: q_N(b) = b - b(1-b)^N lies in span{b^2..b^(N+1)}, exact sup error N^N/(N+1)^(N+1),
     l1 coefficient norm 2^N - 1; Markov lower bound for any p in span{b^k : k >= 2}.
  D  twins: a_n = Lambda(n+2) and the parity twists a_n^(+-) = Lambda(n+2)(1 +- lambda(n)) at x = 1e6, 1e7:
     T_z for z in {1, 1.5, 2, 3}; the twist changes T_1 by the full amount and T_z (z >= 2) by O(L^(1-z)).
  E  negative controls.
"""
import math, time, sys
from fractions import Fraction
import numpy as np
import mpmath as mp

T0 = time.time()
C2 = 0.66016181584686957
NPASS = 0
NFAIL = 0


def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))
    sys.stdout.flush()


def sieve_tables(X):
    """spf, lambda (Liouville), mu, squarefree indicator up to X (numpy)."""
    spf = np.zeros(X + 1, dtype=np.int32)
    for p in range(2, int(X ** 0.5) + 1):
        if spf[p] == 0:
            blk = spf[p * p::p]
            blk[blk == 0] = p
            spf[p * p::p] = blk
    idx = np.arange(X + 1, dtype=np.int64)
    isprime = (spf == 0)
    isprime[:2] = False
    spf[isprime] = idx[isprime].astype(np.int32)
    # Omega and omega, mu via iteration n -> n / spf(n)
    Omega = np.zeros(X + 1, dtype=np.int8)
    sqfree = np.ones(X + 1, dtype=bool)
    sqfree[0] = False
    for p in np.nonzero(isprime)[0]:
        p = int(p)
        pk = p
        while pk <= X:
            Omega[pk::pk] += 1
            pk *= p
        if p * p <= X:
            sqfree[p * p::p * p] = False
    lam = np.where(Omega % 2 == 0, 1, -1).astype(np.int8)
    lam[0] = 0
    mu = np.where(sqfree, lam, 0).astype(np.int8)
    return spf, isprime, lam, mu, sqfree


def lambda_z_direct(n, z, spf):
    """Lambda_z(n) = sum over squarefree d | n of mu(d) log^z(n/d) (direct divisor enumeration)."""
    ps = []
    m = n
    while m > 1:
        p = int(spf[m])
        ps.append(p)
        while m % p == 0:
            m //= p
    tot = 0.0
    r = len(ps)
    for mask in range(1 << r):
        d = 1
        sgn = 1
        for i in range(r):
            if mask >> i & 1:
                d *= ps[i]
                sgn = -sgn
        e = n // d
        if e > 1:
            tot += sgn * math.log(e) ** z
    return tot


def M_k_exact(K, dps=30):
    """M_k = (-1)^k G^(k)(1), G(1+u) = u zeta(2+2u) / F(u), F(u) = u zeta(1+u) = 1 + sum (-1)^n gamma_n u^(n+1)/n!."""
    mp.mp.dps = dps
    F = [mp.mpf(1)] + [(-1) ** n * mp.stieltjes(n) / mp.factorial(n) for n in range(K + 1)]
    Z2 = mp.taylor(lambda t: mp.zeta(2 + 2 * t), 0, K + 1)
    # 1/F as a power series
    invF = [mp.mpf(0)] * (K + 2)
    invF[0] = 1 / F[0]
    for j in range(1, K + 2):
        invF[j] = -sum(F[i] * invF[j - i] for i in range(1, j + 1)) / F[0]
    H = [sum(Z2[i] * invF[j - i] for i in range(j + 1)) for j in range(K + 1)]  # zeta(2+2u)/F(u)
    G = [mp.mpf(0)] + H  # times u
    return [(-1) ** k * mp.factorial(k) * G[k] for k in range(K + 1)]


print("# exponent_extrapolation_check.py  (route card J)")
X = 10 ** 7
spf, isprime, lam, mu, sqfree = sieve_tables(X)
Q = np.cumsum(sqfree.astype(np.int64))  # Q[y] = #{squarefree n <= y}
print(f"tables to {X}: {time.time() - T0:.1f}s")

# ---------------- A ----------------
print("\n## A  Selberg's example a = 1 + lambda")
logs = np.zeros(X + 1)
logs[1:] = np.log(np.arange(1, X + 1, dtype=np.float64))


def lam_Lz_sum(x, z):
    m = np.arange(1, x + 1)
    return float(np.sum(lam[1:x + 1] * logs[1:x + 1] ** z * Q[x // m]))


# A1: identity vs direct divisor sums at x = 30000
x0 = 30000
for z in (0.5, 1.0, 1.5, 2.0, 3.0):
    direct = sum(int(lam[n]) * lambda_z_direct(n, z, spf) for n in range(2, x0 + 1))
    ident = lam_Lz_sum(x0, z)
    check(f"A1 identity sum lambda Lambda_z = sum lambda(m) log^z m Q(x/m), x={x0}, z={z}",
          abs(direct - ident) <= 1e-7 * max(1.0, abs(direct)), f"direct={direct:.6f} identity={ident:.6f}")
# A1b: Lambda_k vanishes when omega(n) > k (integer k), and Lambda_1 = Lambda
check("A1b Lambda_2(30)=Lambda_2(210)=0, Lambda_3(210)=0, Lambda_3(30)!=0",
      abs(lambda_z_direct(30, 2, spf)) < 1e-9 and abs(lambda_z_direct(210, 2, spf)) < 1e-9
      and abs(lambda_z_direct(210, 3, spf)) < 1e-9 and abs(lambda_z_direct(30, 3, spf)) > 1,
      f"L3(30)={lambda_z_direct(30, 3, spf):.4f}")
def vonmangoldt(n):
    p = int(spf[n])
    while n % p == 0:
        n //= p
    return math.log(p) if n == 1 else 0.0


check("A1c Lambda_1 = Lambda on 2 <= n < 3000",
      all(abs(lambda_z_direct(n, 1, spf) - vonmangoldt(n)) < 1e-9 for n in range(2, 3000)))

Mk = M_k_exact(4)
print("M_k = sum lambda(m) log^k m / m = (-1)^k G^(k)(1):", [mp.nstr(v, 12) for v in Mk])
check("A2 M_0 = G(1) = 0 and M_1 = -zeta(2)", abs(Mk[0]) < 1e-20 and abs(Mk[1] + mp.zeta(2)) < 1e-20,
      f"M1={mp.nstr(Mk[1], 15)}")
# Direct partial sums of sum lambda(m) log^k m / m converge slowly; compare at 1e7 with crude tolerance
for k in (1, 2, 3):
    ps = float(np.sum(lam[1:X + 1] * logs[1:X + 1] ** k / np.arange(1, X + 1)))
    check(f"A3 partial sum_{{m<=1e7}} lambda(m) log^{k} m / m within 7% of M_{k} (slow convergence: tail ~ L^k exp(-c sqrt L))", abs(ps - float(Mk[k])) < 0.07 * abs(float(Mk[k])),
          f"partial={ps:.5f} M_k={float(Mk[k]):.5f}")
c6 = 6 / math.pi ** 2
print("\nx, k, sum lambda Lambda_k / x, (6/pi^2) M_k, T_k(1+lambda) = (sum Lambda_k + sum lambda Lambda_k)/(k x L^(k-1))")
for x in (10 ** 5, 10 ** 6, 10 ** 7):
    L = math.log(x)
    for k in (1, 2, 3):
        s_lam = lam_Lz_sum(x, k)
        pred = c6 * float(Mk[k])
        print(f"  {x:>9} {k}  {s_lam / x:+.5f}  {pred:+.5f}   ratio-to-scale {s_lam / (k * x * L ** (k - 1)):+.5f}")
        if x == 10 ** 7:
            gaps = [abs(lam_Lz_sum(xx, k) / xx - pred) for xx in (10 ** 5, 10 ** 6, 10 ** 7)]
            check(f"A4 |sum lambda Lambda_{k} / x - (6/pi^2) M_{k}| decreases along 1e5, 1e6, 1e7 and is < 3% at 1e7",
                  gaps[0] > gaps[1] > gaps[2] and gaps[2] < 0.03 * abs(pred), f"{s_lam / x:+.5f} vs {pred:+.5f}; gaps {[round(g, 4) for g in gaps]}")
# real exponents: sum lambda Lambda_z / x stays O(1) for z >= 1 (and is not o(1) relative to x L^(z-1) only at z = 1)
print("\nreal z: sum lambda Lambda_z / x  and  / (z x L^(z-1))")
vals = {}
for z in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5):
    row = []
    for x in (10 ** 5, 10 ** 6, 10 ** 7):
        s = lam_Lz_sum(x, z)
        row.append(s / x)
        vals[(z, x)] = s
    L = math.log(10 ** 7)
    print(f"  z={z:<5} " + "  ".join(f"{v:+.5f}" for v in row) + f"   rel@1e7={vals[(z, 10 ** 7)] / (z * 1e7 * L ** (z - 1)):+.5f}")
check("A5 sum lambda Lambda_z / x stabilises (relative change 1e6 -> 1e7 below 3%) for z in [0.5, 2.5]",
      all(abs(vals[(z, 10 ** 7)] / 1e7 / (vals[(z, 10 ** 6)] / 1e6) - 1) < 0.03 for z in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5)))
check("A6 relative parity defect at 1e7: |rel(z)| < 0.12 for z >= 2, = -1 +- 0.01 at z = 1",
      all(abs(vals[(z, 10 ** 7)] / (z * 1e7 * math.log(1e7) ** (z - 1))) < 0.12 for z in (2.0, 2.5))
      and abs(vals[(1.0, 10 ** 7)] / 1e7 + 1) < 0.01)

# ---------------- B ----------------
print("\n## B  the dipole at beta = log m / log x -> 0")
x = 10 ** 7
L = math.log(x)
m = np.arange(1, x + 1)
w = lam[1:x + 1] * Q[x // m] * L / x  # weight of the atom at beta = log m / L in L*(difference measure)/2
beta = logs[1:x + 1] / L
for z in (1.0, 2.0):
    contrib = w * beta ** z  # pairing with f(beta) = beta^z equals sum lambda Lambda_z * L / (x L^z) = s/(x L^(z-1))
    cum = np.cumsum(contrib)
    tot = cum[-1]
    for M in (10, 100, 10 ** 3, 10 ** 4, 10 ** 5):
        print(f"  z={z}: share of pairing from m <= {M:>6} (beta <= {math.log(M) / L:.3f}): {cum[M - 1]:+.5f} of total {tot:+.5f}")
cumz1 = np.cumsum(w * beta)
check("B1 z=1: the m <= 1e5 part (beta <= 0.72) carries the total -1 within 0.02; the m <= 100 part (beta <= 0.29) over half",
      abs(cumz1[10 ** 5 - 1] - cumz1[-1]) < 0.02 and abs(cumz1[-1] + 1) < 0.01 and cumz1[99] < 0.5 * cumz1[-1],
      f"m<=100: {cumz1[99]:+.5f}; m<=1e5: {cumz1[10 ** 5 - 1]:+.5f}; total={cumz1[-1]:+.5f}")
TV = {}
for xx in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
    LL = math.log(xx)
    mm = np.arange(1, xx + 1)
    TV[xx] = float(np.sum(np.abs(Q[xx // mm])) * LL / xx)
    print(f"  total variation of (L/x) sum lambda(m) Q(x/m) delta_(log m/L) at x={xx}: {TV[xx]:.2f};  /L^2 = {TV[xx] / LL ** 2:.4f}")
check("B2 total variation / L^2 tends to 6/pi^2 (within 0.06 at 1e7)",
      abs(TV[10 ** 7] / math.log(1e7) ** 2 - c6) < 0.06, f"{TV[10 ** 7] / math.log(1e7) ** 2:.4f} vs {c6:.4f}")

Mert = np.cumsum(mu.astype(np.int64))
TV1 = {}
for xx in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
    LL = math.log(xx)
    mm = np.arange(1, xx + 1)
    TV1[xx] = float(np.sum(np.abs(Mert[xx // mm]))) * LL / xx
    print(f"  total variation of sigma_x[1] = (L/x) sum_m |M(x/m)| delta_(log m/L) at x={xx}: {TV1[xx]:.3f};  /L = {TV1[xx] / LL:.4f}")
check("B3 sigma_x[1] (a_n = 1) also has unbounded variation: TV/L in [0.9, 1.1] for x = 1e4..1e7",
      all(0.9 < TV1[xx] / math.log(xx) < 1.1 for xx in TV1))

# ---------------- C ----------------
print("\n## C  Muntz-type extrapolation lemma (exact rationals)")
okC = True
for N in (1, 2, 5, 10, 20, 40, 60):
    # q_N(b) = b - b(1-b)^N = -sum_{j=1}^N C(N,j)(-1)^j b^(j+1)
    coeffs = {j + 1: Fraction(-math.comb(N, j) * (-1) ** j) for j in range(1, N + 1)}
    l1 = sum(abs(c) for c in coeffs.values())
    # value and derivative at 0 vanish since lowest power is 2
    # sup error: e(b) = b(1-b)^N, maximum at b = 1/(N+1)
    bstar = Fraction(1, N + 1)
    emax = bstar * (1 - bstar) ** N
    # check identity q_N(b) + b(1-b)^N = b at several rational points
    pts = [Fraction(i, 37) for i in range(38)]
    ident = all(sum(c * b ** e for e, c in coeffs.items()) + b * (1 - b) ** N == b for b in pts)
    grid = max(float(b * (1 - b) ** N) for b in [Fraction(i, 2000) for i in range(2001)])
    ok = ident and l1 == 2 ** N - 1 and emax == Fraction(N ** N, (N + 1) ** (N + 1)) and grid <= float(emax) + 1e-15
    okC &= ok
    print(f"  N={N:>2}: sup|b - q_N| = N^N/(N+1)^(N+1) = {float(emax):.3e} (1/(eN) = {1 / (math.e * N):.3e}); l1 coeff = 2^N - 1 = {l1}")
check("C1 q_N identity, exact sup error, l1 norm 2^N - 1 (N = 1..60 sample)", okC)
# Markov: for p in span{b^2..b^n}, h = b - p has h'(0) = 1, so ||h||_inf on [0,1] >= 1/(2 n^2)
okM = True
for N in (1, 5, 20, 60):
    n = N + 1
    okM &= float(Fraction(N ** N, (N + 1) ** (N + 1))) >= 1 / (2 * n * n)
check("C2 the q_N error respects the Markov lower bound 1/(2 n^2), n = N+1", okM)

# ---------------- D ----------------
print("\n## D  twins: a_n = Lambda(n+2), a^(+-) = Lambda(n+2)(1 +- lambda(n))")
H = 2 * C2


def twin_sums(x, zs):
    ps = np.nonzero(isprime[5:x + 3])[0] + 5  # primes p = n + 2 with 3 <= n <= x
    S = {z: 0.0 for z in zs}
    Sl = {z: 0.0 for z in zs}
    for p in ps:
        p = int(p)
        n = p - 2
        lp = math.log(p)
        ln = int(lam[n])
        for z in zs:
            v = lambda_z_direct(n, z, spf) * lp
            S[z] += v
            Sl[z] += ln * v
    return S, Sl


zs = (1.0, 1.5, 2.0, 3.0)
res = {}
for x in (10 ** 6, 10 ** 7 - 3):
    t = time.time()
    S, Sl = twin_sums(x, zs)
    res[x] = (S, Sl)
    L = math.log(x)
    print(f"  x={x}  ({time.time() - t:.1f}s)")
    for z in zs:
        sc = z * H * x * L ** (z - 1)
        print(f"    z={z}: T_z(a)={S[z] / sc:.4f}  T_z(a+)={(S[z] + Sl[z]) / sc:.4f}  T_z(a-)={(S[z] - Sl[z]) / sc:.4f}"
              f"   sum lambda(n)Lambda_z(n)Lambda(n+2) / x = {Sl[z] / x:+.4f}")
x = 10 ** 7 - 3
S, Sl = res[x]
L = math.log(x)
check("D1 z=1: twist kills T_1(a+) up to n = q^(2j) prime powers (lambda = +1 there): (S+Sl)/S < 1e-3",
      abs(S[1.0] + Sl[1.0]) < 1e-3 * S[1.0], f"(S+Sl)/S = {(S[1.0] + Sl[1.0]) / S[1.0]:.2e}")
check("D2 z=2,3: |T_z(a+) - T_z(a-)| = 2|sum lambda Lambda_z Lambda(+2)|/(zHxL^(z-1)) < 0.2 at x = 1e7",
      all(abs(2 * Sl[z] / (z * H * x * L ** (z - 1))) < 0.2 for z in (2.0, 3.0)),
      ", ".join(f"z={z}: {2 * Sl[z] / (z * H * x * L ** (z - 1)):+.4f}" for z in (2.0, 3.0)))
r6 = {z: res[10 ** 6][1][z] / 10 ** 6 for z in zs}
r7 = {z: Sl[z] / x for z in zs}
check("D3 sum lambda Lambda_z Lambda(+2) / x stays O(1) from 1e6 to 1e7 for z = 2, 3 (ratio of the two in [0.5, 2])",
      all(0.5 < r7[z] / r6[z] < 2 for z in (2.0, 3.0)), ", ".join(f"z={z}: {r6[z]:+.3f} -> {r7[z]:+.3f}" for z in (2.0, 3.0)))
T6 = {z: res[10 ** 6][0][z] / (z * H * 1e6 * math.log(1e6) ** (z - 1)) for z in zs}
T7 = {z: S[z] / (z * H * x * L ** (z - 1)) for z in zs}
check("D4 T_1(a) within 0.02 of 1 at 1e7 (HL); T_z(a) for z = 1.5, 2, 3 increases toward 1 from 1e6 to 1e7 (slow secondary terms)",
      abs(T7[1.0] - 1) < 0.02 and all(T6[z] < T7[z] < 1 for z in (1.5, 2.0, 3.0)),
      ", ".join(f"z={z}: {T6[z]:.4f} -> {T7[z]:.4f}" for z in zs))

# ---------------- E ----------------
print("\n## E  negative controls")
# E1: drop Q (use x/m instead of floor counts of squarefree): identity must fail at small x
x0 = 30000
mm = np.arange(1, x0 + 1)
wrong = float(np.sum(lam[1:x0 + 1] * logs[1:x0 + 1] * (x0 // mm)))
direct = sum(int(lam[n]) * lambda_z_direct(n, 1.0, spf) for n in range(2, x0 + 1))
check("E1 control: with floor(x/m) in place of Q(x/m) the identity fails", abs(wrong - direct) > 100,
      f"wrong={wrong:.1f} direct={direct:.1f}")
# E2: Muntz bound with a fake 'span' including b^1 is trivially exact; with span{b^2..} the Markov bound is positive
check("E2 control: a polynomial with p'(0)=0 cannot approximate b better than 1/(2n^2): b^2 at n=2 has error 1/4 >= 1/8",
      max(float(Fraction(i, 1000) - Fraction(i, 1000) ** 2) for i in range(1001)) >= 1 / 8)
# E3: random completely multiplicative signs: sum f Lambda_1 / x is NOT -1 (parity defect is specific to lambda)
rng = np.random.default_rng(1)
fp = np.where(rng.random(X + 1) < 0.5, 1, -1)
xx = 10 ** 6
s = 0.0
for p in np.nonzero(isprime[:xx + 1])[0]:
    s += fp[p] * math.log(int(p))
check("E3 control: random signs on primes give |sum f(p) log p| / x < 0.01 (no dipole)", abs(s / xx) < 0.01, f"{s / xx:+.5f}")
# E4: shift-1 control: a_n = Lambda(n+1) has H = 0 (2 | n), so T_2 -> 0
ps = np.nonzero(isprime[5:10 ** 6 + 2])[0] + 5
s2 = sum(lambda_z_direct(int(p) - 1, 2.0, spf) * math.log(int(p)) for p in ps)
check("E4 control: shift 1 (H = 0): sum Lambda_2(n)Lambda(n+1) / (x L) < 0.15", s2 / (1e6 * math.log(1e6)) < 0.15,
      f"{s2 / (1e6 * math.log(1e6)):.4f}")

print(f"\nSUMMARY: {NPASS} PASS, {NFAIL} FAIL; {time.time() - T0:.1f}s")
