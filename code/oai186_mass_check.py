#!/usr/bin/env python3
"""oai186_mass_check.py -- Session 68 helper card notes/oai186-mass-A3-check.md.

Part A: exact checks for [8] Lemma A.3 (masked reciprocal phases) against
        Polymath 8a [15] Prop 4.12 / Cor 4.16 (arXiv:1402.0811v3).
Part B: rigorous enclosures of Stadlmann's [19] (arXiv:2309.00425v3) two mass
        integrals (Lemma 21, p. 38: claimed <= 3e-7; Lemma 22, p. 39: claimed
        <= 1e-5), whose sum is kappa_true in [8] Prop 2.21 (claimed <= 1/50000).

Run: python3.13 -I code/oai186_mass_check.py > code/oai186_mass_check.out

Method for Part B (see card for the proof of the error bound):
  * innermost variable integrated in closed form,
  * cylindrical cell decomposition (exact rationals) of the remaining 3-D
    region w.r.t. every hyperplane occurring in the printed limits, the
    branch switches of the printed min/max, and the non-emptiness conditions,
  * on each cell (mapped to [0,1]^3) a tensor Gauss-Legendre rule with
    rigorous nodes/weights (arb), plus the analytic error bound
    |I-Q| <= sum_k 4 M_k rho^(1-2n)/(rho-1), M_k = sup|f| with x_k in the
    Bernstein ellipse E_rho (covered by a complex box) and the other
    coordinates in [0,1]; analyticity is certified by Re(log args) > 0 and
    nonvanishing denominators on that box (arb, rigorous).
  * independent cross-checks: scipy adaptive quadrature on the same cells
    (float), and a Duffy-collapsed Gauss-Legendre rule on a Delaunay
    triangulation of the regions exactly as stated in the lemma statements
    (no printed limits, no closed form, no decomposition).  [audit S68: docstring
    previously said 'raw midpoint grid'.]
"""
import sys, time, itertools, random
from fractions import Fraction as Fr
from math import gcd, isqrt, cos, pi
import cmath

T0 = time.time()
NCHK = 0; NFAIL = 0; NNEG = 0
def check(name, cond, neg=False, info=""):
    """neg=True: a negative control; cond must be the *expected failure*
    already negated by the caller, i.e. we record PASS iff cond is True."""
    global NCHK, NFAIL, NNEG
    NCHK += 1
    if neg: NNEG += 1
    tag = "PASS" if cond else "FAIL"
    if not cond: NFAIL += 1
    print(f"[{tag}]{' (NEG)' if neg else ''} {name}" + (f"  -- {info}" if info else ""))
    sys.stdout.flush()

# ============================================================================
print("=" * 78)
print("PART A. [8] Lemma A.3 versus [15] Prop 4.12 / Cor 4.16")
print("=" * 78)

# ---- A1. Exponent margins in [8] p. 33 (first paragraph) -------------------
# Linear forms in (1, w, d) as tuples of Fractions.
def lf(c, w, d): return (Fr(c), Fr(w), Fr(d))
def add(*fs): return tuple(sum(x) for x in zip(*fs))
def sc(k, f): return tuple(Fr(k) * x for x in f)
half = lf(Fr(1, 2), 0, 0)
# N/Q >> x^{1/2 - 2 sigma - 2 w - delta}; evaluate at the largest sigma allowed.
def margin(sig):  # 1/2 - 2 sig - 2w - d
    return add(half, sc(-2, sig), lf(0, -2, -1))
sig1 = sc(Fr(1, 5), lf(1, -54, -15))      # 54w+15d+5s<1   ([8] (2.11) r=1 = [15] Thm 5.1(i))
sig2 = sc(Fr(1, 4), lf(1, -56, -16))      # 56w+16d+4s<1   (r=2)
sigm = sc(Fr(1, 4), lf(1, -28, -8))       # 4s+28w+8d<1    ([8] (2.17), Lemma 2.20)
check("A1a Type I r=1 margin = 1/10 + (98/5)w + 5d", margin(sig1) == lf(Fr(1, 10), Fr(98, 5), 5))
check("A1b Type I r=2 margin = 26w + 7d", margin(sig2) == lf(0, 26, 7))
check("A1c minorant (2.17) margin = 12w + 3d", margin(sigm) == lf(0, 12, 3))
# Type II: N >> x^{1/2-2w-c}, i.e. sigma -> 2w: margin 1/2 - 6w - d
check("A1d Type II margin = 1/2 - 6w - d", margin(lf(0, 2, 0)) == lf(Fr(1, 2), -6, -1))
# 1/2-6w-d > 7/17 whenever 68w+14d<1 (w,d>=0): 3/34-6w-d > 3/34 - 6(1-14d)/68 - d = 16d/68 >= 0
ok = True
rnd = random.Random(20261130)
for _ in range(20000):
    d = Fr(rnd.randint(0, 10**6), 10**8); wmax = (1 - 14 * d) / 68
    w = wmax * Fr(rnd.randint(0, 10**6 - 1), 10**6)
    if not (Fr(1, 2) - 6 * w - d > Fr(7, 17)): ok = False
check("A1e Type II margin > 7/17 on 20000 random (w,d) with 68w+14d<1", ok)
check("A1f algebra: 3/34 - 6(1-14d)/68 - d == 16d/68 identically",
      all(Fr(3, 34) - 6 * (1 - 14 * d) / 68 - d == Fr(16, 68) * d for d in [Fr(0), Fr(1, 7), Fr(3, 1000)]))
