#!/usr/bin/env python3
"""Checks for the masked q-van der Corput rerun in the proof of [8] Lemma A.3.

[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930), pp. 32-33.
[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c): Prop 4.12 (pp. 32-36), Lemma 4.8 (p. 28),
       Cor 4.16 (pp. 37-38), the e_q convention on P^1 (p. 24).
Card: notes/oai186-masked-qvdc-check.md.

Run: /usr/bin/python3 -I code/oai186_masked_qvdc_check.py > code/oai186_masked_qvdc_check.out
Standard library only, no network.

Conventions.  A local factor at a prime p | m is described by a list of "terms" (alpha_i, lam_i), i in a subset of
{1,2} (the i with p | d_i), meaning F_p(v) = prod_i 1_{v != -lam_i} e_p(alpha_i / (v + lam_i)).  alpha_i is the
local coefficient after CRT and after v -> a + d v (all of these are bijective changes of the residues mod p).
Exact values are represented as None (the value 0) or an exponent j mod p (the value e(j/p)).  Exact sums are
compared as count vectors of exponents modulo the single relation sum_j e(j/p) = 0 (a vector represents 0 iff it is
constant).  Inequalities between moduli of complex sums are tested in floating point; every sum has <= 37 terms, so
the rounding error is < 1e-12, and each asserted inequality is reported with its margin.
"""
import cmath
import itertools
import math
import random
import sys
import time
from fractions import Fraction

T0 = time.time()
RESULTS = []  # (id, ok, is_negative_control, text)


def check(cid, ok, text, neg=False):
    RESULTS.append((cid, bool(ok), neg, text))
    tag = "PASS" if ok else "FAIL"
    if neg:
        tag += " (negative control: the negated claim was refuted as intended)" if ok else " (negative control)"
    print(f"[{tag}] {cid}: {text}")
    sys.stdout.flush()


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def inv(a, p):
    return pow(a, p - 2, p)


# ---------------------------------------------------------------- local evaluation

def masked_val(terms, v, p):
    """[8]: E-masked local value: 0 at every original denominator zero, else exponent sum."""
    j = 0
    for (al, la) in terms:
        t = (v + la) % p
        if t == 0:
            return None
        j = (j + al * inv(t, p)) % p
    return j


def pm8a_factor_val(terms, v, p):
    """[15] p.24, rational-function reading, factor by factor: alpha/(X+lam) reduced mod p; alpha = 0 gives 0/1 -> 1."""
    j = 0
    for (al, la) in terms:
        if al % p == 0:
            continue
        t = (v + la) % p
        if t == 0:
            return None
        j = (j + al * inv(t, p)) % p
    return j


def residues(terms, p):
    """Partial-fraction coefficients of f = sum alpha_i/(X+lam_i) mod p: dict pole mu=-lam -> coefficient."""
    r = {}
    for (al, la) in terms:
        mu = (-la) % p
        r[mu] = (r.get(mu, 0) + al) % p
    return {mu: c for mu, c in r.items() if c}


def combined_val(terms, v, p):
    """[15] Cor 4.16 proof: e_q(f(n)) for the single combined rational function f, reduced mod p (P^1 convention)."""
    r = residues(terms, p)
    j = 0
    for mu, c in r.items():
        t = (v - mu) % p
        if t == 0:
            return None
        j = (j + c * inv(t, p)) % p
    return j


def zero_phase(terms, p):
    return len(residues(terms, p)) == 0


def Zset(terms, p):
    return {(-la) % p for (_, la) in terms}


def configs(p, normalize=True):
    """All local configurations: one term (exclusive prime) or two terms (shared prime). lam_1 = 0 when normalize
    (translation v -> v + c changes sums only by a unimodular factor e_p(-hc), proved trivially)."""
    out = []
    for al in range(p):
        out.append(((al, 0),))
    for a1 in range(p):
        for a2 in range(p):
            for l2 in range(p):
                out.append(((a1, 0), (a2, l2)))
    return out


ROOTS = {}


def roots(p):
    if p not in ROOTS:
        ROOTS[p] = [cmath.exp(2j * math.pi * k / p) for k in range(p)]
    return ROOTS[p]


def csum(vals, p, h=0):
    w = roots(p)
    s = 0j
    for v, j in enumerate(vals):
        if j is not None:
            s += w[(j + h * v) % p]
    return s


