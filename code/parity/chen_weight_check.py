#!/usr/bin/env python3
"""Route card M (2026-12-04): checks for the 'quadratic refinement of Chen's weight'
(arXiv:2612.04863, Wang-Zhu-Song) and its transfer to the twin (p+2 = P_2) problem.

Run:  /usr/bin/python3 -I code/parity/chen_weight_check.py > code/parity/chen_weight_check.out

Everything here is recomputed from formulas printed in the preprint (section/equation numbers
are given). Nothing here bears on twin primes themselves; the twin prime conjecture is OPEN.

Parts
  A  exact rational arithmetic of the printed final comparison ((8.1)-(8.4), (4.7), (6.3), Table 1)
  B  the weight W of (5.2): Lemma 5.1 (exhaustive over occupation vectors) and the expansion (5.4)
  C  linear-sieve functions (normalized, s*F = 1 on [1,3]): D(10), Q_F table (Sect. 7), (4.4) reference term
  D  Monte Carlo for the correction mass J of (6.2), the cost of the quadratic term, and a
     Hardy-Littlewood / parity-model consistency test of the printed signed sum L
  E  twin transfer: Lichtman's level caps for a = N (Goldbach) versus a = -2 (twins)
Each check prints PASS/FAIL; negative controls must FAIL their test and are reported as PASS
when they do.
"""
import time
from fractions import Fraction as Fr
from math import comb, factorial

import mpmath as mp
import numpy as np

T0 = time.time()
mp.mp.dps = 50
RESULTS = []


def check(name, ok, info=""):
    RESULTS.append(bool(ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))


def control(name, test_value, info=""):
    """Negative control: the underlying test must be False."""
    RESULTS.append(not test_value)
    print(f"[{'PASS' if not test_value else 'FAIL'}] NEG-CONTROL {name}: test is "
          f"{'False as required' if not test_value else 'True (control did not fail!)'}"
          + (f"  ({info})" if info else ""))


# ---------------------------------------------------------------- A. printed arithmetic
print("=== A. Printed final comparison (2612.04863 Sect. 8, (4.7), (6.3), Table 1) ===")
L = Fr("5.20025515"); J = Fr("0.473563690"); K = Fr("6.78273257")
b = Fr(93241, 125000)
check("b = 93241/125000 = 0.745928", b == Fr("0.745928"))
c12 = L - K * J
print(f"  L - K J = {float(c12):.10f}")
check("(8.2) L - KJ > 1.98819 with printed L, J, K", c12 > Fr("1.98819"))
z = (1 - b) / (1 + b)
logb_ub = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(8)) + 2 * z ** 17 / (17 * (1 - z * z))
true_log = mp.log(1 / mp.mpf(b.numerator) * b.denominator)
check("(8.3) series bound >= log(1/b) (mpmath 50 digits)",
      mp.mpf(logb_ub.numerator) / logb_ub.denominator >= true_log,
      f"log(1/b)={mp.nstr(true_log, 15)}, bound-log={mp.nstr(mp.mpf(logb_ub.numerator)/logb_ub.denominator-true_log, 3)}")
db = L - K * J - K * logb_ub
print(f"  L - KJ - K*logbound = {float(db):.6e}  vs 1/400000 = {1/400000:.6e}")
check("(8.4) L - KJ - K log(1/b) > 1/400000", db > Fr(1, 400000))
root = mp.exp(-(mp.mpf(L.numerator) / L.denominator - mp.mpf(K.numerator) / K.denominator
                * mp.mpf(J.numerator) / J.denominator) / (mp.mpf(K.numerator) / K.denominator))
print(f"  zero of L-KJ-K log(1/b) with printed (rounded) L,J,K: b0 = {mp.nstr(root, 12)}")
check("b0 within 1e-8 of the printed bracket (0.745927704, 0.745927705)",
      abs(root - mp.mpf("0.7459277045")) < mp.mpf("1e-8"))
