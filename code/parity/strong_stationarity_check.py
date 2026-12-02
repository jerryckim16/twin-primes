#!/usr/bin/env python3
"""Checks for notes/parity-attempts/2026-12-02-strong-stationarity.md (route card G, Session 73, helper).

Run: /usr/bin/python3 -I code/parity/strong_stationarity_check.py > code/parity/strong_stationarity_check.out
Standard library only; deterministic (seeded control). Nothing here proves an asymptotic; all output is Computed.

Notation. Log averages on a window, Tao-style (x/omega < n <= x):
    E^log_{(A,B]} F(n) = sum_{A<n<=B} F(n)/n / sum_{A<n<=B} 1/n,     here A = N/OMEGA, B = N.
For a sequence a and the pattern H = {0, 2}:
    C      = E^log_{(A,N]}      a(n)  a(n+2)                    (undilated correlation)
    R(p)   = E^log_{(A,N]}      a(n)  a(n+2p)                   (correlation at the dilated shift 2p)
    L(p)   = E^log_{(A/p,N/p]}  a(pm) a(pm+2p)                  (dilation n -> pn restricted to multiples of p;
                                                                 the change of variables n' = pn gives
                                                                 L(p) = E^log_{(A,N]} p 1_{p|n'} a(n')a(n'+2p)
                                                                 up to window-boundary terms)
    avgX   = sum_{p in PS} X(p)/p / sum_{p in PS} 1/p             (log average over the primes PS)
Two identities from Frantzikinakis-Host arXiv:1804.08556v3:
    (GEN)  avgL - avgR -> 0      [FH Thm 3.2, p. 10: holds for ANY bounded sequences, no multiplicativity;
                                   in the limit N -> oo, then PS -> all primes]
    (DIL)  C - avgR -> 0         [FH Cor. 3.7 (11), p. 12 (there along P_d = P cap (dN+1)); here d = 1, weights 1]
For completely multiplicative a with a(p)^2 = 1 on PS one has L(p) = C (window (A/p,N/p] in place of (A,N]),
so (GEN) and (DIL) coincide. For Lambda they come apart: L(p) = 0 exactly, while R(p) ~ S(2p) (Hardy-Littlewood).

Sections
  A  exact dilation facts (counts): lambda(p k) = -lambda(k); chi_4(p k) = chi_4(p) chi_4(k);
     theta(p m) theta(p m + 2p) != 0 only for (p, m) = (3, 1); the fake theta' has no twin term.
  B  the two-point table (C, avgL, avgR) for lambda, mu, chi_4, random +-1, 1_{3|n}, 1_P (bounded),
     theta = 1_P log, fake theta' = theta(n)(1 + lambda(n+2)); checks of (GEN) and (DIL).
  C  per-prime dilation ratios for theta against the Hardy-Littlewood prediction S(2p)/S(2) = (p-1)/(p-2);
     the averaged HL prediction for (DIL) at finite PS.
  D  the fake theta': 1-point distribution in residue classes matches theta (sieve-type data), twin term 0,
     dilated shifts 2p carry the full HL mass -> (DIL) fails for the fake.
  E  the Turan-Kubilius weight W(n) = sum_{p in PS} 1_{p|n} / sum_{p in PS} 1/p: mean ~ 1 over all n,
     exactly 0 on every prime n > max PS; and the m = 1 form of (GEN) (E a(pm) vs E a(n)).
  F  the precision budget of the entropy-decrement step (Tao-Teraeväinen arXiv:1710.02112v1, (15), p. 7:
     x >= exp exp exp(a eps^-3)): smallest admissible eps against the twin signal ~ 1/log^2 x in the 1_P
     normalisation.
"""
import math
import random
import time

T0 = time.time()
NPASS = 0
NFAIL = 0


def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))


