#!/usr/bin/env python3
"""Route card R (2026-12-06): rough twin pairs and the Kloosterman-fraction level.

Run: /usr/bin/python3 -I code/parity/rough_twins_check.py > code/parity/rough_twins_check.out
Tolerances are fixed in the code BEFORE the first run and were not re-tuned.
Parts:
  A  DHR sieve constants (alpha_kappa, beta_kappa) by shooting on the system of
     Kao arXiv:1606.03505v1 Thm 2 (= Diamond-Halberstam Thm 6.1), kappa = 1, 2.
  B  derived exponents: 1/beta_2, vector-sieve thresholds, the DFI/BC level region.
  C  the Kloosterman-fraction identity nu/d = {-2 inv(d1 mod d2)/d2} (exact rationals).
  D  trivial-root defect beyond x: n(n+2) versus n^2+1 at prime moduli; balanced boxes.
  E  counts of n <= 1e7 with n, n+2 both n^c-rough; Omega patterns; sieve bounds.
"""
import math, random, sys, time
from fractions import Fraction
import numpy as np


def fsolve(fun, x0, xtol=1e-10, maxit=60):
    """2-D Newton with forward-difference Jacobian (scipy is not available)."""
    x = np.array(x0, dtype=float)
    for _ in range(maxit):
        r = np.array(fun(x)); hstep = 1e-6
        J = np.zeros((2, 2))
        for k in range(2):
            e = np.zeros(2); e[k] = hstep
            J[:, k] = (np.array(fun(x + e)) - r) / hstep
        try:
            dx = np.linalg.solve(J, -r)
        except np.linalg.LinAlgError:
            break
        lam = 1.0
        while lam > 1e-3 and np.linalg.norm(fun(x + lam * dx)) > np.linalg.norm(r):
            lam /= 2
        x = x + lam * dx
        if np.linalg.norm(lam * dx) < xtol:
            break
    return x

T0 = time.time()
NPASS = NFAIL = 0
EG = math.exp(0.5772156649015329)


def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(("PASS" if ok else "FAIL") + "  " + name + ("  [" + info + "]" if info else ""))


# ---------------------------------------------------------------- A: DHR constants
H = 1e-3
SMAX = 30.0
M1 = int(round(1 / H))
GRID = np.arange(0, int(SMAX / H) + 1) * H


def sigma_kappa(kappa):
    """Ankeny-Onishi sigma: s^-k sigma = (2e^g)^-k / Gamma(k+1) on (0,2];
    d/ds (s^-k sigma) = -k s^-k-1 sigma(s-2) for s > 2 (Kao (11)-(12))."""
    s = GRID
    sig = np.zeros_like(s)
    c0 = (2 * EG) ** (-kappa) / math.gamma(kappa + 1)
    m2 = 2 * M1
    sig[: m2 + 1] = c0 * s[: m2 + 1] ** kappa
    g = c0  # value of s^-k sigma at s = 2
    for i in range(m2 + 1, len(s)):
        a = -kappa * s[i - 1] ** (-kappa - 1) * sig[i - 1 - m2]
        b = -kappa * s[i] ** (-kappa - 1) * sig[i - m2]
        g += 0.5 * H * (a + b)
        sig[i] = g * s[i] ** kappa
    return sig


def dhr_solve(kappa, alpha, beta, sig):
    """F = 1/sigma on (0, alpha], f = 0 on (0, beta]; (s^k F)' = k s^(k-1) f(s-1)
    for s > alpha; (s^k f)' = k s^(k-1) F(s-1) for s > beta (Kao (13)-(16))."""
    s = GRID
    F = np.where(s > 0, 1.0 / np.maximum(sig, 1e-300), np.inf)
    f = np.zeros_like(s)
    ia = int(math.floor(alpha / H))
    ib = int(math.floor(beta / H))
    # values at the exact break points by linear interpolation
    def interp(arr, t):
        j = int(math.floor(t / H)); w = t / H - j
        return (1 - w) * arr[j] + w * arr[j + 1]
    Fa = interp(F, alpha)  # = 1/sigma(alpha)
    accF = alpha ** kappa * Fa
    accf = 0.0
    lastF = (alpha, kappa * alpha ** (kappa - 1) * interp(f, alpha - 1))
    lastf = (beta, kappa * beta ** (kappa - 1) * interp(F, beta - 1))
    for i in range(1, len(s)):
        si = s[i]
        if i > ib:
            val = kappa * si ** (kappa - 1) * F[i - M1]
            accf += 0.5 * (si - lastf[0]) * (val + lastf[1])
            lastf = (si, val)
            f[i] = accf / si ** kappa
        if i > ia:
            val = kappa * si ** (kappa - 1) * f[i - M1]
            accF += 0.5 * (si - lastF[0]) * (val + lastF[1])
            lastF = (si, val)
            F[i] = accF / si ** kappa
    return F, f


