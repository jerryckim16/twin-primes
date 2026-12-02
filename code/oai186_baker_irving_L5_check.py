#!/usr/bin/env python3
"""Checks for Baker-Irving [2] Lemma 5 ("Type I" sums, smooth moduli), as referred to by [8] footnote 4.

[2]  = R.C. Baker, A.J. Irving, "Bounded intervals containing many primes", arXiv:1505.01815v1
       (SHA-256 eafa5de75e20a226bb151fce3463de2248c05d2d455410717f1371adb0a5ef9e), pp. 3-7 (Def 1, (1.4),
       Lemmas 3-5).
[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930), p. 11
       (Lemma 2.20, (2.19)), pp. 12-13 (Prop 2.22 and proof, footnote 4).
[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c), Def 2.6 (p. 10), Thm 2.8 (p. 11),
       Lemma 2.10(iii) (p. 12), Lemma 3.4 (p. 19), Type 0 case (pp. 21-22).
[19] = J. Stadlmann, arXiv:2309.00425v3 (SHA-256 d356514b...e9ea399), Lemma 18 (pp. 34-35), Lemma 20 (p. 37).
Card: notes/oai186-baker-irving-L5-check.md.

Run: /usr/bin/python3 -I code/oai186_baker_irving_L5_check.py > code/oai186_baker_irving_L5_check.out
Standard library only, no network, deterministic (seed 20261202).

Everything is exact: integers and Fractions.  Linear constraints in (w, d, s, eta) (w = varpi, d = delta,
s = sigma) are represented as dicts {variable: Fraction} with key 1 for the constant term, and identities
between them are checked coefficient by coefficient.

A negative control evaluates a deliberately wrong variant; it is reported "control OK" when the wrong variant is
refuted, and counts as a failure otherwise.
"""
import math
import random
import sys
import time
from fractions import Fraction as F

T0 = time.time()
random.seed(20261202)
N_CHECKS = 0
N_FAIL = 0
N_CTRL = 0


def check(cid, ok, text):
    global N_CHECKS, N_FAIL
    N_CHECKS += 1
    if not ok:
        N_FAIL += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {cid}: {text}")
    sys.stdout.flush()


def control(cid, wrong_holds, text):
    """wrong_holds: truth value of the WRONG statement; it must be False."""
    global N_CTRL, N_FAIL
    N_CTRL += 1
    if wrong_holds:
        N_FAIL += 1
    print(f"[{'control OK (wrong variant fails)' if not wrong_holds else 'CONTROL BROKEN'}] {cid}: {text}")
    sys.stdout.flush()


# ------------------------------------------------------------------ linear forms
def lf(**kw):
    """Linear form; keyword 'c' is the constant term."""
    out = {}
    for k, v in kw.items():
        out[1 if k == "c" else k] = F(v)
    return out


def add(*forms):
    out = {}
    for f in forms:
        for k, v in f.items():
            out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v != 0}


def scal(a, f):
    return {k: F(a) * v for k, v in f.items() if F(a) * v != 0}


def subst(f, var, g):
    """Substitute variable var := linear form g in f."""
    out = {k: v for k, v in f.items() if k != var}
    return add(out, scal(f.get(var, 0), g))


def ev(f, **vals):
    return sum((v if k == 1 else v * F(vals[k])) for k, v in f.items())


def eq(f, g):
    return add(f, scal(-1, g)) == {}


ONE = lf(c=1)
# varpi_0(eta) := 7/600 + 17 eta/240, so that theta_0(eta) = 1/2 + 2 varpi_0(eta) ([2] (1.4), p. 3)
W0 = lf(c=F(7, 600), eta=F(17, 240))
THETA0 = add(lf(c=F(1, 2) + F(7, 300)), lf(eta=F(17, 120)))
GAMMA0 = add(lf(c=F(199, 600)), lf(eta=F(119, 240)))      # Lemma 5's lower bound exponent for N
SIG4 = add(lf(c=F(1, 10)), lf(eta=-1))                    # sigma = 1/10 - eta in Lemma 4

# ------------------------------------------------------------------ Part A: [2] Lemmas 4-5 bookkeeping
print("Part A: [2] Lemma 4 (p. 6-7) and Lemma 5 (p. 7) constants, exact linear-form identities")