# The A.5 instance: N/q0 >> N/Q >> x^{2g-1/2-2w-d}, and 2g-1/2-2w-d > 12w+3d  <=>  g > 1/4+7w+2d
check("A1g A.5: 2g-1/2-2w-d - (12w+3d) == 2(g - (1/4+7w+2d))",
      all(2 * g - Fr(1, 2) - 2 * w - d - (12 * w + 3 * d) == 2 * (g - (Fr(1, 4) + 7 * w + 2 * d))
          for g in [Fr(3, 10), Fr(1, 2)] for w in [Fr(1, 100), Fr(253, 20000)] for d in [Fr(1, 10**7)]))
# A.5 braces: (RQ^2)^{7/6} x^{d/6} / (M N^{1/2}) with RQ^2 = x^{1+4w+d}/N, MN = x, N = x^g
# exponent = 7/6(1+4w+d) - 7g/6 + d/6 - (1 - g) - g/2 = (1+28w+8d-4g)/6
def braces_exp(g, w, d):
    return Fr(7, 6) * (1 + 4 * w + d) - Fr(7, 6) * g + d / 6 - (1 - g) - g / 2
check("A1h A.5 first brace exponent == (1+28w+8d-4g)/6",
      all(braces_exp(g, w, d) == (1 + 28 * w + 8 * d - 4 * g) / 6
          for g in [Fr(3, 10), Fr(2, 5)] for w in [Fr(1, 100), Fr(1, 50)] for d in [Fr(0), Fr(1, 1000)]))
# (1+28w+8d-4g) < 0  <=>  g > 1/4+7w+2d (the same hypothesis)
check("A1i A.5 saving iff g > 1/4+7w+2d",
      all(((1 + 28 * w + 8 * d - 4 * g) < 0) == (g > Fr(1, 4) + 7 * w + 2 * d)
          for g in [Fr(k, 1000) for k in range(250, 500, 3)] for w in [Fr(1, 100)] for d in [Fr(1, 1000)]))

# ---- A2. The factorisation in the proof of Lemma A.3 -----------------------
def divisors(n):
    ds = [1]
    p = 2; m = n
    while p * p <= m:
        if m % p == 0:
            e = 0
            while m % p == 0: m //= p; e += 1
            ds = [d * p**k for d in ds for k in range(e + 1)]
        p += 1
    if m > 1: ds = [d * k for d in ds for k in (1, m)]
    return sorted(ds)
def squarefree(n):
    p = 2
    while p * p <= n:
        if n % (p * p) == 0: return False
        p += 1
    return True
def dense(n, y):
    """[15] Def 2.1(ii), i=1: for every 1 <= R <= y n there is r | n with R/y <= r <= R.
    Equivalent (exact): consecutive divisors have ratio <= y (and n >= R/y for R <= yn)."""
    ds = divisors(n)
    return all(Fr(ds[i + 1], ds[i]) <= y for i in range(len(ds) - 1))
def icbrt_floor_frac(x):  # largest integer r with r^3 <= x (x Fraction)
    r = int(round(float(x) ** (1 / 3))) + 2
    while Fr(r) ** 3 > x: r -= 1
    return r
cnt = 0; ok_dense = ok_r = True; neg_found = False
for q in range(2, 1200):
    if not squarefree(q): continue
    for y in [Fr(2), Fr(3), Fr(5), Fr(7, 2), Fr(11)]:
        if not dense(q, y): continue
        for d in divisors(q):
            m = q // d
            # [15] Lem 2.10(i): m | q, q y-dense  =>  m is y (q/m) = y d -dense
            if not dense(m, y * d): ok_dense = False
            if m > 1 and not dense(m, y) and not neg_found: neg_found = True
            # choose r | m: largest divisor <= R := (m y d)^{1/3} = (q y)^{1/3}
            assert m * y * d == q * y
            R3 = q * y   # R^3
            r = max(t for t in divisors(m) if Fr(t) ** 3 <= R3)
            s = m // r
            # sqrt(r) <= (qy)^{1/6} <=> r^3 <= qy ;  s^{1/4} <= (qy)^{1/6} <=> s^3 <= (qy)^2
            if not (Fr(r) ** 3 <= q * y and Fr(s) ** 3 <= (q * y) ** 2): ok_r = False
            cnt += 1
check("A2a [15] Lem 2.10(i): m = q/d is (yd)-densely divisible (exhaustive)", ok_dense, info=f"{cnt} (q,y,d) triples, q<1200 squarefree")
check("A2b r = largest divisor of m below (qy)^{1/3}: r^3 <= qy and s^3 <= (qy)^2, i.e. sqrt r, s^{1/4} <= (qy)^{1/6}", ok_r)
check("A2c NEG: m = q/d is NOT always y-densely divisible (the yd loss is needed)", neg_found, neg=True)

