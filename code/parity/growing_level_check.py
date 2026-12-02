#!/usr/bin/env python3
"""Numerical checks for notes/parity-attempts/2026-12-02-growing-level.md (route card H).

Run: /usr/bin/python3 -I code/parity/growing_level_check.py > code/parity/growing_level_check.out
     (python3.13 -I also works).  Needs numpy; nothing else outside the standard library.
Nothing here proves an asymptotic.  Labels in the card: exact identities are "Computed (exact)",
everything else is "Computed" (illustration at finite x, with controls).

Notation.  Lambda_R(n) = sum_{d | n, d <= R} mu(d) log(R/d)   (Goldston-Yildirim (1.1), arXiv:math/0111212)
           E_R = Lambda - Lambda_R
           G_R(f) = sum_{d <= R, f | d} mu(d) log(R/d) / d
           T_R(0) = sum_f phi(f) G_R(f)^2      = sum_{d,e<=R} mu mu log log / [d,e]  (main term of sum Lambda_R^2 / x)
           T_R(2) = sum_{f sqfree} k(f) G_R(f)^2, k(f) = mu(f) (f odd), -mu(f) (f even)
                  = sum_{d,e<=R, (d,e)|2} mu mu log log / [d,e]   (main term of sum Lambda_R(n)Lambda_R(n+2) / x)
Sections
  A  exact structure: Lambda_R on R-rough n; E_R(p) = log(p/R); the four-term decomposition (exact rationals);
     Selberg-type parity fake with IDENTICAL level-R divisor data and no twins (exact rationals); negative control.
  B  correlations at x = 10^6, 10^7: pure sum vs T_R(2) and 2C_2; mixed sums; sum Lambda_R^2 vs T_R(0) and log R;
     ||E_R||^2 vs log(x/R) - 1 + c_R; sum E_R E_R(+2) vs sum Lambda Lambda(+2) - 2C_2 x; Cauchy-Schwarz ratio.
  C  smooth additive twists at a/q on (X, 2X), X = 10^6: Lambda_R reproduces the major-arc mean and is rigid while
     qR << X; E_R inherits Lambda's variance (non-rigid); leakage once qR >~ X; growth exponent; random control.
"""
import math, time, random
from fractions import Fraction
import numpy as np

T0 = time.time()
C2 = 0.66016181584686957  # twin prime constant
NPASS = 0
NFAIL = 0


def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""), flush=True)