def exact_sum_is(vals, p, target_counts):
    """Exact: sum_v e(vals[v]/p) == sum_j target_counts[j] e(j/p)  (both in Z[zeta_p]; difference must be constant)."""
    cnt = [0] * p
    for j in vals:
        if j is not None:
            cnt[j] += 1
    d = [cnt[j] - target_counts[j] for j in range(p)]
    return len(set(d)) == 1


# ================================================================ Part A: local facts
print("Part A: local (one prime) facts")

# A1: translated difference f(X+t)-f(X) vanishes identically iff t = 0 or f = 0 (exact, partial fractions), p >= 3.
for P_RANGE in [primes_upto(31)[1:]]:
    bad = 0
    tested = 0
    for p in P_RANGE:
        for terms in configs(p):
            r = residues(terms, p)
            for t in range(1, p):
                # g = f(X+t) - f(X): pole of f(X+t) at mu - t with coefficient c
                g = {}
                for mu, c in r.items():
                    g[(mu - t) % p] = (g.get((mu - t) % p, 0) + c) % p
                    g[mu] = (g.get(mu, 0) - c) % p
                gz = all(c == 0 for c in g.values())
                tested += 1
                if gz != (len(r) == 0):
                    bad += 1
    check("A1", bad == 0,
          f"for p = 3..31 (all local configs, lam_1 = 0, all t != 0; {tested} cases): f(X+t) - f(X) == 0 in F_p(X) "
          f"iff f == 0. Hence for nonzero-phase p the translated difference is nonconstant exactly when p does not "
          f"divide the shift h ([8]: 'vanishes exactly when p | h'); 'bounded primes' = {{2}} only (A1N)")

# A1N: p = 2 exception
p = 2
terms = ((1, 0), (1, 1))
r = residues(terms, p)
g = {}
for mu, c in r.items():
    g[(mu - 1) % p] = (g.get((mu - 1) % p, 0) + c) % p
    g[mu] = (g.get(mu, 0) - c) % p
check("A1N", len(r) > 0 and all(c == 0 for c in g.values()),
      "p = 2: f = 1/X + 1/(X+1) is nonzero but f(X+1) - f(X) == 0; the claim 'translated difference vanishes only "
      "if p | h' is FALSE at p = 2, so [8]'s 'outside bounded primes' is needed", neg=True)

# A2: [15] Cor 4.16 CRT identity 'e_{d1}(c1/(n+l1)) e_{d2}(c2/(n+l2)) = e_q(f(n))' vs masks, exact, exhaustive.
for p in [5, 7, 11, 13]:
    bad_mask_vs_fac = 0
    max_diff_pts = 0
    ident_fail_cfgs = 0
    ident_fail_unexpected = 0
    mask_vs_comb_bad = 0
    for terms in configs(p):
        Z = Zset(terms, p)
        zero_term_poles = {(-la) % p for (al, la) in terms if al % p == 0}
        dpts = [v for v in range(p) if masked_val(terms, v, p) != pm8a_factor_val(terms, v, p)]
        max_diff_pts = max(max_diff_pts, len(dpts))
        if not set(dpts) <= zero_term_poles:
            bad_mask_vs_fac += 1
        fpts = [v for v in range(p) if pm8a_factor_val(terms, v, p) != combined_val(terms, v, p)]
        degenerate = (len(terms) == 2 and terms[0][1] % p == terms[1][1] % p and terms[0][0] % p != 0
                      and (terms[0][0] + terms[1][0]) % p == 0)
        if fpts:
            ident_fail_cfgs += 1
            if not (degenerate and fpts == [(-terms[0][1]) % p]):
                ident_fail_unexpected += 1
        elif degenerate:
            ident_fail_unexpected += 1
        cpts = [v for v in range(p) if masked_val(terms, v, p) != combined_val(terms, v, p)]
        if not (set(cpts) <= Z and len(cpts) <= 2):
            mask_vs_comb_bad += 1
    check(f"A2a[p={p}]", bad_mask_vs_fac == 0 and max_diff_pts <= 2,
          f"masked F_p and [15]'s factor-by-factor P^1 values differ only at poles of zero-coefficient terms, in at "
          f"most {max_diff_pts} <= 2 points (re-check of A4a of the mass-A3 card)")
    check(f"A2b[p={p}]", ident_fail_unexpected == 0 and ident_fail_cfgs > 0,
          f"[15]'s CRT identity (factor product = e_p(f) for the combined reduced f) FAILS in exactly the degenerate "
          f"shared-prime configurations lam1 = lam2, alpha1 + alpha2 = 0 != alpha1 ({ident_fail_cfgs} configs, lam1=0), "
          f"each at the single point v = -lam1 (product 0, combined value 1); no other failure")
    check(f"A2c[p={p}]", mask_vs_comb_bad == 0,
          "masked F_p and the combined [15] e_p(f_p) differ only on Z_p, in <= 2 points (the 'at most two terms')")