# ---- A3. Cor 4.16 for N < d (why [8] adds the hypothesis N >= d) -----------
# d = q, N fixed >= 2 (audit S68: N = 1 makes |psi^(j)| << log^O(1) N degenerate): with x0 = a,
# psi fixed, psi(0)=1, the sum has one term of modulus 1 (a+l_i units) once q exceeds the support,
# while Cor 4.16's first RHS is q^eps (q^{-1/2} N^{1/2} q^{1/6} y^{1/6} + q^{-1} N B), B <= 1.
# (Only the first bound fails; the variant bound has RHS >= 1.)
# With y = q^eta, exponent of the first term = -1/3 + eta/6 + eps < 0 for eta < 2-6 eps.
for eta in [Fr(0), Fr(1, 2), Fr(1)]:
    e1 = Fr(-1, 2) + Fr(1, 6) + eta / 6
    check(f"A3 NEG: Cor 4.16 RHS exponent at d=q, fixed N>=2, y=q^{eta} is {e1} < 0 (bound fails for N<d)", e1 < 0, neg=True)
# concrete: q = 30030 is 13-smooth hence 13-densely divisible ([15] Lem 2.10(iii))
check("A3' 30030 is 13-densely divisible (Def 2.1 check)", dense(30030, Fr(13)))
# with N >= d (X = N/d >= 1) the sqrt(X)(qy)^{1/6} term is >= 1 >= one term: no conflict.

# ---- A4. Local facts used in the masked proof (exhaustive, small primes) ---
def inv(a, p): return pow(a, p - 2, p)
def E_mask(c, t, p):  # [8]: 1_{(t,p)=1} e_p(c tbar)
    t %= p
    if t == 0: return 0
    return cmath.exp(2j * pi * (c * inv(t, p) % p) / p)
def E_poly(c, t, p):  # [15] p. 24 convention: e_p of the reduced fraction c/t in P^1
    c %= p; t %= p
    if c == 0: return 1          # 0/t reduces to 0 -> e_p(0) = 1 (incl. t = 0, cf. Example 4.1)
    if t == 0: return 0          # c/0 = infinity -> 0
    return cmath.exp(2j * pi * (c * inv(t, p)) / p)
okA = okB = okC = True; nexc = {}
for p in [5, 7, 11, 13]:
    for c1, c2, l1, l2 in itertools.product(range(p), repeat=4):
        F = [E_mask(c1, v + l1, p) * E_mask(c2, v + l2, p) for v in range(p)]
        G = [E_poly(c1, v + l1, p) * E_poly(c2, v + l2, p) for v in range(p)]
        ndiff = sum(1 for a, b in zip(F, G) if abs(a - b) > 1e-9)
        if ndiff > 2: okA = False
    # exclusive prime: normalised mean of v -> E_mask(c, v+l) is -1/p (p !| c) or (p-1)/p
    for c, l in itertools.product(range(p), repeat=2):
        mean = sum(E_mask(c, v + l, p) for v in range(p)) / p
        target = Fr(-1, p) if c % p else Fr(p - 1, p)
        if abs(mean - float(target)) > 1e-9: okB = False
        if abs(mean) > (p if c % p == 0 else 1) / p + 1e-12: okB = False
    pass
check("A4a masks change each local factor in at most two points (p=5,7,11,13, all c,l)", okA)
check("A4b exclusive-prime normalised mean is -1/p (p!|c) or (p-1)/p (p|c), |mean| <= (c,p)/p", okB)
# translated difference as a rational function over F_p:
#   g(X) = f(X+h) - f(X),  f(X) = c1/(X+l1) + c2/(X+l2).
# Over the common denominator D = prod of the four linear factors, g = N/D with
# deg N < deg D, so g is constant iff N == 0 identically. Claim ([8] proof of A.3,
# from [15] proof of Prop 4.12(ii)): for p outside a bounded set, f != 0 and p !| h
# imply N != 0.
def pmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return r
def padd(a, b, p):
    n = max(len(a), len(b)); a = a + [0] * (n - len(a)); b = b + [0] * (n - len(b))
    return [(x + y) % p for x, y in zip(a, b)]
def frac_sum_numer(terms, p):
    """terms: list of (coef, shift) meaning coef/(X+shift); numerator over prod of all denominators."""
    N = [0]
    for i, (c, sh) in enumerate(terms):
        prod = [c % p]
        for j, (_, sh2) in enumerate(terms):
            if j != i: prod = pmul(prod, [sh2 % p, 1], p)
        N = padd(N, prod, p)
    return N
def tdiff_exceptions(p):
    exc = 0
    for c1, c2, l1, l2 in itertools.product(range(p), repeat=4):
        if all(x == 0 for x in frac_sum_numer([(c1, l1), (c2, l2)], p)): continue   # f == 0 (zero phase)
        for h in range(1, p):
            N = frac_sum_numer([(c1, l1 + h), (c2, l2 + h), (-c1, l1), (-c2, l2)], p)
            if all(x == 0 for x in N): exc += 1
    return exc
exc = {p: tdiff_exceptions(p) for p in [5, 7, 11, 13]}
check("A4c nonzero phase f: f(X+h)-f(X) is a nonconstant rational function for all h != 0 (p=5,7,11,13)",
      all(v == 0 for v in exc.values()), info=str(exc))
# NEG: at p = 2, 3 ('bounded primes') the statement fails
exc_small = {p: tdiff_exceptions(p) for p in [2, 3]}
check("A4d NEG: at p=2 or 3 there are nonzero f with f(X+h) == f(X), p !| h ('outside bounded primes' is needed)",
      sum(exc_small.values()) > 0, neg=True, info=str(exc_small))

