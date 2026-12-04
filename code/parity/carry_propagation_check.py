#!/usr/bin/python3
"""Route card L: the Mauduit-Rivat carry-propagation mechanism and shift-2 correlations.

Route card: notes/parity-attempts/2026-12-04-carry-propagation.md
Run: /usr/bin/python3 -I code/parity/carry_propagation_check.py      (numpy only; ~30 s)

t(n) = (-1)^{s_2(n)} (Thue-Morse), rs(n) = (-1)^{#(11 blocks)} (Rudin-Shapiro), lam = Liouville.
c(n) = number of carries when adding 2 to n = number of trailing 1s of floor(n/2); t(n+2)t(n) = -(-1)^{c(n)}.

A. Exact Thue-Morse autocorrelation B(x) = sum_{0<=n<x} t(n)t(n+2):
   B(2^K) = -(2^K - 4(-1)^K)/3 (K >= 1) and |B(x) + x/3| <= (4/3)log2(x) + 2 (x >= 2).
B. Primes up to X = 1e7: sum t(p), sum t(p+2), sum t(p)t(p+2) (-> -1/3), the carry decomposition identity.
C. Liouville up to X: sum lam(n)lam(n+2), sum_p lam(p+2) (records only; the limits are OPEN).
D. Carry defect D_r(f) = (1/N) sum_{a mod 2^r} min(#{n = a: w = +1}, #{n = a: w = -1}), w = f(n)f(n+2),
   N = 2^23, r = 4..12; exact formula for t; literal MR Definition 1 counts (q = 2, kappa = 2).
E. Rudin-Shapiro: carry defect small but shift-2 autocorrelation o(N) (carry property does not force
   global non-cancellation; it forbids class-wise cancellation).
Negative controls are marked [neg]: they must print FAIL.
"""
import time, math
import numpy as np

T0 = time.time()
npass = nfail = 0


def check(name, ok, info=""):
    global npass, nfail
    if ok:
        npass += 1
    else:
        nfail += 1
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))


def popcount(a):
    return np.bitwise_count(a.astype(np.uint64)).astype(np.int64)


def tm(n):  # Thue-Morse on an int array
    return 1 - 2 * (popcount(n) & 1)


def rs(n):
    n = n.astype(np.uint64)
    return 1 - 2 * (popcount(n & (n >> np.uint64(1))) & 1)


# ---------------- A. exact Thue-Morse autocorrelation ----------------
print("== A. Thue-Morse shift-2 autocorrelation ==")


def AB_exact(x):
    """(A(x), B(x)) with A(x) = sum_{n<x} t(n)t(n+1), B(x) = sum_{n<x} t(n)t(n+2), via the carry recursion."""
    memo = {}

    def A(N):
        if N <= 1:
            return -N  # A(0) = 0, A(1) = t(0)t(1) = -1
        if N in memo:
            return memo[N]
        m = N // 2
        v = -m - A(m) if N % 2 == 0 else -m - A(m) - 1
        memo[N] = v
        return v

    def t_int(n):
        return -1 if bin(n).count("1") % 2 else 1

    N = x // 2
    B = 2 * A(N) if x % 2 == 0 else 2 * A(N) + t_int(N) * t_int(N + 1)
    return A(x), B


