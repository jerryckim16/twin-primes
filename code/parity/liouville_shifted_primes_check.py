#!/usr/bin/env python3
"""Route card T (2026-12-07): signs of the Liouville function at shifted primes.

Run: /usr/bin/python3 -I code/parity/liouville_shifted_primes_check.py > code/parity/liouville_shifted_primes_check.out

Computes, for x = 1e6, 1e7, 1e8,
    delta_+(x) = #{p <= x : lambda(p+2) = +1} / pi(x),   delta_-(x) = 1 - delta_+(x),
the biased variants restricted to Omega(p+2) <= k, the mu(p+2) split (the quantity of
Lu-Wang-Wu arXiv:2610.20242v2 Thm 2), and the same densities for a few other shifts d.

Method. Omega(n) for all n <= N + 16 by a segmented sieve (numpy): for each prime q <= sqrt
of the block end and each power q^k, divide the multiples of q^k by q and add 1; a leftover
cofactor > 1 is one prime and adds 1. Squarefreeness is marked on multiples of q^2.
Independent checks: a pure-Python LINEAR sieve (smallest prime factor) for n <= 1e6 + 16,
an independent numpy Eratosthenes sieve for primes and twin primes up to 1e8 + 16,
trial division at random points, and Q(x) = sum_{d <= sqrt x} mu(d) floor(x/d^2).
[audit 2026-12-07] Two GLOBAL identities that test Omega (resp. its parity) at every n, in every
sieve block, against the independent Eratosthenes prime list:
  B7  sum_{n <= X} Omega(n) = sum_{p^k <= X} floor(X/p^k),   X = 1e8 + 16;
  B8  sum_{n <= x} lambda(n) floor(x/n) = floor(sqrt x)   (since lambda * 1 = 1_squares), x = 1e6, 1e7, 1e8;
and E2 now compares mu(p+2) with the linear-sieve Moebius function (p <= 1e6) instead of a tautology.
Negative controls (each PASSES when the planted error is DETECTED):
  NC1 a deliberately wrong lambda (counting distinct prime factors, (-1)^omega);
  NC2 the parity-conspiracy model lambda_fake(p+2) = +1 for every p (criterion-only, weak);
  NC3 a wrong "prime" list (all odd numbers) (criterion-only, weak);
  NC4 a wrong Omega that forgets the large cofactor;
  NC5 [audit] Omega replaced by omega (multiplicity forgotten) must fail B7 and B8;
  NC6 [audit] Omega without the large cofactor must fail B7.
Tolerances were fixed before the first run and not re-tuned.
"""
import math, random, sys, time
import numpy as np

T0 = time.time()
NPASS = 0
NFAIL = 0


def check(name, ok, detail=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))
    sys.stdout.flush()


XS = [10**6, 10**7, 10**8]
N = XS[-1]
D = 16                     # largest shift used
M = N + D + 1              # arrays indexed 0..N+D