def dhr_constants(kappa, guess):
    sig = sigma_kappa(kappa)
    def res(v):
        F, f = dhr_solve(kappa, v[0], v[1], sig)
        return [F[-1] - 1.0, f[-1] - 1.0]
    sol = fsolve(res, guess, xtol=1e-10)
    F, f = dhr_solve(kappa, sol[0], sol[1], sig)
    return sol, F, f, sig

print("== A: DHR sifting limits by shooting (grid h = 1e-3, s <= 30)")
(a2, b2), F2, f2, sig2 = dhr_constants(2, [5.3, 4.3])
print(f"kappa=2: alpha_2 = {a2:.5f}, beta_2 = {b2:.5f}; sigma_2(30) = {sig2[-1]:.8f}")
check("sigma_2(30) = 1 within 1e-6 (Ankeny-Onishi normalisation)", abs(sig2[-1] - 1) < 1e-6)
check("beta_2 = 4.2664 within 2e-3 (Kao 1606.03505v1 p. 7)", abs(b2 - 4.2664) < 2e-3, f"{b2:.5f}")
check("alpha_2 = 5.3577 within 2e-3 (Kao p. 7)", abs(a2 - 5.3577) < 2e-3, f"{a2:.5f}")
# Kao's closed form (p. 7) on (2,4]: F_2(s) = 4e^{2g}/(2(s-1)^2 - s^2 log(s/2)); check at s = 3
s3 = 3.0
F2_closed = 4 * EG ** 2 / (2 * (s3 - 1) ** 2 - s3 ** 2 * math.log(s3 / 2))
i3 = int(round(s3 / H))
check("F_2(3) = 1/sigma_2(3) agrees with Kao's closed form within 1e-4", abs(F2[i3] - F2_closed) < 1e-4,
      f"{F2[i3]:.6f} vs {F2_closed:.6f}")
(a1, b1), F1, f1, _ = dhr_constants(1, [2.1, 1.9])
print(f"kappa=1: alpha_1 = {a1:.5f}, beta_1 = {b1:.5f}")
check("kappa = 1 gives alpha_1 = beta_1 = 2 within 5e-3 (Kao p. 6)", abs(a1 - 2) < 5e-3 and abs(b1 - 2) < 5e-3)
i35 = int(round(3.5 / H))
f1_35 = 2 * EG * math.log(2.5) / 3.5
check("f_1(3.5) = 2e^g log(2.5)/3.5 within 1e-3 (Kao p. 6)", abs(f1[i35] - f1_35) < 1e-3, f"{f1[i35]:.5f}")
# negative control: the kappa = 2 system shot with the kappa = 1 sigma must NOT give 4.2664
sig1 = sigma_kappa(1)
def res_bad(v):
    F, f = dhr_solve(2, v[0], v[1], sig1)
    return [F[-1] - 1.0, f[-1] - 1.0]
bad = fsolve(res_bad, [5.3, 4.3], xtol=1e-10)
check("NEG: wrong sigma (kappa=1) in the kappa=2 system does not give beta_2 = 4.2664",
      not abs(bad[1] - 4.2664) < 2e-3, f"got {bad[1]:.4f}")

def lin_f(s):
    return float(np.interp(s, GRID, f1))
def lin_F(s):
    return float(np.interp(s, GRID, np.minimum(F1, 1e6)))
def dhr2_f(s):
    return float(np.interp(s, GRID, f2))
def dhr2_F(s):
    return float(np.interp(s, GRID, np.minimum(F2, 1e6)))

# ---------------------------------------------------------------- B: exponents
print("\n== B: exponents")
c_dhr = 1 / b2
print(f"c_DHR(level x) = 1/beta_2 = {c_dhr:.5f}")
check("1/beta_2 in [0.2343, 0.2345]", 0.2343 <= c_dhr <= 0.2345)
s0 = 1 + math.sqrt(math.e)
check("symmetric vector sieve threshold: 2 f_1(s) = F_1(s) at s0 = 1 + sqrt(e) (|diff| < 1e-3)",
      abs(2 * lin_f(s0) - lin_F(s0)) < 1e-3, f"s0 = {s0:.5f}")
for name, th in [("trivial level x", 1.0), ("DFI Thm 2 balanced, 96/95", 96 / 95), ("BC Thm 1 balanced, 40/39", 40 / 39)]:
    print(f"symmetric product vector sieve, {name}: c < {th / (2 * s0):.5f}")