# ============================================================================
print()
print("=" * 78)
print("PART B. Stadlmann [19] Lemmas 21-22: the two mass integrals")
print("=" * 78)
from flint import arb, acb, ctx
ctx.prec = 120
a_ = Fr(40481, 100000); b_ = Fr(59519, 100000); c_ = Fr(33856, 100000)
lam = Fr(19038, 100000); u_ = Fr(23848, 100000)
check("B0 constants: b=1-a, xi=1-2a, u=1-4xi ([8] (2.19))", b_ == 1 - a_ and lam == 1 - 2 * a_ and u_ == 1 - 4 * lam)
# primality of the last factor (so no Buchstab function enters the integrals):
check("B0' Lemma 21: (4/3)b + 2xi > 1 (n5 prime)", Fr(4, 3) * b_ + 2 * lam > 1)
check("B0'' Lemma 22 / Prop 2: 6 xi > 1 (n6 prime), b + 3 xi > 1 (n4 prime)", 6 * lam > 1 and b_ + 3 * lam > 1)

# ---- linear forms over k variables: tuple (c0, c1..ck) ---------------------
def L(*c): return tuple(Fr(x) for x in c)
def ev(f, x): return f[0] + sum(ci * xi for ci, xi in zip(f[1:], x))
def lsub(f, g): return tuple(a - b for a, b in zip(f, g))

# A "problem" = (k=3 outer vars), planes (linear forms in 3 vars whose zero sets matter),
# bounding box per var, predicate(x)->branch or None, integrand builder.
def cad(planes, box):
    """Cylindrical decomposition of box (3 vars) w.r.t. planes.
    Returns list of cells (c_lo, c_hi, g_lo, g_hi, f_lo, f_hi, sample)."""
    # level-3 candidates: x3 = phi(x1,x2)  (linear forms in 2 vars)
    lv3 = set(); lv2 = set(); lv1 = set()
    def solve_last(f, k):  # f in vars 1..k, solve f=0 for x_k -> form in vars 1..k-1
        ck = f[k]
        return tuple(-f[i] / ck for i in range(k))
    allp = list(planes)
    for i, (lo, hi) in enumerate(box):
        e = [Fr(0)] * 4; e[i + 1] = Fr(1)
        allp.append(tuple([-lo] + e[1:])); allp.append(tuple([-hi] + e[1:]))
    for f in allp:
        if f[3] != 0: lv3.add(solve_last(f, 3))
        elif f[2] != 0: lv2.add(solve_last(f[:3], 2))
        elif f[1] != 0: lv1.add(solve_last(f[:2], 1))
    lv3 = sorted(lv3)
    for g, h in itertools.combinations(lv3, 2):
        dlt = lsub(g, h)  # in vars 1..2
        if dlt[2] != 0: lv2.add(solve_last(dlt, 2))
        elif dlt[1] != 0: lv1.add(solve_last(dlt[:2], 1))
    lv2 = sorted(lv2)
    for g, h in itertools.combinations(lv2, 2):
        dlt = lsub(g, h)
        if dlt[1] != 0: lv1.add(solve_last(dlt, 1))
    c1s = sorted(set(t[0] for t in lv1 if box[0][0] <= t[0] <= box[0][1]))
    cells = []
    for c_lo, c_hi in zip(c1s, c1s[1:]):
        x1 = (c_lo + c_hi) / 2
        g_sorted = sorted(set(lv2), key=lambda g: ev(g, (x1,)))
        vals = [(ev(g, (x1,)), g) for g in g_sorted]
        # dedupe equal values (identical functions on this interval)
        uniq = []
        for v, g in vals:
            if not uniq or v != uniq[-1][0]: uniq.append((v, g))
        for (v_lo, g_lo), (v_hi, g_hi) in zip(uniq, uniq[1:]):
            x2 = (v_lo + v_hi) / 2
            if not (box[1][0] < x2 < box[1][1]): continue
            vals3 = sorted(((ev(f, (x1, x2)), f) for f in lv3), key=lambda t: t[0])
            u3 = []
            for v, f in vals3:
                if not u3 or v != u3[-1][0]: u3.append((v, f))
            for (w_lo, f_lo), (w_hi, f_hi) in zip(u3, u3[1:]):
                x3 = (w_lo + w_hi) / 2
                if not (box[2][0] < x3 < box[2][1]): continue
                cells.append((c_lo, c_hi, g_lo, g_hi, f_lo, f_hi, (x1, x2, x3)))
    return cells

# ---------------- Problem 1: [19] Lemma 21 integral (p. 38) ------------------
# vars (a1,a2,a3); a4 integrated in closed form:
#   a1 in [xi, a], a2 in [xi, min(a1, a-a1)], a3 in [xi, a2],
#   a4 in [max(xi, b-a2-a3), min(a3, (1-a1-a2-a3)/2)],
#   integrand 1/(a1 a2 a3 a4 (1-a1-a2-a3-a4)).
# int_L^U da4/(a4(S-a4)) = (1/S) [log(a4/(S-a4))]_L^U, S = 1-a1-a2-a3.
P1_planes = [
    L(-lam, 1, 0, 0), L(-a_, 1, 0, 0),                    # a1 limits
    L(-lam, 0, 1, 0), L(0, 1, -1, 0), L(a_, -1, -1, 0),     # a2 limits
    L(-lam, 0, 0, 1), L(0, 0, 1, -1),                       # a3 limits
    L(b_ - lam, 0, -1, -1),                                 # switch xi vs b-a2-a3
    L(1, -1, -1, -3),                                       # switch a3 vs S/2 : 1-a1-a2-3a3
    L(1 - 2 * lam, -1, -1, -1),                             # S/2 = xi
    L(-b_, 0, 1, 2),                                        # a3 = b-a2-a3
    L(1 - 2 * b_, -1, 1, 1),                                # S/2 = b-a2-a3
]
def P1_branch(x):
    a1, a2, a3 = x
    if not (lam <= a1 <= a_ and lam <= a2 <= min(a1, a_ - a1) and lam <= a3 <= a2): return None
    S = 1 - a1 - a2 - a3
    Lc = 'xi' if lam >= b_ - a2 - a3 else 'b'
    Uc = 'a3' if a3 <= S / 2 else 'S2'
    Lv = lam if Lc == 'xi' else b_ - a2 - a3
    Uv = a3 if Uc == 'a3' else S / 2
    if not (Uv > Lv): return None
    return (Lc, Uc)