# A2d: concrete integer instance of the A2b phenomenon and its size
p = 5
N = 1000
lhs = 0
rhs = 0
for n in range(1, N + 1):
    lhs += 0 if n % p == 0 else 1  # e_5(1/n) e_5(-1/n) = 1 off 5|n, 0*0 on 5|n
    rhs += 1                        # f = 1/X - 1/X = 0 -> e_5(0) = 1
check("A2d", lhs == 800 and rhs == 1000,
      "instance d1 = d2 = 5, c1 = 1, c2 = -1, l1 = l2 = 0, n in [1,1000]: sum of [15]'s LHS = 800, sum of e_q(f(n)) "
      "= 1000. The identity used in [15] Cor 4.16's proof fails on n = 0 (5) (a set of size N/p, not O(1)); the "
      "Cor 4.16 bound itself is not violated here (B = 1, bound ~ N)")

# A2e: rational-number reading of e_p(c/(n+l)) with p | c is not p-periodic (convention ambiguity in [15] p. 24).


def e_rat(x, p):
    """[15] p. 24 on P^1(Q): x = a/b in lowest terms; e_p(a b^{-1}) if p does not divide b, else 0 (None)."""
    a, b = x.numerator, x.denominator
    if b % p == 0:
        return None
    return (a * inv(b % p, p)) % p


p = 7
vals = {n: e_rat(Fraction(p, n), p) for n in (p, 2 * p, p * p)}
check("A2e", vals[p] == 1 and vals[2 * p] == inv(2, p) and vals[p * p] is None,
      f"rational-number reading of [15] p.24: e_7(7/n) at n = 7, 14, 49 gives exponents {vals[7]}, {vals[14]}, "
      f"{vals[49]} (None = value 0): not 7-periodic although 7 | c; the rational-function reading gives 1 at all "
      f"three. [8]'s E_m (unit mask, c * t^-1 mod m) is periodic and unambiguous")

# A3: complete masked sums with linear twist (the completion step), p = 5..23.
A3_C = 3.0
for p in primes_upto(23)[2:]:
    worst = 0.0
    exact_bad = 0
    excl_bad = 0
    n_nz = 0
    for terms in configs(p):
        vals = [masked_val(terms, v, p) for v in range(p)]
        Z = Zset(terms, p)
        if zero_phase(terms, p):
            # h = 0: p - |Z| exactly; h != 0: -sum_{z in Z} e(hz) exactly
            for h in range(p):
                tw = [None if j is None else (j + h * v) % p for v, j in enumerate(vals)]
                tgt = [0] * p
                if h == 0:
                    tgt[0] = p - len(Z)
                else:
                    for z in Z:
                        tgt[(h * z) % p] -= 1
                if not exact_sum_is(tw, p, tgt):
                    exact_bad += 1
        else:
            n_nz += 1
            for h in range(p):
                worst = max(worst, abs(csum(vals, p, h)) / math.sqrt(p))
            if len(terms) == 1:
                tgt = [0] * p
                tgt[0] = -1
                if not exact_sum_is(vals, p, tgt):
                    excl_bad += 1
    check(f"A3a[p={p}]", worst <= A3_C,
          f"nonzero-phase masked complete sums sum_v F_p(v) e_p(hv), all {n_nz} configs x all h: "
          f"max |S|/sqrt(p) = {worst:.4f} <= {A3_C} (finite instance of the Weil input [15] Lem 4.2; float)")
    check(f"A3b[p={p}]", exact_bad == 0,
          "zero-phase masked sums (exact): h = 0 gives p - |Z_p|; h != 0 gives -sum_{z in Z_p} e_p(hz), modulus <= 2")
    check(f"A3c[p={p}]", excl_bad == 0,
          "exclusive nonzero-phase prime (exact): sum_{v != -lam} e_p(alpha/(v+lam)) = -1, i.e. normalized mean -1/p")