# B_b geometric mass: int_{b/(1+b)}^{1/2} du/(u(1-u)) = log(1/b)
bm = mp.mpf(b.numerator) / b.denominator
mass = mp.quad(lambda u: 1 / (u * (1 - u)), [bm / (1 + bm), mp.mpf(1) / 2])
check("excluded-semiprime mass = log(1/b)", abs(mass - true_log) < mp.mpf("1e-40"))
Ustar = Fr(287597313627080056845369, 42220962575000000000000)
G4 = Fr(14492987501, 500000000000)
print(f"  U* <= {float(Ustar):.10f}, G4 >= {float(G4):.10f}, U*-G4 = {float(Ustar - G4):.10f}")
check("(4.7) U* - G4 < K = 6.78273257", Ustar - G4 < K)
Jrat = Fr(396966088350619, 838252800000000)
check("(6.3) J rational < 0.473563690", Jrat < J, f"J_rat={float(Jrat):.12f}")
# Table 1 (p. 21): L = (1/7)[6S1+S2-4(S3-sav)-2(S4+S5+S6)-S7+2(S8+g8)+2(S9+g9)+S10+SBB]
T = dict(S1=12.475796, S2=6.951911, S3=9.699736, S4=3.259341, S5=0.272400, S6=2.296754,
         S7=2.207973, S8=1.744428, S9=1.382621, S10=0.712449, SBB=0.228061,
         sav3=0.004271, g8=0.017663, g9=0.005986)
coef = dict(S1=6, S2=1, S3=-4, S4=-2, S5=-2, S6=-2, S7=-1, S8=2, S9=2, S10=1, SBB=1, sav3=4, g8=2, g9=2)
Ltab = sum(coef[k] * T[k] for k in T) / 7
maxround = sum(abs(c) for c in coef.values()) * 1e-6 / 7
print(f"  L from Table 1 (6-decimal, outward rounded) = {Ltab:.8f}; printed L = 5.20025515; "
      f"max rounding effect {maxround:.2e}")
check("Table 1 reproduces L: Ltab <= L <= Ltab + max rounding", Ltab <= 5.20025515 <= Ltab + maxround)
print(f"  share of the quadratic term in L: SBB/7 = {T['SBB']/7:.6f}")

# ---------------------------------------------------------------- B. the weight
print("\n=== B. Weight (5.2) and Lemma 5.1, expansion (5.4) ===")
# classes: 1=[a,b) 2=[b,d0) 3=[d0,sig) 4=[sig,tau) 5=[tau,1]


def W_of(v, six=6, binom=True, minus1=True):
    v1, v2, v3, v4, v5 = v
    r = v1; d = v1 + v2; s = d + v3; t = s + v4
    w = six + (1 if r == 0 else 0) - 2 * t - d - s + r * (d + s - r - (1 if minus1 else 0))
    if binom:
        w += comb(d - r, 2)
    return w


def vectors(maxk):
    out = []
    for k in range(1, maxk + 1):
        def rec(i, left, cur):
            if i == 4:
                out.append(tuple(cur + [left])); return
            for x in range(left + 1):
                rec(i + 1, left - x, cur + [x])
        rec(0, k, [])
    return out


V = vectors(11)
print(f"  occupation vectors with 1 <= Omega <= 11: {len(V)}")


def lemma_ok(**kw):
    worst = -99
    for v in V:
        k = sum(v); w = W_of(v, **kw)
        E = max(w, 0) if k >= 3 else 0
        lhs = w - E; rhs = 7 if k <= 2 else 0
        worst = max(worst, lhs - rhs)
    return worst <= 0, worst


ok, worst = lemma_ok()
check("Lemma 5.1: W - E <= 7*1_{Omega<=2} on all occupation vectors", ok, f"max(lhs-rhs)={worst}")
pos2 = sorted({(v, W_of(v)) for v in V if sum(v) == 2 and W_of(v) > 0})
print("  Omega=2 class pairs with W>0 (the P_2 allowance):",
      ", ".join(f"{''.join('ABCDE'[i]*v[i] for i in range(5))}:{w}" for v, w in pos2))
print("  Omega=1: W =", {''.join('ABCDE'[i] * v[i] for i in range(5)): W_of(v) for v in V if sum(v) == 1})
# expansion (5.4): W = 6 + 1_{r=0} - 4 S3 - 2(S4+S5+S6) - S7 + 2 S8 + 2 S9 + S10 + SBB  (per integer)


def expansion(v, wrong=False):
    v1, v2, v3, v4, v5 = v
    S3 = v1 + v2; S456 = v3 + v4; S7 = v3
    S8 = comb(v1, 2); S9 = v2 * v1; S10 = v3 * v1; SBB = comb(v2, 2)
    if wrong:   # drop the '-1' bookkeeping: r(r-1) -> r^2 counted as 2*S8 + r
        S8 = comb(v1, 2) + v1 / 2
    return 6 + (1 if v1 == 0 else 0) - 4 * S3 - 2 * S456 - S7 + 2 * S8 + 2 * S9 + S10 + SBB