P1_box = [(lam, a_), (lam, a_), (lam, a_)]

# ---------------- Problem 2: [19] Lemma 22 integral (p. 39) ------------------
# vars (a2,a3,a4); a5 integrated in closed form:
#   a2 in [xi,u], a3 in [xi, min(u,a2)], a4 in [max(a3,xi), min(u, a-a2)],
#   a5 in [max(xi, b-a3-a4), min(u, (1-a2-a3-a4)/2)], integrand 1/(prod a_i (1-sum)).
P2_planes = [
    L(-lam, 1, 0, 0), L(-u_, 1, 0, 0),
    L(-lam, 0, 1, 0), L(-u_, 0, 1, 0), L(0, 1, -1, 0),
    L(0, 0, -1, 1), L(-lam, 0, 0, 1), L(-u_, 0, 0, 1), L(a_, -1, 0, -1),
    L(b_ - lam, 0, -1, -1),                     # switch xi vs b-a3-a4
    L(1 - 2 * u_, -1, -1, -1),                  # switch u vs S/2
    L(1 - 2 * lam, -1, -1, -1),                 # S/2 = xi
    L(1 - 2 * b_, -1, 1, 1),                    # S/2 = b-a3-a4  (S=1-a2-a3-a4)
    L(b_ - u_, 0, -1, -1),                      # u = b-a3-a4
]
def P2_branch(x):
    a2, a3, a4 = x
    if not (lam <= a2 <= u_ and lam <= a3 <= min(u_, a2) and max(a3, lam) <= a4 <= min(u_, a_ - a2)): return None
    S = 1 - a2 - a3 - a4
    Lc = 'xi' if lam >= b_ - a3 - a4 else 'b'
    Uc = 'u' if u_ <= S / 2 else 'S2'
    Lv = lam if Lc == 'xi' else b_ - a3 - a4
    Uv = u_ if Uc == 'u' else S / 2
    if not (Uv > Lv): return None
    return (Lc, Uc)
P2_box = [(lam, u_), (lam, u_), (lam, u_)]

def A(fr): return arb(fr.numerator) / fr.denominator

def make_integrand(problem, branch, cell, lib):
    """Return f(u1,u2,u3) on [0,1]^3 for the cell (including Jacobian).
    lib='arb' (acb-valued, with analyticity flag) or 'float'."""
    c_lo, c_hi, g_lo, g_hi, f_lo, f_hi, _ = cell
    Lc, Uc = branch
    if lib == 'arb':
        K = lambda fr: acb(A(fr))
    else:
        K = lambda fr: float(fr)
    cl, ch = K(c_lo), K(c_hi)
    G = [K(t) for t in g_lo], [K(t) for t in g_hi]
    F = [K(t) for t in f_lo], [K(t) for t in f_hi]
    xi, aa, bb, uu, one = K(lam), K(a_), K(b_), K(u_), K(Fr(1))
    def f(u1, u2, u3, check_analytic=False):
        x1 = cl + (ch - cl) * u1
        gl = G[0][0] + G[0][1] * x1; gh = G[1][0] + G[1][1] * x1
        x2 = gl + (gh - gl) * u2
        fl = F[0][0] + F[0][1] * x1 + F[0][2] * x2; fh = F[1][0] + F[1][1] * x1 + F[1][2] * x2
        x3 = fl + (fh - fl) * u3
        jac = (ch - cl) * (gh - gl) * (fh - fl)
        if problem == 1:
            a1, a2, a3 = x1, x2, x3
            S = one - a1 - a2 - a3
            Lv = xi if Lc == 'xi' else bb - a2 - a3
            Uv = a3 if Uc == 'a3' else S / 2
            pre = a1 * a2 * a3
        else:
            a2, a3, a4 = x1, x2, x3
            S = one - a2 - a3 - a4
            Lv = xi if Lc == 'xi' else bb - a3 - a4
            Uv = uu if Uc == 'u' else S / 2
            pre = a2 * a3 * a4
        args = [Uv, S - Uv, Lv, S - Lv]
        dens = [pre, S]
        if check_analytic:
            for t in args:
                if not (t.real > 0): return None
            for t in dens:
                if not (t.real > 0): return None   # Re>0 => nonzero
        if lib == 'arb':
            # separate logs: each argument has Re > 0 (certified above when the
            # analytic flag is requested), so log(z/w) = log z - log w (principal branch)
            val = (Uv.log() - (S - Uv).log() - Lv.log() + (S - Lv).log()) / S
        else:
            from math import log
            val = (log(Uv / (S - Uv)) - log(Lv / (S - Lv))) / S
        return val / pre * jac
    return f

