#!/usr/bin/env python3
"""Checks for Stadlmann [19] App. A, Lemmas 23-24, as used (through [19] Lemma 3) by [8] App. A.4.2.

[19] = J. Stadlmann, arXiv:2309.00425v3 (SHA-256 d356514b...e9ea399), pp. 39-42 (Lemmas 23-26, (A.1)-(A.5)).
[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930), pp. 6, 10, 12, 35.
[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c), Lemma 4.9 (pp. 29-32), (5.10)-(5.30).
Card: notes/oai186-stadlmann-L23-24-check.md.

Run: /usr/bin/python3 -I code/oai186_stadlmann_L23_24_check.py > code/oai186_stadlmann_L23_24_check.out
Standard library only, no network.

Exactness.  Part A works in Z[zeta_q] = Z[X]/Phi_q(X): a sum of roots of unity is a coefficient list of length q
(exponents mod q), and it is 0 iff its reduction modulo the cyclotomic polynomial Phi_q is 0 (exact integer
polynomial division; Phi_q is monic).  Parts B-D use integers and Fractions.  The single floating-point line (A5) is
an illustration of the tail decay and is labelled as such.
"""
import cmath
import itertools
import math
import random
import sys
import time
from fractions import Fraction

T0 = time.time()
RESULTS = []  # (id, ok, neg, text)


def check(cid, ok, text, neg=False):
    RESULTS.append((cid, bool(ok), neg, text))
    tag = "PASS" if ok else "FAIL"
    if neg:
        tag += " (negative control: the negated claim was refuted as intended)" if ok else " (negative control)"
    print(f"[{tag}] {cid}: {text}")
    sys.stdout.flush()


def is_squarefree(n):
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def lcm(a, b):
    return a * b // math.gcd(a, b)