K = 24
Nb = 1 << K
n = np.arange(Nb + 2, dtype=np.int64)
tv = tm(n)
prodB = tv[:Nb] * tv[2:Nb + 2]
cumB = np.concatenate([[0], np.cumsum(prodB)])  # cumB[x] = B(x)
ok = all(cumB[1 << k] == -((1 << k) - 4 * (-1) ** k) // 3 for k in range(1, K + 1))
check("A1 B(2^K) = -(2^K - 4(-1)^K)/3 by brute force, K = 1..24", ok)
ok = all(AB_exact(1 << k)[1] == -((1 << k) - 4 * (-1) ** k) // 3 for k in range(1, 61))
check("A2 recursion gives the same closed form for K = 1..60 (exact integers)", ok)
xs = np.arange(2, Nb + 1)
dev = np.abs(cumB[2:Nb + 1] + xs / 3.0)
bound = (4.0 / 3.0) * np.log2(xs) + 2
check("A3 |B(x) + x/3| <= (4/3)log2 x + 2 for all 2 <= x <= 2^24", bool(np.all(dev <= bound)),
      "max dev = %.3f, max dev/log2 x = %.3f" % (dev.max(), (dev / np.log2(xs)).max()))
rng = np.random.default_rng(12345)
samp = rng.integers(2, Nb + 1, 2000)
check("A4 recursion B(x) equals brute force at 2000 random x <= 2^24",
      all(AB_exact(int(x))[1] == cumB[int(x)] for x in samp))
check("A5 [neg] wrong constant -1/4: |B(2^24) + 2^24/4| <= 2*24", abs(cumB[Nb] + Nb / 4) <= 48,
      "B(2^24)/2^24 = %.6f" % (cumB[Nb] / Nb))
check("A6 [neg] sign-flipped closed form -(2^K + 4(-1)^K)/3 for K = 1..24",
      all(cumB[1 << k] == -((1 << k) + 4 * (-1) ** k) // 3 for k in range(1, K + 1)))

# ---------------- B. primes ----------------
print("== B. Thue-Morse along primes, X = 1e7 ==")
X = 10 ** 7
sieve = np.ones(X + 3, dtype=bool)
sieve[:2] = False
for p in range(2, int((X + 2) ** 0.5) + 1):
    if sieve[p]:
        sieve[p * p::p] = False
P = np.nonzero(sieve[:X + 1])[0].astype(np.int64)
piX = len(P)
tp = tm(P)
tp2 = tm(P + 2)
S1, S2, S3 = tp.sum(), tp2.sum(), (tp * tp2).sum()
print("   pi(X) = %d; sum t(p) = %d (%.5f), sum t(p+2) = %d (%.5f), sum t(p)t(p+2) = %d (%.5f)"
      % (piX, S1, S1 / piX, S2, S2 / piX, S3, S3 / piX))
LogP = np.log(P.astype(float))
print("   Lambda-weighted (primes only): sum log p t(p)/X = %.5f, sum log p t(p+2)/X = %.5f"
      % ((LogP * tp).sum() / X, (LogP * tp2).sum() / X))
for x in (10 ** 5, 10 ** 6, 10 ** 7):
    k = np.searchsorted(P, x, side="right")
    print("   x = %8d: sum t(p)/pi = %+.5f, sum t(p+2)/pi = %+.5f, sum t(p)t(p+2)/pi = %+.5f"
          % (x, tp[:k].sum() / k, tp2[:k].sum() / k, (tp[:k] * tp2[:k]).sum() / k))
check("B1 |sum_{p<=X} t(p)|/pi(X) < 0.05 (record, non-discriminating; MR give o(pi), saving tiny)", abs(S1) / piX < 0.05)
check("B2 |sum_{p<=X} t(p+2)|/pi(X) < 0.05 (record, non-discriminating; Prop C gives o(pi))", abs(S2) / piX < 0.05)
check("B3 |sum_p t(p)t(p+2)/pi(X) + 1/3| < 0.005 (Prop D: limit -1/3)", abs(S3 / piX + 1 / 3) < 0.005)
check("B4 [neg] sum_p t(p)t(p+2) = o(pi): |.|/pi(X) < 0.01", abs(S3) / piX < 0.01)
half = P >> 1
cP = popcount(half ^ (half + 1)) - 1  # trailing ones of floor(p/2)
w = -(1 - 2 * (cP & 1))
check("B5 identity t(p+2) = -(-1)^{c(p)} t(p) for all p <= X", bool(np.all(tp2 == w * tp)))
dec = sum(-(-1) ** j * tp[cP == j].sum() for j in range(int(cP.max()) + 1))
check("B6 sum t(p+2) = -sum_j (-1)^j sum_{c(p)=j} t(p) (exact)", dec == S2)
odd = P[P > 2]
cO = cP[P > 2]
fr = [np.mean(cO == j) for j in range(6)]
check("B7 #{p: c(p)=j}/pi ~ 2^{-j-1} (j=0..5, PNT in APs mod 2^{j+2}), tol 0.003",
      all(abs(fr[j] - 2.0 ** (-j - 1)) < 0.003 for j in range(6)), " ".join("%.4f" % f for f in fr))
check("B8 [neg] wrong law c(p)=j w.p. 2^{-j} (tol 0.003)", all(abs(fr[j] - 2.0 ** (-j)) < 0.003 for j in range(6)))

# ---------------- C. Liouville ----------------
print("== C. Liouville, X = 1e7 ==")
M = X + 3
Om = np.zeros(M, dtype=np.int8)
rem = np.arange(M, dtype=np.int64)
for p in range(2, int(M ** 0.5) + 1):
    if sieve[p]:
        pk = p
        while pk < M:
            Om[::pk] += 1
            rem[::pk] //= p
            pk *= p
Om += (rem > 1).astype(np.int8)
lam = (1 - 2 * (Om.astype(np.int64) & 1))
lam[0] = 0
nn = np.arange(1, X + 1)
L2 = (lam[1:X + 1] * lam[3:X + 3])
check("C0 lam completely multiplicative spot check (lam(mn) = lam(m)lam(n), 10^4 random pairs)",
      all(lam[a * b] == lam[a] * lam[b] for a, b in rng.integers(1, 3000, (10000, 2))))
Sl = L2.sum()
Slp = lam[P + 2].sum()
print("   sum_{n<=X} lam(n)lam(n+2) = %d (%.6f X); sum_{p<=X} lam(p+2) = %d (%.5f pi(X))" % (Sl, Sl / X, Slp, Slp / piX))
check("C1 |sum lam(n)lam(n+2)|/X < 0.01 (record only; two-point Chowla is OPEN)", abs(Sl) / X < 0.01)
check("C2 |sum_p lam(p+2)|/pi(X) < 0.05 (record only; OPEN, parity barrier)", abs(Slp) / piX < 0.05)
lw = 1.0 / nn
lw[nn <= 10 ** 4] = 0.0  # log-average over 1e4 < n <= 1e7 (Tao's x/omega < n <= x shape)
for r in (4, 8):
    cls = nn % (1 << r)
    num = np.bincount(cls, weights=L2 * lw, minlength=1 << r)
    den = np.bincount(cls, weights=lw, minlength=1 << r)
    print("   r=%d: max_a |log-avg (1e4<n<=1e7) class mean of lam(n)lam(n+2)| = %.4f" % (r, np.max(np.abs(num / den))))

# ---------------- D. carry defects ----------------
print("== D. carry defects D_r(f), N = 2^23, shift 2 ==")
N = 1 << 23
nD = np.arange(N, dtype=np.int64)


def defect(wv, r):
    cls = nD & ((1 << r) - 1)
    plus = np.bincount(cls, weights=(wv > 0), minlength=1 << r)
    tot = np.bincount(cls, minlength=1 << r)
    return np.minimum(plus, tot - plus).sum() / N


def t_defect_exact(r, K):
    L = K - r
    Mm = 1 << L
    even = sum(1 << (L - j - 1) for j in range(0, L, 2)) + (1 if L % 2 == 0 else 0)
    return 2 * min(even, Mm - even) / (1 << K)


wt = tm(nD) * tm(nD + 2)
wl = lam[nD] * lam[nD + 2]
wl[0] = lam[2]  # n = 0 unused class value; harmless
wr = rs(nD) * rs(nD + 2)
wrand = rng.choice([-1, 1], N)
wper = np.array([1, 1, -1, 1, -1, -1, 1, -1])[nD % 8]  # 8-periodic control
rows = []
okt = okl = okr = okp = True
for r in range(4, 13):
    dt, dl, dr, dra, dp = defect(wt, r), defect(wl, r), defect(wr, r), defect(wrand, r), defect(wper, r)
    rows.append((r, dt, dl, dr, dra, dp))
    okt &= abs(dt - t_defect_exact(r, 23)) < 1e-15
    okl &= dl > 0.45
    okr &= dr <= 4.0 / (1 << r)
    okp &= dp == 0
print("   r   D_r(t)      2/(3*2^r)   D_r(lam)  D_r(RS)     D_r(random) D_r(periodic)")
for r, dt, dl, dr, dra, dp in rows:
    print("   %2d  %.3e  %.3e  %.4f    %.3e  %.4f      %.1f" % (r, dt, 2 / (3 * 2 ** r), dl, dr, dra, dp))
check("D1 D_r(t) equals the exact finite-N formula (r = 4..12)", okt)
check("D2 D_r(t) -> 2/(3*2^r): relative gap < 1e-3 at N = 2^23",
      all(abs(rw[1] * 3 * 2 ** rw[0] / 2 - 1) < 1e-3 for rw in rows))
check("D3 D_r(lam) > 0.45 for r = 4..12 (Prop B: log-density defect is 1/2)", okl,
      "min = %.4f" % min(rw[2] for rw in rows))
check("D4 D_r(RS) <= 4/2^r (RS has the carry property)", okr)
check("D5 periodic control: D_r = 0 for r >= 3", okp)
check("D6 [neg] D_r(lam) <= 2^{2-r} (lam would then look 'digital')", all(rw[2] <= 2.0 ** (2 - rw[0]) for rw in rows))
check("D7 [neg] wrong t constant: D_r(t) = 2^{-r} within 1e-3 relative",
      all(abs(rw[1] * 2 ** rw[0] - 1) < 1e-3 for rw in rows))

# literal MR Definition 1 (q = 2, kappa = 2): #{l < 2^lam_ : exists k1, k2 < 4 with mismatch}
lam_, kap = 20, 2
ell = np.arange(1 << lam_, dtype=np.int64)


def def1_bad(f, rho):
    R = (1 << (kap + rho)) - 1
    bad = np.zeros(len(ell), dtype=bool)
    for k1 in range(4):
        for k2 in range(4):
            a = (ell << kap) + k1
            b = a + k2
            bad |= (f(b) * f(a)) != (f(b & R) * f(a & R))
    return int(bad.sum())


flam = lambda v: lam[v]
okT, fracL = True, []
for rho in range(1, 11):
    bt = def1_bad(tm, rho)
    okT &= bt <= (1 << (lam_ - rho))
    fracL.append(def1_bad(flam, rho) / (1 << lam_))
check("D8 MR Def. 1 for t (kappa=2, lambda=20): bad l <= 2^{lambda-rho}, rho = 1..10", okT)
check("D9 MR Def. 1 for lam: bad fraction > 0.9 for rho = 1..10 (no decay in rho)", min(fracL) > 0.9,
      " ".join("%.3f" % f for f in fracL))
check("D10 [neg] MR Def. 1 for lam with constant 4: bad <= 4*2^{lambda-rho}", all(f <= 4 * 2.0 ** (-rho)
      for f, rho in zip(fracL, range(1, 11))))

# ---------------- E. Rudin-Shapiro ----------------
print("== E. Rudin-Shapiro shift-2 autocorrelation, N = 2^23 ==")
Srs = int(wr.sum())
print("   sum_{n<2^23} rs(n)rs(n+2) = %d (%.6f N)" % (Srs, Srs / N))
check("E1 |sum rs(n)rs(n+2)|/N < 0.01 (carry property + global two-point cancellation coexist)", abs(Srs) / N < 0.01)
cls = nD & 15
cm = np.bincount(cls, weights=wr, minlength=16) / np.bincount(cls, minlength=16)
check("E2 RS class means of rs(n)rs(n+2) mod 16 are far from 0 (max |mean| > 0.9)", np.max(np.abs(cm)) > 0.9,
      " ".join("%+.2f" % v for v in cm))
check("E3 [neg] Thue-Morse also has global cancellation: |sum t(n)t(n+2)|/N < 0.01", abs(wt.sum()) / N < 0.01)

print("Summary: %d PASS, %d FAIL (expected FAIL: the %d [neg] controls A5 A6 B4 B8 D6 D7 D10 E3)" % (npass, nfail, 8))
print("runtime %.1f s" % (time.time() - T0))