# A3N: the sqrt(p) bound fails at zero-phase primes at frequency 0 -> expansion (or factoring out) is needed.
p = 23
vals = [masked_val(((0, 0),), v, p) for v in range(p)]
r = abs(csum(vals, p, 0)) / math.sqrt(p)
check("A3N", not (r <= A3_C),
      f"claim 'every masked local complete sum is <= {A3_C} sqrt(p)' is FALSE at a zero-phase prime (p = 23, "
      f"alpha = 0, h = 0: |S|/sqrt(p) = {r:.3f}); the zero-phase primes must be expanded/removed first", neg=True)

# A4: masked translated differences (the correlation A(k,l) locally), p = 5..13, all configs, t != 0, all twists.
A4_C = 6.0
for p in [5, 7, 11, 13]:
    worst = 0.0
    diffbad = 0
    maxdiff = 0
    zbad = 0
    for terms in configs(p):
        zp = zero_phase(terms, p)
        Fv = [masked_val(terms, v, p) for v in range(p)]
        Z = Zset(terms, p)
        for t in range(p):
            # masked correlation value M(v) = F(v+t) conj F(v)
            M = []
            for v in range(p):
                a, b = Fv[(v + t) % p], Fv[v]
                M.append(None if (a is None or b is None) else (a - b) % p)
            if t == 0:
                for h in range(p):
                    tw = [None if j is None else (j + h * v) % p for v, j in enumerate(M)]
                    tgt = [0] * p
                    if h == 0:
                        tgt[0] = p - len(Z)
                    else:
                        for z in Z:
                            tgt[(h * z) % p] -= 1
                    if not exact_sum_is(tw, p, tgt):
                        zbad += 1
                continue
            if zp:
                continue
            # Weil version: e_p(g(v)) with g = f(X+t) - f(X) reduced, 0 at its poles
            r = residues(terms, p)
            g = {}
            for mu, c in r.items():
                g[(mu - t) % p] = (g.get((mu - t) % p, 0) + c) % p
                g[mu] = (g.get(mu, 0) - c) % p
            g = {mu: c for mu, c in g.items() if c}
            W = []
            for v in range(p):
                if any((v - mu) % p == 0 for mu in g):
                    W.append(None)
                else:
                    W.append(sum(c * inv((v - mu) % p, p) for mu, c in g.items()) % p)
            dp = [v for v in range(p) if M[v] != W[v]]
            maxdiff = max(maxdiff, len(dp))
            union = {(z - t) % p for z in Z} | set(Z)
            if not set(dp) <= union:
                diffbad += 1
            for h in range(p):
                worst = max(worst, abs(csum(M, p, h)) / math.sqrt(p))
    check(f"A4a[p={p}]", diffbad == 0 and maxdiff <= 4,
          f"masked translated difference vs [15]'s e_p(g) (g = f(X+t)-f(X) reduced): differ only on Z_p U (Z_p - t), "
          f"max {maxdiff} <= 4 points ([8]: 'at most ... four terms')")
    check(f"A4b[p={p}]", worst <= A4_C,
          f"nonzero-phase f, all t != 0, all twists h': max |sum_v F(v+t) conj F(v) e_p(h'v)|/sqrt(p) = {worst:.4f} "
          f"<= {A4_C} (finite instance of Weil; float)")
    check(f"A4c[p={p}]", zbad == 0,
          "t = 0 (p | h): the correlation is the mask 1_{v not in Z_p} (zero phase); exact sums p - |Z_p| (h' = 0) "
          "and -sum_z e_p(h'z) (h' != 0)")

# ================================================================ Part B: composite / global facts
print("Part B: composite facts")
rng = random.Random(20261201)


def squarefree_divisors(ps):
    out = []
    for k in range(len(ps) + 1):
        for c in itertools.combinations(ps, k):
            out.append(c)
    return out


def crt(res):
    """res: list of (z, p) -> z mod prod p"""
    M = 1
    x = 0
    for z, p in res:
        # solve x' = x mod M, x' = z mod p
        t = ((z - x) * inv(M % p, p)) % p
        x = x + M * t
        M *= p
    return x % M, M