# DFI Theorem 1 region (a = exponent of d1-range, b = of d2-range):
#   trivial: a + b <= 1 ; DFI Thm 1: max + a + b <= 2 and 2 min + a + b <= 2 ;
#   BC Thm 1 (A = 1 worst): (17/20)(a+b) + max/4 <= 1 and (7/8)(a+b) + max/8 <= 1 ;
#   DFI Thm 2: (7/8)(a+b) + (11/48) max <= 1.
def in_R(a, b, eps=0.0):
    mx, mn, t = max(a, b), min(a, b), a + b
    if t <= 1 - eps:
        return True
    if mx + t <= 2 - eps and 2 * mn + t <= 2 - eps and mx <= 1:
        return True
    if 17 / 20 * t + mx / 4 <= 1 - eps and 7 / 8 * t + mx / 8 <= 1 - eps:
        return True
    if 7 / 8 * t + 11 / 48 * mx <= 1 - eps:
        return True
    return False
best = (0, None)
for a in np.arange(0.0, 1.0001, 0.0025):
    for b in np.arange(a, 1.0001, 0.0025):
        if in_R(a, b) and a + b > best[0]:
            best = (a + b, (a, b))
print(f"max level exponent in R: {best[0]:.4f} at (a,b) = {best[1]}")
check("max of a+b over R is 6/5 at (2/5, 4/5) within 5e-3", abs(best[0] - 1.2) < 5e-3
      and abs(best[1][0] - 0.4) < 5e-3)
check("NEG: the box (1, x^{1.2}) (d1 = 1, d2 beyond x) is NOT in R", not in_R(0.0, 1.2))
check("balanced points of R stop at a+b = 40/39 within 5e-3",
      abs(max(2 * a for a in np.arange(0.4, 0.6, 1e-4) if in_R(a, a)) - 40 / 39) < 5e-3)
# asymmetric product vector sieve: maximise c with V = f F + F f - F F > 0, box in R
def V(s1, s2):
    return lin_f(s1) * lin_F(s2) + lin_F(s1) * lin_f(s2) - lin_F(s1) * lin_F(s2)
bestc = (0, None)
for a in np.arange(0.05, 1.0, 0.005):
    for b in np.arange(a, 1.0, 0.005):
        if not in_R(a, b):
            continue
        lo, hi = 0.01, 0.5
        if V(a / lo, b / lo) <= 0:
            continue
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if V(a / mid, b / mid) > 0:
                lo = mid
            else:
                hi = mid
        if lo > bestc[0]:
            bestc = (lo, (round(a, 3), round(b, 3)))
print(f"best product (linear x linear) vector sieve with box in R: c = {bestc[0]:.5f} at (a,b) = {bestc[1]}")
check("vector-sieve optimum over R stays below 1/beta_2", bestc[0] < c_dhr, f"{bestc[0]:.4f} < {c_dhr:.4f}")
for g in [1 / 95, 1 / 39, 1 / 5]:
    print(f"hypothetical DHR at level x^(1+{g:.4f}) (NOT available, see card): c = {(1 + g) / b2:.5f}")

# ---------------------------------------------------------------- C: Kloosterman fraction identity
print("\n== C: Kloosterman-fraction identity for the roots of n(n+2) mod d1 d2")
random.seed(20261206)
def rand_sqfree_odd(lo, hi):
    while True:
        m = random.randrange(lo, hi) | 1
        if all(m % (p * p) for p in range(3, int(math.isqrt(m)) + 1, 2)):
            return m
ok = True; okneg = 0; trials = 0
while trials < 2000:
    d1 = rand_sqfree_odd(3, 10 ** 6); d2 = rand_sqfree_odd(3, 10 ** 6)
    if math.gcd(d1, d2) != 1:
        continue
    trials += 1
    d = d1 * d2
    nu = (d1 * ((-2 * pow(d1, -1, d2)) % d2)) % d   # CRT root
    ok &= (nu % d1 == 0) and ((nu + 2) % d2 == 0)
    lhs = Fraction(nu, d)
    rhs = Fraction((-2 * pow(d1, -1, d2)) % d2, d2)
    ok &= (lhs == rhs)
    rhs_bad = Fraction((2 * pow(d1, -1, d2)) % d2, d2)   # sign error
    okneg += (lhs == rhs_bad)