def tau(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


# ---------------------------------------------------------------- cyclotomic arithmetic

_PHI = {}


def poly_divmod(num, den):
    """num, den: integer coefficient lists, lowest degree first; den monic.  Returns remainder."""
    num = list(num)
    dd = len(den) - 1
    assert den[-1] == 1
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        if c:
            for j in range(dd + 1):
                num[i - dd + j] -= c * den[j]
    rem = num[:dd] if dd > 0 else []
    return rem


def poly_exact_div(num, den):
    num = list(num)
    dd = len(den) - 1
    q = [0] * (len(num) - dd)
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        q[i - dd] = c
        if c:
            for j in range(dd + 1):
                num[i - dd + j] -= c * den[j]
    assert all(v == 0 for v in num[:dd])
    return q


def phi(q):
    if q in _PHI:
        return _PHI[q]
    p = [-1] + [0] * (q - 1) + [1]  # X^q - 1
    for d in range(1, q):
        if q % d == 0:
            p = poly_exact_div(p, phi(d))
    _PHI[q] = p
    return p


def is_zero_cyc(vec, q):
    """vec[j] = coefficient of zeta_q^j (j mod q).  True iff sum vec[j] zeta^j = 0 exactly."""
    if q == 1:
        return sum(vec) == 0
    return all(c == 0 for c in poly_divmod(vec, phi(q)))


# ======================================================================== Part A: Lemma 24 (completion in m)
print("Part A: [19] Lemma 24 (completion of sums), exact finite form and its truncation")
rng = random.Random(20261201)


def lemma24_vectors(q, psi, cs, avals, hset):
    """Return (LHS*q, RHS*q) as cyclotomic vectors for: q*sum_i c_i sum_m psi(m) 1_{m = a_i (q)}
    versus  sum_{h in hset} sum_i c_i zeta^{a_i h} * sum_m psi(m) zeta^{-m h}   (h = 0 gives the main term)."""
    lhs = [0] * q
    for c, a in zip(cs, avals):
        lhs[0] += q * c * sum(v for m, v in psi.items() if (m - a) % q == 0)
    rhs = [0] * q
    for h in hset:
        for c, a in zip(cs, avals):
            for m, v in psi.items():
                rhs[(h * (a - m)) % q] += c * v
    return lhs, rhs


# A1: exact identity with h over the representatives (-q/2, q/2] (what the proof of [15] Lemma 4.9 uses).
ok = True
ncase = 0
for q in list(range(1, 31)) + [36, 42, 60]:
    for _ in range(4):
        X = rng.randint(1, 3 * q + 5)
        psi = {m: rng.randint(0, 9) for m in range(1, X + 1)}
        k = rng.randint(1, 5)
        cs = [rng.randint(-5, 5) for _ in range(k)]
        av = [rng.randrange(q) for _ in range(k)]
        hs = [h for h in range(-((q - 1) // 2), q // 2 + 1)]
        lhs, rhs = lemma24_vectors(q, psi, cs, av, hs)
        ok &= is_zero_cyc([a - b for a, b in zip(lhs, rhs)], q)
        # the h = 0 term is (1/q) sum psi * sum c  (times q): check separately
        main = [0] * q
        main[0] = sum(psi.values()) * sum(cs)
        r0 = [0] * q
        for c, a in zip(cs, av):
            for m, v in psi.items():
                r0[0] += c * v
        ok &= (main == r0)
        ncase += 1
check("A1", ok, f"exact in Z[zeta_q], {ncase} random cases, q <= 60: sum_i c_i sum_m psi(m)1_(m=a_i (q)) = "
      "(1/q) sum psi sum c + (M/q) sum_(h in (-q/2,q/2], h != 0) phi_H(h) sum_i c_i e(a_i h/q) with phi_H as in "
      "(A.4) (discrete, q-periodic in h); this is the untruncated Lemma 24")

# A2: phi_H of (A.4) is q-periodic in h (discrete transform), so the h-range must not wrap around.
ok = True
for q in range(1, 25):
    psi = {m: rng.randint(0, 9) for m in range(1, 2 * q + 4)}
    for h in range(-q, q + 1):
        v1 = [0] * q
        v2 = [0] * q
        for m, val in psi.items():
            v1[(-m * h) % q] += val
            v2[(-m * (h + q)) % q] += val
        ok &= (v1 == v2)
check("A2", ok, "exact: phi_H(h + q) = phi_H(h) for the discrete phi_H of (A.4) (q <= 24, |h| <= q); "
      "so an h-range 0 < |h| <= B with B >= q counts residue classes twice")

# A3 (finding F1, negative control): Lemma 24 as literally stated (no upper bound on B) is false for B >= q.
# q = 1: every B >= M^(-1+eps) is admissible; take B = 1.  phi_H(h) = (1/M) sum psi for all h.
psi = {m: 1 for m in range(100, 201)}  # a nonnegative bump-like block at scale M = 100 (values exact)
Msc = 100
q = 1
cs = [1]
av = [0]
lhs = sum(psi.values())
main = Fraction(sum(psi.values()), q) * sum(cs)
phiH = Fraction(sum(psi.values()), Msc)
rhs_trunc = main + Fraction(Msc, q) * sum(phiH * cs[0] for h in (-1, 1))
check("A3", rhs_trunc != lhs and rhs_trunc == 3 * lhs,
      f"q = 1, B = 1 >= q M^(-1+eps): Lemma 24's right side = {rhs_trunc} = 3 x left side {lhs}; the difference "
      "is not O(M^-A sum|c_i|).  Lemma 24 needs B < q; B <= q/2 is a convenient sufficient form (see A6, A6N). "
      "(For q = 1 the ratio 3 holds for every psi, so the non-smooth block psi used here is no loss.)", neg=True)

# A3b: general B >= q: exact cyclotomic discrepancy is nonzero, q = 5, B = 5.
q = 5
psi = {m: rng.randint(1, 9) for m in range(1, 23)}
cs = [2, -1, 3]
av = [1, 3, 4]
hs_lit = [h for h in range(-5, 6)]  # 0 < |h| <= 5 together with the main term h = 0
lhs, rhs = lemma24_vectors(q, psi, cs, av, hs_lit)
check("A3b", not is_zero_cyc([a - b for a, b in zip(lhs, rhs)], q),
      "exact: q = 5, B = 5: the identity with h over the integers 0 < |h| <= B is FALSE (residues counted twice)",
      neg=True)

# A4: B <= q/2 is satisfied in [19]'s application.  q = r q0 q1' q2' with r in [R,2R), q_i in [Q,2Q) (dyadic),
# B = H(q0) = x^eps R Q^2/(q0 M):  B/q in (x^eps/(8M), x^eps/M].  Exponent bookkeeping with [8]'s numbers.
OM = Fraction(253, 20000)
DE = Fraction(9, 10 ** 7)
EP = DE / 10 ** 101
gam_lo = 32 * OM + 10 * DE + 400 * EP
gam_hi = Fraction(1, 2)
ok = True
for gam in (gam_lo, Fraction(9, 20), gam_hi):
    eM = 1 - gam  # M = x^(1-gamma) (M N ~ x)
    # B/q <= x^(eps - eM) <= 1/2 for large x  <=>  eps - eM < 0
    ok &= (EP - eM < 0)
    # B/q >= x^eps/(8M) >= M^(-1+eps') with eps' = eps/2:  eps - eM >= -eM + eM*eps/2, i.e. eps >= eM eps/2
    ok &= (EP > eM * EP / 2)
check("A4", ok, "exact exponents at omega = 253/20000, delta = 9e-7, eps = delta/10^101, gamma in [(A.9) lower, 1/2]: "
      "q M^(-1+eps/2) << H(q0) <= q/2 for large x, so Lemma 24 is applied in its valid range (B/q ~ x^eps/M)")

# A4b: total error of Lemma 24 over (r, l, q1, q2):  M^-A * R*(N/R)*Q^2*N  vs  N^2 M R^-1:  need Q^2 R <= M^(A+1)
# up to logs.  Q^2 R = (QR)^2/R <= x^(1+4w+2eps)/x^(-4eps-delta+gamma).  A = 1 suffices.
ok = True
for gam in (gam_lo, Fraction(9, 20), gam_hi):
    eQ2R = 1 + 4 * OM + 2 * EP - (gam - 4 * EP - DE)
    ok &= eQ2R < 2 * (1 - gam)
check("A4b", ok, "exact exponents: sum over r, l, q1, q2 of Lemma 24's error M^-A sum|c_n| is << N^2 M R^-1 x^-c "
      "already for A = 1 (Q^2 R <= x^(1+4w+delta+6eps-gamma) < M^2)")

# A5 [float illustration only]: the tail sum_{B<|h|<=q/2} decays for a C^infinity bump.
def bump(t):
    if t <= 1 or t >= 2:
        return 0.0
    return math.exp(-1.0 / ((t - 1) * (2 - t)))


Mf = 400
qf = 997
epsf = 0.6
Bf = qf * Mf ** (-1 + epsf)
psif = {m: bump(m / Mf) for m in range(Mf, 2 * Mf + 1)}
cf = [1.0, -0.5, 0.25]
af = [3, 500, 911]
lhsf = sum(c * sum(v for m, v in psif.items() if (m - a) % qf == 0) for c, a in zip(cf, af))
rhsf = sum(psif.values()) / qf * sum(cf)
for h in range(-(qf // 2), qf // 2 + 1):
    if h == 0 or abs(h) > Bf:
        continue
    ph = sum(v * cmath.exp(-2j * math.pi * m * h / qf) for m, v in psif.items()) / Mf
    rhsf += Mf / qf * ph * sum(c * cmath.exp(2j * math.pi * a * h / qf) for c, a in zip(cf, af))
err = abs(lhsf - rhsf)
check("A5", err < 1e-6 * sum(abs(c) for c in cf),
      f"[float illustration, not a proof] bump at M = {Mf}, q = {qf}, B = q M^(-0.4) = {Bf:.1f}: |LHS - truncated "
      f"RHS| = {err:.2e} (relative to sum|c| = 1.75)")

# A4c [audit]: the ratio B/q itself, exactly.  q = [q1,q2] r = r q1 q2/q0 with dyadic r in [R,2R), q_i in [Q,2Q);
# B = H(q0) = x^eps R Q^2/(q0 M).  Then (B/q) * (M/x^eps) = R Q^2/(r q1 q2) lies in (1/8, 1].
ok = True
for _ in range(3000):
    R = rng.randint(1, 60)
    Qv = rng.randint(1, 60)
    r = rng.randint(R, 2 * R - 1) if R > 1 else 1
    q1 = rng.randint(Qv, 2 * Qv - 1) if Qv > 1 else 1
    q2 = rng.randint(Qv, 2 * Qv - 1) if Qv > 1 else 1
    q0 = math.gcd(q1, q2)
    qmod = lcm(q1, q2) * r
    ratio = Fraction(R * Qv * Qv, q0) / qmod  # = (B/q) * M / x^eps
    ok &= Fraction(1, 8) < ratio <= 1
check("A4c", ok, "[audit] exact on 3000 random dyadic (R, Q, r, q1, q2): H(q0)/([q1,q2] r) = (x^eps/M) * t with "
      "t in (1/8, 1]; so B/q ~ x^eps/M, which is <= 1/2 and >= M^(-1+eps) once x^eps >> 8 and M <= x")

# A6 / A6N [audit, float illustration]: the real threshold is B < q (up to a margin q M^(-1+eps)), not B <= q/2.
# q = 7 << M = 400: B = 6 (> q/2) double-counts the classes h = +-4..+-6, but there Psi(h/q) is negligible;
# B = 7 adds h = +-7, where Psi(1) = Psi(0) = sum psi: the error is (2/q) * sum psi * sum c, i.e. about twice the
# left side (which is ~ sum psi / q).
def lemma24_float(q, psi, cs, avals, B, Msc):
    lhs_ = sum(c * sum(v for m, v in psi.items() if (m - a) % q == 0) for c, a in zip(cs, avals))
    rhs_ = sum(psi.values()) / q * sum(cs)
    for h in range(-int(B), int(B) + 1):
        if h == 0:
            continue
        ph_ = sum(v * cmath.exp(-2j * math.pi * m * h / q) for m, v in psi.items()) / Msc
        rhs_ += Msc / q * ph_ * sum(c * cmath.exp(2j * math.pi * a * h / q) for c, a in zip(cs, avals))
    return abs(lhs_ - rhs_)


e6 = lemma24_float(7, psif, [1.0], [3], 6, Mf)
e7 = lemma24_float(7, psif, [1.0], [3], 7, Mf)
check("A6", e6 < 1e-6, f"[float illustration] q = 7, M = {Mf}, B = 6 in (q/2, q): |LHS - RHS| = {e6:.2e} "
      "(classes counted twice, but at |h/q mod 1| >= 1/7 where Psi is negligible)")
check("A6N", abs(e7 - 2 * sum(psif.values()) / 7) < 1e-6 * sum(psif.values()),
      f"[float, negative control] claim 'Lemma 24 holds at B = q' FAILS: q = 7, B = 7: |LHS - RHS| = {e7:.4f} = "
      f"(2/q) sum psi = {2 * sum(psif.values()) / 7:.4f}, not O(M^-A)", neg=True)

# ======================================================================== Part B: Lemma 24 inside Lemma 26's proof
print("Part B: the application of Lemma 24 to Lemma 23's Sigma(b1,b2) (proof of [19] Lemma 26)")


def inv_mod(a, m):
    return pow(a, -1, m) if m > 1 else 0


# B1: [15] (5.22) / [19]'s y: for squarefree q1 r, q2 r, (n, q1 r) = (n + l r, q2) = 1, the set of m mod [q1,q2] r with
# m n = b1 (q1), m (n+lr) = b2 (q2), m n = a (r) is one class y iff C*(n) = 1 (b1/n = b2/(n+lr) mod (q1,q2)),
# empty otherwise.
sqf = [k for k in range(1, 43) if is_squarefree(k)]
ok = True
cnt = 0
for _ in range(1500):
    r = rng.choice(sqf)
    q1 = rng.choice([k for k in sqf if math.gcd(k, r) == 1 and k <= 30])
    q2 = rng.choice([k for k in sqf if math.gcd(k, r) == 1 and k <= 30])
    P = lcm(lcm(q1, q2), r)
    if P > 3000:
        continue
    a = rng.choice([t for t in range(1, P + 1) if math.gcd(t, P) == 1])
    b1 = rng.choice([t for t in range(1, P + 1) if math.gcd(t, P) == 1])
    b2 = rng.choice([t for t in range(1, P + 1) if math.gcd(t, P) == 1])
    l = rng.choice([t for t in range(-12, 13) if t != 0])
    n = rng.randrange(1, 5 * P)
    if math.gcd(n, q1 * r) != 1 or math.gcd(n + l * r, q2) != 1:
        continue
    q0 = math.gcd(q1, q2)
    Cstar = (b1 * inv_mod(n, q0) - b2 * inv_mod((n + l * r) % q0 if q0 > 1 else 0, q0)) % q0 == 0 if q0 > 1 else True
    sols = [m for m in range(P) if (m * n - b1) % q1 == 0 and (m * (n + l * r) - b2) % q2 == 0 and (m * n - a) % r == 0]
    ok &= (len(sols) == 1) if Cstar else (len(sols) == 0)
    if Cstar and sols:
        y = sols[0]
        ok &= (y * n - b1) % q1 == 0 and (y * (n + l * r) - b2) % q2 == 0
    cnt += 1
check("B1", ok, f"exhaustive in m on {cnt} random instances (squarefree q1 r, q2 r, all units): the three congruences "
      "define exactly one class y mod [q1,q2]r when C*(n) = 1 and none otherwise ([15] (5.22), [19] Lemma 23's y)")

# B1N: drop squarefreeness of q1 r: q1 = r = 3, q2 = 1, b1 = 1, a = 2, n = 1: no class although C*(n) = 1.
q1, q2, r, a, b1, b2, n, l = 3, 1, 3, 2, 1, 1, 1, 1
P = lcm(lcm(q1, q2), r)
sols = [m for m in range(P) if (m * n - b1) % q1 == 0 and (m * (n + l * r) - b2) % q2 == 0 and (m * n - a) % r == 0]
check("B1N", len(sols) == 0, "claim 'a class y exists whenever C*(n) = 1' FAILS when (q1, r) > 1 (q1 = r = 3): "
      "the CRT step needs q1 r, q2 r squarefree ([19]: | P(x^delta); [8]: | P_I)", neg=True)


# B2: CRT phase split e_{r q0 q1 q2}(y h) = Phi_l(h, n, r, q0, q1', q2') (with q1 = q0 q1', q2 = q0 q2').
def frac_mod1(x):
    return x - math.floor(x)


def Phi(h, n, r, q0, q1p, q2p, a, b1, b2, l):
    t1 = Fraction((a * h * inv_mod(n * q0 * q1p * q2p % r, r)) % r, r) if r > 1 else Fraction(0)
    m2 = q0 * q1p
    t2 = Fraction((b1 * h * inv_mod(n * r * q2p % m2, m2)) % m2, m2) if m2 > 1 else Fraction(0)
    t3 = Fraction((b2 * h * inv_mod((n + l * r) * r * q0 * q1p % q2p, q2p)) % q2p, q2p) if q2p > 1 else Fraction(0)
    return frac_mod1(t1 + t2 + t3)


ok = True
cnt = 0
for _ in range(1500):
    r = rng.choice(sqf)
    q0 = rng.choice([k for k in sqf if math.gcd(k, r) == 1 and k <= 15])
    q1p = rng.choice([k for k in sqf if math.gcd(k, r * q0) == 1 and k <= 15])
    q2p = rng.choice([k for k in sqf if math.gcd(k, r * q0 * q1p) == 1 and k <= 15])
    q1, q2 = q0 * q1p, q0 * q2p
    P = r * q0 * q1p * q2p
    if P > 20000:
        continue
    units = lambda: rng.choice([t for t in range(1, 200) if math.gcd(t, P) == 1])
    a, b1, b2 = units(), units(), units()
    l = rng.choice([t for t in range(-12, 13) if t != 0])
    found = False
    for n in range(1, 4 * P):
        if math.gcd(n, r * q0 * q1p) == 1 and math.gcd(n + l * r, q0 * q2p) == 1:
            if q0 == 1 or (b1 * inv_mod(n % q0, q0) - b2 * inv_mod((n + l * r) % q0, q0)) % q0 == 0:
                found = True
                break
    if not found:
        continue
    # y by CRT
    y = None
    for m in range(P):
        if (m * n - b1) % q1 == 0 and (m * (n + l * r) - b2) % q2 == 0 and (m * n - a) % r == 0:
            y = m
            break
    if y is None:
        ok = False
        continue
    for h in range(-6, 7):
        if h == 0:
            continue
        ok &= frac_mod1(Fraction(y * h, P)) == Phi(h, n, r, q0, q1p, q2p, a, b1, b2, l)
    ok &= (lcm(q1, q2) * r == P)
    cnt += 1
check("B2", ok, f"exact (Fractions mod 1) on {cnt} instances, 12 h each: e_([q1,q2]r)(y h) = Phi_l(h,n,r,q0,q1',q2') "
      "of [19] Lemma 26 / [15] (5.29), and [q1,q2] r = r q0 q1' q2'")

# B2N: q2 not squarefree (q1 = 2, q2 = 4): q0 = 2, q2' = 2, and q0 is not invertible mod q2': Phi_l is undefined.
q1, q2 = 2, 4
q0 = math.gcd(q1, q2)
q2p = q2 // q0
check("B2N", math.gcd(q0, q2p) > 1, "claim 'q0 = (q1,q2) is a unit mod q2/q0' FAILS for q2 = 4: the split (5.29) "
      "needs q2 squarefree", neg=True)

# B3: C0(n) on n mod q0: the solutions of b1/n = b2/(n+lr) (q0) with n, n+lr units form at most (q0, l) classes
# (since (q0, r b1) = 1), the source of the factor (q0, l) in Lemma 26's target.
ok = True
cnt = 0
for q0 in [k for k in range(2, 80) if is_squarefree(k)]:
    for _ in range(12):
        r = rng.choice([t for t in range(1, 60) if math.gcd(t, q0) == 1])
        b1 = rng.choice([t for t in range(1, q0) if math.gcd(t, q0) == 1] or [1])
        b2 = rng.choice([t for t in range(1, q0) if math.gcd(t, q0) == 1] or [1])
        l = rng.choice([t for t in range(-40, 41) if t != 0])
        s = 0
        for n in range(q0):
            if math.gcd(n, q0) == 1 and math.gcd(n + l * r, q0) == 1:
                if (b1 * inv_mod(n, q0) - b2 * inv_mod((n + l * r) % q0, q0)) % q0 == 0:
                    s += 1
        ok &= s <= math.gcd(q0, l)
        cnt += 1
check("B3", ok, f"exhaustive n mod q0 on {cnt} cases: #{{n : C0(n) = 1, units}} <= (q0, l)")

# B4: final q0, l summation of Lemma 26's proof:  sum_{q0 <= Q} (q0, l)/q0 <= tau(l) H_Q  and
# sum_{1 <= l <= L} tau(l) <= L H_L (H = harmonic number), exactly.
HQ = [Fraction(0)]
for k in range(1, 401):
    HQ.append(HQ[-1] + Fraction(1, k))
ok = True
for l in range(1, 151):
    t = tau(l)
    acc = Fraction(0)
    for Qv in range(1, 401):
        acc += Fraction(math.gcd(Qv, l), Qv)
        if Qv % 20 == 0 or Qv < 20:
            ok &= acc <= t * HQ[Qv]
ok2 = all(sum(tau(l) for l in range(1, L + 1)) <= L * HQ[L] for L in range(1, 401))
check("B4", ok and ok2, "exact: sum_{q0<=Q} (q0,l)/q0 <= tau(l) H_Q (l <= 150, Q <= 400) and sum_{l<=L} tau(l) <= L H_L "
      "(L <= 400); so the assumed Sigma* bound gives |Sigma1*| << M N (N/R) x^-eps log^2 x << N^2 M R^-1 log^-A x")

# B4N: without the q0^-2 in Lemma 26's target (q0^-1 instead) the q0-sum is sum (q0,l) >= Q: no log saving.
Qv, l = 400, 12
check("B4N", sum(math.gcd(k, l) for k in range(1, Qv + 1)) > tau(l) * HQ[Qv],
      "claim 'sum_{q0<=Q} (q0,l) <= tau(l) H_Q' FAILS (Q = 400, l = 12): the q0^-2 in the target of Lemma 26 is "
      "needed against the q0 M/(R Q^2) normalisation of (A.5)", neg=True)

# B5: normalisation of (A.5): M/(r[q1,q2]) = q0 M/(r q1 q2), and with dyadic r in [R,2R), q_i in [Q,2Q) it lies in
# (q0 M/(8 R Q^2), q0 M/(R Q^2)].
ok = True
for _ in range(2000):
    R = rng.randint(1, 50)
    Qv = rng.randint(1, 50)
    r = rng.randint(R, 2 * R - 1) if R > 1 else 1
    q1 = rng.randint(Qv, 2 * Qv - 1) if Qv > 1 else 1
    q2 = rng.randint(Qv, 2 * Qv - 1) if Qv > 1 else 1
    q0 = math.gcd(q1, q2)
    c = Fraction(1, r * lcm(q1, q2))
    ok &= c == Fraction(q0, r * q1 * q2)
    ok &= Fraction(q0, 8 * R * Qv * Qv) < c <= Fraction(q0, R * Qv * Qv)
check("B5", ok, "exact on 2000 random dyadic (r, q1, q2): 1/(r[q1,q2]) = q0/(r q1 q2) is within a factor 8 of "
      "q0/(R Q^2), the weight in (A.5)")

# ======================================================================== Part C: hypotheses vs [8]'s parameters
print("Part C: Lemma 23 / Lemma 26 hypotheses against [8]'s ranges (exact exponent arithmetic)")
a_star = Fraction(40481, 100000)
sig_m = Fraction(1, 2) - a_star


def ranges(om, de, si, ep):
    lo = max(Fraction(1, 4) + 12 * om + 4 * de + 100 * ep, 32 * om + 10 * de + 400 * ep)  # (A.9)
    hi = Fraction(1, 2) - 4 * om - 2 * de - 50 * ep
    return lo, hi


def c214(om, de, si):
    return 72 * om + 24 * de < 1 and 48 * om + 16 * de + 4 * si < 1 and 64 * om + 20 * de + 2 * si < 1


# C1: [8]'s order-three example (p. 12): omega = 253/20000, 0 < delta < 1e-6, sigma = sigma_m (+ tau chosen after).
ok = True
for de in (Fraction(1, 10 ** 7), Fraction(9, 10 ** 7), Fraction(999999, 10 ** 12)):
    om = Fraction(253, 20000)
    ok &= c214(om, de, sig_m)
    marg = 1 - 64 * om - 20 * de - 2 * sig_m
    tau_ = marg / 8
    ep = de / 10 ** 101
    si = sig_m + tau_
    ok &= c214(om, de, si)
    lo, hi = ranges(om, de, si, ep)
    ok &= lo <= Fraction(1, 2) - si          # (A.9) reaches down to N = x^(1/2 - sigma)
    ok &= lo > 4 * om + 2 * de and hi <= Fraction(1, 2)          # Lemma 23 / 26: gamma in (4w+2d, 1/2]
    ok &= lo > 12 * om + 6 * de and hi < Fraction(1, 2) - 2 * om - 8 * ep  # Lemma 3 / 27 range
    ok &= ep < de / 10 ** 100
check("C1", ok, "exact at [8]'s order-three example omega = 253/20000, delta in {1e-7, 9e-7, 1e-6 - 1e-12}, "
      "sigma = sigma_m + tau (tau = margin/8), eps = delta/10^101: (2.14) strict; (A.9) covers gamma down to 1/2 - sigma; "
      "(A.9) lies inside Lemma 23's (4w+2d, 1/2] and Lemma 3's (12w+6d, 1/2-2w-8eps); eps < 10^-100 delta")

# C1b: random admissible (omega, delta, sigma) with (2.14): same inclusions (enlargement omega0 -> omega by margin/8).
ok = True
cnt = 0
while cnt < 400:
    om0 = Fraction(rng.randint(1, 1388), 100000)
    de0 = Fraction(rng.randint(1, 4000), 100000)
    si = Fraction(rng.randint(1, 25000), 100000)
    if not c214(om0, de0, si):
        continue
    m = min(1 - 72 * om0 - 24 * de0, 1 - 48 * om0 - 16 * de0 - 4 * si, 1 - 64 * om0 - 20 * de0 - 2 * si)
    om, de = om0 + m / 1000, de0 + m / 1000
    ok &= c214(om, de, si)
    ep = de / 10 ** 101
    lo, hi = ranges(om, de, si, ep)
    if lo <= hi:
        ok &= lo > 4 * om + 2 * de and hi <= Fraction(1, 2)
        ok &= lo > 12 * om + 6 * de and hi < Fraction(1, 2) - 2 * om - 8 * ep
    # (A.9)'s lower end never exceeds 1/2 - sigma when (2.14) holds with room 400 eps
    ok &= (32 * om + 10 * de + 400 * ep <= Fraction(1, 2) - si) == (64 * om + 20 * de + 800 * ep + 2 * si <= 1)
    cnt += 1
check("C1b", ok, f"exact on {cnt} random admissible (omega0, delta0, sigma), enlarged by margin/1000: (A.9) inside "
      "Lemma 23's and Lemma 3's gamma ranges; (A.9)'s lower end <= 1/2 - sigma iff the third (2.14) inequality "
      "(with 800 eps room)")

# C1N: delta = 2e-6 at omega = 253/20000, sigma = sigma_m: (2.14) fails and (A.9) misses N = x^(1/2-sigma).
om, de = Fraction(253, 20000), Fraction(2, 10 ** 6)
lo, hi = ranges(om, de, sig_m, de / 10 ** 101)
check("C1N", (not c214(om, de, sig_m)) and lo > Fraction(1, 2) - sig_m,
      "claim '(A.9) covers N = x^(1/2-sigma_m) at delta = 2e-6' FAILS: the order-three example needs delta < 1e-6",
      neg=True)

# C2: [8] (A.10) inside [19] (A.1)-(A.2).  r from D^(3) (1,1): x^(-delta0-3eps) N <= r <= x^(-3eps) N, times a
# transferred factor c <= x^(eps/2) (c = x^o(1)), then dyadic R0 in [r/2, r]; q = qr in [x^(1/2-eps), x^(1/2+2w-eps)].
ok = True
for (om0, de0) in [(Fraction(253, 20000), Fraction(9, 10 ** 7)), (Fraction(1, 500), Fraction(1, 50))]:
    om, de = om0 * (1 + Fraction(1, 10 ** 6)), de0 * (1 + Fraction(1, 10 ** 6))
    ep = de / 10 ** 101
    # exponents relative to N for r (c contributes [0, eps/2]):
    r_lo, r_hi = -de0 - 3 * ep, -3 * ep + ep / 2
    ok &= (r_lo >= -de - 4 * ep) and (r_hi <= -2 * ep) and (r_hi < -2 * ep)  # strict: room for constants
    q_lo, q_hi = Fraction(1, 2) - ep, Fraction(1, 2) + 2 * om0 - ep
    ok &= (q_lo >= Fraction(1, 2) - ep) and (q_hi <= Fraction(1, 2) + 2 * om + ep)
check("C2", ok, "exact exponents: [8] (A.10) (r from D^(3) orientation (1,1), transferred c <= x^(eps/2), "
      "BV below x^(1/2-eps)) lies inside [19] (A.1)-(A.2), for the order-three and order-two example parameters")

# C3: Lemma 23's gamma > 4w + 2d gives R Q^2 << x^(1 - (delta - 6 eps)) (= [15] (5.15)) and H(q0) q0 << H0.
ok = True
for gam in (4 * OM + 2 * DE + Fraction(1, 10 ** 9), gam_lo, Fraction(1, 2)):
    eRQ2 = 2 * (Fraction(1, 2) + 2 * OM + EP) - (gam - 4 * EP - DE)
    ok &= eRQ2 <= 1 - (DE - 6 * EP) + 2 * Fraction(1, 10 ** 9) and eRQ2 < 1
    eH0 = EP + eRQ2 - (1 - gam)  # H q0 = x^eps R Q^2 / M,  M = x^(1-gamma)
    ok &= eH0 <= 4 * OM + DE + 7 * EP
check("C3", ok, "exact exponents: Lemma 23's gamma > 4w+2d gives R Q^2 << x^(1-delta+6eps) < x ([15] (5.15)) and "
      "q0 H(q0) <= x^(4w+delta+7eps) = H0 ([8] (A.12))")

# C3N: at gamma = 4w + delta (below Lemma 23's range) R Q^2 can reach x^(1 + 6 eps) > x.
gam = 4 * OM + DE
eRQ2 = 2 * (Fraction(1, 2) + 2 * OM + EP) - (gam - 4 * EP - DE)
check("C3N", eRQ2 > 1, "claim 'R Q^2 << x' FAILS at gamma = 4w + delta: the lower bound gamma > 4w+2d of Lemma 23 is "
      "what gives [15] (5.15), used for the l = 0 diagonal ([15] p. 47) inside Lemma 23's summary",
      neg=True)

# ======================================================================== Part D: coprimality reductions
print("Part D: coprimality reductions")
# D1: a, b1, b2 units mod P (P = P_I, squarefree) => (r q0 q1 q2, a b1 b2) = 1 for every r q0 [q1,q2] | P; and
# (q0, a b1 b2) = 1 ([19] Lemma 26 (iii); [8]: one fixed primitive class mod P_I, b_i coprime to P_I).
ok = True
for PI in (2 * 3 * 5 * 7, 3 * 5 * 7 * 11, 2 * 5 * 11 * 13):
    divs = [d for d in range(1, PI + 1) if PI % d == 0]
    units = [t for t in range(1, PI) if math.gcd(t, PI) == 1]
    for _ in range(300):
        a, b1, b2 = rng.choice(units), rng.choice(units), rng.choice(units)
        r, q1, q2 = rng.choice(divs), rng.choice(divs), rng.choice(divs)
        if math.gcd(r, q1) > 1 or math.gcd(r, q2) > 1:
            continue
        q0 = math.gcd(q1, q2)
        ok &= math.gcd(r * q1 * q2, a * b1 * b2) == 1 and math.gcd(q0, a * b1 * b2) == 1
check("D1", ok, "exact: classes coprime to P_I are units for every r, q1, q2 | P_I, and (q0, a b1 b2) = 1")

# D2: (q1, P(D0)) = (q2, P(D0)) = 1  =>  q0 = (q1,q2) is 1 or > D0 (exhaustive, D0 = 7, q_i <= 2000).
D0 = 7
rough = [k for k in range(1, 2001) if all(k % p for p in (2, 3, 5, 7))]
ok = all(math.gcd(x1, x2) == 1 or math.gcd(x1, x2) > D0 for x1 in rough[:300] for x2 in rough[:300])
check("D2", ok, "exhaustive (D0 = 7, 300 x 300 rough q_i): q0 = (q1,q2) = 1 or q0 > D0 (needed by Lemma 25 / [8] A.2)")

# ------------------------------------------------------------------------ summary
nfail = sum(1 for (_, ok, _, _) in RESULTS if not ok)
nneg = sum(1 for (_, _, neg, _) in RESULTS if neg)
print(f"runtime {time.time() - T0:.1f} s")
print(f"{len(RESULTS)} checks, {nfail} failures, {nneg} controls")
