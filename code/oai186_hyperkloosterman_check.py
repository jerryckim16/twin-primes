#!/usr/bin/env python3
"""Checks for [8] Section A.3 "Hyper-Kloosterman correlations" (p. 33): Lemma A.4, the unit-masked
correlations C_p(a,b;h), the 9 sqrt(p) bound, the Fourier coefficients of Kl3, and Lemma A.5.

[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930), p. 33.
[5]  = Fouvry-Kowalski-Michel, "The Friedlander-Iwaniec character sum", note (2013), friedlander-iwaniec-sum.pdf
       (SHA-256 16ffe513...6f66): S(alpha,beta) and Kl2 (p. 1), Prop. 2 (p. 1), Prop. 6 (p. 3).
[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c): Lemma 4.4 (p. 26), Rem. 6.10 (p. 69),
       Lemma 6.25 and Cor. 6.26 (pp. 79-81).
Card: notes/oai186-hyperkloosterman-check.md.

Run: /usr/bin/python3 -I code/oai186_hyperkloosterman_check.py > code/oai186_hyperkloosterman_check.out
Standard library only, no network.

Conventions.  e(x) = exp(2 pi i x).  An element sum_k c_k zeta_p^k of Z[zeta_p] is a length-p integer vector; it is
0 iff the vector is constant (the only relation is 1 + zeta + ... + zeta^{p-1} = 0).  A rational r is the vector
r*e_0.  We work with p*Kl3(c;p) = sum_{x1x2x3=c} e_p(x1+x2+x3) (vector N[c]) and K2(c;p) = sum_{u!=0} e_p(u+c/u)
(vector K[c]) so everything is integral.  Products/convolutions are done by Kronecker substitution in big integers
(all coefficients are nonnegative and < 2^40).  Group-ring identities for composite moduli are compared as exact
exponent-count vectors in Z[Z/m] (stronger than equality in C).  Inequalities are tested in double precision;
every float sum has <= 140 terms of modulus <= 9, so the rounding error is small (audit 1 Dec: < 1e-8 for B1, C5, C8; see the card), and all margins reported are
far larger than that.
"""
import cmath
import math
import random
import sys
import time
from math import gcd

T0 = time.time()
RESULTS = []
BITS = 40
MASK = (1 << BITS) - 1


