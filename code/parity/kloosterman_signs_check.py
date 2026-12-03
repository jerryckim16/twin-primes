#!/usr/bin/env python3
"""Numerical checks for notes/parity-attempts/2026-12-03-kloosterman-signs.md (route card I).

Run:  python3 -I code/parity/kloosterman_signs_check.py > code/parity/kloosterman_signs_check.out
Standard library only (no numpy).  Deterministic (fixed seed).  About 13 s.
Nothing here proves an asymptotic statement.  Exact identities are "Computed (exact, up to float
rounding < 1e-6)"; statistics at finite height are "Computed" and only illustrate Heuristic claims.

Notation: S(m,n;c) = sum_{x mod c, (x,c)=1} e((m x + n xbar)/c)  (real);  k(c) = S(1,1;c)/sqrt(c).
At a prime p, k(p) = 2 cos(theta_p) (Weil).  Sato-Tate measure (2/pi) sin^2 t dt gives
E[k] = 0, E[k^2] = 1, E[k^4] = 2, E[k^6] = 5 (Catalan numbers), P(k > 0) = 1/2.

Sections
  A  exact identities: twisted multiplicativity S(1,1;ab) = S(1, bbar^2; a) S(1, abar^2; b) for (a,b) = 1
     (Fouvry-Michel 2007 (1.3), proved in the card); FM Remark 1.1 S(1,1;q(q-1)) = S(1,1;q)S(1,1;q-1);
     FM p. 676 second moment sum_{a=1}^{p-1} S(1,a;p)^2 = p(p-1) - 1; negative control (naive multiplicativity);
     Drappeau-Maynard p. 3 (printed with bars = the inverse form; the bar-less reading fails: a check that
     the bars matter).
  B  horizontal Sato-Tate statistics of k(p), p <= 30000 (Katz's conjecture; Heuristic), vertical
     Sato-Tate at one prime (Katz's theorem; illustration); negative control (Gaussian 4th moment 3).
  C  k(p1 p2) for p1 < p2, p1 p2 <= 20000, via A's identity: sign proportion and moments.
  D  parity models: M(n) = -mu(n) 2^omega(n) (squarefree n) and M*(n) = -lambda(n)|k(n)|.
     Type I ratio  R = sum_{q<=Q} |sum_{q|n} s_n g(n/X)| / sum_{q<=Q} sum_{q|n} |s_n| g(n/X)  with Q = sqrt(X):
     small for k, M, M* (cancellation).  R(|s|) = 1 identically for any unsigned s, so the |s| controls are
     tautological; the non-tautological control D1-neg2 is a SIGNED sequence without Type I cancellation
     (+|M| on 3 | n, random signs elsewhere), which must fail the D1 threshold.  [audit 2026-12-03]
"""
import math, time, random

T0 = time.time()
NPASS = 0
NFAIL = 0
NCTRL_OK = 0
NCTRL_BAD = 0


def check(name, cond, info=""):
    global NPASS, NFAIL
    if cond:
        NPASS += 1
        print(f"PASS  {name}  {info}")
    else:
        NFAIL += 1
        print(f"FAIL  {name}  {info}")


def control(name, cond_should_be_false, info=""):
    """Negative control: the asserted condition is expected to be FALSE."""
    global NCTRL_OK, NCTRL_BAD
    if not cond_should_be_false:
        NCTRL_OK += 1
        print(f"CONTROL-FAILS-AS-EXPECTED  {name}  {info}")
    else:
        NCTRL_BAD += 1
        print(f"CONTROL-UNEXPECTEDLY-PASSED  {name}  {info}")


def primes_upto(N):
    s = bytearray([1]) * (N + 1)
    s[0] = s[1] = 0
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(N + 1) if s[i]]


def S_direct(m, n, c):
    """S(m,n;c) directly (exact modular inverses, float cosines)."""
    if c == 1:
        return 1.0
    tot = 0.0
    w = 2 * math.pi / c
    for x in range(1, c):
        if math.gcd(x, c) == 1:
            xb = pow(x, -1, c)
            tot += math.cos(w * ((m * x + n * xb) % c))
    return tot


_INV = {}