check("A1", eq(add(lf(c=F(1, 2)), scal(2, W0)), THETA0),
      "(1.4): theta_0(eta) = 1/2 + 7/300 + 17 eta/120 = 1/2 + 2 varpi_0(eta), varpi_0 = 7/600 + 17 eta/240")

# A2: [15] Thm 2.8(iii) first condition at sigma = 1/10 - eta:
#     1 - (160/3)w - 16d - (34/9)(1/10 - eta) = (160/3)(7/600 - 3d/10 + 17 eta/240 - w)
lhs = add(ONE, lf(w=F(-160, 3), d=-16), scal(F(-34, 9), SIG4))
rhs = scal(F(160, 3), add(lf(c=F(7, 600), d=F(-3, 10), eta=F(17, 240)), lf(w=-1)))
check("A2", eq(lhs, rhs), "Lemma 4: (160/3)w + 16d + (34/9)s < 1 at s = 1/10 - eta  <=>  w < 7/600 - 3d/10 + 17eta/240")
wrong = scal(F(160, 3), add(lf(c=F(7, 600), d=F(-3, 10), eta=F(17, 120)), lf(w=-1)))
control("A2N", eq(lhs, wrong), "same with 17eta/120 (the theta-coefficient) in place of 17eta/240: identity fails")

# A3: second condition of Thm 2.8(iii): 1 - 64w - 18d - 2s = 64(1/80 - 9d/32 + eta/32 - w)
lhs = add(ONE, lf(w=-64, d=-18), scal(-2, SIG4))
rhs = scal(64, add(lf(c=F(1, 80), d=F(-9, 32), eta=F(1, 32)), lf(w=-1)))
check("A3", eq(lhs, rhs), "Lemma 4: 64w + 18d + 2s < 1 at s = 1/10 - eta  <=>  w < 1/80 - 9d/32 + eta/32")

# A4: (1/80 + eta/32) - (7/600 + 17eta/240) = (19/480)(2/95 - eta): second weaker than first iff eta < 2/95 (d -> 0)
diff = add(lf(c=F(1, 80), eta=F(1, 32)), scal(-1, W0))
check("A4", eq(diff, scal(F(19, 480), lf(c=F(2, 95), eta=-1))),
      "(1/80 + eta/32) - varpi_0(eta) = (19/480)(2/95 - eta): [2]'s 'eta < 2/95' is exact")
# A5: 68w + 14d < 1 <=> w < 1/68 - 7d/34 ; 1/68 - varpi_0 = (17/240)(62/1445 - eta)
check("A5", eq(scal(F(1, 68), add(ONE, lf(w=-68, d=-14))), add(lf(c=F(1, 68), d=F(-7, 34)), lf(w=-1)))
      and eq(add(lf(c=F(1, 68)), scal(-1, W0)), scal(F(17, 240), lf(c=F(62, 1445), eta=-1))),
      "Lemma 4 / Thm 2.8(iv): 68w + 14d < 1 <=> w < 1/68 - 7d/34; 1/68 - varpi_0 = (17/240)(62/1445 - eta)")
# A6: case 1: (3/5 - eta) - theta_0 = (137/120)(46/685 - eta)
c1 = add(lf(c=F(3, 5), eta=-1), scal(-1, THETA0))
check("A6", eq(c1, scal(F(137, 120), lf(c=F(46, 685), eta=-1))),
      "Lemma 5 case 1: theta_0(eta) < 3/5 - eta  <=>  eta < 46/685 (exact)")
control("A6N", eq(c1, scal(F(137, 120), lf(c=F(46, 658), eta=-1))),
        "with 46/658 (digit swap) in place of 46/685: identity fails")
# A7: case 3: 1/4 + 7 varpi_0(eta) = 199/600 + 119 eta/240
check("A7", eq(add(lf(c=F(1, 4)), scal(7, W0)), GAMMA0),
      "Lemma 5 case 3: 1/4 + 7 varpi_0(eta) = 199/600 + 119eta/240 (Lemma 5's hypothesis on N)")
control("A7N", eq(add(lf(c=F(1, 4)), scal(7, W0)), add(lf(c=F(199, 600)), lf(eta=F(119, 120)))),
        "with 119eta/120: identity fails")
