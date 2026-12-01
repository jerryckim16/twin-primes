#!/usr/bin/env python3
"""Checks for Polymath8a [15] Sec. 5.3, from display (5.19) to the Sigma'_0 display on p. 49 (Cauchy-Schwarz,
expansion of the dispersion square (5.20), n2 = n1 + l r, diagonal term T, (5.22)-(5.24), completion by
Lemma 4.9(ii), main term X, Sigma'_0), as used by [8] App. A (Lemma A.2/(A.3), A.4.2, A.5).

[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c), pp. 44-49 (printed page numbers).
[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930), pp. 4, 6-7,
       10-13, 31-32, 35, 37 (PDF page numbers; Claimed preprint).
Card: notes/oai186-pm53-setup-check.md.

Run: /usr/bin/python3 -I code/oai186_pm53_setup_check.py > code/oai186_pm53_setup_check.out
Standard library only, no network, fixed random seed.

Exactness: every verdict is an exact comparison of integers, Gaussian integers (pairs of ints), Fractions, or
elements of Z[zeta_q] (integer polynomials reduced modulo the cyclotomic polynomial).  Lines marked
"(negative control)" verify that a deliberately WRONG variant FAILS on the data; they count as PASS when the
wrong variant is refuted.  Models are small finite instances: they test the algebra and the counting, never an
asymptotic statement.
"""
import random
import sys
import time
from fractions import Fraction as F
from math import gcd
from itertools import product

T0 = time.time()
RESULTS = []


def check(cid, ok, text, neg=False):
    RESULTS.append((cid, bool(ok), neg))
    tag = "PASS" if ok else "FAIL"
    if neg:
        tag += " (negative control: wrong variant refuted)" if ok else " (negative control NOT refuted)"
    print(f"[{tag}] {cid}: {text}")
    sys.stdout.flush()


rng = random.Random(20261201)


def lcm(a, b):
    return a // gcd(a, b) * b


def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def tau(n):
    c, d = 0, 1
    while d * d <= n:
        if n % d == 0:
            c += 1 if d * d == n else 2
        d += 1
    return c


def units(q):
    return [b for b in range(q) if gcd(b, q) == 1]


# Gaussian integers as (re, im)
def gmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gconj(u):
    return (u[0], -u[1])


def gadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def gscale(k, u):
    return (k * u[0], k * u[1])


G0 = (0, 0)
UNITS4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# ================================================================ Part A: (5.18) -> (5.19)
print("== Part A: reduction to (5.19) ([15] pp. 45-47) ==")

# A1: Delta = Delta1 + Delta2, and Delta1(f; a (qr)) = phi(P)^{-1} sum_{b (P)*} Delta0(f; a, a, b)  (CRT step, p. 46)
P = 2 * 3 * 5 * 7 * 11
X1 = 4000
f = [0] + [rng.randint(-9, 9) for _ in range(X1)]
UP = units(P)
bad = 0
badN = 0
ntri = 0
for (q, r) in [(5, 6), (35, 2), (77, 3), (7, 30), (55, 21), (1, 6), (385, 1)]:
    assert gcd(q, r) == 1 and P % (q * r) == 0
    for a in [1, 13, 101, 2309]:
        def S(cond):
            return sum(f[n] for n in range(1, X1 + 1) if cond(n))
        full = S(lambda n: n % (q * r) == a % (q * r))
        Aq = S(lambda n: gcd(n, q) == 1 and n % r == a % r)
        Aqr = S(lambda n: gcd(n, q * r) == 1)
        D1 = F(full) - F(Aq, phi(q))
        D2 = F(Aq, phi(q)) - F(Aqr, phi(q * r))
        Delta = F(full) - F(Aqr, phi(q * r))
        # Delta0(f; a, a, b): sum_{n=a (r), n=a (q)} f - sum_{n=a (r), n=b (q)} f
        byclass = {}
        for n in range(1, X1 + 1):
            if n % r == a % r:
                byclass[n % q] = byclass.get(n % q, 0) + f[n]
        avg = F(0)
        avgN = F(0)
        for b in UP:
            d0 = byclass.get(a % q, 0) - byclass.get(b % q, 0)
            avg += d0
        avgN = avg / phi(q)
        avg = avg / len(UP)
        ntri += 1
        if not (Delta == D1 + D2 and D1 == avg):
            bad += 1
        if D1 != avgN and q > 1:
            badN += 1
check("A1", bad == 0, f"Delta = Delta1 + Delta2 and Delta1(f; a (qr)) = phi(P_I)^-1 sum_(b (P_I)*) Delta0(f; a, a, b), "
      f"P_I = 2310, {ntri} (q, r, a) cases, random integer f on [1, {X1}]")
check("A1N", badN > 0, f"variant with phi(q)^-1 in place of phi(P_I)^-1 (b still over (Z/P_I)*) fails in {badN} of "
      f"{ntri - 4} cases with q > 1", neg=True)

# A2: Dirichlet expansion  sum_{n=a (r), n=b (q)} (alpha*beta)(n) = sum_m alpha(m) sum_{n': m n' = a (r), m n' = b (q)} beta(n')
Mm, Nn = 60, 45
alpha = {m: rng.randint(-5, 5) for m in range(Mm, 2 * Mm)}
beta = {n: rng.randint(-5, 5) for n in range(Nn, 2 * Nn)}
conv = {}
for m, am in alpha.items():
    for n, bn in beta.items():
        conv[m * n] = conv.get(m * n, 0) + am * bn