# B1: expansion identity prod_p 1_{v not in Z_p} = sum_{e | m0} (-1)^omega(e) sum_{z} 1_{v = z (e)}, exact.
b1bad = 0
maxterms3 = 0
maxterms5 = 0
for trial in range(60):
    ps = rng.sample([5, 7, 11, 13, 17], rng.choice([1, 2, 3]))
    m0 = math.prod(ps)
    union_mode = trial % 2 == 1
    Zs = {}
    for p in ps:
        Z = set(rng.sample(range(p), rng.choice([1, 2])))
        if union_mode:  # correlation: union of two shifted copies, <= 4 points
            s = rng.randrange(p)
            Z = Z | {(z - s) % p for z in Z}
        Zs[p] = sorted(Z)
    nterms = 0
    lhs = [1 if all(v % p not in Zs[p] for p in ps) else 0 for v in range(m0)]
    rhs = [0] * m0
    for e in squarefree_divisors(ps):
        for zs in itertools.product(*[Zs[p] for p in e]):
            nterms += 1
            z, E = crt(list(zip(zs, e))) if e else (0, 1)
            for v in range(z, m0, E) if E > 1 else range(m0):
                rhs[v] += (-1) ** len(e)
    if lhs != rhs:
        b1bad += 1
    bound = (5 if union_mode else 3) ** len(ps)
    if nterms > bound:
        b1bad += 1
    if union_mode:
        maxterms5 = max(maxterms5, nterms / 5 ** len(ps))
    else:
        maxterms3 = max(maxterms3, nterms / 3 ** len(ps))
check("B1", b1bad == 0,
      "60 random instances (m0 up to 5*7*11*13*17 factors, |Z_p| <= 2, and unions of two shifts <= 4): the "
      "zero-phase expansion is an exact identity; number of terms <= 3^omega (sum) and <= 5^omega (correlations), "
      f"max ratios {maxterms3:.3f}, {maxterms5:.3f}")

# B1N: naive expansion of the product of two masks without taking the union (overlapping points) is wrong.
p = 7
Z1 = {0, 3}
Z2 = {3, 5}
lhs = [1 if (v not in Z1 and v not in Z2) else 0 for v in range(p)]
naive = [1 - sum(1 for z in Z1 if v == z) - sum(1 for z in Z2 if v == z) for v in range(p)]
check("B1N", lhs != naive,
      "1_{v not in Z1} 1_{v not in Z2} = 1 - sum_{Z1} - sum_{Z2} is FALSE when Z1, Z2 overlap (p = 7, Z1 = {0,3}, "
      "Z2 = {3,5}, v = 3 gives -1 vs 0); the expansion must use the union (<= 4 points, 5 terms)", neg=True)


# B2-B4: exact global S-level checks with E-masks.
def E_val(m, c, t):
    """[8] E_m(c;t) as (None | exponent mod m)."""
    if m == 1:
        return 0
    if math.gcd(t, m) != 1:
        return None
    return (c * pow(t % m, -1, m)) % m


def prime_factors(n):
    out = []
    k = 2
    while k * k <= n:
        if n % k == 0:
            out.append(k)
            n //= k
        else:
            k += 1
    if n > 1:
        out.append(n)
    return out


def rand_instance(rng, pool):
    ps = rng.sample(pool, min(len(pool), rng.choice([2, 3, 4])))
    d1 = math.prod(x for x in ps if rng.random() < 0.7)
    d1 = d1 if d1 > 1 else ps[0]
    d2 = math.prod(x for x in ps if rng.random() < 0.7)
    d2 = d2 if d2 > 1 else ps[-1]
    q = d1 * d2 // math.gcd(d1, d2)
    qp = prime_factors(q)
    d = math.prod(x for x in qp if rng.random() < 0.35)
    c1 = rng.choice([0, 1, rng.randrange(q), rng.choice(qp), rng.choice(qp) * rng.randrange(1, 5)])
    c2 = rng.choice([0, 1, rng.randrange(q), rng.choice(qp), -c1])
    l1 = rng.randrange(q)
    l2 = rng.choice([l1, rng.randrange(q), l1 + rng.choice(qp)])
    a = rng.randrange(d) if d > 1 else 0
    return d1, d2, q, d, c1, c2, l1, l2, a