# A8: Lemma 3 (2.2) with s = 1/2 - g: 1 - 4s - 28w - 8d = 4(g - 1/4 - 7w - 2d)
lhs = add(ONE, scal(-4, lf(c=F(1, 2), g=-1)), lf(w=-28, d=-8))
check("A8", eq(lhs, scal(4, lf(g=1, c=F(-1, 4), w=-7, d=-2))),
      "Lemma 3 (2.2) at sigma = 1/2 - gamma  <=>  gamma > 1/4 + 7w + 2d (the 'N >= x^{1/4+7w+2d}' of case 3)")
# A9: Type I/II split inside Lemma 4: s - 2 varpi_0 = (137/120)(46/685 - eta) (same constant as case 1)
check("A9", eq(add(SIG4, scal(-2, W0)), scal(F(137, 120), lf(c=F(46, 685), eta=-1))),
      "[15] Def 2.6 Type I^(4) range [1/2 - s, 1/2 - 2w - c] nonempty iff s > 2w; at s = 1/10 - eta, w = varpi_0: "
      "iff eta < 46/685")
# A10: ordering of the eta bounds
bounds = [F(2, 95), F(62, 1445), F(46, 685), F(1, 10)]
check("A10", bounds == sorted(bounds) and F(2, 95) < F(1, 10),
      f"2/95 = {float(bounds[0]):.6f} < 62/1445 = {float(bounds[1]):.6f} < 46/685 = {float(bounds[2]):.6f} "
      f"< 1/10: Lemma 5's eta < 2/95 implies all others (sigma = 1/10 - eta > 0, case-3 range <= 1/2)")

# A11: coverage of N = x^g, g in [gamma_0(eta), 1], by the three cases (exact grid + random rationals)
def case_of(g, eta):
    out = []
    if g >= F(3, 5) - eta:
        out.append(1)
    if F(2, 5) + eta <= g <= F(3, 5) - eta:
        out.append(2)
    if ev(GAMMA0, eta=eta) <= g <= F(2, 5) + eta:
        out.append(3)
    return out


etas = [F(k, 9500) for k in range(0, 200)] + [F(2, 95) - F(1, 10 ** 9)]
uncovered = 0
npts = 0
for eta in etas:
    g0 = ev(GAMMA0, eta=eta)
    pts = [g0, F(2, 5) + eta, F(1, 2), F(3, 5) - eta, F(1)] + [g0 + (1 - g0) * F(k, 400) for k in range(401)]
    pts += [g0 + (1 - g0) * F(random.randint(0, 10 ** 6), 10 ** 6) for _ in range(40)]
    for g in pts:
        npts += 1
        if not case_of(g, eta):
            uncovered += 1
check("A11", uncovered == 0, f"cases 1-3 cover every g in [gamma_0(eta), 1] ({npts} exact points, {len(etas)} eta "
                             f"values in [0, 2/95))")
# control: drop case 2 (Lemma 4): the band (2/5 + eta, 3/5 - eta) is uncovered
unc2 = sum(1 for eta in etas[:20] for g in [F(1, 2), F(11, 20)]
           if not [c for c in case_of(g, eta) if c != 2])
control("A11N", unc2 == 0, f"without case 2 (Lemma 4) the points g = 1/2, 11/20 are uncovered ({unc2} of 40)")

# A12: in case 2 the SHORTER factor lies in [2/5 + eta, 1/2] (Lemma 4's N-range, the Type I^(4) + Type II^(1)
#      ranges of [15] Def 2.6); it is psi (smooth, SW by [15] Lemma 3.4(iii)) iff g <= 1/2, and alpha iff g > 1/2.
ok12 = True
n_alpha = n_psi = 0
for eta in etas:
    lo, hi = F(2, 5) + eta, F(3, 5) - eta
    for k in range(201):
        g = lo + (hi - lo) * F(k, 200)
        short = min(g, 1 - g)
        if not (F(2, 5) + eta <= short <= F(1, 2)):
            ok12 = False
        if g > F(1, 2):
            n_alpha += 1
        else:
            n_psi += 1
check("A12", ok12 and n_alpha > 0 and n_psi > 0,
      f"case 2: min(g, 1-g) in [2/5+eta, 1/2] always; shorter factor = alpha (needs alpha SW) in {n_alpha} of "
      f"{n_alpha + n_psi} grid points (exactly g > 1/2), = psi otherwise")