bad = 0
cnt = 0
for (q, r) in [(5, 6), (7, 2), (35, 3), (11, 1)]:
    for a in [1, 17]:
        for b in units(q)[:4]:
            lhs = sum(v for s, v in conv.items() if s % r == a % r and s % q == b % q)
            rhs = sum(am * sum(bn for n, bn in beta.items() if (m * n) % r == a % r and (m * n) % q == b % q)
                      for m, am in alpha.items())
            cnt += 1
            bad += lhs != rhs
check("A2", bad == 0, f"expansion of the Dirichlet convolution under n = a (r), n = b (q): {cnt} cases exact")

# A3: Cauchy-Schwarz step: (sum_r sum_m |alpha(m)| |Y_{r,m}|)^2 <= (sum_r sum_m alpha(m)^2)(sum_r sum_m psi(m) Y_{r,m}^2)
#     for psi >= 1 on supp(alpha) (integer data, c_{q,r} = +-1, so Y integer)
bad = 0
negfail = 0
for trial in range(60):
    Rs = [2, 3, 6] if trial % 2 else [2, 3]
    Qs = [5, 7, 35, 11]
    a = rng.choice([1, 13, 19])
    b1, b2 = rng.sample([1, 2, 3, 4, 8, 9, 16], 2)
    c = {(q, r): rng.choice([1, -1]) for q in Qs for r in Rs}
    al = {m: rng.randint(-4, 4) for m in range(30, 60)}
    be = {n: rng.randint(-4, 4) for n in range(100, 140)}   # supp(beta) disjoint from supp(alpha)
    L = 0
    S2a = 0
    S2Y = 0
    S2Ybad = 0
    for r in Rs:
        for m in al:
            Y = 0
            for q in Qs:
                for n, bn in be.items():
                    if (m * n) % r == a % r:
                        Y += c[(q, r)] * bn * ((1 if (m * n) % q == b1 % q else 0) - (1 if (m * n) % q == b2 % q else 0))
            L += abs(al[m]) * abs(Y)
            S2a += al[m] ** 2
            psi = 1 + (m % 3)       # any psi >= 1 on supp(alpha)
            S2Y += psi * Y * Y
            psibad = 1 if m in be else 0  # ">= 1 on supp(beta)" only (the printed wording): vanishes on supp(alpha)
            S2Ybad += psibad * Y * Y
    if not (L * L <= S2a * S2Y):
        bad += 1
    if L > 0 and not (L * L <= S2a * S2Ybad):
        negfail += 1
check("A3", bad == 0, "Cauchy-Schwarz in (r, m) with weight psi_M >= 1 on supp(alpha): 60 random integer models")
check("A3N", negfail > 0, f"printed wording 'psi_M >= 1 on the support of beta' (p. 47, l. 1) does not suffice: with supp(alpha), "
      f"supp(beta) disjoint, the inequality fails in {negfail} of 60 models (so the condition must be on supp(alpha))", neg=True)

# ================================================================ Part B: (5.20), n2 = n1 + l r, diagonal
print("== Part B: expansion (5.20), the substitution n2 = n1 + l r, the diagonal T ([15] p. 47) ==")

Rs = [2, 3]
Qs = [5, 7, 11, 35, 55, 77]
Mr = range(25, 50)
Nr = range(30, 60)
a = 1
b1, b2 = 2, 3
assert all(gcd(b, 2 * 3 * 5 * 7 * 11) == 1 for b in (a,)) and gcd(b1, 385) == 1 and gcd(b2, 385) == 1
cG = {(q, r): rng.choice(UNITS4) for q in Qs for r in Rs}
bG = {n: (rng.randint(-3, 3), rng.randint(-3, 3)) for n in Nr}
psi = {m: 1 + (m % 2) for m in Mr}


def inner(r, m, bb):
    """sum_{q,n: mn = a (r), mn = bb (q)} c_{q,r} beta(n)"""
    v = G0
    for q in Qs:
        for n in Nr:
            if (m * n) % r == a % r and (m * n) % q == bb % q:
                v = gadd(v, gmul(cG[(q, r)], bG[n]))
    return v


# LHS of (5.19)
LHS = 0
for r in Rs:
    for m in Mr:
        v = G0
        for q in Qs:
            for n in Nr:
                if (m * n) % r == a % r:
                    e = (1 if (m * n) % q == b1 % q else 0) - (1 if (m * n) % q == b2 % q else 0)
                    if e:
                        v = gadd(v, gscale(e, gmul(cG[(q, r)], bG[n])))
        LHS += psi[m] * (v[0] ** 2 + v[1] ** 2)


def Sig(bb1, bb2, conj=True):
    """Sigma(b1,b2) as printed on p. 47 (quadruple sum, conjugates on c_{q2,r} and beta(n2))."""
    tot = G0
    for r in Rs:
        for m in Mr:
            L1 = [(q, n) for q in Qs for n in Nr if (m * n) % r == a % r and (m * n) % q == bb1 % q]
            L2 = [(q, n) for q in Qs for n in Nr if (m * n) % r == a % r and (m * n) % q == bb2 % q]
            for (q1, n1) in L1:
                u = gmul(cG[(q1, r)], bG[n1])
                for (q2, n2) in L2:
                    w = gmul(cG[(q2, r)], bG[n2])
                    if conj:
                        w = gconj(w)
                    tot = gadd(tot, gscale(psi[m], gmul(u, w)))
    return tot