def S_value(inst, n):
    d1, d2, q, d, c1, c2, l1, l2, a = inst
    x = E_val(d1, c1, n + l1)
    y = E_val(d2, c2, n + l2)
    if x is None or y is None:
        return None
    return (x * (q // d1) + y * (q // d2)) % q  # exponent mod q


def B_factor(inst, use_prime_delta=True):
    d1, d2, q, d, c1, c2, l1, l2, a = inst
    g = math.gcd(d1, d2)
    B = Fraction(1)
    for di, ci in ((d1, c1), (d2, c2)):
        de = di // g
        dp = de // math.gcd(d, de) if use_prime_delta else de
        B *= Fraction(math.gcd(ci, dp), dp)
    return B


pool = [5, 7, 11, 13]
b2bad = b3bad = b4bad = 0
b3neg_found = False
n_inst = 400
worst_mean_ratio = 0.0
for trial in range(n_inst):
    inst = rand_instance(rng, pool)
    d1, d2, q, d, c1, c2, l1, l2, a = inst
    m = q // d
    mp = prime_factors(m)
    # B2: q-periodicity, d-constancy and CRT factorization of the masked summand over v (n = a + d v)
    for n in range(q):
        if S_value(inst, n) != S_value(inst, n + q * rng.randrange(1, 50)):
            b2bad += 1
    # primes dividing d: the local factor at p | d is constant on n = a (d)
    for p in prime_factors(d):
        seen = set()
        for v in range(m):
            n = a + d * v
            loc = []
            for di, ci, li in ((d1, c1, l1), (d2, c2, l2)):
                if di % p == 0:
                    loc.append(E_val(p, ci * pow((di // p) % p, -1, p), n + li))
            seen.add(tuple(loc))
        if len(seen) != 1:
            b2bad += 1
    # local CRT factorization at p | m in the variable v: value equals prod_p F_p(v) (exponent sum)
    for v in range(m):
        n = a + d * v
        tot = S_value(inst, n)
        local_none = False
        acc = 0
        for p in prime_factors(q):
            for di, ci, li in ((d1, c1, l1), (d2, c2, l2)):
                if di % p == 0:
                    ev = E_val(p, ci * pow((di // p) % p, -1, p), n + li)
                    if ev is None:
                        local_none = True
                    else:
                        acc += Fraction(ev, p)
        if local_none != (tot is None):
            b2bad += 1
        elif tot is not None and (acc - Fraction(tot, q)).denominator != 1:
            b2bad += 1
    # B3: complete mean over n = a (d), n mod q vs B
    s = sum(cmath.exp(2j * math.pi * j / q) for j in (S_value(inst, a + d * v) for v in range(m)) if j is not None)
    mean = abs(s) / m
    B = B_factor(inst)
    worst_mean_ratio = max(worst_mean_ratio, mean / float(B))
    if mean > float(B) + 1e-9:
        b3bad += 1
    if mean > float(B_factor(inst, use_prime_delta=False)) + 1e-6:
        b3neg_found = True
    # B4: factorization F = F_r * F_s with F_r r-periodic, for every divisor r of m (masks included)
    for rr in squarefree_divisors(mp):
        r = math.prod(rr)
        s_ = m // r

        def loc(v, primes):
            n = a + d * v
            acc = Fraction(0)
            for p in primes:
                for di, ci, li in ((d1, c1, l1), (d2, c2, l2)):
                    if di % p == 0:
                        ev = E_val(p, ci * pow((di // p) % p, -1, p), n + li)
                        if ev is None:
                            return None
                        acc += Fraction(ev, p)
            return acc % 1
        rps = list(rr)
        sps = [x for x in mp if x not in rr]
        for v in range(m):
            k = rng.randrange(1, 6)
            if loc(v + k * r, rps) != loc(v, rps):
                b4bad += 1
check("B2", b2bad == 0,
      f"{n_inst} random instances (q = [d1,d2] from primes 5..13, d | q, degenerate choices of c, l included): the "
      "E-masked summand is q-periodic, each prime p | d gives a constant on n = a (d), and over n = a + dv it "
      "factors exactly (masks and phases) into the local F_p(v), p | m (exact rational arithmetic)")
check("B3", b3bad == 0,
      f"same instances: |(1/m) sum_{{v mod m}} F(v)| <= B = prod (c_i, delta_i')/delta_i' (float, max ratio "
      f"{worst_mean_ratio:.4f}); this is the 'normalized means give B' step")
check("B3N", b3neg_found,
      "with delta_i in place of delta_i' (ignoring d) the mean bound FAILS on some instance: the primes of d must be "
      "removed from B, as in [15] Cor 4.16 and [8]", neg=True)
check("B4", b4bad == 0,
      "same instances, every factorization m = r s: the r-part of the masked F (masks included) is r-periodic, so "
      "F(v + k r) = F_r(v) F_s(v + k r) holds exactly with masks (the q-van der Corput shift)")

# B5: gcd summation.  Exact: sum_{h=1}^{H} (s,h) <= H tau(s); hence sum_{1<=k!=l<=K} (s,k-l) <= 2 K^2 tau(s).
b5bad = 0
cnt = 0
for s in range(1, 1200):
    if any(s % (k * k) == 0 for k in range(2, int(s ** 0.5) + 1)):
        continue
    tau = sum(1 for k in range(1, s + 1) if s % k == 0)
    acc = 0
    for H in range(1, 120):
        acc += math.gcd(s, H)
        cnt += 1
        if acc > H * tau:
            b5bad += 1
for s in [30, 210, 2310, 1155, 77]:
    tau = sum(1 for k in range(1, s + 1) if s % k == 0)
    for K in [1, 2, 5, 17, 40]:
        tot = sum(math.gcd(s, k - l) for k in range(1, K + 1) for l in range(1, K + 1) if k != l)
        if tot > 2 * K * K * tau:
            b5bad += 1
check("B5", b5bad == 0,
      f"exact: sum_{{h<=H}} (s,h) <= H tau(s) for all squarefree s < 1200, H < 120 ({cnt} cases), and "
      "sum_{k!=l<=K} (s,k-l) <= 2K^2 tau(s) (the divisor-bound input of the gcd summation; the bound is "
      "sum_{t|s} t floor(H/t) <= H tau(s))")

# B5b: [15]'s indicator step and [8]'s indicator-free form give the same final bound when Y <= s0.
b5b = 0
for s in [35, 385, 1001, 5005]:
    for N in [Fraction(s, 7), Fraction(s, 3), Fraction(s, 1)]:
        for h in range(1, 60):
            g = math.gcd(s, h)
            ind = 1 if N >= Fraction(s, g) else 0
            # (s,h)^{1/2} 1_{N >= s/(s,h)} <= (s,h)^{1/2} sqrt((s,h) N / s): compare squares
            if ind * g > g * g * N / s:
                b5b += 1
            # [8]: Y sqrt((s,h))/sqrt(s) <= Y (s,h)/sqrt(s) trivially (g >= 1): squares
            if N * N * g / s > N * N * g * g / s:
                b5b += 1
check("B5b", b5b == 0,
      "exact: [15]'s step 1_{N >= s/(s,h)} <= sqrt((s,h)N/s) and [8]'s indicator-free Y sqrt((s0,h))/sqrt(s0) <= "
      "Y (s0,h)/sqrt(s0); both reduce the off-diagonal to the divisor sum of B5")

# B6: case split arithmetic for each expansion term (scale Y, r0 | r, s0 | s, m1 = r0 s0), exact on a grid.
b6bad = 0
b6neg = False
for r0 in range(1, 40):
    for s0 in range(1, 40):
        for Y in [Fraction(k, 4) for k in range(4, 400)]:
            if Y >= s0 and r0 * s0 > Y * r0:
                b6bad += 1                   # sqrt(m1) <= sqrt(Y r0) when Y >= s0
            if r0 > Y and Y * Y > Y * r0:
                b6bad += 1                   # trivial bound Y <= sqrt(Y r0) when r0 > Y
            if 1 <= r0 <= Y:
                K = math.floor(Y / r0)
                if not (K >= 1 and Y / K < 2 * r0):
                    b6bad += 1               # Y^2/K <= 2 Y r0
                if Y / K > r0:
                    b6neg = True
            if Y <= s0 and Y * Y / s0 > s0:
                b6bad += 1                   # Y s0^{-1/2} <= s0^{1/2}
check("B6", b6bad == 0,
      "exact grid r0, s0 < 40, Y in [1,100] step 1/4: (i) Y >= s0 => sqrt(r0 s0) <= sqrt(Y r0); (ii) r0 > Y => "
      "Y <= sqrt(Y r0); (iii) r0 <= Y, K = floor(Y/r0) => K >= 1 and Y/K < 2 r0; (iv) Y <= s0 => Y/sqrt(s0) <= "
      "sqrt(s0). These are the per-term case splits of the masked rerun (as in [15]: 'assume N <= s', 'r <= N')")
check("B6N", b6neg,
      "the sharper 'Y/K <= r0' is FALSE on the grid (floor loss): the factor 2 (absorbed in <<) is needed", neg=True)

# B6N2: without the case split Y <= s0, the indicator-free off-diagonal term exceeds K^2 sqrt(s0).
s0 = 35
Y = Fraction(10 * s0)
check("B6N2", Y / Fraction(s0) ** 1 * 1 > 1 and (Y * Y / s0) > s0,
      "for Y = 10 s0, Y/sqrt(s0) > sqrt(s0): the off-diagonal bound K^2 sqrt(s0) needs Y <= s0; the case Y > s0 "
      "must go to the completion bound (B6 (i))", neg=True)

# B7: end-to-end exact check of the expansion applied to an actual masked sum S over an interval.
b7bad = 0
n_zp = 0
n_degen = 0
naive_differs = 0
for trial in range(60):
    inst = rand_instance(rng, [5, 7, 11])
    d1, d2, q, d, c1, c2, l1, l2, a = inst
    m = q // d
    mp = prime_factors(m)
    # classify zero-phase primes of m and their Z_p in the v variable
    zp = {}
    for p in mp:
        terms = []
        for di, ci, li in ((d1, c1, l1), (d2, c2, l2)):
            if di % p == 0:
                al = (ci * pow((di // p) % p, -1, p)) % p
                # n + li = a + d v + li = 0  <=>  v = -(a+li) d^{-1}
                lam = ((a + li) * pow(d % p, -1, p)) % p
                al2 = (al * pow(d % p, -1, p)) % p  # alpha/(a+dv+l) = (alpha d^{-1})/(v + lam)
                terms.append((al2, lam))
        if zero_phase(terms, p):
            zp[p] = sorted(Zset(terms, p))
            n_zp += 1
            if len(terms) == 2 and any(al % p for al, _ in terms):
                n_degen += 1
    m0 = math.prod(zp)
    X0 = rng.randrange(0, 50)
    L = rng.randrange(1, 4 * m + 5)
    vs = range(X0, X0 + L)
    # direct S (exponents mod q) via n = a + d v
    direct = [0] * q
    for v in vs:
        j = S_value(inst, a + d * v)
        if j is not None:
            direct[j] += 1
    # expansion: S = sum_e (-1)^omega(e) sum_z sum_{v = z (e)} G(v), G = summand with zero-phase masks removed
    expd = [0] * q

    def G(v):
        n = a + d * v
        x1 = None if (d1 > 1 and any(math.gcd(n + l1, p) != 1 for p in prime_factors(d1) if p not in zp)) else 1
        x2 = None if (d2 > 1 and any(math.gcd(n + l2, p) != 1 for p in prime_factors(d2) if p not in zp)) else 1
        if x1 is None or x2 is None:
            return None
        # phase: at zero-phase primes the phase is trivial; compute the exponent with units forced
        acc = Fraction(0)
        for p in prime_factors(q):
            for di, ci, li in ((d1, c1, l1), (d2, c2, l2)):
                if di % p == 0:
                    t = (n + li) % p
                    if t == 0:
                        if p in zp:
                            continue  # zero-phase: mask removed, phase trivial
                        return None
                    acc += Fraction((ci * pow((di // p) % p, -1, p) * pow(t, -1, p)) % p, p)
        # zero-phase primes contribute phase 0 on units: check the summed local phase there is 0
        return int((acc % 1) * q) % q
    for e in squarefree_divisors(sorted(zp)):
        for zs in itertools.product(*[zp[p] for p in e]):
            z, E = crt(list(zip(zs, e))) if e else (0, 1)
            for v in vs:
                if E > 1 and v % E != z:
                    continue
                j = G(v)
                if j is not None:
                    expd[j] += (-1) ** len(e)
    if direct != expd:
        b7bad += 1
    naive = [0] * q
    for v in vs:
        j = G(v)
        if j is not None:
            naive[j] += 1
    if naive != direct:
        naive_differs += 1
check("B7", b7bad == 0 and n_degen > 0,
      f"60 random instances ({n_zp} zero-phase primes, {n_degen} of them degenerate shared primes with nonzero "
      "coefficients), interval sums over v: the masked S equals sum_{e | m0} (-1)^omega(e) sum_z (sum over "
      "v = z (e) of the summand with zero-phase masks removed), exactly (exponent count vectors); here the "
      "zero-phase primes are detected from the local reduced phase, including the degenerate shared case")

check("B7N", naive_differs > 0,
      f"claim 'dropping the zero-phase masks (keeping only the e = 1 term) leaves S unchanged' is FALSE "
      f"({naive_differs} of 60 instances differ): the masks at zero-phase primes are not negligible as sets of "
      f"points and must be expanded, as [8] does", neg=True)

# ================================================================ summary
elapsed = time.time() - T0
n = len(RESULTS)
nf = sum(1 for r in RESULTS if not r[1])
nn = sum(1 for r in RESULTS if r[2])
print()
print(f"SUMMARY: {n} checks, {nf} failures, {nn} negative controls (each must and did refute its claim), "
      f"runtime {elapsed:.1f} s")
sys.exit(1 if nf else 0)