GL_CACHE = {}
def gl_nodes(n):
    if n not in GL_CACHE:
        nodes = []
        for k in range(n):
            x, w = arb.legendre_p_root(n, k, weight=True)
            nodes.append((acb((x + 1) / 2), acb(w / 2)))   # map to [0,1]
        GL_CACHE[n] = nodes
    return GL_CACHE[n]

def ellipse_box(rho):
    # Bernstein ellipse for [0,1]: centre 1/2, half-axes (rho+1/rho)/4, (rho-1/rho)/4
    r = arb(rho); ax = (r + 1 / r) / 4; ay = (r - 1 / r) / 4
    return acb(arb(0.5, ax.upper()), arb(0, ay.upper()))

def cell_integral(problem, branch, cell, n):
    f = make_integrand(problem, branch, cell, 'arb')
    nodes = gl_nodes(n)
    Q = acb(0)
    for x, wx in nodes:
        for y, wy in nodes:
            s = acb(0)
            for z, wz in nodes:
                s += wz * f(x, y, z)
            Q += wx * wy * s
    # rigorous truncation bound
    unit = acb(arb(0.5, 0.5))
    best = None
    for rho in [8, 6, 4, 3, 2, 1.5, 1.25]:
        E = ellipse_box(rho); tot = arb(0); ok = True
        for k in range(3):
            args = [unit, unit, unit]; args[k] = E
            v = f(*args, check_analytic=True)
            if v is None or not v.abs_upper().is_finite():
                ok = False; break
            M = v.abs_upper()
            r = arb(rho)
            tot += 4 * M * r ** (1 - 2 * n) / (r - 1)
        if ok:
            ub = tot.upper()
            if best is None or ub < best[0]: best = (ub, rho)
    if best is None: raise RuntimeError("no analytic ellipse found for a cell")
    return Q.real, best[0], best[1]

def float_cell_integral(problem, branch, cell):
    from scipy.integrate import nquad
    f = make_integrand(problem, branch, cell, 'float')
    v, e = nquad(lambda a, b, c: f(a, b, c), [[0, 1]] * 3, opts={'epsabs': 0, 'epsrel': 1e-11, 'limit': 50})
    return v, e

def run_problem(problem, planes, branch_fn, box, n_list, label):
    t = time.time()
    cells = cad(planes, box)
    inside = []
    for cell in cells:
        br = branch_fn(cell[6])
        if br is not None: inside.append((br, cell))
    print(f"  {label}: {len(cells)} cylindrical cells in the box, {len(inside)} inside the region "
          f"(branch types: {sorted(set(br for br, _ in inside))})")
    results = {}
    for n in n_list:
        Q = arb(0); Etot = arb(0); rhos = []
        for br, cell in inside:
            q, e, rho = cell_integral(problem, br, cell, n)
            Q += q; Etot += e; rhos.append(rho)
        lo = (Q - Etot).lower(); hi = (Q + Etot).upper()
        results[n] = (Q, Etot, lo, hi)
        print(f"  {label}: GL n={n}: Q = {Q.str(20, radius=True)}; truncation bound <= {Etot.str(3)}; "
              f"min rho used {min(rhos)}")
        print(f"      enclosure [{lo.str(15)}, {hi.str(15)}]")
    vf = 0.0; ef = 0.0
    for br, cell in inside:
        v, e = float_cell_integral(problem, br, cell); vf += v; ef += e
    print(f"  {label}: scipy nquad (float, adaptive Gauss-Kronrod) on the same cells: {vf:.15e} (est. err {ef:.1e})")
    print(f"  {label}: time {time.time() - t:.1f} s")
    return results, vf, inside

N_LIST = [8, 12]
res1, vf1, cells1 = run_problem(1, P1_planes, P1_branch, P1_box, N_LIST, "I21")
res2, vf2, cells2 = run_problem(2, P2_planes, P2_branch, P2_box, N_LIST, "I22")

nmax = max(N_LIST)
_, _, lo1, hi1 = res1[nmax]; _, _, lo2, hi2 = res2[nmax]
check("B1 enclosures for n=8 and n=12 overlap (I21)", res1[8][2] <= res1[12][3] and res1[12][2] <= res1[8][3])
check("B2 enclosures for n=8 and n=12 overlap (I22)", res2[8][2] <= res2[12][3] and res2[12][2] <= res2[8][3])
check("B3 scipy value lies in the rigorous enclosure (I21)", float(lo1) - 1e-18 <= vf1 <= float(hi1) + 1e-18)
check("B4 scipy value lies in the rigorous enclosure (I22)", float(lo2) - 1e-18 <= vf2 <= float(hi2) + 1e-18)
check("B5 I21 <= 3e-7 ([19] Lemma 21 claim, as 3x/(10^7 log x))", hi1 < arb(3) / 10**7, info=f"I21 <= {hi1.str(8)}")
check("B6 I22 <= 1e-5 ([19] Lemma 22 claim, 0.00001 x/log x)", hi2 < arb(1) / 10**5, info=f"I22 <= {hi2.str(8)}")
tot_hi = hi1 + hi2; tot_lo = lo1 + lo2
check("B7 I21 + I22 <= 1.03e-5 ([19] section 4.8, 0.0000103)", tot_hi < arb(103) / 10**7, info=f"sum in [{tot_lo.str(10)}, {tot_hi.str(10)}]")
check("B8 kappa_true = I21 + I22 < 1/50000 ([8] Prop 2.21)", tot_hi < arb(1) / 50000)
print(f"  ratio (I21+I22) / (1/50000) <= {(tot_hi * 50000).str(6)}")
# negative controls on the enclosure (tightness / non-vacuity)
check("B9 NEG: claim 'I22 <= 0.5e-5' fails", not (hi2 < arb(5) / 10**6), neg=True)
check("B10 NEG: claim 'I21 <= 1e-8' fails", not (hi1 < arb(1) / 10**8), neg=True)
check("B11 NEG: perturbed value I22*(1+1e-6) is outside the enclosure",
      not (lo2 <= (lo2 + hi2) / 2 * (1 + arb(1) / 10**6) <= hi2), neg=True)