def check(cid, ok, text, neg=False):
    RESULTS.append((cid, bool(ok), neg))
    tag = "PASS" if ok else "FAIL"
    if neg:
        tag += " (negative control: the wrong claim was refuted as intended)" if ok else " (negative control)"
    print(f"[{tag}] {cid}: {text}")
    sys.stdout.flush()


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def pf(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def sqfree(n):
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def inv(a, m):
    return pow(a, -1, m)


# ------------------------------------------------------------ exact Z[zeta_p] helpers

def enc(vec):
    x = 0
    for c in reversed(vec):
        x = (x << BITS) | c
    return x


def dec_fold(x, p):
    """decode a nonnegative Kronecker integer and fold exponents mod p."""
    out = [0] * p
    i = 0
    while x:
        out[i % p] += x & MASK
        x >>= BITS
        i += 1
    return out


def is_rational(vec, r_num, r_den=1):
    """vec (integers) equals the rational r_num/r_den in Z[zeta]?  i.e. r_den*vec - r_num*e_0 is constant."""
    w = [r_den * c for c in vec]
    w[0] -= r_num
    return all(c == w[0] for c in w)


def equal_cyc(v1, v2):
    d = [a - b for a, b in zip(v1, v2)]
    return all(c == d[0] for c in d)


def to_complex(vec, p, tab):
    return sum(c * tab[k] for k, c in enumerate(vec) if c)


def prime_tables(p):
    """N[c][k] = #{x in F_p^3: x1x2x3 = c, x1+x2+x3 = k}; K[c][k] = #{u != 0: u + c/u = k}."""
    N = [[0] * p for _ in range(p)]
    for x1 in range(p):
        for x2 in range(p):
            s12 = x1 + x2
            pr = x1 * x2 % p
            row = None
            for x3 in range(p):
                N[pr * x3 % p][(s12 + x3) % p] += 1
    K = [[0] * p for _ in range(p)]
    for c in range(p):
        for u in range(1, p):
            K[c][(u + c * inv(u, p)) % p] += 1
    return N, K


# ============================================================ Part A: normalisations (prime p)
PR = [p for p in primes_upto(61) if p >= 3]
TABS, ENC_N, ENC_R, ENC_K, CTAB = {}, {}, {}, {}, {}
for p in PR:
    N, K = prime_tables(p)
    R = [[N[c][(-j) % p] for j in range(p)] for c in range(p)]  # conj(p Kl3(c))
    TABS[p] = (N, K, R)
    ENC_N[p] = [enc(N[c]) for c in range(p)]
    ENC_R[p] = [enc(R[c]) for c in range(p)]
    ENC_K[p] = [enc(K[c]) for c in range(p)]
    CTAB[p] = [cmath.exp(2j * math.pi * k / p) for k in range(p)]

# A1: [5]'s Kl2(a) = p^{-1/2} sum_x e((a x + x^{-1})/p) equals K2(a;p)/sqrt(p)  (x -> x^{-1})
ok = True
for p in PR:
    K = TABS[p][1]
    for a in range(1, p):
        v = [0] * p
        for x in range(1, p):
            v[(a * x + inv(x, p)) % p] += 1
        ok &= v == K[a]
check("A1", ok, f"exact, p in 3..61, all a != 0: [5]'s sqrt(p)*Kl2(a) = sum_x e_p(a x + 1/x) equals [8]'s K2(a;p) = "
      f"sum_u e_p(u + a/u) as exponent multisets (the inner substitution x -> 1/x); so [5]'s normalised sum is K2/sqrt(p)")

# A2: Kl3(0;p) = 1/p, hence |Kl3(0;p)|^2 = p^{-2}  ([15] Rem 6.10: (-1)^{m-1} q^{-(m-1)/2} = p^{-1} for m = 3)
ok = all(is_rational(TABS[p][0][0], 1) for p in PR)
check("A2", ok, "exact, p in 3..61: p*Kl3(0;p) = 1 in Z[zeta_p], i.e. Kl3(0;p) = 1/p and |Kl3(0;p)|^2 = p^-2 "
      "(matches [15] Rem 6.10 for m = 3 and [8]'s 'unit mask removes |Kl3(0;p)|^2 = p^-2')")

# A3: conj Kl3(c) = Kl3(-c); K2 is real (symmetric multiset)
ok = all(TABS[p][2][c] == TABS[p][0][(-c) % p] for p in PR for c in range(p))
ok &= all(TABS[p][1][c][k] == TABS[p][1][c][(-k) % p] for p in PR for c in range(p) for k in range(p))
check("A3", ok, "exact, p in 3..61: conj(Kl3(c;p)) = Kl3(-c;p) for all c, and K2(c;p) is real (symmetric exponent "
      "multiset), so (A.6) involves real numbers and no conjugation is lost")

# A4: |Kl3(c;p)| <= 3 for c != 0 (Deligne; [10] Thm 4.1.1 / [15] Prop 6.9, Rem 6.10)  -- float instances
mx, arg = 0.0, None
mx_sqrt = 0.0
for p in PR:
    for c in range(1, p):
        z = abs(to_complex(TABS[p][0][c], p, CTAB[p])) / p
        if z > mx:
            mx, arg = z, (p, c)
        mx_sqrt = max(mx_sqrt, z * math.sqrt(p))
check("A4", mx <= 3 + 1e-9, f"float, p in 3..61, all c != 0: max |Kl3(c;p)| = {mx:.4f} at (p,c) = {arg} <= 3 "
      f"(finite instances of Deligne's bound; the bound itself is [Cl])")
check("A4N", mx_sqrt > 3, f"wrong normalisation 1/sqrt(p) instead of 1/p: max |p^-1/2 sum| = {mx_sqrt:.3f} > 3, "
      "so '|Kl3| <= 3' would FAIL; [8]'s 1/m normalisation (= [15] (6.10) with m = 3) is the right one", neg=True)

# ============================================================ Part B: Lemma A.4 second estimate (A.6)

def T8_all(p):
    """T8[(A,B)] = sum_{t != 0,-1} K2(A/t) K2(B/(t+1)) as exact vector, all A,B in F_p^x."""
    EK = ENC_K[p]
    invs = [0] + [inv(t, p) for t in range(1, p)]
    out = {}
    for A in range(1, p):
        for B in range(1, p):
            acc = 0
            for t in range(1, p - 1):  # t != 0, -1
                acc += EK[A * invs[t] % p] * EK[B * invs[t + 1] % p]
            out[(A, B)] = dec_fold(acc, p)
    return out


T8 = {}
mxB, argB, failB_neg = 0.0, None, False
for p in PR:
    T8[p] = T8_all(p)
    for (A, B), vec in T8[p].items():
        z = abs(to_complex(vec, p, CTAB[p]))
        r = z / (p * math.sqrt(p))
        if r > mxB:
            mxB, argB = r, (p, A, B)
        if z > 8 * math.sqrt(p) + 1e-9:
            failB_neg = True
check("B1", mxB <= 8 + 1e-9, f"float (from exact vectors), p in 3..61, all A, B != 0: max |sum_(t != 0,-1) "
      f"K2(A/t)K2(B/(t+1))| / (p sqrt p) = {mxB:.4f} at (p,A,B) = {argB} <= 8 ((A.6); finite instances of [5] Prop 2)")
check("B1N", failB_neg, "forgetting the factor p from the normalisation (claiming |sum K2 K2| <= 8 sqrt p) FAILS on "
      "these instances: (A.6) is [5] Prop 2 times p = (sqrt p)^2", neg=True)

# B2: [8]'s sum IS p*S(A,B) with [5]'s outer variable u = t (no outer substitution needed); the literal outer
# substitution u -> 1/t gives a different sum.
ok_direct, ok_outer, differs = True, True, 0
for p in PR:
    for A in range(1, p):
        for B in range(1, p):
            # [5]: S(A,B) = sum_{u in F_p^x - {-1}} Kl2(A/u) Kl2(B/(1+u)); times p = sum K2 K2 (by A1)
            acc = 0
            for u in range(1, p - 1):
                acc += ENC_K[p][A * inv(u, p) % p] * ENC_K[p][B * inv(1 + u, p) % p]
            ok_direct &= equal_cyc(dec_fold(acc, p), T8[p][(A, B)])
            acc2 = 0  # outer u -> 1/t : K2(A t) K2(B t/(t+1)); a reindexing of F_p - {0,-1}
            for t in range(1, p - 1):
                acc2 += ENC_K[p][A * t % p] * ENC_K[p][B * t * inv(t + 1, p) % p]
            ok_outer &= equal_cyc(dec_fold(acc2, p), T8[p][(A, B)])
            acc3 = 0  # wrong form: invert only the first argument
            for t in range(1, p - 1):
                acc3 += ENC_K[p][A * t % p] * ENC_K[p][B * inv(t + 1, p) % p]
            differs += not equal_cyc(dec_fold(acc3, p), T8[p][(A, B)])
check("B2", ok_direct, "exact, p in 3..61: the sum in (A.6) equals p*S(A,B) of [5] p. 1 with u = t literally "
      "(same excluded points t = 0, -1); the only change of normalisation is Kl2 = K2/sqrt(p) (A1)")
check("B3", ok_outer, "exact, p in 3..61: the outer substitution u -> 1/t maps F_p - {0,-1} to itself and gives the "
      "equal sum sum_t K2(At)K2(Bt/(t+1)); so 'substitute u -> u^-1' is harmless under either reading (inner: A1; outer: "
      "a reindexing), but not needed to reach the display")
check("B3N", differs > 0, f"wrong form sum_t K2(At)K2(B/(t+1)) (only one argument inverted) differs from the (A.6) sum "
      f"for {differs} (p,A,B): the exact checks B2/B3 do discriminate between forms", neg=True)

# ============================================================ Part C: unit-masked correlations C_p(a,b;h)

def C_all(p):
    """p^2 * C_p(1, beta; eta) as exact vectors, all beta in F_p^x, eta in F_p."""
    EN, ER = ENC_N[p], ENC_R[p]
    out = {}
    for beta in range(1, p):
        prods = [None] + [EN[v] * ER[beta * v % p] for v in range(1, p)]
        for eta in range(p):
            acc = 0
            for v in range(1, p):
                acc += prods[v] << (BITS * (eta * v % p))
            out[(beta, eta)] = dec_fold(acc, p)
    return out


CC = {}
ok_orth, neg_orth1, neg_orth_full, ok_prop6, ok_S, ok_full, neg_sign = True, False, False, True, True, True, False
mxC, argC, mxC0 = 0.0, None, 0.0
mx8 = 0.0
for p in PR:
    CC[p] = C = C_all(p)
    p2 = p * p
    for (beta, eta), vec in C.items():
        if eta == 0:
            # [8]: C_p(a,b;0) = p 1_{a=b} - 1 - p^-1 - p^-2  ; times p^2: p^3 1 - p^2 - p - 1
            target = (p ** 3 if beta == 1 else 0) - p2 - p - 1
            ok_orth &= is_rational(vec, target)
            if not is_rational(vec, (p ** 3 if beta == 1 else 0) - p2):
                neg_orth1 = True
            # full sum (v in F_p, including v = 0) adds |Kl3(0)|^2 = p^-2 -> must NOT satisfy the masked formula
            full = vec[:]
            full[0] += 1
            if not is_rational(full, target):
                neg_orth_full = True
            if beta != 1:
                mxC0 = max(mxC0, abs(to_complex(vec, p, CTAB[p])) / p2 / math.sqrt(p))
        else:
            # [5] Prop 6 + scaling t = eta*u: p^2 C(1,beta;eta) = p*T8(1/eta, beta/eta) - 1  (C = S(a/h,b/h) - p^-2)
            ie = inv(eta, p)
            rhs = [p * c for c in T8[p][(ie, beta * ie % p)]]
            rhs[0] -= 1
            ok_S &= equal_cyc(vec, rhs)
            wrong = rhs[:]
            wrong[0] += 2  # sign error: + p^-2
            if not equal_cyc(vec, wrong):
                neg_sign = True
            z = abs(to_complex(vec, p, CTAB[p])) / p2
            if z / math.sqrt(p) > mxC:
                mxC, argC = z / math.sqrt(p), (p, beta, eta)
            full = vec[:]
            full[0] += 1  # unmasked sum = S(a/h, b/h) exactly
            mx8 = max(mx8, abs(to_complex(full, p, CTAB[p])) / p2 / math.sqrt(p))
check("C1", ok_orth, "exact, p in 3..61, all b/a in F_p^x: C_p(a,b;0) = p 1_{a=b} - 1 - p^-1 - p^-2 ([8]'s "
      "orthogonality formula; by hand: Parseval over multiplicative characters with |tau(chi)|^2 = p, tau(chi_0) = -1)")
check("C1N", neg_orth1, "dropping the -p^-1 - p^-2 terms (C_p(a,b;0) = p 1_{a=b} - 1) is FALSE exactly", neg=True)
check("C1N2", neg_orth_full, "the UNmasked sum over all v in F_p (adds Kl3(0)conj Kl3(0) = p^-2) does NOT satisfy the "
      "stated formula: the formula is specific to the unit mask v in F_p^x", neg=True)

# [5] Prop 6 checked directly (all alpha != 0, all beta incl. 0) in [5]'s own variables
for p in PR:
    for alpha in range(1, p):
        for beta in range(p):
            acc = 0
            for t in range(1, p):
                if (t + beta) % p == 0:
                    continue
                acc += ENC_K[p][inv(t, p)] * ENC_K[p][alpha * inv(t + beta, p) % p]
            rhs = [p * c for c in dec_fold(acc, p)]
            rhs[0] -= 1
            ok_prop6 &= equal_cyc(CC[p][(alpha, beta)], rhs)
check("C2", ok_prop6, "exact, p in 3..61, all alpha != 0 and all beta (beta = 0 included): [5] Prop 6, "
      "sum_(a in F_p^x) Kl3(a) conj Kl3(alpha a) e_p(beta a) = sum_(t != 0,-beta) Kl2(1/t)Kl2(alpha/(t+beta)) - p^-2")
check("C3", ok_S, "exact, p in 3..61, all b/a, all h != 0: C_p(a,b;h) = S(a/h, b/h) - p^-2 with S = [5]'s sum "
      "(Prop 6 + t = h u/a); equivalently the UNmasked correlation equals S(a/h,b/h) exactly and the unit mask removes "
      "|Kl3(0;p)|^2 = p^-2. Hence |C_p| <= 8 sqrt p + p^-2 by [5] Prop 2 [Cl]")
check("C3N", neg_sign, "sign control: C_p(a,b;h) = S(a/h,b/h) + p^-2 is FALSE exactly", neg=True)

# C4: scaling C(a,b;h) = C(1,b/a;h/a) for all a,b,h directly (small p), so the (1,beta,eta) tables cover all a,b,h
ok = True
for p in [3, 5, 7, 11, 13]:
    EN, ER = ENC_N[p], ENC_R[p]
    for a in range(1, p):
        ia = inv(a, p)
        for b in range(1, p):
            for h in range(p):
                acc = 0
                for v in range(1, p):
                    acc += (EN[a * v % p] * ER[b * v % p]) << (BITS * (h * v % p))
                ok &= equal_cyc(dec_fold(acc, p), CC[p][(b * ia % p, h * ia % p)])
check("C4", ok, "exact, p in 3..13, all a, b != 0, all h: C_p(a,b;h) = C_p(1, b/a; h/a) (v -> v/a), so C1, C3 cover "
      "all (a,b,h)")

check("C5", mxC <= 9 and mx8 <= 8 + 1e-9, f"float, p in 3..61, h != 0: max |C_p(a,b;h)|/sqrt p = {mxC:.4f} at "
      f"(p, b/a, h/a) = {argC}; unmasked max |S|/sqrt p = {mx8:.4f} <= 8; both <= 9 (finite instances of [5] Prop 2)")
check("C6", mxC0 <= 9, f"exact formula C1: for a != b, h = 0, |C_p| = 1 + 1/p + 1/p^2 <= 9 sqrt p (max ratio "
      f"{mxC0:.4f}); for a = b, h = 0, C_p = p - 1 - 1/p - 1/p^2 in (0, p]. So the case display of [8] holds; note "
      "p <= 9 sqrt p for p <= 81, so the case split only matters for p > 81")
diag_ratio = min((p - 1 - 1 / p - 1 / p ** 2) / math.sqrt(p) for p in [61])
check("C6N", diag_ratio > 2, f"claiming |C_p(a,a;0)| <= 2 sqrt p FAILS (ratio {diag_ratio:.2f} at p = 61): the diagonal "
      "a = b, h = 0 is genuinely of size p and must be separated (it gives the gcd factor in Lemma A.5)", neg=True)

# Fourier coefficients of v -> Kl3(a v; p), unit mask:  p*FC(a,h) = p K2(-a/h) - 1 (h != 0), -1 (h = 0)
ok_fc, neg_fc, mxF = True, False, 0.0
for p in PR:
    EN = ENC_N[p]
    for a in range(1, p):
        for h in range(p):
            acc = 0
            for v in range(1, p):
                acc += EN[a * v % p] << (BITS * (h * v % p))
            vec = dec_fold(acc, p)
            if h == 0:
                ok_fc &= is_rational(vec, -1)
            else:
                c = (-a * inv(h, p)) % p
                rhs = [p * x for x in TABS[p][1][c]]
                rhs[0] -= 1
                ok_fc &= equal_cyc(vec, rhs)
                wr = [p * x for x in TABS[p][1][(a * inv(h, p)) % p]]
                wr[0] -= 1
                if not equal_cyc(vec, wr):
                    neg_fc = True
            mxF = max(mxF, abs(to_complex(vec, p, CTAB[p])) / p / math.sqrt(p))
check("C7", ok_fc, "exact, p in 3..61, all a != 0, all h: sum_(v in F_p^x) Kl3(av;p) e_p(hv) = K2(-a/h;p) - 1/p "
      "(h != 0) and = -1/p (h = 0) (orthogonality in x3); so |.| <= 2 sqrt p + 1/p <= 3 sqrt p given Weil |K2| <= 2 sqrt p [Cl]")
check("C7N", neg_fc, "sign control: K2(+a/h) in place of K2(-a/h) is FALSE exactly for some (p,a,h)", neg=True)
check("C8", mxF <= 3, f"float, p in 3..61: max |unit-masked Fourier coefficient of v -> Kl3(av;p)| / sqrt p = "
      f"{mxF:.4f} <= 3 ([8]'s '3 sqrt p'; finite instances)")

# ============================================================ Part D: composite moduli and Lemma A.5

def kl3_group_ring(m, units_only=False):
    """cnt[c] = exponent-count list of sum_{x1x2x3 = c mod m} e_m(x1+x2+x3)  (= m*Kl3(c;m))."""
    cnt = [[0] * m for _ in range(m)]
    rng = [x for x in range(m) if gcd(x, m) == 1] if units_only else list(range(m))
    for x1 in rng:
        for x2 in rng:
            pr, s = x1 * x2 % m, x1 + x2
            for x3 in rng:
                cnt[pr * x3 % m][(s + x3) % m] += 1
    return cnt


# D1: twisted multiplicativity ([15] Lemma 4.4 / proof of Lemma 6.25): Kl3(c; m1 m2) = Kl3(c m2bar^3; m1) Kl3(c m1bar^3; m2)
pairs = [(2, 3), (2, 5), (3, 5), (2, 7), (3, 7), (2, 11), (2, 13), (5, 7), (3, 11), (2, 15), (5, 6), (3, 10)]
ok, negc = True, False
GR = {}
for m in sorted({a for pq in pairs for a in pq} | {a * b for a, b in pairs}):
    GR[m] = kl3_group_ring(m)
for (m1, m2) in pairs:
    m = m1 * m2
    for c in range(m):
        for cube, store in ((3, "ok"), (1, "neg")):
            c1 = c * pow(inv(m2, m1), cube, m1) % m1
            c2 = c * pow(inv(m1, m2), cube, m2) % m2
            prod = [0] * m
            for y, ny in enumerate(GR[m1][c1]):
                if ny:
                    for z, nz in enumerate(GR[m2][c2]):
                        if nz:
                            prod[(y * m2 + z * m1) % m] += ny * nz
            if store == "ok":
                ok &= prod == GR[m][c]
            elif prod != GR[m][c]:
                negc = True
check("D1", ok, "exact in the group ring Z[Z/m], m = m1 m2 in {6,10,15,14,21,22,26,35,33,30,30,30}, all c mod m (units and "
      "non-units): m Kl3(c;m) = [m1 Kl3(c m2bar^3; m1)] [m2 Kl3(c m1bar^3; m2)], so [8]'s composite Kl3 is twisted-"
      "multiplicative as used in [15] Lemma 6.25")
check("D1N", negc, "without the cube (c m2bar in place of c m2bar^3) the factorisation is FALSE", neg=True)

# composite |Kl3(c;m)| <= 3^omega(m) for units (Rem 6.10 + D1), used for the H < 1 case
mxu = 0.0
for m, cnt in GR.items():
    tab = [cmath.exp(2j * math.pi * k / m) for k in range(m)]
    for c in range(m):
        if gcd(c, m) == 1:
            mxu = max(mxu, abs(sum(n * tab[k] for k, n in enumerate(cnt[c]) if n)) / m / 3 ** len(pf(m)))
check("D2", mxu <= 1 + 1e-9, f"float, composite m in D1, unit c: max |Kl3(c;m)| / 3^omega(m) = {mxu:.4f} <= 1 "
      "(the O(1)-term bound used for H < 1 in Lemma A.5, from [15] Rem 6.10 [Cl] and D1)")

# complex Kl3 at primes from the exact tables, composite via D1 (CRT product)
KL3P = {p: [to_complex(TABS[p][0][c], p, CTAB[p]) / p for c in range(p)] for p in PR}
KL3P[2] = [complex(sum(n * (-1) ** k for k, n in enumerate(GR[2][c]))) / 2 for c in range(2)]


def kl3c(c, m):
    val = 1 + 0j
    for p in pf(m):
        mp = m // p
        val *= KL3P[p][c * pow(inv(mp % p, p), 3, p) % p]
    return val


ok = True
for m in [6, 10, 15, 21, 30, 35]:
    tab = [cmath.exp(2j * math.pi * k / m) for k in range(m)]
    for c in range(m):
        if gcd(c, m) == 1:
            ok &= abs(sum(n * tab[k] for k, n in enumerate(GR[m][c])) / m - kl3c(c, m)) < 1e-9
check("D3", ok, "float: the CRT-product evaluation of composite Kl3 used below agrees with brute force to 1e-9")


def lcm(a, b):
    return a * b // gcd(a, b)


def g_data(s, r1, r2, a1, a2):
    d = gcd(r1, r2)
    u1, u2 = r1 // d, r2 // d
    sp = s * d
    X = a2 * u1 ** 3 - a1 * u2 ** 3
    G2 = gcd(X, d) * gcd(a2 * r1 ** 3 - a1 * r2 ** 3, s)  # G^2 as printed in [8]
    return d, u1, u2, sp, X, G2


# D4: the arithmetic of Lemma A.5's proof
ok, cnt = True, 0
neg_sd, neg_15 = False, False
sqf = [n for n in range(1, 31) if sqfree(n)]
rnd = random.Random(186)
for s in sqf:
    for r1 in sqf:
        for r2 in sqf:
            if gcd(s, r1 * r2) != 1:
                continue
            for _ in range(3):
                a1 = rnd.randrange(1, 10 ** 6)
                a2 = rnd.randrange(1, 10 ** 6)
                d, u1, u2, sp, X, G2 = g_data(s, r1, r2, a1, a2)
                q = s * lcm(r1, r2)
                cnt += 1
                ok &= (a2 * r1 ** 3 - a1 * r2 ** 3 == d ** 3 * X)
                ok &= gcd(sp, u1) == 1 and gcd(sp, u2) == 1 and gcd(u1, u2) == 1
                ok &= r1 * s == u1 * sp and r2 * s == u2 * sp and q == sp * u1 * u2
                ok &= gcd(X, sp) == G2
            # (s,d) = 1 is needed: drop it
    # negative: allow s sharing a prime with d
for (s, r1, r2, a1, a2) in [(3, 3, 6, 1, 1), (5, 5, 10, 2, 3), (3, 6, 15, 1, 2)]:
    d, u1, u2, sp, X, G2 = g_data(s, r1, r2, a1, a2)
    if gcd(X, sp) != G2:
        neg_sd = True
for (s, r1, r2, a1, a2) in [(1, 10, 15, 1, 1), (1, 14, 21, 3, 3)]:
    d, u1, u2, sp, X, G2 = g_data(s, r1, r2, a1, a2)
    if gcd(a2 - a1, d) != gcd(X, d):
        neg_15 = True
check("D4", ok, f"exact, {cnt} cases (squarefree s, r1, r2 <= 30, (s, r1 r2) = 1, random a_i): s' = sd, u1, u2 pairwise "
      "coprime; r_i s = u_i s'; q = s' u1 u2; a2 r1^3 - a1 r2^3 = d^3 (a2 u1^3 - a1 u2^3); and (a2 u1^3 - a1 u2^3, s') = G^2 "
      "as printed (uses (s,d) = 1)")
check("D4N", neg_sd, "with (s,d) > 1 (outside the hypotheses) the equality (a2u1^3 - a1u2^3, sd) = G^2 FAILS: the "
      "hypothesis (s, r1 r2) = 1 is used", neg=True)
check("D4N2", neg_15, "[15]'s factor (a2 - a1, d) differs from [8]'s (a2 u1^3 - a1 u2^3, d) when u1 != u2 "
      "(e.g. r1 = 10, r2 = 15, a1 = a2 = 1): the two lemmas are not the same statement", neg=True)

# D5: complete unit-masked Fourier coefficients F(n) = sum_{(h,q)=1} Kl3(a1h;r1s) conj Kl3(a2h;r2s) e_q(nh)
#     vs [8]'s explicit product of local bounds: 9 sqrt(p) or p at p | s' (p when a2u1^3 = a1u2^3 and n = 0 mod p),
#     3 sqrt(p) at p | u1 u2.  Hence |F(n)| <= 9^omega(q) sqrt(q) (X, n, s')^{1/2} <= 9^omega sqrt(q) G.
inst, ok, mx_rat, mx_ratG, mx_loc = 0, True, 0.0, 0.0, 0.0
configs = []
sqf2 = [n for n in range(1, 43) if sqfree(n)]
for s in sqf2:
    for r1 in sqf2:
        for r2 in sqf2:
            if gcd(s, r1 * r2) == 1 and 1 < s * lcm(r1, r2) <= 42 and r1 <= r2:
                configs.append((s, r1, r2))
for (s, r1, r2) in configs + [(5, 6, 3), (7, 2, 6), (1, 22, 33), (1, 26, 39), (5, 21, 14)]:
    q = s * lcm(r1, r2)
    d, u1, u2, sp, _, _ = g_data(s, r1, r2, 1, 1)
    U1 = [a for a in range(1, r1 * s + 1) if gcd(a, r1 * s) == 1]
    U2 = [a for a in range(1, r2 * s + 1) if gcd(a, r2 * s) == 1]
    allp = [(a1, a2) for a1 in U1 for a2 in U2]
    deg = [(a1, a2) for (a1, a2) in allp if (a2 * u1 ** 3 - a1 * u2 ** 3) % sp == 0]
    sel = allp if len(allp) <= 12 else rnd.sample(allp, 8) + deg[:6]
    E = [cmath.exp(2j * math.pi * k / q) for k in range(q)]
    H = [h for h in range(q) if gcd(h, q) == 1]
    for (a1, a2) in sel:
        f = {h: kl3c(a1 * h % (r1 * s), r1 * s) * kl3c(a2 * h % (r2 * s), r2 * s).conjugate() for h in H}
        X = a2 * u1 ** 3 - a1 * u2 ** 3
        G = math.sqrt(gcd(X, sp))
        for n in range(q):
            F = abs(sum(f[h] * E[n * h % q] for h in H))
            loc = 1.0
            for p in pf(q):
                if sp % p == 0:
                    loc *= p if (X % p == 0 and n % p == 0) else 9 * math.sqrt(p)
                else:
                    loc *= 3 * math.sqrt(p)
            inst += 1
            ok &= F <= loc * (1 + 1e-9) + 1e-9
            Gn = math.sqrt(gcd(gcd(X, n), sp))
            ok &= loc <= 9 ** len(pf(q)) * math.sqrt(q) * Gn * (1 + 1e-12)
            mx_loc = max(mx_loc, F / loc)
            mx_rat = max(mx_rat, F / (math.sqrt(q) * Gn))
            mx_ratG = max(mx_ratG, F / (math.sqrt(q) * G))
check("D5", ok, f"float, {len(configs) + 5} moduli configurations (q = s[r1,r2] <= 42 plus 5 larger, incl. d > 1 and "
      f"s > 1), {inst} coefficients F(n): |F(n)| <= prod of [8]'s local bounds (max ratio {mx_loc:.4f}) <= 9^omega(q) "
      f"sqrt(q) (X,n,s')^1/2; max |F(n)|/(sqrt(q)(X,n,s')^1/2) = {mx_rat:.4f}, max |F(n)|/(sqrt(q) G) = {mx_ratG:.4f}")

# D6 (control = known [15] issue): [15] Lemma 6.25's factor (a2 - a1, n, r1, r2)^1/2 fails; [8]'s G does not.
# family s = 1, r1 = 2p, r2 = 3p (d = p, u1 = 2, u2 = 3), a2 = 1, a1 = 8/27 mod p, a1 odd, n = 0; p != 19 (27-8 = 19)
rows, ok_exact, ok8 = [], True, True
for p in [5, 7, 11, 13, 17, 23]:
    s, r1, r2 = 1, 2 * p, 3 * p
    q = 6 * p
    a2 = 1
    a1 = (8 * inv(27, p)) % p
    if a1 % 2 == 0:
        a1 += p
    assert gcd(a1, 2 * p) == 1 and (a1 - a2) % p != 0
    F0 = sum(kl3c(a1 * h % r1, r1) * kl3c(a2 * h % r2, r2).conjugate() for h in range(q) if gcd(h, q) == 1)
    exact = (p - 1 - 1 / p - 1 / p ** 2) / 6
    ok_exact &= abs(F0 - exact) < 1e-9
    g15 = gcd(a2 - a1, p)  # (a2 - a1, n=0, r1, r2) = (a2 - a1, p)
    rows.append((p, abs(F0) / (math.sqrt(q) * math.sqrt(g15))))
    d, u1, u2, sp, X, G2 = g_data(s, r1, r2, a1, a2)
    ok8 &= abs(F0) <= 9 ** 3 * math.sqrt(q) * math.sqrt(G2)
grow = all(rows[i + 1][1] > rows[i][1] for i in range(len(rows) - 1))
check("D6", ok_exact and ok8, "family s = 1, r1 = 2p, r2 = 3p, a2 = 1, a1 = 8/27 (p), n = 0, p in {5,...,23}\\{19}: "
      "F(0) = (p - 1 - 1/p - 1/p^2)/6 exactly to 1e-9, consistent with [8]'s bound since G = sqrt(p)")
check("D6N", grow and rows[-1][1] > rows[0][1] * 2, "[15] Lemma 6.25 as printed (factor (a2 - a1, n, r1, r2)^1/2 = 1 here) "
      "would need |F(0)|/sqrt(q) bounded up to q^eps; observed ratios " + ", ".join(f"p={p}: {r:.3f}" for p, r in rows) +
      " grow like sqrt(p)/(6 sqrt 6): the printed [15] form is refuted (known: notes/drafts/2026-11-14-note-to-polymath8a-"
      "lemma-6-25.md); [8]'s G is the corrected factor", neg=True)

# ------------------------------------------------------------ summary
n = len(RESULTS)
fails = sum(1 for r in RESULTS if not r[1])
negs = sum(1 for r in RESULTS if r[2])
print(f"\nSUMMARY: {n} checks, {fails} failures, {negs} negative controls (each must and did refute its claim), "
      f"runtime {time.time() - T0:.1f} s")
