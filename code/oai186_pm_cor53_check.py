#!/usr/bin/env python3
"""Checks for Polymath8a [15] Lemma 5.2 / Corollary 5.3 and its input (1.4), as used by [8] App. A.4.2 (p. 35)
and App. A.5 (p. 37), including the exceptional-moduli / q0 dichotomy "q0 = 1 or q0 >= D0".

[8]  = OpenAI, short_gaps.pdf (SHA-256 456f05e0...0b930), pp. 6-7, 10-11, 32, 35, 37 (Claimed preprint).
[15] = D.H.J. Polymath, "New equidistribution estimates of Zhang type", arXiv:1402.0811v3
       (SHA-256 f4b4556f...b65c), Lemma 1.3 (p. 6-7), Def 2.1 (p. 8), Lemma 2.10 (p. 12), Thm 5.1 (p. 38),
       (5.6)-(5.11), Lemma 5.2, Cor 5.3 (pp. 42-44), p. 48 (q0 dichotomy).
Card: notes/oai186-pm-cor53-check.md.

Run: /usr/bin/python3 -I code/oai186_pm_cor53_check.py > code/oai186_pm_cor53_check.out
Standard library only, no network, fixed random seed.

Exactness: every verdict is an exact comparison of integers or Fractions.  Printed "max ratio" figures are floats
for display only.  Lines marked "(negative control)" test a WRONG variant (a perturbed hypothesis or a dropped
factor); they PASS when the wrong variant is refuted on the data.  Asymptotic statements (x -> infinity) are not
tested numerically: Parts A-C and E test the finite combinatorial steps on models with small D0, Part D the
exponent arithmetic for [8]'s parameters.
"""
import random
import sys
import time
from fractions import Fraction
from math import gcd, isqrt

T0 = time.time()
RESULTS = []


def check(cid, ok, text, neg=False):
    RESULTS.append((cid, bool(ok), neg))
    tag = "PASS" if ok else "FAIL"
    if neg:
        tag += " (negative control: wrong variant refuted on the data)" if ok else " (negative control)"
    print(f"[{tag}] {cid}: {text}")
    sys.stdout.flush()


rng = random.Random(20261202)

# ---------------------------------------------------------------- arithmetic tables
NMAX = 200_000
tau = [0] * (NMAX + 1)
for d in range(1, NMAX + 1):
    for m in range(d, NMAX + 1, d):
        tau[m] += 1
phi = list(range(NMAX + 1))
primes_of = [[] for _ in range(NMAX + 1)]
for p in range(2, NMAX + 1):
    if phi[p] == p:  # p prime
        for m in range(p, NMAX + 1, p):
            phi[m] -= phi[m] // p
            primes_of[m].append(p)
PRIMES = [p for p in range(2, NMAX + 1) if primes_of[p] == [p]]


def squarefree(n):
    r = 1
    for p in primes_of[n]:
        r *= p
    return r == n


def small_part(n, D0):
    """prod_{p | n, p <= D0} p  (the quantity in [15] (5.8))"""
    s = 1
    for p in primes_of[n]:
        if p <= D0:
            s *= p
    return s


def iroot(X, k):
    d = int(round(X ** (1.0 / k)))
    while d ** k > X:
        d -= 1
    while (d + 1) ** k <= X:
        d += 1
    return d


def divisors(n):
    ds = [1]
    for p in primes_of[n]:
        e, pk, new = 0, 1, []
        t = n
        while t % p == 0:
            t //= p
            e += 1
        for j in range(1, e + 1):
            pk *= p
            new += [d * pk for d in ds]
        ds += new
    return sorted(ds)


def dense1(n, y):
    """n in D^(1)(y) of [15] Def 2.1 (p. 8), y a Fraction >= 1: for every 1 <= R <= yn there is r | n with
    R/y <= r <= R.  Equivalent: consecutive divisors satisfy d_{i+1} <= y d_i (1 and n are divisors)."""
    ds = divisors(n)
    return all(ds[i + 1] <= y * ds[i] for i in range(len(ds) - 1))