check("(5.4) expansion equals W(v) for every occupation vector",
      all(expansion(v) == W_of(v) for v in V))
control("Lemma 5.1 with base coefficient 6 -> 7", lemma_ok(six=7)[0])
control("(5.4) identity with the '-1' in r(d+s-r-1) dropped", all(expansion(v, wrong=True) == W_of(v) for v in V))

# ---------------------------------------------------------------- C. sieve functions
print("\n=== C. Linear sieve functions (normalized: sF=1 on [1,3], sf=0 on [0,2]) ===")


def sieve_tables(n, smax=12):
    h = 1.0 / n
    N = smax * n + 1
    s = np.arange(N) * h
    A = np.ones(N); B = np.zeros(N)       # A = s*Fn, B = s*fn
    for i in range(2 * n + 1, N):         # B' = A(s-1)/(s-1) for s>2 ; A' = B(s-1)/(s-1) for s>3
        j = i - n
        B[i] = B[i - 1] + 0.5 * h * (A[j - 1] / s[j - 1] + A[j] / s[j]) if s[j - 1] >= 1 else 0.0
        if i > 3 * n:
            A[i] = A[i - 1] + 0.5 * h * (B[j - 1] / s[j - 1] + B[j] / s[j])
    return s, A, B


def at(tab, n, x):
    s, A, B = tab
    i = int(round(x * n)); return A[i], B[i]


vals = {}
for n in (500, 1000, 2000):
    tab = sieve_tables(n)
    vals[n] = {x: at(tab, n, x) for x in (4.0, 5.0, 10.0)}


def rich(x, which):
    a1, a2, a3 = (vals[n][x][which] for n in (500, 1000, 2000))
    r1 = (4 * a2 - a1) / 3; r2 = (4 * a3 - a2) / 3
    return r2, abs(r2 - r1)


A4, eA4 = rich(4.0, 0)
A4_exact = 1 + mp.quad(lambda u: mp.log(u - 2) / (u - 1), [3, 4])
check("grid A(4)=4F(4) agrees with mpmath closed form 1+int_3^4 log(u-2)/(u-1)",
      abs(A4 - float(A4_exact)) < 1e-11, f"grid {A4:.14f} vs {mp.nstr(A4_exact, 15)}")
B4, _ = rich(4.0, 1)
check("grid B(4)=4f(4) = log 3", abs(B4 - float(mp.log(3))) < 1e-11)
A5_exact = 1 + mp.quad(lambda u: mp.log(u - 2) / (u - 1), [3, 4, 5])
A5, _ = rich(5.0, 0)
check("grid A(5) agrees with mpmath (A' = log(s-2)/(s-1) on [3,5])", abs(A5 - float(A5_exact)) < 1e-11)
A10, eA = rich(10.0, 0); B10, eB = rich(10.0, 1)
D10 = (A10 - B10) / 10
lim = float(mp.exp(-mp.euler) / 2)
print(f"  normalized F(10) = {A10/10:.14f}, f(10) = {B10/10:.14f}, limit e^-gamma/2 = {lim:.14f}")
print(f"  D(10) = F(10)-f(10) normalized = {D10:.6e} (Richardson spread {max(eA, eB)/10:.1e});"
      f" unnormalized x 2e^gamma = {D10*2*float(mp.exp(mp.euler)):.6e}")
check("printed D(10) <= 6.07699e-9 is a valid upper bound for the normalized D(10)",
      D10 + max(eA, eB) / 10 <= 6.07699e-9, f"margin {6.07699e-9 - D10:.2e}")
check("printed D(10) bound also valid in the unnormalized convention (2e^gamma D)",
      D10 * 2 * float(mp.exp(mp.euler)) <= 6.07699e-9,
      "printed value is an enclosure width from directed tables, about 60x the true normalized D(10)")
control("perturbed bound D(10) <= 1.0e-10 (below the computed value)", D10 - max(eA, eB) / 10 <= 1.0e-10)
# Q_F(s) = A(s) - s*f(s-1) on [3,4]; Sect. 7 lower bounds on [1,3],[3,13/4],...,[15/4,4]
QF = lambda x: A4_exact if x == 4 else (1 + mp.quad(lambda u: mp.log(u - 2) / (u - 1), [3, x])) - x * mp.log(x - 2) / (x - 1)
table = [(mp.mpf(3), Fr(1)), (mp.mpf(13) / 4, Fr(23, 36)), (mp.mpf(7) / 2, Fr(3, 10)),
         (mp.mpf(15) / 4, Fr(2, 11)), (mp.mpf(4), Fr(1, 15))]