control("A12N", all(g <= F(1, 2) for eta in etas for g in [F(3, 5) - eta]),
        "'the smooth factor is always the shorter one in case 2' (no interchange needed): false at g = 3/5 - eta")

# ------------------------------------------------------------------ Part B: [19] Lemma 18(I) parameters
print("Part B: [19] Lemma 18(I) (pp. 34-35): eta = 0.0138825, delta = 1e-10, level 0.5253, gamma >= 0.33856 - delta")
ETA19 = F(138825, 10 ** 7)
D19 = F(1, 10 ** 10)
LEVEL = F(5253, 10 ** 4)
W = (LEVEL - F(1, 2)) / 2                       # = 0.01265 = 253/20000
check("B0", W == F(253, 20000), "level 0.5253 = 1/2 + 2w with w = 0.01265 = 253/20000")
th19 = ev(THETA0, eta=ETA19)
eps19 = th19 - LEVEL
check("B1", eps19 == F(17, 120) * (ETA19 - F(59, 4250)) and eps19 > 0,
      f"theta_0(0.0138825) = 0.5253 + {float(eps19):.6e} (exact {eps19}); room eps = theta_0 - 0.5253 > 0 for Def 1")
check("B2", ETA19 < F(2, 95) and ETA19 < F(62, 1445) and ETA19 < F(46, 685),
      "eta = 0.0138825 < 2/95, 62/1445, 46/685 (Lemma 5's and Lemma 4's hypotheses)")
g19 = ev(GAMMA0, eta=ETA19)
m19 = F(33856, 10 ** 5) - D19 - g19
check("B3", m19 > 0, f"199/600 + 119eta/240 = {float(g19):.12f} < 0.33856 - 1e-10; margin {float(m19):.6e}")
# B4: delta = 1e-10 is admissible in every case of Lemma 5's proof at level 0.5253 (q <= x^0.5253)
s4 = F(1, 10) - ETA19
c_iii1 = 1 - (F(160, 3) * W + 16 * D19 + F(34, 9) * s4)
c_iii2 = 1 - (64 * W + 18 * D19 + 2 * s4)
c_iv = 1 - (68 * W + 14 * D19)
s3 = F(1, 2) - (F(33856, 10 ** 5) - D19)       # Lemma 3 with N >= x^{0.33856 - delta}
c_23 = 1 - (4 * s3 + 28 * W + 8 * D19)
c_1 = (F(3, 5) - ETA19) - LEVEL
check("B4", min(c_iii1, c_iii2, c_iv, c_23, c_1) > 0,
      f"at w = 0.01265, d = 1e-10: Thm 2.8(iii) margins {float(c_iii1):.4e}, {float(c_iii2):.4e}; (iv) "
      f"{float(c_iv):.4e}; Lemma 3 (2.2) {float(c_23):.4e}; case 1 {float(c_1):.4e}")
dmax = (ev(W0, eta=ETA19) - W) * F(10, 3)
check("B5", dmax == F(10, 3) * F(17, 240) * (ETA19 - F(59, 4250)) and D19 < dmax,
      f"Thm 2.8(iii) first condition caps delta at (10/3)(varpi_0(eta) - 0.01265) = {float(dmax):.6e}; 1e-10 is inside")
dbad = F(1, 10 ** 7)
control("B5N", 1 - (F(160, 3) * W + 16 * dbad + F(34, 9) * s4) > 0,
        f"delta = 1e-7 (> {float(dmax):.3e}) in Lemma 4 at eta = 0.0138825, level 0.5253: condition fails")
# B6: [19]'s (q, a) = 1 with arbitrary a vs [2] Def 1's (a, P) = 1: q | P, (q, a) = 1  <=>  q | P' := P/(a, P)
ok6 = True
n6 = 0
for P in [2 * 3 * 5 * 7, 2 * 3 * 5 * 7 * 11, 3 * 5 * 13 * 17, 2 * 7 * 11 * 13 * 19]:
    for a in range(-60, 61):
        Pp = P // math.gcd(a, P)
        A = {q for q in range(1, P + 1) if P % q == 0 and math.gcd(q, a) == 1}
        B = {q for q in range(1, Pp + 1) if Pp % q == 0}
        n6 += 1
        if A != B or math.gcd(a, Pp) != 1:
            ok6 = False