# ------------------------------------------------------------------ parameters and sieve
N = 1_000_000
OMEGA = 100
A = N // OMEGA
PS = [p for p in range(3, 48) if all(p % q for q in range(2, int(p ** 0.5) + 1))]  # odd primes 3..47
PMAX = max(PS)
M = N + 2 * PMAX + 10
spf = list(range(M + 1))
for p in range(2, int(M ** 0.5) + 1):
    if spf[p] == p:
        for k in range(p * p, M + 1, p):
            if spf[k] == k:
                spf[k] = p
lam = [0] * (M + 1)
mu = [0] * (M + 1)
lam[1] = 1
mu[1] = 1
for n in range(2, M + 1):
    p = spf[n]
    k = n // p
    lam[n] = -lam[k]
    mu[n] = 0 if k % p == 0 else -mu[k]
isprime = [False, False] + [spf[n] == n for n in range(2, M + 1)]
chi4 = [0 if n % 2 == 0 else (1 if n % 4 == 1 else -1) for n in range(M + 1)]
rng = random.Random(20261202)
rnd = [rng.choice((-1, 1)) for _ in range(M + 1)]
per3 = [1 if n % 3 == 0 else 0 for n in range(M + 1)]
oneP = [1 if isprime[n] else 0 for n in range(M + 1)]
theta = [math.log(n) if isprime[n] else 0.0 for n in range(M + 1)]
fake = [theta[n] * (1 + lam[n + 2]) if n + 2 <= M else 0.0 for n in range(M + 1)]
winv = [0.0] + [1.0 / n for n in range(1, M + 1)]
print("N=%d, window (N/%d, N], PS = odd primes %d..%d (%d primes), sum 1/p = %.4f; sieve %.1fs"
      % (N, OMEGA, PS[0], PMAX, len(PS), sum(1 / p for p in PS), time.time() - T0))
print()