qok = True
for x, lb in table:
    q = QF(float(x)) if x != 4 else A4_exact - 4 * mp.log(2) / 3
    if x == 3:
        q = mp.mpf(1)
    qok &= q >= mp.mpf(lb.numerator) / lb.denominator
    print(f"  Q_F({mp.nstr(x,4)}) = {mp.nstr(q, 10)}  >=  {lb} = {float(lb):.6f}")
check("Sect. 7 Q_F lower bounds (right endpoints, Q_F nonincreasing)", qok)
q134 = QF(3.25)
control("Q_F(13/4) >= 7/10 (perturbed table entry, above the true value)", q134 >= mp.mpf(7) / 10)
# (4.4) reference term: 4F(Theta/rho)/rho <= (4/Theta)(1+(Theta/rho-3)^2/4), Theta=299/500, rho=19/96
Th = mp.mpf(299) / 500; rho = mp.mpf(19) / 96; sr = Th / rho
ref = 4 * ((1 + mp.quad(lambda u: mp.log(u - 2) / (u - 1), [3, sr])) / sr) / rho
refb = 4 / Th * (1 + (sr - 3) ** 2 / 4)
check("(4.4) initial reference term bound 4F(Th/rho)/rho <= (4/Th)(1+(Th/rho-3)^2/4)", ref <= refb,
      f"{mp.nstr(ref, 10)} <= {mp.nstr(refb, 10)}")

# ---------------------------------------------------------------- D. J by Monte Carlo
print("\n=== D. Correction mass J (6.2), cost of the quadratic term, HL / parity-model test of L ===")
al, be, d0, sg, ta = 0.09, 0.155, 25 / 128, 0.232, 0.29
rng = np.random.default_rng(20261204)


def W_arr(t, binom=True):
    r = (t < be).sum(1); d = (t < d0).sum(1); s = (t < sg).sum(1); tt = (t < ta).sum(1)
    w = 6 + (r == 0) - 2 * tt - d - s + r * (d + s - r - 1)
    if binom:
        w = w + (d - r) * (d - r - 1) // 2
    return w.astype(float)


def masses(k, nsamp, chunk=400000):
    """(1/k!) int_{t_i>=al, sum t=1} g(W) dt_1..dt_{k-1}/prod t  for several g; returns mean, se."""
    vol = (1 - k * al) ** (k - 1) / factorial(k - 1)
    acc = {key: [] for key in ("pos", "pos0", "pos7", "signed", "count")}
    done = 0
    while done < nsamp:
        m = min(chunk, nsamp - done)
        t = al + (1 - k * al) * rng.dirichlet(np.ones(k), size=m)
        inv = 1.0 / t.prod(1)
        w = W_arr(t); w0 = W_arr(t, binom=False)
        acc["pos"].append(np.maximum(w, 0) / 7 * inv)
        acc["pos0"].append(np.maximum(w0, 0) / 7 * inv)
        acc["pos7"].append(np.maximum(w + 1, 0) / 7 * inv)
        acc["signed"].append(w / 7 * inv)
        acc["count"].append(inv)
        done += m
    out = {}
    for key, lst in acc.items():
        a = np.concatenate(lst)
        out[key] = (vol * a.mean() / factorial(k), vol * a.std() / np.sqrt(len(a)) / factorial(k))
    return out


Mk = {}
for k in range(3, 12):
    Mk[k] = masses(k, 6_000_000 if k <= 5 else 1_000_000)
J_mc = sum(Mk[k]["pos"][0] for k in Mk); J_se = np.sqrt(sum(Mk[k]["pos"][1] ** 2 for k in Mk))
J0_mc = sum(Mk[k]["pos0"][0] for k in Mk); J0_se = np.sqrt(sum(Mk[k]["pos0"][1] ** 2 for k in Mk))
for k in range(3, 8):
    print(f"  k={k}: J_k = {Mk[k]['pos'][0]:.6f} +- {Mk[k]['pos'][1]:.1e}   signed W/7 mass = "
          f"{Mk[k]['signed'][0]:+.6f}   tuple mass = {Mk[k]['count'][0]:.6f}")