# ------------------------------------------------------------------ sieves
def primes_bool(N):
    s = np.ones(N + 1, dtype=bool)
    s[:2] = False
    for p in range(2, int(N ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    return s


def von_mangoldt(N, isp):
    L = np.zeros(N + 1)
    ps = np.nonzero(isp)[0]
    L[ps] = np.log(ps)
    for p in ps[ps <= int(N ** 0.5) + 1]:
        q = int(p) * int(p)
        while q <= N:
            L[q] = math.log(p)
            q *= int(p)
    return L


def mobius(M):
    mu = np.ones(M + 1, dtype=np.int64)
    mu[0] = 0
    isp = primes_bool(M)
    for p in np.nonzero(isp)[0]:
        p = int(p)
        mu[p::p] *= -1
        mu[p * p::p * p] = 0
    return mu


def euler_phi(M):
    ph = np.arange(M + 1, dtype=np.float64)
    isp = primes_bool(M)
    for p in np.nonzero(isp)[0]:
        p = int(p)
        ph[p::p] *= (1.0 - 1.0 / p)
    return np.rint(ph)


def lambda_R(N, R, mu):
    """array LR[0..N], LR[n] = sum_{d|n, d<=R} mu(d) log(R/d)."""
    LR = np.zeros(N + 1)
    for d in range(1, int(R) + 1):
        m = mu[d]
        if m:
            LR[d::d] += m * math.log(R / d)
    LR[0] = 0.0
    return LR


def G_array(R, mu):
    """G[f] = sum_{d<=R, f|d} mu(d) log(R/d)/d for f <= R."""
    Ri = int(R)
    d = np.arange(1, Ri + 1)
    h = np.zeros(Ri + 1)
    h[1:] = mu[1:Ri + 1] * np.log(R / d) / d
    G = np.zeros(Ri + 1)
    for f in range(1, Ri + 1):
        G[f] = h[f::f].sum()
    return G


def T_values(R, mu, phi):
    Ri = int(R)
    G = G_array(R, mu)
    f = np.arange(Ri + 1)
    T0_ = float((phi[1:Ri + 1] * G[1:] ** 2).sum())
    k = np.where(f % 2 == 1, mu[:Ri + 1], -mu[:Ri + 1]).astype(np.float64)
    T2_ = float((k[1:] * G[1:] ** 2).sum())
    return T0_, T2_, G


# ================================================================== A  exact structure
print("== A  exact structure ==")
XA = 30000
RA = 30000 ** 0.4  # ~ 61.8
RAi = int(RA)
NA = XA + 4
isp_list = [False] * (NA + 1)
spf = list(range(NA + 1))
for p in range(2, NA + 1):
    if spf[p] == p:
        isp_list[p] = True
        for m in range(p * p, NA + 1, p):
            if spf[m] == m:
                spf[m] = p
mu_l = [0] * (NA + 1)
mu_l[1] = 1
for n in range(2, NA + 1):
    p = spf[n]
    m = n // p
    mu_l[n] = 0 if m % p == 0 else -mu_l[m]
divs = [[] for _ in range(NA + 1)]
for d in range(1, RAi + 1):
    if mu_l[d]:
        for m in range(d, NA + 1, d):
            divs[m].append(d)
# A1: symbolic Lambda_R(n) = c(n) log R - log Q(n), c integer, Q rational (exact)
ok_rough, ok_small = True, True
nrough = 0
for n in range(1, NA + 1):
    c = sum(mu_l[d] for d in divs[n])
    Q = Fraction(1)
    for d in divs[n]:
        Q *= Fraction(d) ** mu_l[d]
    rough = (n == 1) or spf[n] > RA
    if rough:
        nrough += 1
        if not (c == 1 and Q == 1):
            ok_rough = False
    if 2 <= n <= RA:                     # n <= R: all divisors are <= R, so Lambda_R(n) = Lambda(n) exactly
        m_, p_ = n, spf[n]
        while m_ % p_ == 0:
            m_ //= p_
        want = Fraction(1, p_) if m_ == 1 else Fraction(1)
        if not (c == 0 and Q == want):
            ok_small = False
check("A1 Lambda_R(n) = log R exactly (c=1, Q=1) for every R-rough n <= %d (R = x^0.4 = %.1f; %d such n)" % (NA, RA, nrough), ok_rough)
check("A1 Lambda_R(n) = Lambda(n) exactly for 2 <= n <= R (c=0, Q=1/p if n=p^k, else Q=1); in particular Lambda_R = Lambda on [2, x] once R >= x", ok_small)
print("   consequence: E_R(p) = log(p/R) for primes p > R, E_R(n) = -Lambda_R(n) for n not a prime power")

# A2: four-term decomposition, exact on the rational numbers Fraction(float(.))
LamF = [Fraction(0)] * (NA + 1)
for n in range(2, NA + 1):
    p = spf[n]
    m = n
    while m % p == 0:
        m //= p
    if m == 1:
        LamF[n] = Fraction(math.log(p))
LRF = [Fraction(0)] * (NA + 1)
for n in range(1, NA + 1):
    LRF[n] = sum((Fraction(mu_l[d]) * Fraction(math.log(RA / d)) for d in divs[n]), Fraction(0))
EF = [LamF[n] - LRF[n] for n in range(NA + 1)]
xa = 20000
lhs = sum(LamF[n] * LamF[n + 2] for n in range(1, xa + 1))
rr = sum(LRF[n] * LRF[n + 2] for n in range(1, xa + 1))
re = sum(LRF[n] * EF[n + 2] for n in range(1, xa + 1))
er = sum(EF[n] * LRF[n + 2] for n in range(1, xa + 1))
ee = sum(EF[n] * EF[n + 2] for n in range(1, xa + 1))
check("A2 sum LL(+2) = sum L_R L_R(+2) + sum L_R E_R(+2) + sum E_R L_R(+2) + sum E_R E_R(+2) (exact rationals, x=%d)" % xa,
      lhs == rr + re + er + ee,
      "terms/x: %.4f = %.4f + %.4f + %.4f + %.4f" % tuple(float(t) / xa for t in (lhs, rr, re, er, ee)))
# exact support split of sum E E(+2): twins above R, prime-composite, composite-composite
tw = sum(EF[n] * EF[n + 2] for n in range(1, xa + 1) if isp_list[n] and isp_list[n + 2] and n > RA)
rest = ee - tw
FlogR = Fraction(math.log(RA))
okp = all(EF[p] == Fraction(math.log(p)) - FlogR for p in range(RAi + 1, xa + 3) if isp_list[p])
tw2 = sum((Fraction(math.log(p)) - FlogR) * (Fraction(math.log(p + 2)) - FlogR)
          for p in range(RAi + 1, xa + 1) if isp_list[p] and isp_list[p + 2])
check("A2 E_R(p) = log p - log R for every prime R < p <= x+2, so the twin part of sum E_R E_R(+2) is "
      "sum_{p,p+2 prime > R} log(p/R) log((p+2)/R) (exact rationals)", okp and tw == tw2,
      "twin part/x = %.4f, remaining part/x = %.4f (sum = %.4f)" % (float(tw) / xa, float(rest) / xa, float(ee) / xa))

# A3: Selberg-type parity fake with identical level-R divisor data (exact)
print("-- A3 parity fake: sieve sequence a_n = 1_P(n+2), n <= x; fake g kills n prime > R, keeps all A_d, d <= R --")
XF = 10 ** 6
RF = XF ** 0.4  # 251.19; R^3 > x so R-rough composites <= x are p1 p2 (Omega = 2, liouville = +1)
isp = primes_bool(XF + 3)
spf_np = np.arange(XF + 4)
for p in range(2, int((XF + 3) ** 0.5) + 1):
    if spf_np[p] == p:
        blk = spf_np[p * p::p]
        mask = blk == np.arange(p * p, XF + 4, p)
        blk[mask] = p
        spf_np[p * p::p] = blk
n_ = np.arange(XF + 4)
a = np.zeros(XF + 1, dtype=np.int64)
a[1:] = isp[3:XF + 3].astype(np.int64)        # a_n = 1_P(n+2)
rough = np.zeros(XF + 1, dtype=bool)
rough[2:] = spf_np[2:XF + 1] > RF
Sp = rough & isp[:XF + 1]
Sc = rough & ~isp[:XF + 1]
# Omega = 2 for every R-rough composite (exact check)
idx = np.nonzero(Sc)[0]
cof = idx // spf_np[idx]
check("A3 every R-rough composite n <= x is p1*p2 with p1,p2 > R (liouville(n) = +1)", bool(np.all(isp[cof]) and np.all(cof > RF)),
      "count = %d" % len(idx))
num = int(a[rough].sum())
den = int(a[Sc].sum())
c = Fraction(num, den)
off = ~rough
ok = True
for d in range(1, int(RF) + 1):
    Ad_a = int(a[d::d].sum())
    Ad_g = Fraction(int(a[d::d][off[d::d]].sum())) + c * int(a[d::d][Sc[d::d]].sum())
    if Ad_a != Ad_g:
        ok = False
        break
check("A3 A_d(g) = A_d(a) exactly for every d <= R = %.1f (c = %d/%d)" % (RF, num, den), ok)
twins_a = int((a * isp[:XF + 1]).sum())
twins_g = Fraction(int((a * isp[:XF + 1])[off].sum())) + c * int((a * isp[:XF + 1])[Sc].sum())
check("A3 sum_n g(n) 1_P(n) counts only twins with n <= R (fake has no twins above R)",
      twins_g == int((a * isp[:XF + 1])[:int(RF) + 1].sum()) and twins_a > 100 * twins_g,
      "twins a: %d, fake: %s" % (twins_a, twins_g))
mu_big = mobius(200000)
LRf = lambda_R(XF, RF, mu_big)
ga = a.astype(np.float64).copy()
ga[rough] = 0.0
ga[Sc] = float(c) * a[Sc]
sa = float((a * LRf).sum())
sg = float((ga * LRf).sum())
check("A3 sum a_n Lambda_R(n) = sum g(n) Lambda_R(n) (linear in the level-R data; float)", abs(sa - sg) < 1e-6 * abs(sa),
      "a: %.6e, g: %.6e" % (sa, sg))
# the same construction with von Mangoldt weights aL_n = Lambda(n+2) (float)
LamF1 = von_mangoldt(XF + 3, isp)
aL = LamF1[3:XF + 3].copy()
aL = np.concatenate(([0.0], aL))
cL = aL[rough].sum() / aL[Sc].sum()
gL = aL.copy()
gL[rough] = 0.0
gL[Sc] = cL * aL[Sc]
maxdiff = max(abs(aL[d::d].sum() - gL[d::d].sum()) for d in range(1, int(RF) + 1))
check("A3 Lambda-weighted fake gL: A_d(gL) = A_d(aL) for d <= R to rounding (|diff| < 1e-6 x)", maxdiff < 1e-6 * XF, "max |diff| = %.2e" % maxdiff)
s_true = float((aL * LamF1[:XF + 1]).sum())
s_fake = float((gL * LamF1[:XF + 1]).sum())
sR_true = float((aL * LRf).sum())
sR_fake = float((gL * LRf).sum())
print("   sum Lambda(n+2)Lambda_R(n)/x = %.4f, fake: %.4f  |  sum Lambda(n+2)Lambda(n)/x = %.4f, fake: %.6f  (2C2 = %.4f)"
      % (sR_true / XF, sR_fake / XF, s_true / XF, s_fake / XF, 2 * C2))
check("A3 approximant cross term identical for true and fake, twin sums differ by > 1.0 x",
      abs(sR_true - sR_fake) < 1e-6 * XF and s_true - s_fake > 1.0 * XF)
# negative control: move the R-rough prime mass to even n instead: A_2 changes
g2_even_extra = int(a[Sp].sum())
check("A3 negative control: fake that moves the same mass onto even n changes A_2 (detected)",
      Fraction(int(a[2::2].sum()) + g2_even_extra) != int(a[2::2].sum()))
print("A time %.1fs" % (time.time() - T0))

# ================================================================== B  correlations
print("\n== B  correlations ==")
mu = mobius(1_100_000)
phi = euler_phi(70000)
for x in (10 ** 6, 10 ** 7):
    N = x + 3
    isp = primes_bool(N)
    Lam = von_mangoldt(N, isp)
    LL2 = float((Lam[1:x + 1] * Lam[3:x + 3]).sum())
    LL0 = float((Lam[1:x + 1] ** 2).sum())
    print("x = %.0e: sum Lambda(n)Lambda(n+2)/x = %.4f (2C2 = %.4f); sum Lambda^2/x - log x = %.4f"
          % (x, LL2 / x, 2 * C2, LL0 / x - math.log(x)))
    thetas = (0.2, 0.3, 0.4, 0.5, 0.6) if x == 10 ** 7 else (0.2, 0.3, 0.4, 0.5, 0.6, 0.8)
    for th in thetas:
        R = x ** th
        LR = lambda_R(N, R, mu)
        E = Lam - LR
        rr2 = float((LR[1:x + 1] * LR[3:x + 3]).sum()) / x
        rl = float((LR[1:x + 1] * Lam[3:x + 3]).sum()) / x   # Lambda_R(n) Lambda(n+2)
        lr = float((Lam[1:x + 1] * LR[3:x + 3]).sum()) / x   # Lambda(n) Lambda_R(n+2)
        rr0 = float((LR[1:x + 1] ** 2).sum()) / x
        ll_r = float((Lam[1:x + 1] * LR[1:x + 1]).sum()) / x
        ee0 = float((E[1:x + 1] ** 2).sum()) / x
        ee2 = float((E[1:x + 1] * E[3:x + 3]).sum()) / x
        if R <= 20000:
            T0R, T2R, _ = T_values(R, mu, phi)
        else:
            T0R = T2R = float('nan')
        Ri = int(R)
        dd = np.arange(1, Ri + 1)
        Mt = float(np.where(dd % 2 == 1, mu[1:Ri + 1] * np.log(R / dd) / phi[1:Ri + 1], 0.0).sum())  # mixed main term
        cR = T0R - math.log(R)
        print("  theta=%.1f R=%9.1f | RR(+2)/x=%.4f T_R(2)=%.4f | R.L(+2)/x=%.4f L.R(+2)/x=%.4f | "
              "sum L_R^2/x - log R=%.4f (T_R(0)-log R=%.4f) | sum L L_R/x - log R=%.4f | "
              "||E||^2/x=%.3f log(x/R)=%.3f | EE(+2)/x=%.4f  CS ratio=%.4f | Mtilde_R=%.4f | RR(+2) - x T_R(2) = %.0f (R^2 = %.3g)"
              % (th, R, rr2, T2R, rl, lr, rr0 - math.log(R), cR, ll_r - math.log(R), ee0, math.log(x / R), ee2, abs(ee2) / ee0, Mt, (rr2 - T2R) * x, R * R))
        if th <= 0.4:
            # [audit] the former check "within 2% of 2C2 once R >= 500" admitted a single case and was gated after
            # seeing the data; GY Thm 1.1 gives no rate for the o(1).  Printed only; T_R(2) -> 2C2 is tested below.
            print("   (info) pure sum/x - 2C2 = %+.4f (x=%.0e, theta=%.1f, R=%.1f); finite-R main term T_R(2) - 2C2 = %+.4f"
                  % (rr2 - 2 * C2, x, th, R, T2R - 2 * C2))
            check("B pure sum equals x T_R(2) up to O(R^2) (|diff| <= 3 R^2/x)  (x=%.0e, theta=%.1f)" % (x, th),
                  abs(rr2 - T2R) * x <= 3 * R * R + 1e-9, "diff*x = %.1f, R^2 = %.1f" % ((rr2 - T2R) * x, R * R))
            check("B mixed sums Lambda_R(n)Lambda(n+2), Lambda(n)Lambda_R(n+2) within 0.02 of Mtilde_R = sum_{d<=R odd} mu(d)log(R/d)/phi(d) (x=%.0e, theta=%.1f; GY Thm 1.4, BV range)" % (x, th),
                  abs(rl - Mt) < 0.02 and abs(lr - Mt) < 0.02, "%.4f %.4f vs %.4f" % (rl, lr, Mt))
            check("B sum Lambda_R^2 = x T_R(0) + O(R^2) (x=%.0e, theta=%.1f)" % (x, th),
                  abs(rr0 - T0R) * x <= 3 * R * R + 1e-9, "diff*x = %.1f" % ((rr0 - T0R) * x))
            pred = math.log(x / R) - 1 + cR
            check("B ||E_R||^2/x = log(x/R) - 1 + c_R + o(1) within 0.1 (x=%.0e, theta=%.1f)" % (x, th),
                  abs(ee0 - pred) < 0.1, "obs %.4f pred %.4f" % (ee0, pred))
            pe = LL2 / x - 2 * Mt + T2R
            check("B sum E_R(n)E_R(n+2)/x within 0.03 of sum Lambda Lambda(+2)/x - (2 Mtilde_R - T_R(2)) (x=%.0e, theta=%.1f)" % (x, th),
                  abs(ee2 - pe) < 0.03, "EE/x=%.4f, predicted %.4f; with 2C2 in place of (2Mtilde-T): %.4f" % (ee2, pe, LL2 / x - 2 * C2))
            check("B Cauchy-Schwarz useless: ||E_R||^2/x > 3 while |sum E E(+2)| < 0.02 ||E_R||^2 (x=%.0e, theta=%.1f)" % (x, th),
                  ee0 > 3 and abs(ee2) < 0.02 * ee0, "ratio %.4f" % (abs(ee2) / ee0))
    # negative control: wrong main term (h = 1 has S(1) = 0) for the pure sum
    R = x ** 0.3
    LR = lambda_R(N, R, mu)
    rr1 = float((LR[1:x + 1] * LR[2:x + 2]).sum()) / x
    check("B negative control: shift 1 pure sum is NOT near 2C2 (S(1) = 0) (x=%.0e)" % x, abs(rr1 - 2 * C2) > 0.5, "%.4f" % rr1)
    del Lam, isp, LR, E
    print("  B x=%.0e done %.1fs" % (x, time.time() - T0))

# c_R convergence (Computed): T_R(0) - log R for growing R
crs = []
for R in (100, 1000, 10000, 20000):
    T0R, T2R, _ = T_values(R, mu, phi)
    crs.append((R, T0R - math.log(R), T2R))
print("  T_R(0) - log R and T_R(2):", ", ".join("R=%d: %.4f, %.4f" % t for t in crs))
check("B T_R(0) - log R is bounded and settles (|change| < 0.05 from R=10^4 to 2*10^4)", abs(crs[-1][1] - crs[-2][1]) < 0.05,
      "%.4f -> %.4f" % (crs[-2][1], crs[-1][1]))
check("B T_R(2) -> 2C2 (within 1%% at R = 2*10^4)", abs(crs[-1][2] - 2 * C2) < 0.01 * 2 * C2, "%.5f" % crs[-1][2])

# ================================================================== C  twists
print("\n== C  smooth additive twists on (X, 2X):  S_f(a/q) = sum f(n) w(n/X) e(an/q) ==")


def bump(t):
    out = np.zeros_like(t)
    m = (t > 1) & (t < 2)
    tt = t[m]
    out[m] = np.exp(-1.0 / ((tt - 1) * (2 - tt)))
    return out


def twist_stats(fw, n0, q):
    """mean and variance over reduced a mod q of S(a/q); fw = f*w on n0..n0+len-1."""
    res = (np.arange(len(fw)) + n0) % q
    B = np.bincount(res, weights=fw, minlength=q)
    S = q * np.fft.ifft(B)
    red = np.array([math.gcd(a_, q) == 1 for a_ in range(q)])
    Sr = S[red]
    m = Sr.mean()
    return m, float(np.mean(np.abs(Sr - m) ** 2))


def run_twists(X, thetas, qs, verbose=True):
    N = 2 * X + 2
    isp = primes_bool(N)
    Lam = von_mangoldt(N, isp)
    n = np.arange(X, 2 * X + 1)
    w = bump(n / X)
    W = float(w.sum()) / X
    rng = random.Random(12345)
    rnd = np.array([rng.choice((-1.0, 1.0)) for _ in range(len(n))])
    out = {}
    for th in thetas:
        R = X ** th
        LR = lambda_R(N, R, mu)
        GR = G_array(R, mu) if R <= 20000 else None
        for q in qs:
            mL, vL = twist_stats(Lam[X:2 * X + 1] * w, X, q)
            mR, vR = twist_stats(LR[X:2 * X + 1] * w, X, q)
            mE, vE = twist_stats((Lam - LR)[X:2 * X + 1] * w, X, q)
            _, vN = twist_stats(rnd * w, X, q)
            muq = int(mu[q])
            phq = int(round(q * np.prod([1 - 1 / p for p in set(_pf(q))])))
            pred_maj = muq / phq * W * X
            pred_G = (GR[q] * W * X) if (GR is not None and q <= R) else 0.0
            out[(th, q)] = dict(R=R, mL=mL.real, mR=mR.real, mE=mE.real, vL=vL, vR=vR, vE=vE, vN=vN,
                                pred_maj=pred_maj, pred_G=pred_G, W=W)
            if verbose:
                print("  th=%.1f R=%7.1f q=%5d qR/X=%8.4f | mean/(WX): Lam %+.5f  Lam_R %+.5f  E_R %+.5f  mu/phi %+.5f  G_R(q) %+.5f"
                      " | V/X: Lam %.3e  Lam_R %.3e  E_R %.3e  rnd %.3e"
                      % (th, R, q, q * R / X, mL.real / (W * X), mR.real / (W * X), mE.real / (W * X), pred_maj / (W * X),
                         pred_G / (W * X), vL / X, vR / X, vE / X, vN / X))
    return out


def _pf(q):
    fs = []
    m = q
    p = 2
    while p * p <= m:
        while m % p == 0:
            fs.append(p)
            m //= p
        p += 1
    if m > 1:
        fs.append(m)
    return fs


X = 10 ** 6
qs = (3, 4, 5, 7, 12, 30, 101, 210, 1009, 3001, 9973)
res = run_twists(X, (0.3, 0.4, 0.5), qs)
# C1 major arc: Lambda_R mean = W X G_R(q) (Poisson) and ~ mu(q)/phi(q) W X when q << R
ok1, ok2, ok3, ok4, ok5 = True, True, True, True, True
info5 = []
for (th, q), r in res.items():
    R = r["R"]
    WX = r["W"] * X
    small = q * R <= X ** 0.8
    if small and q <= R:
        if abs(r["mR"] - r["pred_G"]) > 1e-6 * WX:
            ok1 = False
    if small:
        if not (r["vR"] < 1e-8 * r["vL"]):
            ok3 = False
        if not (abs(r["vE"] / r["vL"] - 1) < 1e-3):
            ok4 = False
    if q > R and q * R > 3 * X:
        info5.append("q=%d th=%.1f vR/vL=%.2e" % (q, th, r["vR"] / r["vL"]))
        if not (r["vR"] > 1e-6 * r["vL"]):
            ok5 = False
check("C1 Lambda_R twist mean = W X G_R(q) to 1e-6 W X for q <= R, qR <= X^0.8 (Poisson: only q | d contributes)", ok1)
# G_R(q) -> mu(q)/phi(q) as R/q -> infinity (GY Lemma 2.1, j = 0, k = q, at R/q).  Evaluated through the m-sum
# G_R(q) = (mu(q)/q) sum_{m <= R/q, (m,q)=1} mu(m) log((R/q)/m)/m, for R = 10^3..10^7 while R/q <= len(mu).
# [audit] The former absolute threshold 0.01 at R = 10^6 was not a prediction (Lemma 2.1 gives no usable constant)
# and q = 210 passed with 1% margin.  Replaced by a scale-free convergence test: |error| at R = 10^6 is at most
# 1/10 of |error| at R = 10^3, for every q.
glines = []
ok2 = True
for q in (3, 5, 7, 30, 210):
    phq = q
    for p_ in set(_pf(q)):
        phq = phq // p_ * (p_ - 1)
    errs = {}
    for R in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
        y = R / q
        if int(y) >= len(mu):
            continue
        m_ = np.arange(1, int(y) + 1)
        m_ = m_[(np.gcd(m_, q) == 1) & (mu[1:int(y) + 1] != 0)]
        Gq = int(mu[q]) / q * float((mu[m_] * np.log(y / m_) / m_).sum())
        errs[R] = Gq * phq / int(mu[q]) - 1
    glines.append("q=%d: %s" % (q, " ".join("%+.1e" % errs[R] for R in sorted(errs))))
    if not (abs(errs[10 ** 6]) <= 0.1 * abs(errs[10 ** 3])):
        ok2 = False
check("C1 G_R(q) phi(q)/mu(q) - 1 -> 0 (|.| at R = 10^6 at most 1/10 of |.| at R = 10^3; R = 10^3..10^7 printed): "
      "Lambda_R reproduces the major arc", ok2, "; ".join(glines))
check("C2 Lambda_R twists rigid: Var_a(Lambda_R) < 1e-8 Var_a(Lambda) whenever qR <= X^0.8", ok3)
check("C3 E_R inherits Lambda's non-rigidity: |Var_a(E_R)/Var_a(Lambda) - 1| < 1e-3 whenever qR <= X^0.8", ok4)
check("C4 leakage control: once q > R and qR > 3X, Var_a(Lambda_R) is no longer negligible (> 1e-6 Var_a(Lambda))", ok5,
      "; ".join(info5))
# major-arc mean at q > R: Lambda_R has no main term there
r = res[(0.3, 9973)]
print("  q=9973 > R=%.1f: Lambda_R mean/(WX) = %+.2e, Lambda mean/(WX) = %+.2e, mu/phi = %+.2e" %
      (r["R"], r["mR"] / (r["W"] * X), r["mL"] / (r["W"] * X), r["pred_maj"] / (r["W"] * X)))
# C5 growth exponent of Var_a(E_R) in X (theta = 0.4 fixed), summed over the primes q in [100, 400]; random control
def total_var(X, th, qs_):
    N = 2 * X + 2
    isp_ = primes_bool(N)
    Lam_ = von_mangoldt(N, isp_)
    n = np.arange(X, 2 * X + 1)
    w = bump(n / X)
    LR_ = lambda_R(N, X ** th, mu)
    rng = np.random.default_rng(12345)
    rnd = rng.choice((-1.0, 1.0), size=len(n))
    vE = sum(twist_stats((Lam_ - LR_)[X:2 * X + 1] * w, X, q)[1] for q in qs_)
    vN = sum(twist_stats(rnd * w, X, q)[1] for q in qs_)
    return vE, vN
qps = [q for q in range(100, 401) if all(q % p_ for p_ in range(2, int(q ** 0.5) + 1))]
vE1, vN1 = total_var(250000, 0.4, qps)
vE2, vN2 = total_var(1000000, 0.4, qps)
eE = math.log(vE2 / vE1) / math.log(4)
eN = math.log(vN2 / vN1) / math.log(4)
# [audit] The former window e in [0.8, 1.3] was labelled "not rigid", but e = 0.85 would be consistent with rigidity
# (Var = O(X^{1-eta})).  A two-point finite-X exponent cannot certify non-rigidity.  The check now tests consistency
# with the exponent 1 predicted a priori (GRH + linear independence heuristic for Lambda; exact in mean for +-1).
check("C5 sum over primes q in [100,400] of Var_a(E_R) grows like X^e with |e - 1| <= 0.1 (X = 2.5e5 -> 1e6, theta = 0.4): "
      "consistent with the predicted exponent 1; illustration only, does not certify non-rigidity",
      abs(eE - 1) <= 0.1, "e = %.3f (%d moduli)" % (eE, len(qps)))
check("C5 random +-1 control exponent with |e - 1| <= 0.1", abs(eN - 1) <= 0.1, "e = %.3f" % eN)
print("C time %.1fs" % (time.time() - T0))
print("\nTOTAL: %d PASS, %d FAIL, %.1fs" % (NPASS, NFAIL, time.time() - T0))