# ================================================================ Part A: [15] Lemma 5.2 (p. 43)
print("== Part A: [15] Lemma 5.2 (exceptional moduli are rare), finite combinatorial steps ==")
# A1: if prod_{p|d, p<=D0} p > D0^t then d has >= t+1 distinct primes <= D0, hence tau(d) >= 2^{t+1}.
#     ([15]: exp(log^{2/3} x) = D0^{log^{1/3} x}; "d has at least log^{1/3} x prime factors"; tau(d) >= 2^{...}.)
okA1, nA1, ctlA1 = True, 0, 0
for D0 in (3, 5, 7, 10, 13, 30):
    for t in (1, 2, 3):
        thr = D0 ** t
        for d in range(1, NMAX + 1):
            s = small_part(d, D0)
            w = sum(1 for p in primes_of[d] if p <= D0)
            if s > thr:
                nA1 += 1
                okA1 &= (w >= t + 1) and (tau[d] >= 2 ** (t + 1))
            if s >= thr and w <= t:  # the variant with ">=" in (5.8) would need w >= t+1 here too
                ctlA1 += 1
check("A1", okA1, f"s(d) := prod_(p|d, p<=D0) p > D0^t  =>  #{{p|d: p<=D0}} >= t+1 and tau(d) >= 2^(t+1); "
      f"all d <= {NMAX}, D0 in {{3,5,7,10,13,30}}, t <= 3 ({nA1} (d,D0,t) with s > D0^t)")
check("A1N", ctlA1 > 0, f"variant with '>=' in place of '>' in (5.8): s(d) >= D0^t but only <= t small primes "
      f"in {ctlA1} cases (e.g. d = D0 prime, t = 1)", neg=True)

# A2: Markov step  #{D<=d<=2D : tau(d) >= kappa} <= kappa^{-1} sum_{D<=d<=2D} tau(d), and the model E(D) count.
pref_tau = [0] * (NMAX + 1)
for n in range(1, NMAX + 1):
    pref_tau[n] = pref_tau[n - 1] + tau[n]