print(f"  J (MC) = {J_mc:.6f} +- {J_se:.1e}   printed upper bound 0.473563690")
check("printed J bound >= MC estimate - 4se (valid upper bound)", 0.473563690 >= J_mc - 4 * J_se)
check("printed J bound is tight: within 0.5% of the MC estimate", abs(0.473563690 - J_mc) < 0.005 * J_mc)
J7 = sum(Mk[k]["pos7"][0] for k in Mk)
control("printed J bound >= J for the perturbed weight (base coefficient 6 -> 7)", 0.473563690 >= J7,
        f"J7 = {J7:.4f}")
print(f"  J without the binomial term (MC) = {J0_mc:.6f} +- {J0_se:.1e}")
dJ = J_mc - J0_mc
net = T["SBB"] / 7 - float(K) * dJ
print(f"  quadratic term: gain SBB/7 = {T['SBB']/7:.5f}, cost K*dJ = {float(K)*dJ:.5f}, "
      f"net = {net:+.5f} H_N  (first-order; other terms held fixed)")
check("the quadratic refinement is net positive at first order", net > 0)
# Hardy-Littlewood truth and parity models for the signed A-side sum L (units H_N):
# under HL, #{p: N-p in a box of k-prime products} ~ 2 H_N * tuple mass.
def W_pair(t1):
    t2 = 1 - t1
    v = [0] * 5
    for t in (t1, t2):
        idx = 0 if t < be else 1 if t < d0 else 2 if t < sg else 3 if t < ta else 4
        v[idx] += 1
    return W_of(tuple(v))


brk = sorted({al, be, d0, sg, ta, 1 - ta, 1 - sg, 1 - d0, 1 - be, 0.5})
brk = [x for x in brk if al <= x <= 0.5]
M2 = sum(mp.quad(lambda t: W_pair(float(t)) / 7 / (t * (1 - t)), [a, c]) for a, c in zip(brk[:-1], brk[1:]))
S_sig = {k: Mk[k]["signed"][0] for k in Mk}
L_HL = 2 * (1 + float(M2) + sum(S_sig.values()))
L_even = 2 * (2 * float(M2) + 2 * sum(S_sig[k] for k in Mk if k % 2 == 0))
L_odd = 2 * (2 * 1 + 2 * sum(S_sig[k] for k in Mk if k % 2 == 1))
print(f"  semiprime signed mass M2 = {mp.nstr(M2, 10)};  L_HL = {L_HL:.4f}, L_even(1+lambda) = {L_even:.4f}, "
      f"L_odd(1-lambda) = {L_odd:.4f}; printed L = 5.20025515")
check("printed L <= HL-predicted value of the same signed sum", 5.20025515 <= L_HL)
check("printed L <= parity model 1+lambda (no prime N-p)", 5.20025515 <= L_even)
check("printed L <= parity model 1-lambda (no semiprime N-p)", 5.20025515 <= L_odd)
Je = sum(Mk[k]["pos"][0] for k in Mk if k % 2 == 0)
Jo = sum(Mk[k]["pos"][0] for k in Mk if k % 2 == 1)
print(f"  J_even = {Je:.5f}, J_odd = {Jo:.5f};  even world bound L - 2K J_even = {5.20025515 - 2*float(K)*Je:.4f};"
      f"  odd world bound L - 2K J_odd = {5.20025515 - 2*float(K)*Jo:.4f}")
se_d = 4 * float(np.sqrt(sum(Mk[k]["signed"][1] ** 2 for k in Mk)))  # [audit, S79] real se of L_even - L_odd
print(f"  |L_even - L_odd| = {abs(L_even-L_odd):.1e}, MC se = {se_d:.1e} (parity balance of the HL main terms)")
check("parity balance: |L_even - L_odd| < 3 se (MC)", abs(L_even - L_odd) < 3 * se_d)
# [audit, S79] the switched-sum inputs stay true in both model worlds: 4 J_even, 4 J_odd <= K J
check("model worlds keep the switched bound true: 4 J_even <= K J and 4 J_odd <= K J",
      4 * Je <= float(K) * J_mc and 4 * Jo <= float(K) * J_mc, f"4Je={4*Je:.3f}, 4Jo={4*Jo:.3f}, KJ={float(K)*J_mc:.3f}")