check("2000 random coprime odd squarefree (d1,d2) <= 1e6: nu/d == {-2 inv(d1)/d2} EXACTLY (no O(1/d) error)", ok)
check("NEG: the sign-flipped fraction {+2 inv(d1)/d2} never matches", okneg == 0, f"{okneg} matches")
# the two trivial splittings of a prime d = p: roots 0 and p-2
p = 1000003
check("prime modulus: the roots of n(n+2) mod p are exactly {0, p-2}",
      sorted(v for v in [0, p - 2] if (v * (v + 2)) % p == 0) == [0, p - 2])

# ---------------------------------------------------------------- D: beyond x
print("\n== D: the trivial-root defect beyond level x")
X = 10 ** 5
sieve = np.ones(2 * X + 3, dtype=bool); sieve[:2] = False
for q in range(2, int((2 * X + 3) ** 0.5) + 1):
    if sieve[q]:
        sieve[q * q::q] = False
P = [int(q) for q in np.nonzero(sieve)[0] if X + 2 < q <= 2 * X]
cnt_red = sum(sum(1 for v in (0, q - 2) if 1 <= (v if v else q) <= X) for q in P)
main_red = sum(2 * X / q for q in P)
print(f"n(n+2), primes p in (x+2, 2x], x = 1e5: count = {cnt_red}, main term = {main_red:.1f}")
check("n(n+2): count at prime moduli p > x+2 is exactly 0 (sum r_p = -2x sum 1/p)", cnt_red == 0)
def sqrt_m1(q):
    # a square root of -1 mod q (q = 1 mod 4) via a quadratic non-residue
    for g in range(2, q):
        if pow(g, (q - 1) // 2, q) == q - 1:
            return pow(g, (q - 1) // 4, q)
cnt_irr = 0; main_irr = 0.0
for q in P:
    if q % 4 == 1:
        r = sqrt_m1(q)
        cnt_irr += (r <= X) + (q - r <= X)
        main_irr += 2 * X / q
ratio = cnt_irr / main_irr
print(f"n^2+1, same primes: count = {cnt_irr}, main term = {main_irr:.1f}, ratio = {ratio:.4f}")
check("n^2+1: roots at prime moduli in (x, 2x] equidistributed: |ratio - 1| <= 0.05", abs(ratio - 1) <= 0.05)
# balanced box beyond x: d1, d2 in (1000, 2000], x = 1e6, unweighted
X2 = 10 ** 6
tot_cnt = 0; tot_main = 0.0; npairs = 0
for d1 in range(1001, 2000, 2):
    for d2 in range(1001, 2000, 2):
        if math.gcd(d1, d2) != 1:
            continue
        d = d1 * d2
        nu = (d1 * ((-2 * pow(d1, -1, d2)) % d2)) % d
        if nu == 0:
            nu = d
        tot_cnt += (X2 - nu) // d + 1 if nu <= X2 else 0
        tot_main += X2 / d
        npairs += 1
print(f"balanced box d1,d2 in (1e3,2e3], x = 1e6 (d up to 4e6 > x): pairs = {npairs}, count = {tot_cnt}, main = {tot_main:.1f}, ratio = {tot_cnt / tot_main:.4f}")
check("balanced box beyond x: |count/main - 1| <= 0.02", abs(tot_cnt / tot_main - 1) <= 0.02)
# negative control: unbalanced box d1 in [3, 9], d2 in (x+2, 2x] gives count 0
cnt_u = 0; main_u = 0.0
for d1 in (3, 5, 7, 9):
    for d2 in range(X2 + 3, 2 * X2, 2 * 9973):
        if math.gcd(d1, d2) != 1:
            continue
        d = d1 * d2
        nu = (d1 * ((-2 * pow(d1, -1, d2)) % d2)) % d
        cnt_u += (X2 - nu) // d + 1 if 1 <= nu <= X2 else 0
        main_u += X2 / d
check("NEG: unbalanced box (d1 <= 9, d2 > x+2) has count 0 although main term > 0", cnt_u == 0 and main_u > 0,
      f"main = {main_u:.3f}")

# ---------------------------------------------------------------- E: counts to 1e7
print("\n== E: n <= 1e7 with n and n+2 both n^c-rough")
N = 10 ** 7
spf = np.zeros(N + 3, dtype=np.int32)
for q in range(2, int(math.isqrt(N + 2)) + 1):
    if spf[q] == 0:
        blk = spf[q * q::q]
        blk[blk == 0] = q
        spf[q * q::q] = blk
idx = np.arange(N + 3, dtype=np.int64)
spf = np.where(spf == 0, idx, spf).astype(np.int64)
n = np.arange(3, N + 1, 2, dtype=np.int64)
p0 = spf[n]; p2 = spf[n + 2]
logn = np.log(n.astype(float))
C2 = 0.6601618158468696
def omega_buchstab(u):
    # Buchstab omega on [1, 6] by integrating (u w(u))' = w(u-1)
    hh = 1e-4
    us = np.arange(1.0, 6.0 + hh, hh)
    w = np.zeros_like(us)
    m = int(round(1 / hh))
    w[: m + 1] = 1 / us[: m + 1]          # omega(u) = 1/u on [1, 2]
    acc = us[m] * w[m]                       # u omega(u) = 1 at u = 2
    for i in range(m + 1, len(us)):
        acc += 0.5 * hh * (w[i - m] + w[i - 1 - m])
        w[i] = acc / us[i]
    return float(np.interp(u, us, w))
check("Buchstab omega(2.5) = (1+log 1.5)/2.5 within 1e-4", abs(omega_buchstab(2.5) - (1 + math.log(1.5)) / 2.5) < 1e-4)
print(" c     count(n^c-rough pairs)   heuristic 2C2*sum (u w(u))^2/log^2 n   ratio")
for c in [0.25, 0.3, 0.35, 0.4, 0.45]:
    thr = n.astype(float) ** c
    good = (p0 >= thr) & (p2 >= thr)
    cnt = int(good.sum())
    u = 1 / c
    # first run summed 1/log^2 n over ODD n only (factor-2 bug, 5 FAILs); the heuristic
    # 2C2 (u w(u))^2 / log^2 n is a density over ALL n, so the odd-n sum is doubled here.
    pred = 2 * C2 * (u * omega_buchstab(u)) ** 2 * 2 * float(np.sum(1 / logn ** 2))
    print(f" {c:.2f}  {cnt:10d}   {pred:14.1f}   {cnt / pred:.4f}")
    check(f"c = {c}: count/heuristic in [0.75, 1.33]", 0.75 <= cnt / pred <= 1.33)
# Omega patterns at c = 0.4 (all four sign patterns present), control c = 1/2 strict
thr = n.astype(float) ** 0.4
good = (p0 >= thr) & (p2 >= thr)
om0 = np.where(p0[good] == n[good], 1, 2); om2 = np.where(p2[good] == n[good] + 2, 1, 2)
pats = {(i, j): int(((om0 == i) & (om2 == j)).sum()) for i in (1, 2) for j in (1, 2)}
print(f"c = 0.4: (Omega(n), Omega(n+2)) counts {pats}")
check("c = 0.4: all four Liouville sign patterns occur (target meets lambda(n)lambda(n+2) = +1 and -1)",
      all(v > 0 for v in pats.values()))
good5 = (p0.astype(float) > np.sqrt(n.astype(float))) & (p2.astype(float) > np.sqrt(n.astype(float)))
om0 = np.where(p0[good5] == n[good5], 1, 2); om2 = np.where(p2[good5] == n[good5] + 2, 1, 2)
check("NEG/endpoint: c = 1/2 (strict) leaves only the (prime, prime) pattern",
      int((om0 == 2).sum() + (om2 == 2).sum()) == 0)
ex = n[good5][(om0 == 2) | (om2 == 2)]
print(f"   exceptions at c = 1/2 (threshold n^(1/2), not (n+2)^(1/2)): {len(ex)}; first: {ex[:6].tolist()}; "
      f"all have n+2 = q^2: {bool(np.all(np.isin(ex + 2, (np.arange(2, 3200) ** 2))))}")
# fixed-z sieve ratio S(x, x^c)/(x V(z)) against DHR f_2(s) <= . <= F_2(s), level D = x (s = 1/c)
x = N
print(" c     S(x,x^c)/(x V)   f_2(1/c)   F_2(1/c)")
for c in [0.15, 0.2, 0.3, 0.4]:
    z = x ** c
    S = int(((p0 >= z) & (p2 >= z)).sum())
    V2 = 0.5
    for q in range(3, int(z) + 1):
        if sieve[q] and q < z:
            V2 *= 1 - 2 / q
    # (the factor 1/2 is the local factor at 2: omega(2) = 1)
    ratio = S / (x * V2)
    s = 1 / c
    print(f" {c:.2f}  {ratio:.4f}   {dhr2_f(s):.4f}   {dhr2_F(s):.4f}")
    check(f"c = {c}: f_2(s) - 0.05 <= S/(xV) <= F_2(s) + 0.05 (DHR at level x, s = 1/c)",
          dhr2_f(s) - 0.05 <= ratio <= dhr2_F(s) + 0.05)

print(f"\nSUMMARY: {NPASS} PASS, {NFAIL} FAIL; run time {time.time() - T0:.1f} s")
