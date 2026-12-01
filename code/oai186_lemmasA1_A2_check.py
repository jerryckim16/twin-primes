#!/usr/bin/env python3
"""Checks for [8] Sec. A.1, p. 31-32: Lemma A.1 (divisor bounds in progressions, via Shiu) and Lemma A.2
(zero frequency), displays (A.1)-(A.3).

[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930), pp. 31-32
       (Claimed preprint).
[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c), Lemma 1.3 (p. 6-7), Sec. 5.3 (pp. 46-49).
[19] = J. Stadlmann, arXiv:2309.00425v3 (SHA-256 d356514b...a399), Appendix A, Lemmas 23-25 (pp. 39-40).
Card: notes/oai186-lemmasA1-A2-check.md.

Run: /usr/bin/python3 -I code/oai186_lemmasA1_A2_check.py > code/oai186_lemmasA1_A2_check.out
Standard library only, no network, fixed random seed.

Exactness: every verdict is an exact comparison of integers or Fractions.  Only the printed "max ratio" figures
are floats (illustrative, not used for any verdict).  Lines marked "(negative control)" check that a WRONG
variant fails on the computed data; they PASS when the wrong variant is refuted.
"""
import random
import sys
import time
from fractions import Fraction
from math import gcd, comb

T0 = time.time()
RESULTS = []


def check(cid, ok, text, neg=False):
    RESULTS.append((cid, bool(ok), neg))
    tag = "PASS" if ok else "FAIL"
    if neg:
        tag += " (negative control: wrong variant refuted on the data)" if ok else " (negative control)"
    print(f"[{tag}] {cid}: {text}")
    sys.stdout.flush()


rng = random.Random(20261201)

# ---------------------------------------------------------------- arithmetic tables
NMAX = 200_000
tau = [0] * (NMAX + 1)
for d in range(1, NMAX + 1):
    for m in range(d, NMAX + 1, d):
        tau[m] += 1
phi = list(range(NMAX + 1))
omega = [0] * (NMAX + 1)
for p in range(2, NMAX + 1):
    if phi[p] == p:  # p prime
        for m in range(p, NMAX + 1, p):
            phi[m] -= phi[m] // p
            omega[m] += 1


def H(y):
    """Harmonic number H_y = sum_{e<=y} 1/e as a Fraction."""
    s = Fraction(0)
    for e in range(1, y + 1):
        s += Fraction(1, e)
    return s


def iroot(X, k):
    """largest d with d^k <= X"""
    d = int(round(X ** (1.0 / k)))
    while d ** k > X:
        d -= 1
    while (d + 1) ** k <= X:
        d += 1
    return d


# ================================================================ Part A: Lemma A.1 and its elementary replacement
print("== Part A: Lemma A.1 ([8] p. 31) and an elementary replacement for Shiu ==")