print(f"  HL truth of D_12-weighted sum: Omega=1 part 2.0, Omega=2 part 2*M2+ = "
      f"{2*float(sum(mp.quad(lambda t: max(W_pair(float(t)),0)/7/(t*(1-t)), [a, c]) for a, c in zip(brk[:-1], brk[1:]))):.4f}")

# ---------------------------------------------------------------- E. twin transfer: level caps
print("\n=== E. Level caps: Goldbach (a = N) vs twins (a = -2), Lichtman arXiv:2309.08522 ===")
th = Fr(7, 32)
lev_tw = (5 - 4 * th) / (8 - 6 * th); lev_gb = (5 - th) / 8
mu0 = (1 - th) / (4 - 3 * th); mu1 = (1 - th) / 4
print(f"  levels: twin (|a|<x^eps) {lev_tw} = {float(lev_tw):.5f}; Goldbach (|a|<x^(1+eps)) {lev_gb} = {float(lev_gb):.5f}")
check("Lichtman Thm 1.7 levels 66/107 and 153/256 at theta = 7/32", lev_tw == Fr(66, 107) and lev_gb == Fr(153, 256))
check("breakpoints mu0 = 25/107 (twin), mu1 = 25/128 (Goldbach) = d0 of the preprint", mu0 == Fr(25, 107) and mu1 == Fr(25, 128))
tw_aff = lambda t: (1 - (Fr(3, 2) - 2 * th) * t) / (1 + th)     # Lichtman (7.11), t > mu0
gb_aff = lambda t: 1 - (th + 3 * t) / 2                          # Lichtman (7.2) alpha=1, t > mu1
check("(32-34t)/39 = twin cap (7.11) and 57/64-3t/2 = Goldbach cap at theta=7/32",
      all(tw_aff(Fr(i, 97)) == (32 - 34 * Fr(i, 97)) / 39 and gb_aff(Fr(i, 97)) == Fr(57, 64) - Fr(3, 2) * Fr(i, 97)
          for i in range(98)))
v_gb = lambda t: min((1 + t) / 2, (32 - 34 * t) / 39, Fr(57, 64) - Fr(3, 2) * t)   # preprint (3.6)
v_tw = lambda t: min((1 + t) / 2, (32 - 34 * t) / 39, 1 - Fr(3, 2) * t)            # [audit, S79] Lichtman (6.2), alpha = 0
v_tw_wrong = lambda t: min((1 + t) / 2, (32 - 34 * t) / 39)                      # card's first version (entry dropped)
grid = [Fr(i, 2000) for i in range(0, 1001)]
check("v_twin(t) >= v_Goldbach(t) on [0,1/2] (exact grid, step 1/2000)", all(v_tw(t) >= v_gb(t) for t in grid))
control("reverse inequality v_Goldbach >= v_twin everywhere", all(v_gb(t) >= v_tw(t) for t in grid))
control("[audit, S79] the dropped-entry cap agrees with Lichtman (6.2) beyond t = 2/7", all(v_tw_wrong(t) == v_tw(t) for t in grid))
r_gb = Fr(57, 224); r_tw = Fr(2, 7)
check("square-test endpoints: v_Gb(t)=2t at 57/224, v_tw(t)=2t at 2/7",
      v_gb(r_gb) == 2 * r_gb and v_tw(r_tw) == 2 * r_tw)
for t in (Fr(1, 5), Fr(1, 4), Fr(57, 224), Fr(2, 7)):
    print(f"  t={float(t):.4f}: v_Gb={float(v_gb(t)):.4f}  v_tw={float(v_tw(t)):.4f}")
print("  verbatim transfer (same caps, C(N) -> C_2): pi_12(x) >= 1.98819 C2 x/log^2 x = "
      f"{1.98819/2:.5f} Pi(x), Pi = 2 C2 x/log^2 x")
check("verbatim transfer is below Wu 2004 (1.104 Pi) and R. Li v4 (1.2759 Pi)", 1.98819 / 2 < 1.104 < 1.2759)
print(f"  Lichtman upper-bound constants in H-units: Goldbach 2*3.3907 = {2*3.3907:.4f} (vs K = 6.78273257),"
      f" twins 2*3.2290 = {2*3.2290:.4f}")

print(f"\nSUMMARY: {sum(RESULTS)} PASS, {len(RESULTS)-sum(RESULTS)} FAIL, runtime {time.time()-T0:.1f} s")