# ------------------------------------------------------------------ A  exact dilation facts
print("== A  exact dilation facts (exact counts) ==")
bad_l = sum(1 for p in PS for k in range(1, N // p + 1) if lam[p * k] != -lam[k])
check("A1 lambda(p k) = -lambda(k) for all p in PS, k <= N/p (mismatches)", bad_l == 0, "mismatches=%d" % bad_l)
bad_c = sum(1 for p in PS for k in range(1, N // p + 1) if chi4[p * k] != chi4[p] * chi4[k])
check("A2 chi4(p k) = chi4(p) chi4(k) (mismatches)", bad_c == 0, "mismatches=%d" % bad_c)
hits = [(p, m) for p in PS for m in range(1, N // p + 1) if theta[p * m] and theta[p * m + 2 * p]]
# theta lives on primes only; for the von Mangoldt Lambda the analogous list is pm, pm+2p both powers of p
vm_hits = []
for p in PS:
    pw = set()
    q = p
    while q <= N + 2 * p:
        pw.add(q)
        q *= p
    vm_hits += [(p, m) for m in range(1, N // p + 1) if p * m in pw and p * m + 2 * p in pw]
check("A3 theta(pm)theta(pm+2p) != 0 never happens (pm composite or = p, then pm+2p = 3p)", hits == [],
      "theta hits=%s" % hits)
check("A3' Lambda(pm)Lambda(pm+2p) != 0 only for (p,m) = (3,1)  [3 and 9]", vm_hits == [(3, 1)],
      "Lambda hits=%s" % vm_hits)
twins_win = sum(1 for n in range(A + 1, N + 1) if isprime[n] and isprime[n + 2])
fake_tw = sum(1 for n in range(1, N + 1) if fake[n] and fake[n + 2])
check("A4 fake theta'(n)theta'(n+2) = 0 for all n <= N (n+2 prime forces lambda(n+2) = -1)", fake_tw == 0,
      "nonzero terms=%d; twin pairs (p,p+2) in window: %d" % (fake_tw, twins_win))
print("A time %.1fs" % (time.time() - T0))
print()


# ------------------------------------------------------------------ B  two-point table
def elog_dense(a, s, lo, hi, step=1):
    """sum_{lo<m<=hi} a(step*m) a(step*m + s)/m / sum 1/m  (dense sequences)."""
    if step == 1:
        num = sum([x * y * w for x, y, w in zip(a[lo + 1:hi + 1], a[lo + 1 + s:hi + 1 + s], winv[lo + 1:hi + 1])])
    else:
        num = sum([a[step * m] * a[step * m + s] * winv[m] for m in range(lo + 1, hi + 1)])
    den = sum(winv[lo + 1:hi + 1])
    return num / den


PRIMES_WIN = [n for n in range(2, M + 1) if isprime[n]]


def elog_sparse(a, s, lo, hi, step=1):
    """same, for sequences supported on primes: only m with step*m prime contribute."""
    num = 0.0
    if step == 1:
        for n in PRIMES_WIN:
            if n > hi:
                break
            if n > lo:
                num += a[n] * a[n + s] / n
    else:
        # step*m prime with step >= 3 prime forces m = 1
        if lo < 1 <= hi:
            num += a[step] * a[step + s]
    return num / sum(winv[lo + 1:hi + 1])


SEQS = [("lambda", lam, elog_dense), ("mu", mu, elog_dense), ("chi4", chi4, elog_dense),
        ("rnd+-1", rnd, elog_dense), ("1_{3|n}", per3, elog_dense), ("1_P", oneP, elog_sparse),
        ("theta", theta, elog_sparse), ("fake", fake, elog_sparse)]
WP = [1.0 / p for p in PS]
SW = sum(WP)
TAB = {}
print("== B  two-point dilation table, H = {0,2} ==")
print("%-8s %11s %11s %11s %12s %12s" % ("seq", "C", "avgL", "avgR", "GEN:L-R", "DIL:C-avgR"))
for name, a, f in SEQS:
    C = f(a, 2, A, N)
    Rp = [f(a, 2 * p, A, N) for p in PS]
    Lp = [f(a, 2 * p, A // p, N // p, step=p) for p in PS]
    aR = sum(w * r for w, r in zip(WP, Rp)) / SW
    aL = sum(w * l for w, l in zip(WP, Lp)) / SW
    TAB[name] = (C, Rp, Lp, aR, aL)
    print("%-8s %11.5f %11.5f %11.5f %12.5f %12.5f" % (name, C, aL, aR, aL - aR, C - aR))
print("B time %.1fs" % (time.time() - T0))

lC, lR, lL, laR, laL = TAB["lambda"]
check("B1 lambda: L(p) equals the undilated correlation on (A/p,N/p] (lambda(p)^2 = 1; exact up to float)",
      all(abs(lL[i] - elog_dense(lam, 2, A // p, N // p)) < 1e-12 for i, p in enumerate(PS)))
check("B2 lambda: |C|, |avgR|, |avgL| < 0.02 (Tao16: two-point log Chowla -> 0; both sides of (GEN),(DIL) ~ 0)",
      max(abs(lC), abs(laR), abs(laL)) < 0.02, "C=%.4f avgR=%.4f avgL=%.4f" % (lC, laR, laL))
mC, mR, mL, maR, maL = TAB["mu"]
check("B3 mu: |C|, |avgR|, |avgL| < 0.02", max(abs(mC), abs(maR), abs(maL)) < 0.02,
      "C=%.4f avgR=%.4f avgL=%.4f" % (mC, maR, maL))
cC, cR, cL, caR, caL = TAB["chi4"]
check("B4 chi4 (nonzero positive control): C ~ -1/2 and R(p) = C for every odd p (|diff| < 1e-3): "
      "per prime [audit A10: tautology, 2p = 2 mod 4 for odd p]", abs(cC + 0.5) < 1e-3 and all(abs(r - cC) < 1e-3 for r in cR),
      "C=%.5f max|R(p)-C|=%.1e" % (cC, max(abs(r - cC) for r in cR)))
rC, rR, rL, raR, raL = TAB["rnd+-1"]
check("B5 random +-1 control: |C|, |avgR|, |avgL| < 0.02", max(abs(rC), abs(raR), abs(raL)) < 0.02,
      "C=%.4f avgR=%.4f avgL=%.4f" % (rC, raR, raL))
pC, pR, pL, paR, paL = TAB["1_{3|n}"]
i3 = PS.index(3)
check("B6 1_{3|n} (periodic control): per-prime failure only at p=3 (L(3)=1, R(3)=1/3, C=0), "
      "so the identity needs the average over p", abs(pL[i3] - 1) < 1e-3 and abs(pR[i3] - 1 / 3) < 1e-3
      and abs(pC) < 1e-12 and all(abs(pR[i]) < 1e-12 and abs(pL[i]) < 1e-12 for i in range(len(PS)) if i != i3),
      "L(3)=%.4f R(3)=%.4f; weight of p=3 in avg = %.3f (-> 0 as PS grows)" % (pL[i3], pR[i3], (1 / 3) / SW))
oC, oR, oL, oaR, oaL = TAB["1_P"]
check("B7 1_P bounded: (GEN) holds in ABSOLUTE terms (|avgL-avgR| < 0.02) ...", abs(oaL - oaR) < 0.02,
      "avgL-avgR=%.5f" % (oaL - oaR))
check("B8 ... but fails in RELATIVE terms: avgL = 0 exactly while avgR > 0 (relative error 100%) "
      "[audit A10: avgL = 0 is built into elog_sparse (step branch), justified by P1/A3, not computed]",
      oaL == 0.0 and oaR > 0, "avgL=%r avgR=%.5f  (1/log^2 N = %.5f)" % (oaL, oaR, 1 / math.log(N) ** 2))
tC, tR, tL, taR, taL = TAB["theta"]
check("B9 theta: (GEN) fails by the full mass: avgL = 0 exactly, avgR > 1 [audit A10: avgL = 0 by construction]", taL == 0.0 and taR > 1.0,
      "avgL=%r avgR=%.4f" % (taL, taR))
print()

# ------------------------------------------------------------------ C  per-prime ratios for theta vs HL
print("== C  theta at dilated shifts vs Hardy-Littlewood (Heuristic prediction) ==")
TWO_C2 = 1.3203236316937391
print("C(2)/2C_2 = %.4f" % (tC / TWO_C2))
print("%4s %10s %10s %12s" % ("p", "R(p)/C", "(p-1)/(p-2)", "R(p)/S(2p)"))
ratios_ok = True
for i, p in enumerate(PS):
    pred = (p - 1) / (p - 2)
    print("%4d %10.4f %10.4f %12.4f" % (p, tR[i] / tC, pred, tR[i] / (TWO_C2 * pred)))
    if abs(tR[i] / tC / pred - 1) > 0.08:
        ratios_ok = False
check("C1 theta: R(p)/C within 8% of (p-1)/(p-2) for every p in PS (dilation by p changes only the p-adic factor)",
      ratios_ok)
check("C2 theta: per-prime strong stationarity fails visibly at p=3 (R(3)/C > 1.8; HL predicts 2)",
      tR[0] / tC > 1.8, "R(3)/C=%.4f" % (tR[0] / tC))
hl_avg = sum(w * (p - 1) / (p - 2) for w, p in zip(WP, PS)) / SW
check("C3 theta: avgR/C matches the finite-PS HL prediction E_p (p-1)/(p-2) within 5%",
      abs((taR / tC) / hl_avg - 1) < 0.05, "avgR/C=%.4f, predicted %.4f" % (taR / tC, hl_avg))


def excess(P):
    ps = [p for p in range(3, P + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    return sum(((p - 1) / (p - 2)) / p for p in ps) / sum(1 / p for p in ps) - 1


ex = [(P, excess(P)) for P in (47, 10 ** 3, 10 ** 4, 10 ** 5)]
print("HL excess E^log_{3<=p<=P} (p-1)/(p-2) - 1:", ", ".join("P=%d: %.4f" % e for e in ex))
check("C4 HL excess decreases with P (the averaged identity holds for S only in the limit P -> oo, slowly)",
      all(ex[i][1] > ex[i + 1][1] for i in range(len(ex) - 1)))
print()

# ------------------------------------------------------------------ D  the fake
print("== D  fake theta'(n) = theta(n)(1 + lambda(n+2)) ==")
fC, fR, fL, faR, faL = TAB["fake"]
# Noise calibration (history). A first run used a fixed threshold 0.03 and FAILED (max deviation 0.0650). The
# helper then compared against ONE seeded control draw theta(n)(1 + eps_n) with a factor-2 slack (control max
# dev 0.0385, which is a low draw). Audit A9 (2 Dec 2026) replaced both by the null model's exact per-class
# standard error: for the random-sign control, ratio - 1 = sum theta(n) eps_n/n / sum theta(n)/n has SD
# sigma_{q,b} = sqrt(sum (theta(n)/n)^2) / sum theta(n)/n. D1 reports max |z| of the fake over the 46 classes
# against the two-sided Bonferroni 5% threshold, plus the fake's rank among NDRAW seeded control draws.
# D1 is a noise-level CONSISTENCY check only: it can detect a single-class bias of more than ~3 sigma (3-7%)
# for q <= 13; it says nothing about sieve-indistinguishability (all moduli up to x^theta, bilinear data).
from statistics import NormalDist
QD = (3, 4, 5, 7, 8, 9, 11, 13)
CLS = [(q, b) for q in QD for b in range(q) if math.gcd(b, q) == 1]
CIX = {c: i for i, c in enumerate(CLS)}
PW = [n for n in PRIMES_WIN if A < n <= N]
s_t = [0.0] * len(CLS)
s_f = [0.0] * len(CLS)
s_2 = [0.0] * len(CLS)
memb = []
for n in PW:
    ix = [CIX[(q, n % q)] for q in QD]
    memb.append(ix)
    for i in ix:
        s_t[i] += theta[n] / n
        s_f[i] += fake[n] / n
        s_2[i] += (theta[n] / n) ** 2
dev = [abs(s_f[i] / s_t[i] - 1) for i in range(len(CLS))]
zs = [(s_f[i] / s_t[i] - 1) / (math.sqrt(s_2[i]) / s_t[i]) for i in range(len(CLS))]
iw = max(range(len(CLS)), key=lambda i: abs(zs[i]))
zcrit = NormalDist().inv_cdf(1 - 0.05 / (2 * len(CLS)))
NDRAW = 100
rngD = random.Random(73)
ctl_max = []
for _ in range(NDRAW):
    s_c = [0.0] * len(CLS)
    bits = rngD.getrandbits(len(PW))
    for k, n in enumerate(PW):
        if (bits >> k) & 1:
            w = 2 * theta[n] / n
            for i in memb[k]:
                s_c[i] += w
    ctl_max.append(max(abs(s_c[i] / s_t[i] - 1) for i in range(len(CLS))))
ctl_max.sort()
rank = sum(1 for v in ctl_max if v < max(dev))
check("D1 (consistency at noise level only) fake's 1-point class data for q<=13: max|z| below the Bonferroni "
      "5%% threshold z=%.2f over %d classes" % (zcrit, len(CLS)), abs(zs[iw]) < zcrit,
      "fake max dev=%.4f, max|z|=%.2f at (q,b)=%s; control max dev over %d draws: median %.4f, 90%% %.4f; "
      "fake rank %d/%d" % (max(dev), abs(zs[iw]), CLS[iw], NDRAW, ctl_max[NDRAW // 2], ctl_max[(9 * NDRAW) // 10],
                           rank, NDRAW))
check("D2 fake: C = 0 exactly (no twin term)", fC == 0.0, "C=%r" % fC)
check("D3 fake: avgR / avgR(theta) in [0.9, 1.1] (dilated shifts carry the HL mass)",
      0.9 < faR / taR < 1.1, "ratio=%.4f" % (faR / taR))
check("D4 so (DIL) C = E_p R(p) fails for the fake by ~100% while it holds (to finite-PS HL accuracy) for theta",
      abs(fC - faR) > 0.8 * faR, "fake: C-avgR=%.4f; theta: C*hl_avg - avgR = %.4f" % (fC - faR, tC * hl_avg - taR))
print()

# ------------------------------------------------------------------ E  Turan-Kubilius weight, m = 1
print("== E  Turan-Kubilius weight and the m = 1 form of (GEN) ==")
den = sum(winv[A + 1:N + 1])
Wsum = 0.0
W2 = 0.0
for n in range(A + 1, N + 1):
    c = 0
    for p in PS:
        if n % p == 0:
            c += 1
    w = c / SW
    Wsum += w / n
    W2 += (w - 1) ** 2 / n
EW = Wsum / den
VW = W2 / den
tk_pred = sum((1 / p) * (1 - 1 / p) for p in PS) / SW ** 2
check("E1 E^log W(n) over all n ~ 1 (|.-1| < 0.01)", abs(EW - 1) < 0.01, "E W=%.4f" % EW)
check("E2 E^log (W-1)^2 ~ TK variance sum(1/p)(1-1/p)/(sum 1/p)^2 (within 5%)", abs(VW / tk_pred - 1) < 0.05,
      "Var=%.4f pred=%.4f" % (VW, tk_pred))
nP = sum(1 for n in PRIMES_WIN if A < n <= N)
check("E3 W(n) = 0 for every prime n in the window (primes are TK-exceptional)",
      all(all(n % p for p in PS) for n in PRIMES_WIN if A < n <= N), "primes in window=%d" % nP)
for name, a in (("theta", theta), ("1_P", oneP), ("lambda", lam), ("1_{3|n}", per3)):
    und = sum(a[n] / n for n in range(A + 1, N + 1)) / den
    dil = sum(w * (sum(a[p * m] / m for m in range(A // p + 1, N // p + 1)) / sum(winv[A // p + 1:N // p + 1]))
              for w, p in zip(WP, PS)) / SW
    print("  m=1  %-8s E^log a(n) = %9.5f   E_p E^log a(pm) = %9.5f   diff = %9.5f" % (name, und, dil, dil - und))
    if name == "theta":
        check("E4 theta, m=1: (GEN) fails by ~1 (PNT): dilated mean 0 vs undilated ~ 1", dil == 0 and und > 0.9,
              "undilated=%.4f" % und)
print()

# ------------------------------------------------------------------ F  precision budget
print("== F  entropy-decrement precision budget (TT 1710.02112v1 (15): x >= exp exp exp(a eps^-3), a = 1) ==")
print("%8s %14s %14s %10s" % ("log10 x", "min eps", "1/log^2 x", "ratio"))
okF = True
for e10 in (6, 12, 50, 100, 1000, 10 ** 6):
    lx = e10 * math.log(10)
    lll = math.log(math.log(lx))  # log log log x
    eps = lll ** (-1 / 3)
    sig = 1 / lx ** 2
    print("%8d %14.4f %14.3e %10.2e" % (e10, eps, sig, eps / sig))
    okF = okF and eps > 10 * sig
check("F1 at every tested x the smallest admissible absolute eps exceeds the twin signal 1/log^2 x by > 10x "
      "[audit A10: formula arithmetic with a = 1, not a test]", okF)
print()
print("TOTAL: %d PASS, %d FAIL, %.1fs" % (NPASS, NFAIL, time.time() - T0))