# ---- B12-B16. Independent method: the regions exactly as stated in the lemmas,
# as 4-D convex polytopes (half-space intersection), Delaunay-triangulated, with a
# collapsed-coordinate (Duffy) tensor Gauss-Legendre rule on each 4-simplex.
# No closed-form inner integral, no cell decomposition, no printed integral limits.
import numpy as np
from scipy.spatial import HalfspaceIntersection, ConvexHull, Delaunay
from scipy.optimize import linprog
def polytope_vertices(H):
    """H: list of (coef list, const) meaning coef.x + const >= 0."""
    A_ = np.array([[-c for c in h[0]] for h in H], dtype=float)   # A x <= b form
    b0 = np.array([h[1] for h in H], dtype=float)
    d = A_.shape[1]
    norm = np.linalg.norm(A_, axis=1)
    res = linprog(np.r_[np.zeros(d), -1.0], A_ub=np.c_[A_, norm], b_ub=b0,
                  bounds=[(None, None)] * d + [(0, None)], method='highs')
    xc = res.x[:d]; r = res.x[d]
    hs = np.c_[A_, -b0]                                    # scipy: A x + b <= 0
    hi = HalfspaceIntersection(hs, xc)
    return hi.intersections, r
def simplex_rule(d, n):
    x, w = np.polynomial.legendre.leggauss(n); x = (x + 1) / 2; w = w / 2
    grids = np.meshgrid(*([x] * d), indexing='ij'); W = np.ones_like(grids[0])
    for k in range(d): W = W * np.meshgrid(*([w] * d), indexing='ij')[k]
    U = [g.ravel() for g in grids]; W = W.ravel()
    t = []; rem = np.ones_like(U[0]); jac = np.ones_like(U[0])
    for k in range(d):
        if k < d - 1:
            t.append(rem * U[k]); jac = jac * (1 - U[k]) ** (d - 1 - k); rem = rem * (1 - U[k])
        else:
            t.append(rem * U[k])
    return np.array(t).T, W * jac                         # points in standard simplex, weights
def polytope_integral(H, f, n):
    V, r = polytope_vertices(H)
    tri = Delaunay(V)
    T, Wt = simplex_rule(V.shape[1], n)
    tot = 0.0; vol = 0.0
    for simp in tri.simplices:
        P = V[simp]; E = (P[1:] - P[0]).T
        det = abs(np.linalg.det(E))
        X = P[0] + T @ E.T
        tot += det * np.sum(Wt * f(X)); vol += det * np.sum(Wt)
    assert abs(vol / ConvexHull(V).volume - 1) < 1e-9     # rule integrates 1 exactly
    return tot, vol, len(tri.simplices), r
lamf, af, bf, uf = float(lam), float(a_), float(b_), float(u_)
def f21(X):
    a1, a2, a3, a4 = X.T; a5 = 1 - a1 - a2 - a3 - a4
    return 1.0 / (a1 * a2 * a3 * a4 * a5)
f22 = f21   # same density (product of the 4 variables times the last alpha)
# Lemma 21 statement, Gamma_2: xi<=a4<a3<a2<a1<a, a1+a2<a, a2+a3+a4>b; n5 prime >= p4
H21 = [([0, 0, 0, 1], -lamf), ([0, 0, 1, -1], 0.0), ([0, 1, -1, 0], 0.0), ([1, -1, 0, 0], 0.0),
       ([-1, 0, 0, 0], af), ([-1, -1, 0, 0], af), ([0, 1, 1, 1], -bf), ([-1, -1, -1, -2], 1.0)]
# Lemma 22 statement, Gamma_2 in (a2,a3,a4,a5), a6 = 1 - sum:
# xi<=a2..a6<=u, a2,a4>a3, a2+a4<a, a3+a4+a5>b, a6>=a5
def box4(i):
    e = [0, 0, 0, 0]; e[i] = 1; return [(e, -lamf), ([-x for x in e], uf)]
H22 = sum((box4(i) for i in range(4)), []) + [
       ([1, -1, 0, 0], 0.0), ([0, -1, 1, 0], 0.0), ([-1, 0, -1, 0], af), ([0, 1, 1, 1], -bf),
       ([-1, -1, -1, -2], 1.0), ([-1, -1, -1, -1], 1 - lamf), ([1, 1, 1, 1], uf - 1)]
# [19] Prop 2 / [8] (2.21) form: a2+a3+a5>b instead of a3+a4+a5>b
H22p = [h for h in H22 if h != ([0, 1, 1, 1], -bf)] + [([1, 1, 0, 1], -bf)]
mid1 = (float(lo1) + float(hi1)) / 2; mid2 = (float(lo2) + float(hi2)) / 2
sv = {}
for nm, H, mid in [("I21", H21, mid1), ("I22", H22, mid2), ("I22 Prop-2 form", H22p, mid2)]:
    for n in [6, 10]:
        v, vol, ns, r = polytope_integral(H, f21, n)
        sv[(nm, n)] = v
        print(f"  simplex method {nm}, n={n}: {v:.15e}  ({ns} simplices, rel dev from enclosure midpoint {v / mid - 1:+.2e})")