S11, S12, S21, S22 = Sig(b1, b1), Sig(b1, b2), Sig(b2, b1), Sig(b2, b2)
RHS = gadd(gadd(S11, gscale(-1, S12)), gadd(gscale(-1, S21), S22))
check("B1", RHS == (LHS, 0), f"(5.20): LHS of (5.19) = Sigma(b1,b1) - Sigma(b1,b2) - Sigma(b2,b1) + Sigma(b2,b2) exactly "
      f"(Gaussian-integer model, c_(q,r) in {{+-1,+-i}}, complex beta; value {LHS})")
T11 = Sig(b1, b1, conj=False)
T12 = Sig(b1, b2, conj=False)
T21 = Sig(b2, b1, conj=False)
T22 = Sig(b2, b2, conj=False)
RHSn = gadd(gadd(T11, gscale(-1, T12)), gadd(gscale(-1, T21), T22))
check("B1N", RHSn != (LHS, 0), f"variant without complex conjugation differs ({RHSn} vs {LHS}); the conjugates are printed in "
      f"[15] (lost in pdftotext, visible in the page image)", neg=True)


def Sig_l(bb1, bb2):
    """Sigma(b1,b2) after n2 = n + l r, split into l = 0 (T) and l != 0; also returns max |l| used."""
    T = G0
    off = G0
    maxl = 0
    for r in Rs:
        for l in range(-(60 // r) - 1, 60 // r + 2):
            for q1 in Qs:
                for q2 in Qs:
                    cc = gmul(cG[(q1, r)], gconj(cG[(q2, r)]))
                    for n in Nr:
                        n2 = n + l * r
                        if n2 not in bG:
                            continue
                        bb = gmul(bG[n], gconj(bG[n2]))
                        if bb == G0:
                            continue
                        sm = 0
                        for m in Mr:
                            if (m * n) % q1 == bb1 % q1 and (m * n2) % q2 == bb2 % q2 and (m * n) % r == a % r:
                                sm += psi[m]
                        if sm:
                            maxl = max(maxl, abs(l))
                            term = gscale(sm, gmul(cc, bb))
                            if l == 0:
                                T = gadd(T, term)
                            else:
                                off = gadd(off, term)
    return T, off, maxl


T12l, off12, maxl = Sig_l(b1, b2)
check("B2", gadd(T12l, off12) == S12, f"Sigma(b1,b2) re-parametrised by n2 = n + l r (n1 = n2 (r) since (m, r) = 1) equals the "
      f"quadruple sum; max |l| = {maxl} <= (2N - N)/min r = {(len(Nr)) // min(Rs)}")
check("B2b", maxl <= (len(Nr) - 1) // min(Rs), "range 0 <= |l| << L = N/R: |l| <= (CN - cN)/R")

# B3: diagonal: |T| <= max|beta|^2 max psi * sum_{r,q1,q2} #{s in [c x, C x]: s=b1 (q1), s=b2 (q2), s=a (r)} * max tau(s)
Tabs2 = T12l[0] ** 2 + T12l[1] ** 2
bmax2 = max(v[0] ** 2 + v[1] ** 2 for v in bG.values())
smin, smax = min(Mr) * min(Nr), max(Mr) * max(Nr)
taumax = max(tau(s) for s in range(smin, smax + 1))
cntsum = 0
cntbound = F(0)
bad = 0
for r in Rs:
    for q1 in Qs:
        for q2 in Qs:
            mod = r * lcm(q1, q2)
            k = sum(1 for s in range(smin, smax + 1) if s % q1 == b1 % q1 and s % q2 == b2 % q2 and s % r == a % r)
            cntsum += k
            if k > F(smax - smin + 1, mod) + 1:
                bad += 1
            cntbound += F(smax - smin + 1, mod) + 1
bound = bmax2 * max(psi.values()) * taumax * cntsum
check("B3", bad == 0 and Tabs2 <= bound * bound,
      f"diagonal: |T(b1,b2)| <= max|beta|^2 max psi max tau * sum_(r,q1,q2) #(s in class mod r[q1,q2]) and each count <= "
      f"len/(r[q1,q2]) + 1 (|T| = {Tabs2 ** 0.5:.1f} <= {bound}, float display)")

# B3b: exhaustive count lemma #{s in [S1, S2] : s = b1 (q1), s = b2 (q2), s = a (r)} <= (S2-S1+1)/(r [q1,q2]) + 1
bad = 0
badN = 0
cases = 0
sq = [1, 2, 3, 5, 6, 7, 10, 14, 15, 21, 30, 35]
for q1 in sq:
    for q2 in sq:
        for r in [1, 11, 13]:
            if gcd(q1 * q2, r) != 1:
                continue
            for (x1, x2) in [(1000, 1500), (777, 2000)]:
                for bb1 in range(min(q1, 4)):
                    for bb2 in range(min(q2, 4)):
                        k = 0
                        for s in range(x1, x2 + 1):
                            if s % q1 == bb1 and s % q2 == bb2 and s % r == 1 % r:
                                k += 1
                        cases += 1
                        if k > F(x2 - x1 + 1, r * lcm(q1, q2)) + 1:
                            bad += 1
                        if k > F(x2 - x1 + 1, r * q1 * q2) + 1:
                            badN += 1
check("B3b", bad == 0, f"progression count with modulus r[q1,q2] (0 when b1 != b2 mod (q1,q2)), {cases} cases")
check("B3N", badN > 0, f"variant with modulus r q1 q2 (product, not lcm) fails in {badN} cases (q0 > 1)", neg=True)

# B4: sum_{q1,q2 <= Y} 1/[q1,q2] <= H_Y^3 (the x^{o(1)} in the diagonal sum over q1, q2)
def Hn(y):
    return sum((F(1, e) for e in range(1, y + 1)), F(0))


bad = 0
badN = 0
for Y in [10, 30, 60, 90]:
    s = F(0)
    for q1 in range(1, Y + 1):
        t = F(0)
        for q2 in range(1, Y + 1):
            t += F(gcd(q1, q2), q2)
        s += t / q1
    if not s <= Hn(Y) ** 3:
        bad += 1
    if s <= Hn(Y) ** 2 / 2:
        pass
    if not s <= Hn(Y):
        badN += 1
check("B4", bad == 0, "sum_(q1,q2<=Y) 1/[q1,q2] = sum gcd/(q1 q2) <= H_Y^3, Y in {10,30,60,90}")
check("B4N", badN == 4, "variant '<= H_Y' (one log only) fails for all 4 Y", neg=True)

# ================================================================ Part C: (5.22)-(5.24)
print("== Part C: (5.22)-(5.24): one class mod [q1,q2] r, the cutoff C(n) ([15] pp. 47-48) ==")


def count_m(q1, q2, r, n, l, bb1, bb2, aa):
    mod = lcm(q1, q2) * r
    return sum(1 for m in range(mod)
               if (m * n - bb1) % q1 == 0 and (m * (n + l * r) - bb2) % q2 == 0 and (m * n - aa) % r == 0)


def Cpred(q1, q2, r, n, l, bb1, bb2):
    q0 = gcd(q1, q2)
    unit = gcd(n, q1 * r) == 1 and gcd(n + l * r, q2 * r) == 1
    return 1 if unit and (bb1 * (n + l * r) - bb2 * n) % q0 == 0 else 0


# C1: exhaustive on small moduli, random on larger
bad = 0
cases = 0
small = [(q1, q2, r) for q1 in [1, 3, 5, 15] for q2 in [1, 3, 5, 15] for r in [1, 2, 7]]
for (q1, q2, r) in small:
    mod = lcm(q1, q2) * r
    for bb1 in units(q1) or [0]:
        for bb2 in units(q2) or [0]:
            for aa in (units(r) or [0])[:2]:
                for n in range(mod):
                    for l in [-3, -1, 1, 2, 5]:
                        cases += 1
                        if count_m(q1, q2, r, n, l, bb1, bb2, aa) != Cpred(q1, q2, r, n, l, bb1, bb2):
                            bad += 1
big = [(35, 21, 2), (77, 55, 3), (105, 15, 2), (13, 39, 2), (11, 77, 6)]
for (q1, q2, r) in big:
    for _ in range(40):
        bb1 = rng.choice(units(q1))
        bb2 = rng.choice(units(q2))
        aa = rng.choice(units(r))
        n = rng.randrange(1, 10 ** 6)
        l = rng.choice([-7, -2, 1, 3, 11, 35])
        cases += 1
        if count_m(q1, q2, r, n, l, bb1, bb2, aa) != Cpred(q1, q2, r, n, l, bb1, bb2):
            bad += 1
check("C1", bad == 0, f"(5.22)+(5.23): #{{m mod [q1,q2]r : mn=b1 (q1), m(n+lr)=b2 (q2), mn=a (r)}} = "
      f"C(n) * 1[(n,q1 r) = (n+lr, q2 r) = 1] in {{0,1}}, (q1 q2, r) = 1, b's units; {cases} cases")
# C1N: drop (q1, r) = 1
k = count_m(3, 5, 3, 1, 1, 1, 1, 1)
check("C1N", k != Cpred(3, 5, 3, 1, 1, 1, 1) and k > 1,
      f"with (q1, r) > 1 (q1 = r = 3) the m-count mod [q1,q2]r is {k}, not 0/1 (needs q1 r squarefree)", neg=True)

# C2: number of n mod q0 with b1(n+lr) = b2 n (q0) is (b1-b2, q0) if (b1-b2,q0) | b1 l r else 0, = (b1-b2, q0, l) or 0
#     since (q0, r b1) = 1; hence <= (q0, l).  For fixed n, exactly one class of l mod q0.
bad = 0
cases = 0
for q0 in range(1, 61):
    U = units(q0)
    rs = [r for r in [1, 2, 3, 7, 11, 13] if gcd(r, q0) == 1][:3]
    for bb1 in U[:6]:
        for bb2 in U[:6]:
            for r in rs:
                for l in range(-12, 13):
                    if l == 0:
                        continue
                    cnt = sum(1 for n in range(q0) if (bb1 * (n + l * r) - bb2 * n) % q0 == 0)
                    g = gcd(bb1 - bb2, q0)
                    pred = g if (bb1 * l * r) % g == 0 else 0
                    cnt_units = sum(1 for n in range(q0) if gcd(n, q0) == 1 and gcd(n + l * r, q0) == 1
                                    and (bb1 * (n + l * r) - bb2 * n) % q0 == 0)
                    cases += 1
                    if cnt != pred or (pred and pred != gcd(gcd(bb1 - bb2, q0), l)) or cnt_units > gcd(q0, l):
                        bad += 1
                n = rng.randrange(q0) if q0 > 1 else 0
                lc = sum(1 for l in range(q0) if (bb1 * (n + l * r) - bb2 * n) % q0 == 0)
                cases += 1
                if lc != 1:
                    bad += 1
check("C2", bad == 0, f"C(n) is a union of (b1-b2, q0, l r b1) = (b1-b2, q0, l) <= (q0, l) classes mod q0 (or none), and "
      f"one class of l mod q0 for fixed n; q0 <= 60, {cases} cases")
cnt = sum(1 for n in range(15) if (1 * (n + 1 * 15) - 1 * n) % 15 == 0)
check("C2N", cnt > gcd(15, 1), f"with (r, q0) > 1 (r = q0 = 15, l = 1, b1 = b2) the count is {cnt} > (q0, l) = 1", neg=True)

# ================================================================ Part D: completion (Lemma 4.9(ii)) and the main term
print("== Part D: completion by Lemma 4.9(ii) ([15] pp. 29-32, applied p. 48) and X, Sigma'_0 (p. 49) ==")


def pmul(A, B):
    out = [0] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(B):
                out[i + j] += x * y
    return out


def pdivexact(A, B):
    A = A[:]
    out = [0] * (len(A) - len(B) + 1)
    for i in range(len(A) - len(B), -1, -1):
        cf = A[i + len(B) - 1] // B[-1]
        out[i] = cf
        for j, y in enumerate(B):
            A[i + j] -= cf * y
    assert all(v == 0 for v in A)
    return out


CYC = {}


def cyclo(n):
    if n in CYC:
        return CYC[n]
    P_ = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            P_ = pdivexact(P_, cyclo(d))
    CYC[n] = P_
    return P_


def reduce_mod(A, B):
    A = A[:]
    dB = len(B) - 1
    for i in range(len(A) - 1, dB - 1, -1):
        cf = A[i]
        if cf:
            for j, y in enumerate(B):
                A[i - dB + j] -= cf * y
    return A[:dB] + [0] * max(0, dB - len(A))


def zpow(q, k):
    v = [0] * q
    v[k % q] = 1
    return v


def zadd(u, v):
    return [x + y for x, y in zip(u, v)]


def zmul_q(u, v, q):
    out = [0] * q
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v):
                if y:
                    out[(i + j) % q] += x * y
    return out


bad = 0
badN = 0
cases = 0
for q in [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 21, 30]:
    for trial in range(4):
        K = rng.randint(q, 4 * q)
        x0 = rng.randint(-50, 50)
        psiv = {m: rng.randint(0, 6) for m in range(x0, x0 + K)}
        I = [(rng.randint(-5, 5), rng.randrange(q)) for _ in range(rng.randint(1, 8))]
        lhs = sum(ci * sum(pv for m, pv in psiv.items() if (m - ai) % q == 0) for ci, ai in I)
        Mp = sum(psiv.values())
        # q * LHS  ==  sum_h Psi(h) S(h)   in Z[x]/(x^q - 1) then mod Phi_q;  Psi(h) = sum_m psi(m) z^{-mh}, S(h) = sum c_i z^{a_i h}
        tot = [0] * q
        totN = [0] * q
        for h in range(q):
            Psi = [0] * q
            PsiN = [0] * q
            for m, pv in psiv.items():
                Psi[(-m * h) % q] += pv
                PsiN[(m * h) % q] += pv
            Sh = [0] * q
            for ci, ai in I:
                Sh[(ai * h) % q] += ci
            tot = zadd(tot, zmul_q(Psi, Sh, q))
            totN = zadd(totN, zmul_q(PsiN, Sh, q))
        Phi = cyclo(q)
        diff = reduce_mod(zadd(tot, [-q * lhs] + [0] * (q - 1)), Phi)
        diffN = reduce_mod(zadd(totN, [-q * lhs] + [0] * (q - 1)), Phi)
        # h = 0 term equals M' * sum c_i : the main term (M'/q) sum c_i of (4.15)
        h0 = Mp * sum(ci for ci, _ in I)
        cases += 1
        if any(diff) or h0 != sum(psiv.values()) * sum(ci for ci, _ in I):
            bad += 1
        if any(diffN):
            badN += 1
check("D1", bad == 0, f"completion identity behind (4.14)-(4.15): q sum_i c_i sum_m psi(m) 1[m = a_i (q)] = sum_(h mod q) "
      f"Psi(h) sum_i c_i e_q(a_i h), h = 0 term = M' sum_i c_i; exact in Z[zeta_q], {cases} cases, q <= 30")
check("D1N", badN > 0, f"variant with Psi(h) = sum psi(m) e_q(+mh) (wrong sign) fails in {badN} of {cases} cases", neg=True)

# D2: model of Sigma_0: main-term coefficient with C(n) and unit restrictions; coprime part X independent of (b1, b2)
Rs2 = [2, 3]
Qs2 = [5, 7, 11, 35, 55, 77]
Nr2 = range(40, 80)
a2 = 1
cR = {(q, r): rng.choice([1, -1]) for q in Qs2 for r in Rs2}
bR = {n: rng.randint(-3, 3) for n in Nr2}


def Sigma0_coeff(bb1, bb2):
    """sum_r r^-1 sum_{l != 0} sum_{q1,q2} c c / [q1,q2] sum_n beta(n) beta(n+lr) C(n) U(n), split coprime / not."""
    X = F(0)
    Xp = F(0)
    for r in Rs2:
        for l in range(-40, 41):
            if l == 0:
                continue
            for q1 in Qs2:
                for q2 in Qs2:
                    q0 = gcd(q1, q2)
                    s = 0
                    for n in Nr2:
                        n2 = n + l * r
                        if n2 not in bR:
                            continue
                        s += bR[n] * bR[n2] * Cpred(q1, q2, r, n, l, bb1, bb2)
                    if s:
                        w = F(cR[(q1, r)] * cR[(q2, r)] * s, r * lcm(q1, q2))
                        if q0 == 1:
                            X += w
                        else:
                            Xp += w
    return X, Xp


pairs = [(1, 1), (1, 2), (2, 1), (2, 2), (3, 4)]
vals = [Sigma0_coeff(*p) for p in pairs]
check("D2", len(set(v[0] for v in vals)) == 1, f"(structural: Cpred reduces (5.23) mod 1 when q0 = 1; see D2b) coprime part of "
      f"Sigma_0 (the main term X) is the same for (b1,b2) in {pairs} (X coefficient = {float(vals[0][0]):.4f}, float display)")
check("D2N", len(set(v[1] for v in vals)) > 1, "the q0 > 1 part Sigma'_0 does depend on (b1, b2) (so it must be bounded, "
      "not cancelled)", neg=True)
# D2 is structural: Cpred with q0 = 1 reduces the (5.23) congruence mod 1, so the coprime part cannot depend on (b1, b2)
# by construction (audit, 1 Dec 2026).  D2b tests the same fact on the directly enumerated m-count of (5.22)
# (count_m, no use of Cpred), and D2bN shows that the enumeration does see (b1, b2) once q0 > 1.
bad = 0
cases = 0
for (q1, q2, r) in [(3, 5, 2), (5, 7, 2), (3, 7, 4), (15, 7, 2), (5, 21, 4), (1, 15, 7), (11, 3, 2)]:
    assert gcd(q1, q2) == 1 and gcd(q1 * q2, r) == 1
    for aa in units(r)[:2]:
        for n in range(1, 2 * lcm(q1, q2) * r + 1, 3):
            for l in [-4, -1, 1, 3]:
                vals_b = {count_m(q1, q2, r, n, l, bb1, bb2, aa) for bb1 in units(q1) or [0] for bb2 in units(q2) or [0]}
                cases += 1
                if len(vals_b) != 1:
                    bad += 1
check("D2b", bad == 0, f"direct enumeration: for (q1,q2) = 1 the m-count of (5.22) does not depend on the units (b1, b2); "
      f"{cases} (q1,q2,r,a,n,l) cases, all unit pairs each")
depends = 0
for (q1, q2, r) in [(15, 21, 2), (35, 5, 2), (21, 3, 2)]:
    for n in range(1, 40):
        for l in [1, 2, 5]:
            vb = {count_m(q1, q2, r, n, l, bb1, bb2, 1) for bb1 in units(q1)[:4] for bb2 in units(q2)[:4]}
            depends += len(vb) > 1
check("D2bN", depends > 0, f"with q0 = (q1,q2) > 1 the same enumeration depends on (b1, b2) in {depends} cases "
      f"(so D2b is not vacuous)", neg=True)

# D3: [8]'s route for Sigma'_0 (Lemma A.2 with C(n, l) = C(n) U(n)):
#     sum_{0<|l|<=L} sum_n |beta(n) beta(n+lr)| C(n) U(n) <= (floor(2L/q0) + 1) sum |beta|^2   for each (r, q1, q2), q0 > 1
bad = 0
badN = 0
cases = 0
for trial in range(200):
    r = rng.choice([2, 3, 4, 6, 1])
    q0 = rng.choice([5, 7, 11, 35, 13])
    q1 = q0 * rng.choice([1, 17, 19])
    q2 = q0 * rng.choice([1, 23, 29])
    if gcd(q1 * q2, r) != 1:
        continue
    bb1 = rng.choice(units(q1 * q2))
    bb2 = rng.choice(units(q1 * q2))
    Nlo = rng.randint(50, 400)
    bet = {n: rng.randint(-6, 6) for n in range(Nlo, 2 * Nlo)}
    if trial % 5 == 0:
        for n in bet:
            bet[n] = 3          # constant (extremal) data
    Lm = Nlo // r + 1
    lhs = 0
    for l in range(-Lm, Lm + 1):
        if l == 0:
            continue
        for n, bn in bet.items():
            n2 = n + l * r
            if n2 in bet and bn and bet[n2]:
                lhs += abs(bn * bet[n2]) * Cpred(q1, q2, r, n, l, bb1, bb2)
    s2 = sum(v * v for v in bet.values())
    cases += 1
    if lhs > (2 * Lm // q0 + 1) * s2:
        bad += 1
    if lhs > s2:
        badN += 1
check("D3", bad == 0, f"[8]'s replacement of [15]'s Lemma 1.3 step: sum_(0<|l|<=L) sum_n |beta(n)beta(n+lr)| C(n) U(n) <= "
      f"(floor(2L/q0)+1) sum|beta|^2 with C, U exactly as in (5.24) and (5.22); {cases} models")
check("D3N", badN > 0, f"variant dropping the L/q0 term (bound sum|beta|^2) fails in {badN} of {cases} models", neg=True)

# D4: harmonic q0-sum in the Sigma'_0 display: sum_{D0<=q0<=Q} (1/q0)(1 + L/q0) <= H_Q + L/(D0 - 1)
bad = 0
for Q in [50, 200]:
    for D0 in [2, 5, 20]:
        for L in [1, 10, 1000]:
            s = sum((F(1, q0) * (1 + F(L, q0)) for q0 in range(D0, Q + 1)), F(0))
            if s > Hn(Q) + F(L, D0 - 1):
                bad += 1
check("D4", bad == 0, "sum_(D0<=q0<=Q) q0^-1 (1 + L/q0) <= H_Q + L/(D0-1) (gives MN log + (MN^2/R) D0^-1 log)")

# ================================================================ Part E: exponent bookkeeping
print("== Part E: exponent bookkeeping (Fractions; linear forms in w = varpi, d = delta, s = sigma, e = eps) ==")
# linear forms as dicts over keys '1','w','d','s','e','c'


def lf(**kw):
    return {k: F(v) for k, v in kw.items()}


def ladd(*fs):
    out = {}
    for f_ in fs:
        for k, v in f_.items():
            out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v != 0}


def lneg(f_):
    return {k: -v for k, v in f_.items()}


def lsc(c, f_):
    return {k: c * v for k, v in f_.items()}


# E1: Cauchy-Schwarz: (RM)^{1/2} (N^2 M R^-1)^{1/2} = MN  (exponents in log R, log M, log N)
e1 = ladd(lsc(F(1, 2), lf(R=1, M=1)), lsc(F(1, 2), lf(N=2, M=1, R=-1)))
check("E1", e1 == lf(M=1, N=1), "R^(1/2) M^(1/2) (N^2 M R^-1)^(1/2) = MN: (5.19) with log^-A suffices for (5.18)")
e1n = ladd(lf(R=1, M=F(1, 2)), lsc(F(1, 2), lf(N=2, M=1, R=-1)))
check("E1N", e1n != lf(M=1, N=1), "variant with R (not R^(1/2)) from the r-sum does not give MN", neg=True)

# Exponent of x for each quantity.  N = x^n.  (5.12): R in [n - 3e - d, n - 3e]; (5.13): QR in [1/2, 1/2 + 2w].
# E2: (5.14) NQ <= x^{1/2+2w+d+3e}: NQ = N (QR)/R
nq = ladd(lf(n=1), lf(**{'1': F(1, 2), 'w': 2}), lneg(lf(n=1, e=-3, d=-1)))
check("E2", nq == lf(**{'1': F(1, 2), 'w': 2, 'd': 1, 'e': 3}), "(5.14): NQ << x^(1/2+2w+d+3e) from (5.12)-(5.13)")
# E3: (5.15) RQ^2 = (QR)^2/R <= x^{1 + 4w} / x^{n - 3e - d} ; cases (i)-(iii): n >= 1/2 - s
rq2 = ladd(lf(**{'1': 1, 'w': 4}), lneg(lf(n=1, e=-3, d=-1)))
# substitute the lower bound n = 1/2 - s from (5.2): -n -> -(1/2 - s)
rq2_i = ladd(rq2, lf(n=1), lsc(-1, lf(**{'1': F(1, 2), 's': -1})))
check("E3a", rq2_i == lf(**{'1': F(1, 2), 's': 1, 'w': 4, 'd': 1, 'e': 3}),
      "(5.15), cases (i)-(iii): RQ^2 << x^(1/2 + s + 4w + d + 3e), so s + 4w + d < 1/2 is what is needed")
# (i): 54w+15d+5s<1, (ii): 56w+16d+4s<1, (iii): 160/3 w + 16 d + 34/9 s < 1 (and 64w+18d+2s<1)
cases_ = {'(i)': ({'w': F(54), 'd': F(15), 's': F(5)}),
          '(ii)': ({'w': F(56), 'd': F(16), 's': F(4)}),
          '(iii)': ({'w': F(160, 3), 'd': F(16), 's': F(34, 9)})}
ok = True
lines = []
for nm, co in cases_.items():
    k = min(co['s'], co['w'] / 4, co['d'])     # k (s + 4w + d) <= co . (w,d,s) for w,d,s >= 0
    ok &= (1 / k) < F(1, 2)
    lines.append(f"{nm}: s+4w+d < {1 / k}")
check("E3b", ok, "cases (i)-(iii) of Thm 5.1 force s + 4w + d < 1/2 by coefficient domination: " + "; ".join(lines))
# (iv): N >> x^{1/2 - 2w - c}: RQ^2 << x^{1/2 + 6w + d + 3e + c}; need 6w + d < 1/2 from 68w + 14d < 1 (w, d > 0)
rq2_iv = ladd(rq2, lf(n=1), lsc(-1, lf(**{'1': F(1, 2), 'w': -2, 'c': -1})))
check("E3c", rq2_iv == lf(**{'1': F(1, 2), 'w': 6, 'd': 1, 'e': 3, 'c': 1}),
      "(5.15), case (iv): with N >> x^(1/2-2w-c), RQ^2 << x^(1/2 + 6w + d + 3e + c)")
vmax = max(F(6, 68), F(1, 14))   # max of 6w + d on the triangle 68w + 14d <= 1, w, d >= 0 (vertices)
check("E3d", vmax < F(1, 2), f"case (iv): 68w + 14d < 1 gives 6w + d < max(6/68, 1/14) = {vmax} < 1/2")
check("E3N1", not (F(6, 68) < F(1, 14)), "variant '6w + d < 1/14 from 68w + 14d < 1' fails at the vertex w = 1/68 "
      "(6/68 > 1/14): the bound needs both vertices", neg=True)
# The (i)-(iii) route is NOT available in case (iv): sigma is unconstrained there.  Concrete point:
w_, d_, s_ = F(1, 100), F(1, 100), F(49, 100)
check("E3N2", (68 * w_ + 14 * d_ < 1) and not (s_ + 4 * w_ + d_ < F(1, 2)),
      "in case (iv) (68w+14d<1 only, s < 1/2) s + 4w + d < 1/2 can fail (w=d=1/100, s=49/100): (iv) needs the lower bound "
      "N >> x^(1/2-2w-c), which only (iv) has. So '[15] p. 45: For case (i)' must read '(iv)' (MISPRINT)", neg=True)

# E4: diagonal: T << x^{1+o(1)} vs N^2 M R^-1 = x * N/R ; N/R >= x^{3e} ([15]) and x^{2e} ([8] (A.10), A.5)
check("E4", ladd(lf(n=2, m=1), lneg(lf(r=1))) == ladd(lf(n=1, m=1), lf(n=1), lneg(lf(r=1))),
      "N^2 M R^-1 = (NM)(N/R): the diagonal x^(1+o(1)) is beaten iff N/R >= x^c for a fixed c > 0 "
      "([15]: c = 3e; [8] (A.10) and A.5: c = 2e)")

# E5: (5.25) H0 = x^e (QR)^2 (N/R)/(NM): exponents in [4e, 4w + d + 4e]
lo = ladd(lf(e=1), lf(**{'1': 1}), lf(e=3), lf(**{'1': -1}))
hi = ladd(lf(e=1), lf(**{'1': 1, 'w': 4}), lf(e=3, d=1), lf(**{'1': -1}))
check("E5", lo == lf(e=4) and hi == lf(w=4, d=1, e=4), "(5.25): x^(4e) << H0 << x^(4w+d+4e) from (5.12), (5.13), (5.1)")

# E6: Lemma 4.9(ii) range: q M^{-1+e} <= H := x^e q / M iff M^e <= x^e;  (M/q) = x^e / H
# with M = x^mu (mu <= 1): exponent of H minus exponent of q M^(-1+e) = e (1 - mu) >= 0; M/q = x^e / H exactly
ok6 = all(ladd(lf(e=1, q=1, mu=-1), lneg(lf(q=1, mu=-1, emu=1))) == lf(e=1, emu=-1)
          and (eps * (1 - mu)) >= 0 for mu in [F(1, 2), F(3, 5), F(1)] for eps in [F(1, 100), F(1, 10)])
check("E6", ok6,
      "completion: |h| <= q M^(-1+e) is inside |h| <= H = x^e [q1,q2] r/M since M <= x, and M/q = x^e/H")

# E7: [8] A.4.2: R0 Q^2 << x^{1 + 4w + 2e} / x^{gamma - d - 4e}, gamma >= 1/4 + 12w + 4d + 100e  (A.9), (A.10)
a10 = ladd(lf(**{'1': 1, 'w': 4, 'e': 2}), lf(d=1, e=4), lsc(-1, lf(**{'1': F(1, 4), 'w': 12, 'd': 4, 'e': 100})))
check("E7", a10 == lf(**{'1': F(3, 4), 'w': -8, 'd': -3, 'e': -94}),
      "[8] (A.9)-(A.10): R0 Q^2 << x^(3/4 - 8w - 3d - 94e), so (5.15) holds with a power to spare in A.4.2")
# E8: [8] Prop 2.18 (2.14): 48w + 16d + 4s < 1 gives s + 4w + d < 1/4
check("E8", min(F(4), F(48, 4), F(16)) == 4, "[8] (2.14): 4(s + 4w + d) <= 4s + 48w + 16d < 1, so s + 4w + d < 1/4 < 1/2")
# E9: [8] A.5: gamma > 1/4 + 7w + 2d: RQ^2 << x^{1 + 4w + d + O(e) - gamma} < x^{3/4 - 3w - d + O(e)}
a5 = ladd(lf(**{'1': 1, 'w': 4, 'd': 1}), lsc(-1, lf(**{'1': F(1, 4), 'w': 7, 'd': 2})))
check("E9", a5 == lf(**{'1': F(3, 4), 'w': -3, 'd': -1}), "[8] A.5: RQ^2 << x^(3/4 - 3w - d + O(e)) < x")
# E10: [8] Prop 2.16 transcribes [15] Thm 5.1 (i),(ii),(iv); (j,k) choices satisfy j + k = i - 1 (5.10)
p216 = {1: (54, 15, 5), 2: (56, 16, 4), 'II': (68, 14)}
t51 = {1: (54, 15, 5), 2: (56, 16, 4), 'II': (68, 14)}
jk = {'(i)': (1, 0, 0), '(ii)': (2, 1, 0), '(iii)': (4, 1, 2), '(iv)': (1, 0, 0)}
check("E10", p216 == t51 and all(i - 1 == j + k for (i, j, k) in jk.values()),
      "(transcription comparison, not data-sensitive) [8] Prop 2.16 (p. 10) conditions = [15] Thm 5.1 (i),(ii),(iv) as read; Thm 5.8 (j,k) = (0,0),(1,0),(1,2),(0,0) with j+k = i-1")
# E11: [8] order-two example w0 = 1/500, d0 = 1/50, s = 1/10 + small: (2.11) r = 2, (5.15) and Type II hold
w0, d0, s0 = F(1, 500), F(1, 50), F(1, 10) + F(1, 1000)
check("E11", 56 * w0 + 16 * d0 + 4 * s0 < 1 and 68 * w0 + 14 * d0 < 1 and s0 + 4 * w0 + d0 < F(1, 2)
      and F(1, 2) + 2 * w0 == F(63, 125),
      "[8] p. 13 example w0 = 1/500, d0 = 1/50, s = 1/10 + 1/1000: (2.11) r=2, 68w+14d<1, s+4w+d<1/2; 1/2+2w0 = 63/125")
# E12: Sigma'_0 ratio: MN / (MN^2/R) = R/N <= x^{-2e} in [8]
check("E12", ladd(lf(m=1, n=1), lneg(lf(m=1, n=2, r=-1))) == lf(r=1, n=-1),
      "(A.3)/[15] p. 49: MN log^C / (MN^2/R) = (R/N) log^C, and the D0 term gives D0^-1 log^C")

# ================================================================ summary
n = len(RESULTS)
fails = [c for c, ok, _ in RESULTS if not ok]
negs = sum(1 for _, _, ng in RESULTS if ng)
print(f"\nruntime {time.time() - T0:.1f} s")
print(f"{n} checks, {len(fails)} failures, {negs} controls")