check("B6", ok6, f"{{q | P : (q,a) = 1}} = {{q | P/(a,P)}} and (a, P/(a,P)) = 1 ({n6} pairs (P, a)): [19]'s form "
                 f"reduces to [2] Def 1")

# ------------------------------------------------------------------ Part C: [8]'s numbers
print("Part C: [8] (2.19), Lemma 2.20, Prop 2.22 numbers against Lemma 5's case 3")
CSTAR = F(33856, 10 ** 5)
W8 = F(253, 20000)
eta8 = (W8 - F(7, 600)) * F(240, 17)
check("C1", eta8 == F(59, 4250) and ev(THETA0, eta=eta8) == LEVEL,
      f"varpi_0(eta) = 253/20000 at eta = 59/4250 = {float(eta8):.10f}; theta_0 = 0.5253 exactly")
check("C2", ev(GAMMA0, eta=eta8) == F(1, 4) + 7 * W8 == CSTAR - F(1, 10 ** 5),
      "Lemma 5's N-threshold at that eta = 1/4 + 7w = 0.33855 = c* - 1e-5, i.e. (2.17)'s threshold in [8] at d -> 0")
check("C3", ETA19 > eta8 and ETA19 - eta8 == F(138825, 10 ** 7) - F(59, 4250),
      f"[19]'s eta exceeds 59/4250 by {float(ETA19 - eta8):.4e} (that excess is the room eps of B1)")
control("C3N", ev(THETA0, eta=eta8) > LEVEL,
        "at eta = 59/4250 exactly, theta_0 > 0.5253 (it is equal, so Def 1's x^{theta - eps} falls short of [19]'s "
        "eps-free q <= x^0.5253; [8]'s E_r has x^{1/2+2w-eps}). Negation of C1's equality (audit X7)")

# ------------------------------------------------------------------ Part D: [8] footnote 4 identity
print("Part D: [8] fn 4: mu_{<z} = mu * psi(., z), with psi(1, z) = 1 and P+(1) := 1 (exact, n <= 3000)")
NMAX = 3000
spf = list(range(NMAX + 1))
for i in range(2, int(NMAX ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, NMAX + 1, i):
            if spf[j] == j:
                spf[j] = i


def factor(n):
    fs = []
    while n > 1:
        p = spf[n]
        fs.append(p)
        n //= p
    return fs


MU = [0] * (NMAX + 1)
PPLUS = [1] * (NMAX + 1)
PMINUS = [10 ** 9] * (NMAX + 1)
for n in range(1, NMAX + 1):
    fs = factor(n)
    MU[n] = 0 if len(fs) != len(set(fs)) else (-1) ** len(fs)
    if fs:
        PPLUS[n] = max(fs)
        PMINUS[n] = min(fs)


def psi(n, z):
    return 1 if PMINUS[n] >= z else 0       # n = 1: PMINUS = inf, so psi(1, z) = 1


def conv(f, g, n):
    return sum(f(d) * g(n // d) for d in range(1, n + 1) if n % d == 0)


okD1 = okD2 = True
mism = 0
for z in [2, 3, 4, 5, 7, 10, 11, 13, 30, 31, 100]:
    for n in range(1, NMAX + 1):
        lhs = MU[n] * (1 if PPLUS[n] < z else 0)
        if conv(lambda d: MU[d], lambda e: psi(e, z), n) != lhs:
            okD1 = False
        if conv(lambda d: 1, lambda e: MU[e] * (1 if PPLUS[e] < z else 0), n) != psi(n, z):
            okD2 = False
        # wrong variant: P+(n) <= z
        if conv(lambda d: MU[d], lambda e: psi(e, z), n) != MU[n] * (1 if PPLUS[n] <= z else 0):
            mism += 1
check("D1", okD1, "mu(n) 1_{P+(n) < z} = sum_{de = n} mu(d) psi(e, z) for n <= 3000, 11 values of z")
check("D2", okD2, "inverse form psi(v, z) = sum_{d | v, P+(d) < z} mu(d) (as in [8] Lemma A.8's proof), same range")
control("D1N", mism == 0, f"with P+(n) <= z in place of < z: fails in {mism} (n, z) cases (z prime)")

print(f"runtime {time.time() - T0:.1f} s")
print(f"{N_CHECKS} checks, {N_FAIL} failures, {N_CTRL} controls")