okA2, nA2, worstA2 = True, 0, 0.0
for D0, t in ((5, 1), (7, 1), (7, 2), (13, 2), (30, 2), (30, 3)):
    thr = D0 ** t
    for D in (50, 300, 1000, 5000, 20000, 90000):
        E = [d for d in range(D, 2 * D + 1) if small_part(d, D0) > thr]
        S = pref_tau[2 * D] - pref_tau[D - 1]
        kappa = 2 ** (t + 1)
        okA2 &= len(E) * kappa <= S
        # and sum_{d<=y} tau(d) = sum_e floor(y/e) <= y*H_y  (the "standard bound" (1.3) with C = 1)
        y = 2 * D
        okA2 &= pref_tau[y] == sum(y // e for e in range(1, y + 1))
        nA2 += 1
        worstA2 = max(worstA2, len(E) * kappa / S)
check("A2", okA2, f"|E(D)| <= 2^-(t+1) sum_(D<=d<=2D) tau(d) for the model E(D) = {{d: s(d) > D0^t}}, {nA2} "
      f"(D0,t,D); Dirichlet identity sum_(d<=y) tau = sum_e floor(y/e) (max ratio {worstA2:.3f})")

# A3: the decay 2^{u} >= u^{3(A+1)} (u = log^{1/3} x) eventually, for each fixed A: exact threshold u0(A).
okA3, msg = True, []
for A in (1, 10, 100):
    u0 = None
    for u in range(1, 20000):
        good = all(2 ** v >= v ** (3 * (A + 1)) for v in range(u, u + 200))
        if good and 2 ** u >= u ** (3 * (A + 1)):
            u0 = u
            break
    # beyond u0 monotone: ratio 2^{u+1}/2^u = 2 >= ((u+1)/u)^{3(A+1)} once u >= 3(A+1)/ln 2; check exactly
    if u0 is None:
        okA3 = False
    else:
        u1 = max(u0, 6 * (A + 1))
        okA3 &= all(2 ** u >= u ** (3 * (A + 1)) for u in range(u0, u1 + 1))
        okA3 &= (Fraction(u1 + 1, u1)) ** (3 * (A + 1)) <= 2
        msg.append(f"A={A}: u0={u0}")
check("A3", okA3, "2^u >= u^(3(A+1)) = (log x)^(A+1) for u = log^(1/3) x >= u0(A), with ((u+1)/u)^(3(A+1)) <= 2 "
      "past max(u0, 6(A+1)) (so it persists): " + ", ".join(msg))

# ================================================================ Part B: the trivial bound of Cor 5.3
print("== Part B: Cor 5.3's trivial bound |Delta(alpha*beta; a (d))| << x D^-1 tau(d)^O(1) log^O(1) x ==")
# B1: |alpha*beta| <= tau^(1+2c) when |alpha|,|beta| <= tau^c (worst case alpha = beta = tau^c).
okB1, ctlB1 = True, 0
NB = 100_000
for c in (1, 2, 3):
    conv = [0] * (NB + 1)
    tc = [tau[n] ** c for n in range(NB + 1)]
    for a in range(1, NB + 1):
        ta = tc[a]
        for b in range(1, NB // a + 1):
            conv[a * b] += ta * tc[b]
    for n in range(1, NB + 1):
        okB1 &= conv[n] <= tau[n] ** (1 + 2 * c)
        if conv[n] > tau[n] ** (2 * c):
            ctlB1 += 1
check("B1", okB1, f"(tau^c * tau^c)(n) <= tau(n)^(1+2c), n <= {NB}, c = 1,2,3 (so |alpha*beta| <= "
      "tau^(1+2C1) (log x)^(2C2) for coefficient sequences, [8] Def 2.6 / [15] Def 2.5)")
check("B1N", ctlB1 > 0, f"variant exponent 2c (no +1) fails in {ctlB1} (n,c) cases (e.g. n = p^2, c = 1: 10 > 9)",
      neg=True)

# B2: Prop E (notes/oai186-lemmasA1-A2-check.md), middle form, at k = 3, on random primitive classes, q <= X^(2/3).
def propE(lo_, hi_, q, m, k):
    K = hi_ - lo_ + 1
    s = 0
    for d in range(1, iroot(hi_, k) + 1):
        if gcd(d, q) == 1:
            s += tau[d] ** (2 * k * m) * (K // (d * q) + 1)
    return 2 ** (m * (2 * k - 1)) * s


okB2, okB2cnt, trials, worstB2, ctlB2 = True, True, 0, 0.0, 0
for m in (1, 2, 3):
    for _ in range(70):
        K = rng.choice([500, 5000, 50000])
        lo_ = rng.randint(1, NMAX - K)
        hi_ = lo_ + K - 1
        q = rng.randint(1, iroot(hi_ ** 2, 3))  # q <= hi^(2/3)
        a = rng.randrange(q)
        while gcd(a, q) != 1:
            a = rng.randrange(q)
        first = lo_ + ((a - lo_) % q)
        S = sum(tau[n] ** m for n in range(first, hi_ + 1, q))
        B = propE(lo_, hi_, q, m, 3)
        okB2 &= S <= B
        worstB2 = max(worstB2, S / B)
        trials += 1
        # per-d step: d | n, n == a (q), (a,q)=1  =>  (d,q) = 1; count <= K//(dq) + 1
        for d in range(1, 31):
            cnt = sum(1 for n in range(first, hi_ + 1, q) if n % d == 0)
            if cnt and gcd(d, q) != 1:
                okB2cnt = False
            if cnt > K // (d * q) + 1:
                okB2cnt = False
# B2N: the per-d step needs (a,q) = 1: for a non-primitive class, n == a (q) and d | n with (d,q) > 1 occur.
for q in (4, 6, 12, 30, 210):
    for a in range(q):
        if gcd(a, q) == 1:
            continue
        for n in range(a if a else q, 3000, q):
            if any(n % d == 0 and gcd(d, q) > 1 for d in range(2, 31)):
                ctlB2 += 1
                break
check("B2", okB2, f"Prop E middle form at k = 3: sum_(n in I, n==a (q)) tau^m <= 2^(5m) sum_(d^3<=max I,(d,q)=1) "
      f"tau(d)^(6m)(K//(dq)+1), {trials} random (I,q,a), m <= 3, K <= 5e4, q <= (max I)^(2/3) "
      f"(max ratio {worstB2:.2e})")
check("B2b", okB2cnt, "per-d counts inside Prop E: (a,q)=1 forces (d,q)=1 and #{n in I: n==a (q), d|n} <= K//(dq)+1")
check("B2N", ctlB2 > 0, f"without (a,q)=1 the step '(d,q)=1 is forced' fails ({ctlB2} non-primitive (q,a) with "
      "a witness n, d)", neg=True)

# B3: mean term: phi(q)^-1 <= tau(q)/q, i.e. q/phi(q) <= 2^omega(q) <= tau(q).
okB3, ctlB3 = True, 0
for q in range(1, NMAX + 1):
    okB3 &= q * 1 <= tau[q] * phi[q] and q <= (2 ** len(primes_of[q])) * phi[q]
    if q > phi[q]:
        ctlB3 += 1
check("B3", okB3, f"q/phi(q) <= 2^omega(q) <= tau(q) for q <= {NMAX} (mean term of Delta: "
      "phi(d)^-1 sum_(n,d)=1 |f| <= tau(d) d^-1 sum |f|)")
check("B3N", ctlB3 > 0, f"variant phi(q)^-1 <= q^-1 fails for {ctlB3} q (trivial control: every q >= 2)", neg=True)

# B4: model of the trivial bound: f = tau^m on I = [X/2, X]; exact max over primitive a of |Delta(f; a (q))|
#     against PropE(I, q) + tau(q)/q * PropE(I, 1)  (q = 1 case of Prop E bounds sum_I tau^m).
X = NMAX
lo_, hi_ = X // 2, X
okB4, worstB4, nB4 = True, 0.0, 0
qs = sorted(set(rng.randint(2, iroot(X ** 2, 3)) for _ in range(90)) | {2, 30, 210, 2310})
for m in (1, 2):
    tm = [tau[n] ** m for n in range(hi_ + 1)]
    tot_pref = None
    B1 = propE(lo_, hi_, 1, m, 3)
    for q in qs:
        cls = [0] * q
        cop = 0
        for n in range(lo_, hi_ + 1):
            cls[n % q] += tm[n]
        for r_ in range(q):
            if gcd(r_, q) == 1:
                cop += cls[r_]
        mean = Fraction(cop, phi[q])
        md = max(abs(cls[r_] - mean) for r_ in range(q) if gcd(r_, q) == 1)
        Bq = propE(lo_, hi_, q, m, 3) + Fraction(tau[q], q) * B1
        okB4 &= md <= Bq
        okB4 &= sum(tm[lo_:hi_ + 1]) <= B1
        worstB4 = max(worstB4, float(md / Bq))
        nB4 += 1
check("B4", okB4, f"max_(a,q)=1 |Delta(tau^m 1_I; a (q))| <= PropE(I,q) + tau(q)/q PropE(I,1), I = [{lo_},{hi_}], "
      f"{nB4} (q,m), q <= X^(2/3) (max ratio {worstB4:.2e})")

# ================================================================ Part C: moving small primes; q0 dichotomy
print("== Part C: moving the primes <= D0 from q to r ([15] p. 44, [8] p. 35); q0 = 1 or q0 > D0 ==")
okC1, nC1 = True, 0
LIM = 20000
for D0, thr in ((5, 6), (7, 30), (11, 210), (13, 100)):
    for d in range(1, LIM + 1):
        if not squarefree(d) or small_part(d, D0) > thr:
            continue  # exceptional moduli are discarded first (Cor 5.3)
        for q in divisors(d):
            r = d // q
            c = small_part(q, D0)
            q2, r2 = q // c, r * c
            okC1 &= q2 * r2 == d and all(p > D0 for p in primes_of[q2]) and c <= thr and c <= small_part(d, D0)
            nC1 += 1
check("C1", okC1, f"non-exceptional squarefree d = qr: moving c = prod_(p|q,p<=D0) p gives d = (q/c)(rc), q/c "
      f"D0-rough, c <= s(d) <= threshold; {nC1} (d, q) pairs, d <= {LIM}, 4 models (D0, threshold)")

okC2, nC2, ctlC2 = True, 0, 0
for D0 in (5, 7, 11):
    rough = [n for n in range(1, 4001) if all(p > D0 for p in primes_of[n])]
    for i, a_ in enumerate(rough):
        for b_ in rough[i:]:
            g = gcd(a_, b_)
            okC2 &= g == 1 or g > D0
            nC2 += 1
    sq = [n for n in range(2, 600) if squarefree(n)]
    for i, a_ in enumerate(sq):
        for b_ in sq[i + 1:]:
            g = gcd(a_, b_)
            if 1 < g <= D0:
                ctlC2 += 1
check("C2", okC2, f"q0 = (q^(1), q^(2)) with both D0-rough: q0 = 1 or q0 > D0 (all prime factors > D0), "
      f"{nC2} pairs <= 4000, D0 = 5, 7, 11")
check("C2N", ctlC2 > 0, f"without moving the small primes (arbitrary squarefree q^(i) < 600), 1 < q0 <= D0 occurs "
      f"in {ctlC2} pairs", neg=True)

# C3: [15] Lemma 2.10(i) for single density: m | n, n in D(y) => m in D(y n/m); l = n c => l in D(y c).
okC3, nC3, ctlC3a, ctlC3b = True, 0, 0, 0
for y in (Fraction(2), Fraction(3), Fraction(5, 2)):
    dense = [False] + [dense1(n, y) for n in range(1, 3001)]
    for n in range(1, 3001):
        if not dense[n]:
            continue
        for m_ in divisors(n):
            ok = dense1(m_, y * Fraction(n, m_))
            okC3 &= ok
            nC3 += 1
            if not dense[m_]:
                ctlC3a += 1
        for c in (2, 3, 5, 6, 7, 11, 13, 30):
            l_ = n * c
            if l_ <= NMAX:
                okC3 &= dense1(l_, y * c)
                nC3 += 1
                if not dense1(l_, y):
                    ctlC3b += 1
check("C3", okC3, f"[15] Lemma 2.10(i), i = 1: divisor m of n in D(y) lies in D(y n/m); multiple nc lies in D(yc); "
      f"{nC3} cases, n <= 3000, y in {{2, 3, 5/2}}")
check("C3N", ctlC3a > 0 and ctlC3b > 0, f"without the loss factor: m | n in D(y) but m not in D(y) ({ctlC3a} cases); "
      f"nc not in D(y) ({ctlC3b} cases). So 'singly c x^delta0-dense, hence x^delta-dense' needs delta > delta0",
      neg=True)

# ================================================================ Part D: [8]'s parameters (exact)
print("== Part D: [8]'s parameters against what Cor 5.3's proof uses (exact rationals) ==")
F = Fraction
# Range needed by the proof: d ~ D with x^{o(1)} <= x/D (from (1.4)) and, for the elementary route, Prop E with
# k = 3: X^{1/3} <= X/q, i.e. theta < 2/3 where D <= x^theta.
# A.4.2 (Prop 2.18, (2.14)): 72w + 24d < 1 => w < 1/72; (A.10): R0 Q << x^{1/2 + 2w + eps}, eps < 1e-100 delta.
th_A42_sup = F(1, 2) + 2 * F(1, 72) + F(1, 10 ** 100) * F(1, 24)
# A.5 (Lemma 2.20 first assertion, (2.17)): 4s + 28w + 8d < 1 => w < 1/28; moduli q <= x^{1/2 + 2w - eps}
th_A5_sup = F(1, 2) + 2 * F(1, 28)
# Prop 2.22's numbers (p. 12): w = 253/20000
w22 = F(253, 20000)
th_22 = F(1, 2) + 2 * w22
okD1 = th_A42_sup < F(2, 3) and th_A5_sup < F(2, 3) and th_22 == F(5253, 10000) and th_A5_sup == F(4, 7)
check("D1", okD1, f"sup theta: A.4.2 {float(th_A42_sup):.6f} (= 19/36 + 1e-100/24), A.5 4/7 = {float(th_A5_sup):.6f}, "
      f"Prop 2.22 0.5253; all < 2/3 (margins 5/36 - 1e-100/24 and 2/21)")
# D2: 1/k < 1 - theta with k = 3 in all three; k = 2 fails at 0.5253 (control)
okD2 = all(F(1, 3) < 1 - th for th in (th_A42_sup, th_A5_sup, th_22))
check("D2", okD2, "Prop E with k = 3 applies: 1/3 < 1 - theta for A.4.2, A.5 and Prop 2.22 (X^(1/3) <= X/d for large x)")
check("D2N", not (F(1, 2) < 1 - th_22), "variant k = 2 fails: 1/2 >= 1 - 0.5253 (so k = 3 is the least k)", neg=True)
# D3: (2.14) and (2.17) are open: delta can be enlarged strictly (needed in C3's 'hence x^delta-dense').
okD3, nD3 = True, 0
for _ in range(400):
    w0 = F(rng.randint(1, 1000), 80000)
    d0 = F(rng.randint(1, 1000), 30000)
    s0 = F(rng.randint(1, 1000), 4000)
    lin = [(72, 24, 0), (48, 16, 4), (64, 20, 2)]
    if not all(a * w0 + b * d0 + c * s0 < 1 for a, b, c in lin):
        continue
    slack = min((1 - (a * w0 + b * d0 + c * s0)) / (a + b) for a, b, c in lin)
    w1, d1 = w0 + slack / 2, d0 + slack / 2
    okD3 &= all(a * w1 + b * d1 + c * s0 < 1 for a, b, c in lin) and d1 > d0 and w1 > w0
    nD3 += 1
check("D3", okD3, f"(2.14) open: for {nD3} random admissible (w0, d0, s), (w0 + h, d0 + h) with h = slack/2 stays "
      "admissible, so delta > delta0 can be chosen ([8] p. 35 'enlarge', p. 7 'increase w and d slightly')")
# D4: window after the move: r c <= x^{-3e} N exp(L^{2/3}) <= x^{-2e} N  iff  L^{2/3} <= e L  iff  L >= e^{-3}.
okD4 = True
for e in (F(1, 10), F(1, 1000), F(1, 10 ** 6)):
    L0 = e ** -3
    u0 = 1 / e  # L0^(1/3) = 1/e exactly
    okD4 &= u0 ** 3 == L0 and (u0 ** 2 <= e * L0)  # equality at L0
    L1 = 8 * L0
    okD4 &= (2 * u0) ** 2 <= e * L1  # L1^(1/3) = 2/e: (2/e)^2 = 4/e^2 <= e*8/e^3 = 8/e^2
check("D4", okD4, "after the move r <= x^(-2 eps) N once log x >= eps^-3 (exp(log^(2/3) x) <= x^eps); "
      "matches (A.10) R0 << x^(-2 eps) N")

# ================================================================ Part E: Cor 5.3 assembly on a model
print("== Part E: Cor 5.3 assembly on a model (D0 = 7, threshold 35; moduli d | P_I in [D, 2D]) ==")
# alpha, beta: signed tau^c weights at scales M, N; f = alpha*beta supported in [MN, 4MN].
c = 1
M_, N_ = 220, 220
alpha = {u: rng.choice((-1, 1)) * tau[u] ** c for u in range(M_, 2 * M_)}
beta = {v: rng.choice((-1, 1)) * tau[v] ** c for v in range(N_, 2 * N_)}
fl, fh = M_ * N_, 4 * M_ * N_
f = [0] * (fh + 1)
for u, au in alpha.items():
    for v, bv in beta.items():
        f[u * v] += au * bv
okE0 = all(abs(f[n]) <= tau[n] ** (1 + 2 * c) for n in range(fl, fh + 1))
PI = [p for p in PRIMES if p <= 47]
P_I = 1
for p in PI:
    P_I *= p
a0 = rng.randrange(P_I)
while gcd(a0, P_I) != 1:
    a0 = rng.randrange(P_I)
D0m, thr = 7, 35  # 5*7 = 35 is not > 35 and 2*3*5 = 30 < 35, so s(d) > 35 needs >= 3 primes <= 7
mE = 1 + 2 * c
B1all = propE(fl, fh, 1, mE, 3)
okE1, okE2, okE3, nE = True, True, True, 0
for D in (150, 300, 600, 1200):
    E = [d for d in range(D, 2 * D + 1) if squarefree(d) and all(p <= 47 for p in primes_of[d])
         and small_part(d, D0m) > thr]
    if not E:
        continue
    lhs = Fraction(0)
    rhs = Fraction(0)
    for d in E:
        a = a0 % d
        cls = sum(f[n] for n in range(fl + ((a - fl) % d), fh + 1, d))
        cop = sum(f[n] for n in range(fl, fh + 1) if gcd(n, d) == 1)
        lhs += abs(cls - Fraction(cop, phi[d]))
        rhs += propE(fl, fh, d, mE, 3) + Fraction(tau[d], d) * B1all
    okE1 &= lhs <= rhs
    s1 = sum(tau[d] for d in E)
    s2 = sum(tau[d] ** 2 for d in range(D, 2 * D + 1))
    okE2 &= s1 * s1 <= len(E) * s2
    okE3 &= all(sum(1 for p in primes_of[d] if p <= D0m) >= 3 for d in E)
    okE3 &= len(E) * 2 ** 3 <= pref_tau[2 * D] - pref_tau[D - 1]  # s(d) > 35 forces >= 3 small primes, tau >= 8
    nE += 1
    print(f"   D={D}: |E|={len(E)}, sum_E |Delta| = {float(lhs):.4g}, Prop E sum = {float(rhs):.4g}")
check("E0", okE0, "model alpha*beta (signed tau weights, scales 220, 220) satisfies |alpha*beta| <= tau^3")
check("E1", okE1, f"sum_(d in E(D), d | P_I) |Delta(alpha*beta; a0 (d))| <= sum_E [PropE(d) + tau(d)/d PropE(1)], "
      f"{nE} dyadic D, a0 fixed primitive mod P_I (primes <= 47)")
check("E2", okE2, "Cauchy-Schwarz step: (sum_E tau(d))^2 <= |E| sum_(D<=d<=2D) tau(d)^2")
check("E3", okE3, "model Lemma 5.2: s(d) > 35 (primes <= 7) forces >= 3 small primes (checked per d); |E| <= 2^-3 sum tau")

# ================================================================ summary
npos = sum(1 for _, ok, neg in RESULTS if not neg)
nneg = sum(1 for _, ok, neg in RESULTS if neg)
nfail = sum(1 for _, ok, neg in RESULTS if not ok)
print(f"\nSUMMARY: {len(RESULTS)} checks ({npos} positive, {nneg} negative controls), {nfail} FAIL; "
      f"runtime {time.time() - T0:.1f} s")
sys.exit(1 if nfail else 0)