check("B12 statement-region simplex method agrees with the enclosure to 1e-8 (I21)", abs(sv[("I21", 10)] / mid1 - 1) < 1e-8)
check("B13 statement-region simplex method agrees with the enclosure to 1e-8 (I22)", abs(sv[("I22", 10)] / mid2 - 1) < 1e-8)
check("B14 Prop-2 form (a2+a3+a5>b) gives the same value as Lemma-22 form (p2<->p4)",
      abs(sv[("I22 Prop-2 form", 10)] / sv[("I22", 10)] - 1) < 1e-8)
H21bad = [h for h in H21 if h != ([-1, -1, 0, 0], af)]
vbad = polytope_integral(H21bad, f21, 10)[0]
check("B15 NEG: dropping a1+a2<a in Lemma 21 changes the value by > 5%", abs(vbad / mid1 - 1) > 0.05, neg=True,
      info=f"{vbad:.4e}")
H22bad = [h for h in H22 if h != ([-1, -1, -1, -2], 1.0)]
vbad2 = polytope_integral(H22bad, f21, 10)[0]
check("B16 NEG: dropping a6>=a5 in Lemma 22 changes the value by > 20%", abs(vbad2 / mid2 - 1) > 0.2, neg=True,
      info=f"{vbad2:.4e}")
H22bad3 = [h for h in H22 if h != ([0, 1, 1, 1], -bf)] + [([0, 1, 1, 1], -(bf + 0.001))]
vbad3 = polytope_integral(H22bad3, f21, 10)[0]
check("B16' NEG: shifting b by 0.001 in Lemma 22 moves the value outside the enclosure",
      not (float(lo2) <= vbad3 <= float(hi2)), neg=True, info=f"{vbad3:.6e}")

# ---- B17-B19. Structure of the cell decomposition --------------------------
br1 = sorted(set(br for br, _ in cells1)); br2 = sorted(set(br for br, _ in cells2))
check("B17 I21: lower a4-limit is always b-a2-a3 (branch 'xi' never active)", all(b == 'b' for b, _ in br1),
      info=str(br1))
check("B18 I22: a5-limits are always [b-a3-a4, S/2]", br2 == [('b', 'S2')], info=str(br2))
def cells_volume(cells):
    V = Fr(0)
    for br, cell in cells:
        c_lo, c_hi, g_lo, g_hi, f_lo, f_hi, _ = cell
        D = lsub(f_hi, f_lo)
        def inner(x1):
            gl = ev(g_lo, (x1,)); gh = ev(g_hi, (x1,))
            return (gh - gl) * ev(D, (x1, (gl + gh) / 2))
        m = (c_lo + c_hi) / 2     # inner is a cubic in x1: Simpson is exact
        V += (c_hi - c_lo) / 6 * (inner(c_lo) + 4 * inner(m) + inner(c_hi))
    return V
# the 3-D regions of the outer variables are convex: {min(U-branches) > max(L-branches)}
H3_21 = [([1, 0, 0], -lamf), ([-1, 0, 0], af), ([0, 1, 0], -lamf), ([1, -1, 0], 0.0), ([-1, -1, 0], af),
         ([0, 0, 1], -lamf), ([0, 1, -1], 0.0),
         ([0, 1, 2], -bf),                         # a3 > b-a2-a3
         ([-1, -1, -1], 1 - 2 * lamf),             # S/2 > xi
         ([-1, 1, 1], 1 - 2 * bf)]                 # S/2 > b-a2-a3   (a3 > xi is listed)
H3_22 = [([1, 0, 0], -lamf), ([-1, 0, 0], uf), ([0, 1, 0], -lamf), ([0, -1, 0], uf), ([1, -1, 0], 0.0),
         ([0, -1, 1], 0.0), ([0, 0, 1], -lamf), ([0, 0, -1], uf), ([-1, 0, -1], af),
         ([0, 1, 1], uf - bf),                     # u > b-a3-a4
         ([-1, -1, -1], 1 - 2 * lamf),             # S/2 > xi
         ([-1, 1, 1], 1 - 2 * bf)]                 # S/2 > b-a3-a4
for prob, cells, H3 in [(1, cells1, H3_21), (2, cells2, H3_22)]:
    Vc = cells_volume(cells)
    Vh = ConvexHull(polytope_vertices(H3)[0]).volume
    check(f"B19 problem {prob}: exact cell volume {float(Vc):.12e} = half-space polytope volume {Vh:.12e}",
          abs(Vh / float(Vc) - 1) < 1e-9)
print()
print(f"I21 (Lemma 21) enclosure: [{lo1.str(12)}, {hi1.str(12)}]")
print(f"I22 (Lemma 22) enclosure: [{lo2.str(12)}, {hi2.str(12)}]")
print(f"sum               : [{tot_lo.str(12)}, {tot_hi.str(12)}]   vs 1/50000 = 2e-5")
print()
print(f"SUMMARY: {NCHK} checks, {NFAIL} failures, {NNEG} negative controls; runtime {time.time() - T0:.1f} s")