# A1: pointwise step  tau(n) <= 2^{2k-1} * max_{d|n, d^k<=n} tau(d)^{2k}   (LWW divisor-bound card, Step 1)
N1 = 100_000
maxsmall = {k: [1] * (N1 + 1) for k in (1, 2, 3)}
for d in range(2, N1 + 1):
    td = tau[d]
    for k in (1, 2, 3):
        start = d ** k
        if start > N1:
            continue
        ms = maxsmall[k]
        # multiples n of d with d^k <= n
        m0 = ((start + d - 1) // d) * d
        for n in range(m0, N1 + 1, d):
            if td > ms[n]:
                ms[n] = td
okA1 = True
worst = 0.0
bad_noconst = 0
for k in (1, 2, 3):
    for n in range(1, N1 + 1):
        rhs = 2 ** (2 * k - 1) * maxsmall[k][n] ** (2 * k)
        if tau[n] > rhs:
            okA1 = False
        worst = max(worst, tau[n] / rhs)
        if k >= 2 and tau[n] > maxsmall[k][n] ** (2 * k):
            bad_noconst += 1
check("A1", okA1, f"tau(n) <= 2^(2k-1) max_(d|n, d^k<=n) tau(d)^(2k), all n <= {N1}, k = 1,2,3 "
      f"(max ratio {worst:.3f}, float display)")
check("A1N", bad_noconst > 0, f"variant without the factor 2^(2k-1) fails for {bad_noconst} pairs (n,k), k = 2,3 "
      "(e.g. every prime n: tau = 2 > 1)", neg=True)

# A2: tau^m <= tau_{2^m} at prime powers (Step 2 of the LWW card), control with 2^m - 1
okA2, failN = True, 0
for m in range(1, 9):
    M = 2 ** m
    for j in range(0, 200):
        if (j + 1) ** m > comb(j + M - 1, M - 1):
            okA2 = False
        if j >= 1 and (j + 1) ** m > comb(j + M - 2, M - 2):
            failN += 1
check("A2", okA2, "(j+1)^m <= C(j+2^m-1, 2^m-1) (tau^m <= tau_{2^m} at p^j), j < 200, m <= 8")
check("A2N", failN > 0, f"variant tau^m <= tau_(2^m - 1) fails at {failN} prime-power cases", neg=True)

# A3: sum_{d<=y} tau(d)^j / d <= H_y^{2^j}, exact
okA3 = True
ratios = []
for y in (10, 50, 150, 400):
    Hy = H(y)
    for j in (1, 2, 3):
        s = sum(Fraction(tau[d] ** j, d) for d in range(1, y + 1))
        b = Hy ** (2 ** j)
        okA3 &= s <= b
        ratios.append(float(s / b))
check("A3", okA3, f"sum_(d<=y) tau(d)^j/d <= H_y^(2^j), y in {{10,50,150,400}}, j = 1,2,3 "
      f"(max ratio {max(ratios):.3f}, float display)")

# A4: q/phi(q) <= 2^omega(q) <= tau(q), and sum_{q<=y} tau(q)^J/phi(q) <= H_y^{2^{J+1}}
okA4a = all(q <= 2 ** omega[q] * phi[q] and 2 ** omega[q] <= tau[q] for q in range(1, NMAX + 1))
check("A4a", okA4a, f"q/phi(q) <= 2^omega(q) <= tau(q) for all q <= {NMAX}")
okA4, ctl4 = True, 0
for y in (20, 100, 400):
    Hy = H(y)
    for J in (1, 2, 3):
        s = sum(Fraction(tau[q] ** J, phi[q]) for q in range(1, y + 1))
        okA4 &= s <= Hy ** (2 ** (J + 1))
        if s > Hy ** (2 ** J):  # wrong variant: as if q/phi(q) were bounded
            ctl4 += 1
check("A4", okA4, "sum_(q<=y) tau(q)^J/phi(q) <= H_y^(2^(J+1)), y in {20,100,400}, J = 1,2,3")
check("A4N", ctl4 > 0, f"variant with exponent 2^J (dropping q/phi(q) <= tau(q)) fails in {ctl4} of 9 cases",
      neg=True)


# A5: elementary progression bound (replacement for Shiu), exact intermediate form
def ap_bound(lo_, hi_, q, m, k):
    """Upper bound for sum_{lo<=n<=hi, n == a (q)} tau(n)^m, valid for every a with (a,q) = 1:
       2^{m(2k-1)} * sum_{d^k <= hi, (d,q)=1} tau(d)^{2km} * (K//(d q) + 1),  K = hi - lo + 1."""
    K = hi_ - lo_ + 1
    s = 0
    for d in range(1, iroot(hi_, k) + 1):
        if gcd(d, q) == 1:
            s += tau[d] ** (2 * k * m) * (K // (d * q) + 1)
    return 2 ** (m * (2 * k - 1)) * s


okA5, okcnt, ctl5 = True, True, 0
worst5 = 0.0
trials = 0
for m in (1, 2):
    for k in (2, 3):
        for _ in range(60):
            K = rng.choice([50, 300, 2000, 20000])
            lo_ = rng.randint(1, NMAX - K)
            hi_ = lo_ + K - 1
            q = rng.randint(1, 3000)
            a = rng.randrange(q)
            while gcd(a, q) != 1:
                a = rng.randrange(q)
            first = lo_ + ((a - lo_) % q)
            S = sum(tau[n] ** m for n in range(first, hi_ + 1, q))
            B = ap_bound(lo_, hi_, q, m, k)
            okA5 &= S <= B
            worst5 = max(worst5, S / B)
            trials += 1
            # the per-d counts used inside the bound
            for d in range(1, min(iroot(hi_, k), 40) + 1):
                cnt = sum(1 for n in range(first, hi_ + 1, q) if n % d == 0)
                if cnt and gcd(d, q) != 1:
                    okcnt = False
                if cnt > K // (d * q) + 1:
                    okcnt = False
                if cnt > Fraction(K, d * q):
                    ctl5 += 1
check("A5", okA5, f"sum_(n in I, n==a (q)) tau(n)^m <= 2^(m(2k-1)) sum_(d^k<=max I,(d,q)=1) tau(d)^(2km)(K//(dq)+1), "
      f"{trials} random (I,q,a,m,k), K up to 2e4, q <= 3000 (max ratio {worst5:.2e}, float display)")
check("A5b", okcnt, "per-d counts: d | n, n == a (q), (a,q)=1 forces (d,q)=1, and count <= K//(dq) + 1")
check("A5N", ctl5 > 0, f"variant count <= K/(dq) (no +1) fails in {ctl5} (d, trial) cases", neg=True)

# A6: model of (A.1): u = tau^m on two short intervals in [x, 2x]; exact max_a |Delta(u; a mod q)|
x = 100_000
ints = [(x + 1234, x + 1234 + 2999), (x + 60000, x + 60000 + 1499)]
supp = [n for (l, h) in ints for n in range(l, h + 1)]
okA6, okq1 = True, True
lhs_sum = Fraction(0)
J = 1
for mexp in (1,):
    for q in range(1, 401):
        res = {}
        tot = 0
        for n in supp:
            if gcd(n, q) == 1:
                v = tau[n] ** mexp
                res[n % q] = res.get(n % q, 0) + v
                tot += v
        mean = Fraction(tot, phi[q])
        mx = mean if len(res) < phi[q] else Fraction(0)  # an empty primitive class has |Delta| = mean
        for a, v in res.items():
            mx = max(mx, abs(v - mean))
        if q == 1:
            okq1 &= (mx == 0)
            continue
        bound = sum(ap_bound(l, h, q, mexp, 2) + Fraction(ap_bound(l, h, 1, mexp, 2), phi[q]) for (l, h) in ints)
        okA6 &= mx <= bound
        lhs_sum += tau[q] ** J * mx
check("A6a", okq1, "q = 1 has zero discrepancy: Delta(u; 0 mod 1) = 0 exactly")
check("A6", okA6, "max_(a,q)=1 |Delta(u; a mod q)| <= sum_I [B(I,q) + B(I,1)/phi(q)] (A5 bound), u = tau on two "
      f"intervals of lengths 3000, 1500 in [1e5, 2e5], 2 <= q <= 400 (sum_q tau(q) max|Delta| = {float(lhs_sum):.4g})")

# ================================================================ Part B: Lemma A.2, (A.2)
print("== Part B: Lemma A.2, display (A.2) ([8] p. 31) ==")

# B1: substitution identity
okB1, ctlB1 = True, 0
for _ in range(20000):
    b1, b2, n, l, r = (rng.randint(-50, 50) for _ in range(5))
    mm = n + l * r
    okB1 &= (b1 - b2) * n + b1 * l * r == (b1 - b2) * mm + b2 * l * r
    if (b1 - b2) * n + b1 * l * r != (b1 - b2) * mm + b1 * l * r:
        ctlB1 += 1
check("B1", okB1, "(b1-b2)n + b1 l r = (b1-b2)m + b2 l r with m = n + l r (20000 random integer tuples)")
check("B1N", ctlB1 > 0, f"variant '(b1-b2)m + b1 l r' differs in {ctlB1} tuples", neg=True)

# B2: one class of l per n (and per m), counted in |l| <= L
okB2 = True
cases = 0
for q0 in range(1, 31):
    for b1 in range(0, q0 if q0 > 1 else 1):
        for b2 in range(0, q0 if q0 > 1 else 1):
            for r in (1, 2, 3, 5, 7, 11):
                if gcd(b1 * b2 * r, q0) != 1:
                    continue
                for L in (1, 3, 10, 40):
                    cap = (2 * L) // q0 + 1
                    for n in range(q0):
                        c1 = sum(1 for l in range(-L, L + 1) if ((b1 - b2) * n + b1 * l * r) % q0 == 0)
                        c2 = sum(1 for l in range(-L, L + 1) if ((b1 - b2) * n + b2 * l * r) % q0 == 0)
                        okB2 &= c1 <= cap and c2 <= cap
                        cases += 1
check("B2", okB2, f"for (b1 b2 r, q0) = 1: #{{|l|<=L : (b1-b2)n + b_i l r == 0 (q0)}} <= floor(2L/q0) + 1, "
      f"i = 1, 2, all n mod q0, q0 <= 30 ({cases} cases)")


def lhs_A2(beta, q0, b1, b2, r, L, extra=None):
    """sum_{|l|<=L} sum_n |beta(n) beta(n+lr)| C(n,l), C = indicator of (b1-b2)n + b1 l r == 0 (q0),
       optionally times extra(n,l) in {0,1} (unit restrictions)."""
    s = 0
    for l in range(-L, L + 1):
        for n, bn in beta.items():
            if bn == 0:
                continue
            bm = beta.get(n + l * r, 0)
            if bm == 0:
                continue
            if ((b1 - b2) * n + b1 * l * r) % q0:
                continue
            if extra is not None and not extra(n, l):
                continue
            s += abs(bn * bm)
    return s


okB3 = True
worst3 = 0.0
nB3 = 0
for _ in range(400):
    q0 = rng.randint(1, 60)
    while True:
        b1, b2, r = rng.randint(-40, 40), rng.randint(-40, 40), rng.randint(1, 9)
        if gcd(b1 * b2 * r, q0) == 1:
            break
    L = rng.randint(1, 30)
    Nb = rng.randint(5, 120)
    beta = {n: rng.randint(-5, 5) for n in range(Nb)}
    if rng.random() < 0.3:
        beta[rng.randrange(Nb)] = 40  # a spike
    extra = None
    if rng.random() < 0.5:
        g = rng.randint(2, 7)
        extra = lambda n, l, g=g: gcd(n, g) == 1 and gcd(n + l * r, g) == 1
    lhs = lhs_A2(beta, q0, b1, b2, r, L, extra)
    sq = sum(v * v for v in beta.values())
    rhs = ((2 * L) // q0 + 1) * sq
    okB3 &= lhs <= rhs
    if rhs:
        worst3 = max(worst3, lhs / rhs)
    nB3 += 1
check("B3", okB3, f"(A.2) with explicit constant: LHS <= (floor(2L/q0)+1) sum|beta|^2, {nB3} random cases "
      f"(signed beta, spikes, optional unit restrictions; max ratio {worst3:.3f}, float display)")

# B3N1: drop the '1 +': LHS <= (2L/q0) sum|beta|^2
q0, b1, b2, r, L = 53, 3, 3, 2, 10
beta = {n: rng.randint(1, 4) for n in range(80)}
lhs = lhs_A2(beta, q0, b1, b2, r, L)
sq = sum(v * v for v in beta.values())
check("B3N1", lhs > Fraction(2 * L, q0) * sq,
      f"variant (L/q0) without '1+' fails: q0=53, L=10, b1=b2: LHS {lhs} > (2L/q0) sum beta^2 = {float(Fraction(2*L, q0)*sq):.1f}",
      neg=True)
# B3N2: (b2, q0) != 1  (b2 = 0): spike beta at m0 == 0 (q0) fed by a block of ones
q0, b1, b2, r, L = 101, 1, 0, 1, 400
m0 = 404
beta = {m0: 20}
for l in range(1, L + 1):
    beta[m0 - l] = 1
lhs = lhs_A2(beta, q0, b1, b2, r, L)
sq = sum(v * v for v in beta.values())
rhs = ((2 * L) // q0 + 1) * sq
check("B3N2", lhs > rhs, f"hypothesis (b2, q0) = 1 is needed: b2 = 0, q0 = 101, L = 400, spike: LHS {lhs} > "
      f"(floor(2L/q0)+1) sum beta^2 = {rhs}", neg=True)
# B3N3: (r, q0) != 1: r = q0, b1 = b2: condition always true
q0, b1, b2, r, L = 37, 2, 2, 37, 6
beta = {n: 1 for n in range(0, 2000)}
lhs = lhs_A2(beta, q0, b1, b2, r, L)
sq = sum(v * v for v in beta.values())
rhs = ((2 * L) // q0 + 1) * sq
check("B3N3", lhs > rhs, f"hypothesis (r, q0) = 1 is needed: r = q0 = 37, L = 6: LHS {lhs} > {rhs}", neg=True)

# ================================================================ Part C: the assembly of (A.3)
print("== Part C: assembly of (A.3) ([8] p. 32 from [15] p. 49) ==")

# C1: sum_{Q<q1,q2<=2Q, (q1,q2)=q0} 1/[q1,q2] <= 4/q0
okC1, ctlC1 = True, 0
for Q in (5, 12, 30, 60):
    acc = {}
    for q1 in range(Q + 1, 2 * Q + 1):
        for q2 in range(Q + 1, 2 * Q + 1):
            g = gcd(q1, q2)
            acc[g] = acc.get(g, Fraction(0)) + Fraction(g, q1 * q2)
    for g, s in acc.items():
        okC1 &= s <= Fraction(4, g)
        if s > Fraction(1, g * g):
            ctlC1 += 1
check("C1", okC1, "sum_(Q<q1,q2<=2Q, (q1,q2)=q0) 1/[q1,q2] <= 4/q0 for Q in {5,12,30,60} and every q0")
check("C1N", ctlC1 > 0, f"variant weight 1/q0^2 fails for {ctlC1} (Q, q0) pairs", neg=True)

# C2: sum_{D<=q0<=Q} (1/q0)(1 + L/q0) <= H_Q + L/(D-1)
okC2, ctlC2 = True, 0
for D in (2, 5, 20):
    for Q in (D + 5, 200):
        for L in (1, 50, 1000):
            s = sum(Fraction(1, t) * (1 + Fraction(L, t)) for t in range(D, Q + 1))
            okC2 &= s <= H(Q) + Fraction(L, D - 1)
            if s > H(Q) + Fraction(L, 2 * D):
                ctlC2 += 1
check("C2", okC2, "sum_(D0<=q0<=Q) (1/q0)(1 + L/q0) <= H_Q + L/(D0-1) (D0 in {2,5,20})")
check("C2N", ctlC2 > 0, f"variant with L/(2 D0) fails in {ctlC2} cases", neg=True)

# C3: ratio identity  MN lam (1 + N/(R D0)) / (MN^2/R) = lam (R/N + 1/D0)
okC3, ctlC3 = True, 0
for _ in range(2000):
    M, N, R, D0, lam = (Fraction(rng.randint(1, 10 ** 6), rng.randint(1, 1000)) for _ in range(5))
    left = M * N * lam * (1 + N / (R * D0)) / (M * N * N / R)
    okC3 &= left == lam * (R / N + 1 / D0)
    if left != lam * (R / N + R / (N * D0)):
        ctlC3 += 1
check("C3", okC3, "ratio of (A.3) to MN^2/R equals (log x)^C (R/N + 1/D0) exactly (2000 random rationals)")
check("C3N", ctlC3 > 0, f"variant (R/N + R/(N D0)) differs in {ctlC3} of 2000", neg=True)

# ---------------------------------------------------------------- summary
n_all = len(RESULTS)
n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
n_neg = sum(1 for _, _, neg in RESULTS if neg)
print()
print(f"SUMMARY: {n_all} checks, {n_all - n_fail} PASS, {n_fail} FAIL; {n_neg} negative controls "
      f"(9 data-sensitive; B1N, C3N only show the comparator separates formulas); runtime {time.time() - T0:.0f} s")