def small_primes(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


# ---------------------------------------------------------------- A. segmented Omega sieve
print("== A. segmented sieve for Omega(n), squarefreeness, n <= 1e8 + 16 ==")
SP = small_primes(int(math.isqrt(M)) + 2)
OM = np.zeros(M, dtype=np.int8)
OMSMALL = np.zeros(M, dtype=np.int8)       # Omega without the large cofactor (for NC4)
SQF = np.ones(M, dtype=bool)
OMEGA_DISTINCT = np.zeros(M, dtype=np.int8)  # omega(n), for NC1
B = 1 << 23
for lo in range(1, M, B):
    hi = min(lo + B, M)
    rem = np.arange(lo, hi, dtype=np.int64)
    om = np.zeros(hi - lo, dtype=np.int8)
    w = np.zeros(hi - lo, dtype=np.int8)
    sq = np.ones(hi - lo, dtype=bool)
    for q in SP:
        q = int(q)
        if q * q >= hi:
            break
        st = (-lo) % q
        w[st::q] += 1
        qk = q
        while qk < hi:
            st = (-lo) % qk
            rem[st::qk] //= q
            om[st::qk] += 1
            if qk == q * q:
                sq[st::qk] = False
            qk *= q
    OMSMALL[lo:hi] = om
    big = rem > 1
    om += big
    w += big
    OM[lo:hi] = om
    OMEGA_DISTINCT[lo:hi] = w
    SQF[lo:hi] = sq
OM[0] = 0; OMSMALL[0] = 0; OMEGA_DISTINCT[0] = 0; SQF[0] = False
print(f"   sieve done, {time.time() - T0:.1f} s")
ISPRIME = OM == 1
LAM = np.where(OM % 2 == 0, 1, -1).astype(np.int8)
LAM[0] = 0

# ---------------------------------------------------------------- B. independent checks
print("== B. independent checks ==")
# B1 linear sieve (pure Python) up to 1e6 + 16
L = 10**6 + D + 1
spf = [0] * L
plist = []
for i in range(2, L):
    if spf[i] == 0:
        spf[i] = i; plist.append(i)
    si = spf[i]
    for p in plist:
        if p > si or i * p >= L:
            break
        spf[i * p] = p
om_lin = [0] * L
for i in range(2, L):
    om_lin[i] = om_lin[i // spf[i]] + 1
mism = int(np.count_nonzero(np.array(om_lin[1:], dtype=np.int8) != OM[1:L]))
check("B1 linear sieve Omega == segmented Omega for 1 <= n <= 1e6+16", mism == 0, f"mismatches = {mism}")

# B2 independent Eratosthenes for primes
ER = np.ones(M, dtype=bool); ER[:2] = False
for i in range(2, int(math.isqrt(M - 1)) + 1):
    if ER[i]:
        ER[i * i::i] = False
check("B2 Eratosthenes primes == {Omega = 1} up to 1e8+16", bool(np.array_equal(ER, ISPRIME)))
REF_PI = {10**6: 78498, 10**7: 664579, 10**8: 5761455}       # standard values
REF_TW = {10**6: 8169, 10**7: 58980, 10**8: 440312}          # twin pairs (p, p+2), p <= x
csER = np.cumsum(ER)
twER = ER[:-2] & ER[2:]
cstw = np.cumsum(twER)
for x in XS:
    check(f"B3 pi({x:.0e}) = {REF_PI[x]}", int(csER[x]) == REF_PI[x], f"computed {int(csER[x])}")
    check(f"B4 twin pairs p <= {x:.0e}: {REF_TW[x]} (independent sieve)", int(cstw[x]) == REF_TW[x],
          f"computed {int(cstw[x])}")

# B5 squarefree count via Q(x) = sum_{d<=sqrt x} mu(d) floor(x/d^2), mu from the linear sieve
def mu_small(n):
    r = 1
    while n > 1:
        p = spf[n]; n //= p
        if n % p == 0:
            return 0
        r = -r
    return r

for x in XS:
    Q = sum(mu_small(d) * (x // (d * d)) for d in range(1, math.isqrt(x) + 1))
    c = int(np.count_nonzero(SQF[1:x + 1]))
    check(f"B5 #squarefree <= {x:.0e} matches the Moebius formula", c == Q, f"sieve {c}, formula {Q}")

# B6 trial division at 400 random points (fixed seed)
def omega_td(n):
    c = 0; q = 2
    while q * q <= n:
        while n % q == 0:
            n //= q; c += 1
        q += 1
    return c + (1 if n > 1 else 0)

rng = random.Random(20261207)
pts = [rng.randrange(1, M) for _ in range(400)] + list(range(N - 50, N + D + 1))
bad = [n for n in pts if omega_td(n) != OM[n]]
check("B6 trial division Omega at 400 random n and n in [1e8-50, 1e8+16]", not bad, f"bad = {bad[:5]}")

# [audit] B7 global identity for Omega over ALL n <= X (every block), primes from the independent sieve ER
X7 = M - 1
PRER = np.nonzero(ER)[0].astype(np.int64)


def omega_total(arr):
    return int(arr[1:X7 + 1].sum(dtype=np.int64))


rhs7 = 0
for p in PRER:
    p = int(p)
    if p * p > X7:
        break
    pk = p * p
    while pk <= X7:
        rhs7 += X7 // pk
        pk *= p
rhs7 += int((X7 // PRER).sum())
lhs7 = omega_total(OM)
check("B7 sum_{n<=1e8+16} Omega(n) == sum_{p^k<=1e8+16} floor(X/p^k) (all blocks)", lhs7 == rhs7,
      f"sieve {lhs7}, formula {rhs7}")


# [audit] B8 sum_{n<=x} lambda(n) floor(x/n) = floor(sqrt x), from (lambda * 1)(n) = 1_{n square}
def lam_floor_sum(lam, x):
    tot = 0
    for a in range(1, x + 1, 1 << 24):
        b = min(a + (1 << 24), x + 1)
        n = np.arange(a, b, dtype=np.int64)
        tot += int((lam[a:b].astype(np.int64) * (x // n)).sum())
    return tot


for x in XS:
    v = lam_floor_sum(LAM, x)
    check(f"B8 sum_(n<={x:.0e}) lambda(n) floor(x/n) == floor(sqrt x) = {math.isqrt(x)}", v == math.isqrt(x),
          f"computed {v}")

# ---------------------------------------------------------------- C. main counts
print("== C. delta_+-(x) for lambda(p+2) ==")
PR = np.nonzero(ISPRIME[:N + 1])[0]
results = {}
for x in XS:
    P = PR[PR <= x]
    lam2 = LAM[P + 2].astype(np.int64)
    npos = int(np.count_nonzero(lam2 == 1)); nneg = int(np.count_nonzero(lam2 == -1))
    pi = P.size
    S = int(lam2.sum())
    results[x] = (pi, npos, nneg, S)
    print(f"   x = {x:.0e}: pi = {pi}, #lambda(p+2)=+1: {npos}, #=-1: {nneg}, "
          f"delta_+ = {npos/pi:.6f}, delta_- = {nneg/pi:.6f}, S = sum lambda(p+2) = {S}, "
          f"S/pi = {S/pi:+.6f}, S/sqrt(pi) = {S/math.sqrt(pi):+.3f}")
    check(f"C1 counts add up at {x:.0e}", npos + nneg == pi)
    # Heuristic consistency only (the conjecture is delta -> 1/2); not a proof of anything.
    check(f"C2 |delta_+ - 1/2| < 0.02 at {x:.0e} (heuristic consistency)", abs(npos / pi - 0.5) < 0.02,
          f"{npos/pi - 0.5:+.6f}")

print("== D. biased variants: primes p <= x with Omega(p+2) <= k ==")
for x in XS:
    P = PR[PR <= x]
    o2 = OM[P + 2]
    hist = np.bincount(o2, minlength=30)
    print(f"   x = {x:.0e}: distribution of Omega(p+2): "
          + ", ".join(f"{k}:{int(hist[k])}" for k in range(1, 30) if hist[k]))
    for k in range(1, 7):
        sel = o2 <= k
        tot = int(np.count_nonzero(sel)); neg = int(np.count_nonzero(sel & (o2 % 2 == 1)))
        print(f"      Omega(p+2) <= {k}: count {tot} (fraction of primes {tot/P.size:.6f}), "
              f"lambda=-1 among them: {neg} ({neg/tot:.6f}), lambda=+1: {tot-neg} ({(tot-neg)/tot:.6f})")
    mean = float(o2.mean()); var = float(o2.var())
    print(f"      mean Omega(p+2) = {mean:.4f}, variance = {var:.4f}, log log x = {math.log(math.log(x)):.4f}")
    if x == N:
        k2 = (o2 <= 2)
        tw = int(np.count_nonzero(o2 == 1)); semi = int(np.count_nonzero(o2 == 2))
        check("D1 #(Omega(p+2)=1) equals the twin count (independent sieve)", tw == REF_TW[x])
        print(f"      P_2 split at 1e8: twins {tw}, Omega=2 {semi}, ratio semi/twin = {semi/tw:.4f}")

print("== E. mu(p+2): squarefree shifted primes (cf. LWW Thm 2, CLAIMED) ==")
# A = prod_{q>2} (1 - 1/(q(q-1))): density of primes p with p+2 squarefree (heuristic/BV).
PP = small_primes(10**6)
A = 1.0
for q in PP[1:]:
    A *= 1 - 1 / (q * (q - 1.0))
# [audit] the truncated product exceeds A_2 by about A_2 * sum_{q>1e6} 1/q^2 ~ 5e-8, enough to change the
# 7th digit; A_2/2 is Artin's constant 0.3739558136... (standard value), so A_2 = 0.7479116272...
ARTIN = 0.3739558136
print(f"   A = prod_(2<q<=1e6) (1 - 1/(q(q-1))) = {A:.9f} (truncated; true A_2 = 2*Artin = {2*ARTIN:.9f}); "
      f"A/2 = {A/2:.9f}")
check("E0 truncated product A/2 agrees with Artin's constant to 1e-7", abs(A / 2 - ARTIN) < 1e-7,
      f"{A/2 - ARTIN:+.2e}")
for x in XS:
    P = PR[PR <= x]
    sq = SQF[P + 2]
    nsq = int(np.count_nonzero(sq))
    mpos = int(np.count_nonzero(sq & (LAM[P + 2] == 1))); mneg = nsq - mpos
    print(f"   x = {x:.0e}: #mu(p+2)!=0 = {nsq} ({nsq/P.size:.6f} of primes), #mu=+1 {mpos} "
          f"({mpos/P.size:.6f}), #mu=-1 {mneg} ({mneg/P.size:.6f}); among squarefree: "
          f"+1 {mpos/nsq:.6f}, -1 {mneg/nsq:.6f}")
    if x == N:
        check("E1 squarefree fraction of p+2 within 0.003 of A at 1e8 (heuristic consistency)",
              abs(nsq / P.size - A) < 0.003, f"{nsq/P.size - A:+.6f}")
    if x == XS[0]:
        # [audit] E2 was a tautology (LAM is defined from OM); now: the sieve's mu(p+2) = SQF*LAM against
        # the Moebius function of the independent pure-Python linear sieve, every p <= 1e6.
        mu_sieve = np.where(sq, LAM[P + 2], 0)
        mu_lin = np.array([mu_small(int(p) + 2) for p in P], dtype=np.int64)
        check("E2 mu(p+2) from sieve (SQF*lambda) == linear-sieve mu(p+2), every p <= 1e6",
              bool(np.array_equal(mu_sieve, mu_lin)), f"mismatches {int(np.count_nonzero(mu_sieve != mu_lin))}")

print("== F. other shifts d (Pintz 2010 Thm 1 concerns some even d, 0 < |d| <= 16) ==")
for d in (-1, 1, 2, 4, 6, 8, 16):
    P = PR[(PR <= N) & (PR + d >= 2)]
    l = LAM[P + d].astype(np.int64)
    neg = int(np.count_nonzero(l == -1))
    print(f"   d = {d:+d}: x = 1e8, pi' = {P.size}, delta_- = {neg/P.size:.6f}, "
          f"sum lambda(p+d)/pi' = {l.sum()/P.size:+.6f}")

print("== G. negative controls (PASS = planted error detected) ==")
P = PR[PR <= N]
# NC1 wrong lambda: (-1)^omega instead of (-1)^Omega
wrong = np.where(OMEGA_DISTINCT[P + 2] % 2 == 0, 1, -1)
nd = int(np.count_nonzero(wrong != LAM[P + 2]))
check("NC1 (-1)^omega(p+2) differs from lambda(p+2) at some p (wrong lambda detected)", nd > 0,
      f"differs at {nd} primes; e.g. p = {int(P[np.argmax(wrong != LAM[P + 2])])}")
# NC2 parity-conspiracy model: lambda_fake(p+2) = +1 for all p. A test 'delta_- >= 0.4' must reject it,
# while it is consistent with all Omega <= 1 data (it is wrong at every twin pair) -> detected via twins.
fake = np.ones(P.size, dtype=np.int8)
check("NC2 conspiracy model lambda_fake = +1 rejected by the delta_- >= 0.4 test (criterion-only)",
      not (np.count_nonzero(fake == -1) / P.size >= 0.4))
check("NC2b conspiracy model disagrees with true lambda at every twin prime p (detected)",
      int(np.count_nonzero((fake != LAM[P + 2]) & (OM[P + 2] == 1))) == REF_TW[N])
# NC3 wrong prime list: odd numbers
odds = np.arange(3, 10**6 + 1, 2)
check("NC3 'primes' = odd numbers fails pi(1e6) = 78498 (criterion-only)", odds.size != REF_PI[10**6],
      f"size {odds.size}")
# NC4 Omega forgetting the large cofactor
nd4 = int(np.count_nonzero(OMSMALL[1:L] != np.array(om_lin[1:], dtype=np.int8)))
check("NC4 Omega without the large cofactor disagrees with the linear sieve (detected)", nd4 > 0,
      f"mismatches {nd4}")
# [audit] NC5: Omega -> omega (forget multiplicity) must fail the global identities B7 and B8
l5 = omega_total(OMEGA_DISTINCT)
LAMW = np.where(OMEGA_DISTINCT % 2 == 0, 1, -1).astype(np.int8); LAMW[0] = 0
v5 = lam_floor_sum(LAMW, XS[0])
check("NC5 omega in place of Omega fails B7 and B8 at 1e6 (detected)", l5 != rhs7 and v5 != math.isqrt(XS[0]),
      f"B7: {l5} vs {rhs7}; B8: {v5} vs {math.isqrt(XS[0])}")
# [audit] NC6: Omega without the large cofactor must fail B7
l6 = omega_total(OMSMALL)
check("NC6 Omega without the large cofactor fails B7 (detected)", l6 != rhs7, f"{l6} vs {rhs7}")

print(f"== summary: {NPASS} PASS, {NFAIL} FAIL, run time {time.time() - T0:.1f} s ==")