def inv_table(p):
    t = _INV.get(p)
    if t is None:
        t = [0, 1] + [0] * (p - 2)
        for i in range(2, p):
            t[i] = (-(p // i) * t[p % i]) % p
        if p < 400:
            _INV[p] = t
    return t


def S_prime(t, p, inv=None):
    """S(1,t;p) for p prime, p does not divide t."""
    if inv is None:
        inv = inv_table(p)
    w = 2 * math.pi / p
    t %= p
    return sum(math.cos(w * ((x + t * inv[x]) % p)) for x in range(1, p))


print("Route card I: signs of Kloosterman sums -- numerical checks")
print("=" * 78)

# ---------------------------------------------------------------- A
print("\n[A] exact identities (float rounding only)")
NA = 2000
Sd = [0.0] * (NA + 1)
for c in range(1, NA + 1):
    Sd[c] = S_direct(1, 1, c)
print(f"  direct S(1,1;c) for c <= {NA}: done ({time.time() - T0:.1f}s)")


def smallest_pp(n):
    """split n = a*b with a the full power of the smallest prime of n, b = n/a."""
    p = 2
    while n % p:
        p += 1
    a = 1
    while n % p == 0:
        n //= p
        a *= p
    return a, n


# A1 twisted multiplicativity at every composite c <= NA that is not a prime power
maxerr = 0.0
cnt = 0
naive_bad = 0
for c in range(2, NA + 1):
    a, b = smallest_pp(c)
    if b == 1:
        continue
    ab_ = pow(b, -1, a)
    ba_ = pow(a, -1, b)
    rhs = S_direct(1, ab_ * ab_ % a, a) * S_direct(1, ba_ * ba_ % b, b)
    maxerr = max(maxerr, abs(Sd[c] - rhs))
    cnt += 1
    if abs(Sd[c] - Sd[a] * Sd[b]) > 1e-6:
        naive_bad += 1
check("A1 S(1,1;ab) = S(1,bbar^2;a) S(1,abar^2;b), (a,b)=1", maxerr < 1e-6,
      f"[{cnt} composites c <= {NA}, max |diff| = {maxerr:.2e}]")
control("A1-neg naive S(1,1;ab) = S(1,1;a)S(1,1;b) for all tested c", naive_bad == 0,
        f"[fails at {naive_bad} of {cnt} c]")

# A2 Fouvry-Michel Remark 1.1
maxerr = 0.0
qs = [q for q in range(3, 46) if q * (q - 1) <= NA]
for q in qs:
    maxerr = max(maxerr, abs(Sd[q * (q - 1)] - Sd[q] * Sd[q - 1]))
check("A2 FM Rem. 1.1: S(1,1;q(q-1)) = S(1,1;q) S(1,1;q-1)", maxerr < 1e-6,
      f"[q = 3..{qs[-1]}, max |diff| = {maxerr:.2e}]")

# A3 FM p. 676: sum_{a=1}^{p-1} S(1,a;p)^2 = p(p-1) - 1 ; also S(1,0;p) = -1
for p in (101, 1009):
    inv = inv_table(p)
    vals = [S_prime(a, p, inv) for a in range(1, p)]
    m2 = sum(v * v for v in vals)
    check(f"A3 sum_a S(1,a;{p})^2 = p(p-1)-1", abs(m2 - (p * (p - 1) - 1)) < 1e-5 * p * p,
          f"[{m2:.4f} vs {p * (p - 1) - 1}]")
    if p == 1009:
        VERT = [v / math.sqrt(p) for v in vals]
check("A3b S(1,0;p) = -1 (Ramanujan sum)", abs(S_direct(1, 0, 101) + 1) < 1e-9)

# A4 printed form in Drappeau-Maynard p. 3: Kl(1,ab) = Kl(a^2,b) Kl(b^2,a), Kl(t,n) = S(1,t;n)/sqrt n
#    versus the inverse form proved in the card.  Tested on c = ab, a, b distinct primes, ab <= NA.
P_small = primes_upto(NA)
bad_printed = 0
bad_inverse = 0
tested = 0
for i, a in enumerate(P_small):
    for b in P_small[i + 1:]:
        if a * b > NA:
            break
        tested += 1
        lhs = Sd[a * b]
        printed = S_direct(1, a * a % b, b) * S_direct(1, b * b % a, a)
        ai = pow(a, -1, b)
        bi = pow(b, -1, a)
        inverse = S_direct(1, ai * ai % b, b) * S_direct(1, bi * bi % a, a)
        bad_printed += abs(lhs - printed) > 1e-6
        bad_inverse += abs(lhs - inverse) > 1e-6
check("A4 inverse form holds at all ab <= NA (a<b primes)", bad_inverse == 0, f"[{tested} pairs]")
print(f"INFO  A4 bar-less form Kl(1,ab)=Kl(a^2,b)Kl(b^2,a) (what pdftotext shows for DM p.3; the rendered page "
      f"has Kl(conj(a^2),b)Kl(conj(b^2),a), i.e. the inverse form): fails at {bad_printed} of {tested} pairs")
# S(1,t;p) vs S(1,tbar;p): is the dependence on t symmetric under inversion?
p = 101
inv = inv_table(p)
asym = sum(abs(S_prime(t, p, inv) - S_prime(inv[t], p, inv)) > 1e-6 for t in range(1, p))
print(f"INFO  S(1,t;101) != S(1,tbar;101) for {asym} of 100 residues t")
print(f"  [A] time {time.time() - T0:.1f}s")

# ---------------------------------------------------------------- B
print("\n[B] Sato-Tate statistics at primes (horizontal: Katz's conjecture, Heuristic)")
PB = 30000
PR = [p for p in primes_upto(PB) if p >= 5]
K = {}
for p in PR:
    K[p] = S_prime(1, p) / math.sqrt(p)
ks = [K[p] for p in PR]
N = len(ks)
m1 = sum(ks) / N
m2 = sum(k ** 2 for k in ks) / N
m4 = sum(k ** 4 for k in ks) / N
m6 = sum(k ** 6 for k in ks) / N
pos = sum(k > 0 for k in ks) / N
check("B0 Weil |k(p)| <= 2 for all 5 <= p <= PB", max(abs(k) for k in ks) <= 2 + 1e-9,
      f"[max |k| = {max(abs(k) for k in ks):.6f}, {N} primes]")
print(f"  N = {N} primes in [5, {PB}]: mean k = {m1:+.4f} (ST 0), mean k^2 = {m2:.4f} (ST 1), "
      f"mean k^4 = {m4:.4f} (ST 2), mean k^6 = {m6:.4f} (ST 5), P(k>0) = {pos:.4f} (ST 1/2)")
sd = 1 / math.sqrt(N)
check("B1 |mean k| < 4/sqrt(N)", abs(m1) < 4 * sd, f"[4/sqrt(N) = {4 * sd:.4f}]")
check("B2 |mean k^2 - 1| < 4 sqrt(1)/sqrt(N)", abs(m2 - 1) < 4 * math.sqrt(2 - 1) * sd)
check("B3 |mean k^4 - 2| < 4 sqrt(14-4)/sqrt(N)", abs(m4 - 2) < 4 * math.sqrt(10) * sd)
check("B4 |mean k^6 - 5| < 4 sqrt(132-25)/sqrt(N)", abs(m6 - 5) < 4 * math.sqrt(107) * sd)
check("B5 |P(k>0) - 1/2| < 4 (1/2)/sqrt(N)", abs(pos - 0.5) < 2 * sd)
control("B-neg Gaussian 4th moment: |mean k^4 - 3| < 4 sqrt(10)/sqrt(N)", abs(m4 - 3) < 4 * math.sqrt(10) * sd,
        f"[mean k^4 = {m4:.4f}]")
control("B-neg uniform-angle 4th moment: |mean k^4 - 6| < 4 sqrt(10)/sqrt(N)",
        abs(m4 - 6) < 4 * math.sqrt(10) * sd)
# vertical Sato-Tate at p = 1009 (Katz's theorem; finite-p illustration)
v = VERT
nv = len(v)
vm2 = sum(x ** 2 for x in v) / nv
vm4 = sum(x ** 4 for x in v) / nv
vpos = sum(x > 0 for x in v) / nv
print(f"  vertical, p = 1009, a = 1..1008: mean k^2 = {vm2:.4f}, mean k^4 = {vm4:.4f}, P(k>0) = {vpos:.4f}")
check("B6 vertical p=1009: |mean k^4 - 2| < 0.1", abs(vm4 - 2) < 0.1)
# first moment over growing ranges (no claim: the horizontal law is open)
for X in (2000, 8000, 30000):
    sel = [K[p] for p in PR if p <= X]
    print(f"  p <= {X:6d}: #p = {len(sel):5d}, sum k(p) = {sum(sel):+9.3f}, "
          f"sum k / sqrt(#p) = {sum(sel) / math.sqrt(len(sel)):+.3f}, sum |k| / #p = "
          f"{sum(abs(x) for x in sel) / len(sel):.4f} (ST 8/(3 pi) = {8 / (3 * math.pi):.4f})")
print(f"  [B] time {time.time() - T0:.1f}s")

# ---------------------------------------------------------------- C
print("\n[C] k(p1 p2), p1 < p2 primes, p1 p2 <= 20000 (via the identity of A1)")
XC = 20000
PC = primes_upto(XC // 3)
small = [p for p in PC if p * p < XC]
kc = []
for p2 in PC:
    if p2 < 5:
        continue
    lim = min(p2 - 1, XC // p2)
    p1s = [p for p in PC if 5 <= p <= lim]
    if not p1s:
        continue
    inv2 = inv_table(p2)
    for p1 in p1s:
        t2 = inv2[p1 % p2]
        a2 = S_prime(t2 * t2, p2, inv2)
        i1 = pow(p2, -1, p1)
        a1 = S_prime(i1 * i1, p1)
        kc.append(a1 * a2 / math.sqrt(p1 * p2))
# spot check against direct computation
spot = [(p1, p2) for p1 in (5, 7, 11, 13) for p2 in (17, 19, 101, 131) if p1 * p2 <= NA]
err = max(abs(Sd[p1 * p2] / math.sqrt(p1 * p2) -
              S_prime(pow(p2, -2, p1), p1) * S_prime(pow(p1, -2, p2), p2) / math.sqrt(p1 * p2))
          for p1, p2 in spot)
check("C0 semiprime values agree with direct S(1,1;c)", err < 1e-6, f"[{len(spot)} spots, max err {err:.1e}]")
Nc = len(kc)
c1 = sum(kc) / Nc
c2 = sum(x * x for x in kc) / Nc
cpos = sum(x > 0 for x in kc) / Nc
cabs = sum(abs(x) for x in kc) / Nc
check("C1 Weil |k(p1p2)| <= 4", max(abs(x) for x in kc) <= 4 + 1e-9)
print(f"  N = {Nc}: mean k = {c1:+.4f} (indep. ST 0), mean k^2 = {c2:.4f} (indep. ST 1), "
      f"mean |k| = {cabs:.4f} ((8/3pi)^2 = {(8 / (3 * math.pi)) ** 2:.4f}), P(k>0) = {cpos:.4f}")
check("C2 |P(k(p1p2)>0) - 1/2| < 2/sqrt(N)", abs(cpos - 0.5) < 2 / math.sqrt(Nc))
print(f"  [C] time {time.time() - T0:.1f}s")

# ---------------------------------------------------------------- D
print("\n[D] parity models and the Type I ratio R at Q = sqrt(X)")


def sieve_mu_omega(M):
    mu = [1] * (M + 1)
    om = [0] * (M + 1)
    sqf = bytearray([1]) * (M + 1)
    for p in primes_upto(M):
        for j in range(p, M + 1, p):
            mu[j] = -mu[j]
            om[j] += 1
        pp = p * p
        for j in range(pp, M + 1, pp):
            sqf[j] = 0
    for j in range(M + 1):
        if not sqf[j]:
            mu[j] = 0
    return mu, om


def g(t):  # smooth bump supported in (1,2)
    if t <= 1 or t >= 2:
        return 0.0
    u = (t - 1) * (2 - t)
    return math.exp(-1 / (4 * u)) if u > 0 else 0.0


def typeI_ratio(seq, X, Q):
    """seq: dict or list indexed by n in (X, 2X)."""
    num = 0.0
    den = 0.0
    for q in range(1, Q + 1):
        s = 0.0
        a = 0.0
        start = (X // q + 1) * q
        for n in range(start, 2 * X, q):
            w = g(n / X) * seq[n]
            s += w
            a += abs(w)
        num += abs(s)
        den += a
    return num / den


# D1 large X: model M (provable level < 1 via Selberg-Delange/zero-free region; see card)
XD = 400000
mu, om = sieve_mu_omega(2 * XD)
QD = int(math.isqrt(XD))
M = [-mu[n] * (1 << om[n]) if mu[n] else 0 for n in range(2 * XD + 1)]
absM = [abs(x) for x in M]
rnd = random.Random(12345)
RS = [(1 if rnd.random() < 0.5 else -1) * x for x in absM]
PRD = set(p for p in primes_upto(2 * XD) if p > XD)
check("D0 model M: M(p) = +2 > 0 at every prime p in (X,2X)", all(M[p] == 2 for p in PRD), f"[{len(PRD)} primes]")
check("D0b model M: M(p1p2) = -4 < 0 for every n=p1p2 squarefree in (X,2X)",
      all(M[n] == -4 for n in range(XD + 1, 2 * XD) if mu[n] == 1 and om[n] == 2))
rM = typeI_ratio(M, XD, QD)
rR = typeI_ratio(RS, XD, QD)
rA = typeI_ratio(absM, XD, QD)
print(f"  X = {XD}, Q = {QD}: R(M) = {rM:.4f}, R(random signs x |M|) = {rR:.4f}, R(|M|) = {rA:.4f}")
check("D1 R(M) < 0.05 (Type I cancellation of the parity model)", rM < 0.05)
control("D1-neg R(|M|) < 0.05 (unsigned control must fail; tautological, R(|s|) = 1)", rA < 0.05)
# non-tautological control (audit): signed, but biased on the class 0 mod 3 -> no Type I cancellation at 3 | q
rnd3 = random.Random(54321)
C3 = [x if n % 3 == 0 else (1 if rnd3.random() < 0.5 else -1) * x for n, x in enumerate(absM)]
rC3 = typeI_ratio(C3, XD, QD)
control("D1-neg2 R(signed, +|M| on 3|n, random signs else) < 0.05 (signed control without Type I "
        "cancellation must fail)", rC3 < 0.05, f"[R = {rC3:.4f}]")
# R(M) at Q = X^0.7 (beyond 1/2, level allowed for M; illustration only)
Q7 = int(XD ** 0.7)
rM7 = typeI_ratio(M, XD, Q7)
print(f"  R(M) at Q = X^0.7 = {Q7}: {rM7:.4f}")

# D2 small X: the true k, the model M* = -lambda |k|, and controls
X0 = 1000
lam = [0] * (2 * X0 + 1)
for n in range(1, 2 * X0 + 1):
    m, c, p = n, 0, 2
    while p * p <= m:
        while m % p == 0:
            m //= p
            c += 1
        p += 1
    if m > 1:
        c += 1
    lam[n] = -1 if c % 2 else 1
kk = [0.0] * (2 * X0 + 1)
for n in range(X0 + 1, 2 * X0):
    kk[n] = Sd[n] / math.sqrt(n)
Mstar = [-lam[n] * abs(kk[n]) for n in range(2 * X0 + 1)]
absk = [abs(x) for x in kk]
Q0 = int(math.isqrt(X0))
r_k = typeI_ratio(kk, X0, Q0)
r_s = typeI_ratio(Mstar, X0, Q0)
r_a = typeI_ratio(absk, X0, Q0)
r_lk = typeI_ratio([lam[n] * kk[n] for n in range(2 * X0 + 1)], X0, Q0)
print(f"  X = {X0}, Q = {Q0}: R(k) = {r_k:.4f}, R(M*) = {r_s:.4f}, R(lambda k) = {r_lk:.4f}, R(|k|) = {r_a:.4f}")
check("D2 M*(p) > 0 at every prime p in (X0, 2X0)",
      all(Mstar[p] > 0 for p in primes_upto(2 * X0 - 1) if p > X0))
check("D3 R(k) and R(M*) both < R(|k|)/2 (same order of Type I cancellation)", max(r_k, r_s) < r_a / 2)
rndk = random.Random(777)
r_rk = typeI_ratio([(1 if rndk.random() < 0.5 else -1) * absk[n] for n in range(2 * X0 + 1)], X0, Q0)
print(f"INFO  D3 is a weak check (threshold 0.5): random signs x |k| give R = {r_rk:.4f} at the same X, Q")
control("D3-neg R(|k|) < 0.3 (unsigned control must fail; tautological, R(|s|) = 1)", r_a < 0.3)
# sign statistics in the window
pk = [kk[p] for p in primes_upto(2 * X0 - 1) if p > X0]
print(f"  primes in ({X0},{2 * X0}): true P(k>0) = {sum(x > 0 for x in pk) / len(pk):.3f}; model M*: 1.000")

print("\n" + "=" * 78)
print(f"SUMMARY: {NPASS} PASS, {NFAIL} FAIL; negative controls: {NCTRL_OK} failed as expected, "
      f"{NCTRL_BAD} unexpectedly passed")
print(f"total time {time.time() - T0:.1f}s")
