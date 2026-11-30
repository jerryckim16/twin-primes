#!/usr/bin/env python3
"""Exact checks for [8] App. A.4 (Prop 2.18: Stadlmann [19] Prop 1 on triply densely divisible moduli).

Card: notes/oai186-appA4-check.md (2026-11-30, Session 68, helper agent).
Run:  python3.13 -I code/oai186_appA4_check.py > code/oai186_appA4_check.out

Sections
  [A] dense divisibility (Def 2.1 of [8] = [15] Def 2.1), exact on finite sets of squarefree integers:
      the factorisations A.4 takes ((1,1) orientation, small-prime transfer, q1 = u1 v1, d | r).
  [B] Lemma A.7 (double completion): exact modular identities (q-reduction, change of variables),
      scale identity, and equality with [19] Lemma 13 after expansion.
  [C] numerical illustration only (floats): the complete sums bounded via Lemma A.4 (Deligne/Katz) for p <= 31.
  [D] A.4 p.36 linearisation (n = u n1 + F d, n~ = v n1 + G d), exact on random instances.
  [E] Lemma 6 fibre count O(1 + gH/V) = O(gK), exact enumeration; NEG: [19]'s O(g) fails when V < H.
  [F] gcd sum of [19] Lemma 15 in A.4's form k = w2 j, exact.
  [G] exponent bookkeeping of A.4 ((A.9)-(A.15)), exact Fractions, vertex enumeration of the parameter polytope.
  [H] A.5 against Baker-Irving [2] Lemma 3: footnote-1 gcd correction, h-gcd sum, exponents.
Every NEG check is a negative control: it is required to FAIL the corresponding claim (and is counted as passing
when it does).
"""
import itertools, math, random, sys, time, cmath
from fractions import Fraction as F
from math import gcd

T0 = time.time()
random.seed(20261130)
RESULTS = []


def check(name, cond, neg=False, info=""):
    RESULTS.append((name, bool(cond), neg))
    tag = "NEG " if neg else ""
    print(f"  [{'ok' if cond else 'FAIL'}] {tag}{name}" + (f"  -- {info}" if info else ""))


def primes_upto(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(n + 1) if s[i]]


def divisors_sf(m, ps):
    """divisors of squarefree m given its prime list ps"""
    out = [1]
    for p in ps:
        out += [d * p for d in out]
    return sorted(out)


def pf(m):
    r, p = [], 2
    while p * p <= m:
        if m % p == 0:
            r.append(p); m //= p
            if m % p == 0:
                raise ValueError("not squarefree")
        p += 1
    if m > 1:
        r.append(m)
    return r


# ---------------------------------------------------------------- [A] dense divisibility
MEMO = {}


def dd(m, r, Y):
    """m in D^(r)(Y) per [8] Def 2.1: for all j+k=r-1 and all real 1<=U<=Ym there is m=uv,
    U/Y<=v<=U, u in D^(j)(Y), v in D^(k)(Y).  U in [v, Yv] for a given v; check that these intervals
    (over admissible v) cover [1, Ym].  Exact (Y a Fraction)."""
    if r == 0:
        return True
    key = (m, r, Y)
    if key in MEMO:
        return MEMO[key]
    divs = divisors_sf(m, pf(m))
    ok = True
    for j in range(r):
        k = r - 1 - j
        if not cover(m, divs, j, k, Y):
            ok = False
            break
    MEMO[key] = ok
    return ok


def cover(m, divs, j, k, Y, lo=F(1), hi=None):
    """do the intervals [v, Y v], v | m with m/v in D^(j)(Y), v in D^(k)(Y), cover [lo, hi]?"""
    if hi is None:
        hi = Y * m
    vs = [v for v in divs if dd(m // v, j, Y) and dd(v, k, Y)]
    reach = lo
    for v in vs:  # sorted ascending
        if v > reach:
            return False
        reach = max(reach, Y * v)
        if reach >= hi:
            return True
    return reach >= hi


def section_A():
    print("[A] dense divisibility, exact on finite sets")
    ps = primes_upto(40)
    sample = set()
    for _ in range(700):
        k = random.randint(1, 5)
        sample.add(math.prod(random.sample(ps, k)))
    sample = sorted(sample)
    Ys = [F(2), F(3), F(5), F(7, 2)]
    n1 = sum(1 for m in sample for Y in Ys if dd(m, 1, Y))
    n3 = sum(1 for m in sample for Y in Ys if dd(m, 3, Y))
    print(f"    sample: {len(sample)} squarefree m (primes <= 40, <=5 factors), Y in {[str(y) for y in Ys]}; "
          f"#(m,Y) in D1: {n1}, in D3: {n3}")

    YsW = Ys + [F(6), F(8), F(11)]
    n3w = sum(1 for m in sample for Y in YsW if dd(m, 3, Y))
    print(f"    for A1/A2 also Y in {{6, 8, 11}}: #(m,Y) in D3 = {n3w}")
    # A1 nesting D3 subset D2 subset D1 ([8] p.4 / [15] Lem 2.10(0))
    bad = [(m, Y) for m in sample for Y in YsW if dd(m, 3, Y) and not (dd(m, 2, Y) and dd(m, 1, Y))]
    check("A1 nesting D^(3)(Y) c D^(2)(Y) c D^(1)(Y) on sample", not bad)

    # A2 (1,1) orientation: m in D^(3)(Y) => for every target U in [1, Ym] a factor v in [U/Y, U] with v, m/v in D^(1)(Y)
    bad = []
    for m in sample:
        for Y in YsW:
            if dd(m, 3, Y) and not cover(m, divisors_sf(m, pf(m)), 1, 1, Y):
                bad.append((m, Y))
    check("A2 D^(3) supplies the (1,1) factorisation q*r at every target (both factors singly Y-dense)", not bad)

    # A2-NEG: D^(2) does not supply (1,1)
    neg = [(m, Y) for m in sample for Y in Ys if dd(m, 2, Y) and not cover(m, divisors_sf(m, pf(m)), 1, 1, Y)]
    check("A2-NEG some m in D^(2)(Y) has NO (1,1) factorisation at some target (order 3 is needed)",
          len(neg) > 0, neg=True, info=f"{len(neg)} cases, e.g. {neg[:2]}")

    # A3 Lemma 2.10(i), divisor part: m in D^(i)(Y), d | m => d in D^(i)(Y m/d), i = 1, 2
    bad = []
    for m in sample[:250]:
        for Y in Ys[:2]:
            for i in (1, 2):
                if dd(m, i, Y):
                    for d in divisors_sf(m, pf(m)):
                        if not dd(d, i, Y * (m // d)):
                            bad.append((m, Y, i, d))
    check("A3 [15] Lem 2.10(i) divisor: d | m in D^(i)(Y) => d in D^(i)(Y m/d) (i=1,2)", not bad)
    neg = [(m, Y, d) for m in sample[:250] for Y in Ys[:2] if dd(m, 1, Y)
           for d in divisors_sf(m, pf(m)) if not dd(d, 1, Y)]
    check("A3-NEG divisor of a singly Y-dense m need not be Y-dense (the factor m/d is needed)",
          len(neg) > 0, neg=True, info=f"{len(neg)} cases, e.g. {neg[:2]}")

    # A4 Lemma 2.10(i), multiple part (small-prime transfer to r): r in D^(1)(Y), c coprime squarefree => rc in D^(1)(cY)
    bad = []
    for r_ in sample[:250]:
        for Y in Ys[:2]:
            if dd(r_, 1, Y):
                for c in (2, 3, 6, 5, 30, 7):
                    if gcd(c, r_) == 1 and not dd(r_ * c, 1, Y * c):
                        bad.append((r_, Y, c))
    check("A4 [15] Lem 2.10(i) multiple: r in D^(1)(Y), (c,r)=1 => rc in D^(1)(cY) (transfer of small primes)", not bad)

    # A5 A.4's q1 = u1 v1: q^(1) singly Y-dense, q0 | q^(1), q1 = q^(1)/q0; for every target X with
    # 1 <= X <= q0*Y*q1 there is u1 | q1 with X/(q0 Y) <= u1 <= X  (and v1 = q1/u1 then lies in
    # [q1/X, q0 Y q1 / X], i.e. (A.11) after scaling).  Also the whole-quotient branch X > q1.
    bad, cnt = [], 0
    for q in sample[:300]:
        for Y in Ys[:2]:
            if not dd(q, 1, Y):
                continue
            for q0 in divisors_sf(q, pf(q)):
                q1 = q // q0
                d1 = divisors_sf(q1, pf(q1)) if q1 > 1 else [1]
                # test the critical targets X = each divisor*{1, Y q0} and a few random X
                Xs = set()
                for u in d1:
                    Xs.add(F(u)); Xs.add(F(u) * Y * q0)
                for _ in range(4):
                    Xs.add(F(random.randint(1, 10 ** 6), 10 ** 6) * q0 * Y * q1 + 1 - F(1, 10 ** 7))
                for X in Xs:
                    if not (1 <= X <= q0 * Y * q1):
                        continue
                    cnt += 1
                    if X > q1:
                        ok = (X / (q0 * Y) <= q1 <= X)
                    else:
                        ok = any(X / (q0 * Y) <= u <= X for u in d1)
                    if not ok:
                        bad.append((q, Y, q0, X))
    check("A5 q1 = q^(1)/q0 split at any target X in [1, q0 Y q1]: u1 in [X/(q0 Y), X] (A.11 shape)", not bad,
          info=f"{cnt} (q,Y,q0,X) tested")
    # A5-NEG: [19]'s smooth-moduli shape U <= q0^{-1} X (window [X/(q0 Y), X/q0]) is NOT supplied by single density
    neg = []
    for q in sample[:300]:
        for Y in Ys[:2]:
            if not dd(q, 1, Y):
                continue
            for q0 in divisors_sf(q, pf(q)):
                if q0 == 1:
                    continue
                q1 = q // q0
                d1 = divisors_sf(q1, pf(q1)) if q1 > 1 else [1]
                for u in d1:
                    for X in (F(u) * q0 - F(1, 1000), F(u) * q0 * Y):
                        if q0 <= X <= q0 * q1 and not any(X / (q0 * Y) <= w <= X / q0 for w in d1):
                            neg.append((q, Y, q0, X))
    check("A5-NEG with [19]'s window u1 <= X/q0 (Lemma 27 shape) some singly dense q^(1) has no u1",
          len(neg) > 0, neg=True, info=f"{len(neg)} cases, e.g. {neg[:1]}")

    # A6 d | r at target D with 1 <= D <= Y r (Lemma 4): x^-delta D <= d <= D
    bad, cnt = [], 0
    for r_ in sample[:300]:
        for Y in Ys:
            if not dd(r_, 1, Y):
                continue
            dr = divisors_sf(r_, pf(r_))
            for D in [F(v) for v in dr] + [F(v) * Y for v in dr] + [F(random.randint(1, 10 ** 5), 10 ** 5) * Y * r_ + 1 for _ in range(3)]:
                if 1 <= D <= Y * r_:
                    cnt += 1
                    if not any(D / Y <= d <= D for d in dr):
                        bad.append((r_, Y, D))
    check("A6 singly Y-dense r supplies d | r with D/Y <= d <= D for every 1 <= D <= Y r (Lemma 4)", not bad,
          info=f"{cnt} targets")
    # A6-NEG: when D > Y r (outside the range) it can fail
    neg = [(r_, Y) for r_ in sample[:300] for Y in Ys if dd(r_, 1, Y) and r_ > 1
           and not any(Y * r_ * 2 / Y <= d <= Y * r_ * 2 for d in divisors_sf(r_, pf(r_)))]
    check("A6-NEG for D = 2 Y r (> Y r) no divisor lies in [D/Y, D]", len(neg) > 0, neg=True)

    # A7 squarefreeness / coprimality bookkeeping: if r q0 u1 v_i q2 (i=1,2) squarefree and r = d r1 then
    # m = r1 q0 u1 [v1,v2] q2 is squarefree and (d, m) = 1  (A.4 p.35)
    bad, cnt = [], 0
    for _ in range(3000):
        pr = random.sample(ps, 9)
        r1, d, q0, u1, q2, g, a1, a2 = pr[0], pr[1], pr[2], pr[3], pr[4], pr[5], pr[6], pr[7]
        if random.random() < 0.5:
            r1, d, q0 = 1, pr[1] * pr[8], 1
        v1, v2 = g * a1, g * a2 if random.random() < 0.7 else a2
        m = r1 * q0 * u1 * (v1 * v2 // gcd(v1, v2)) * q2
        p1, p2 = d * r1 * q0 * u1 * v1 * q2, d * r1 * q0 * u1 * v2 * q2
        try:
            pf(p1); pf(p2)
        except ValueError:
            continue
        cnt += 1
        sf = True
        try:
            pf(m)
        except ValueError:
            sf = False
        if not (sf and gcd(d, m) == 1):
            bad.append((p1, p2))
    check("A7 rq0u1v_iq2 squarefree => m = r1 q0 u1 [v1,v2] q2 squarefree and (d,m)=1", not bad and cnt > 100,
          info=f"{cnt} instances")


# ---------------------------------------------------------------- [B] Lemma A.7 algebra
def inv(a, m):
    return pow(a % m, -1, m)


def phase(num, mod):
    """num/mod in Q/Z as a Fraction in [0,1)"""
    return F(num % mod, mod)


def section_B():
    print("[B] Lemma A.7: exact modular identities")
    ps = primes_upto(60)
    # B1 q-reduction: for squarefree m = q m1 and units/denominators, e_m(AL/(F1F2)) = e_q(const) e_{m1}((AL/q^3)/((n0+Bd0+g1/q)(n0+(B+L)d0+g2/q)))
    bad, cnt = 0, 0
    for _ in range(400):
        pr = random.sample(ps, 5)
        q, m1 = pr[0] * (pr[1] if random.random() < 0.5 else 1), pr[2] * pr[3] * (pr[4] if random.random() < .5 else 1)
        m = q * m1
        A, B, L = random.randrange(m), random.randrange(m), random.randrange(m)
        ds, ns = random.randrange(q), random.randrange(q)
        g1, g2 = ns + B * ds, ns + (B + L) * ds
        for _ in range(6):
            d0, n0 = random.randrange(-50, 50), random.randrange(-50, 50)
            d, n = q * d0 + ds, q * n0 + ns
            F1, F2 = n + B * d, n + (B + L) * d
            if gcd(F1 * F2, m) != 1:
                continue
            cnt += 1
            lhs = phase(A * L * inv(F1 * F2, m), m)
            # q-part: constant (depends only on d*, n*): AL * m1^{-1} / (g1 g2) mod q
            qpart = phase(A * L * inv(m1, q) * inv(g1 * g2, q), q)
            # m1-part: numerator AL/q^3, denominators (n0 + B d0 + g1/q)(n0 + (B+L) d0 + g2/q) mod m1
            qi = inv(q, m1)
            G1 = (n0 + B * d0 + g1 * qi) % m1
            G2 = (n0 + (B + L) * d0 + g2 * qi) % m1
            m1part = phase(A * L * qi ** 3 * inv(G1 * G2, m1), m1)
            if (lhs - qpart - m1part) % 1 != 0:
                bad += 1
    check("B1 Lemma A.7 / [19] Lem 13 congruence reduction: e_m = e_q(const) * e_{m1}(AL q^-3/(..)(..)) exactly",
          bad == 0 and cnt > 500, info=f"{cnt} (m,q,d,n) instances")
    # B1b same slopes B, B+L; mask: if (g1 g2, q) > 1 the q-part's denominator is a non-unit and every term vanishes
    bad = 0
    for _ in range(300):
        pr = random.sample(ps, 3)
        q, m1 = pr[0], pr[1] * pr[2]
        m = q * m1
        B, L = random.randrange(m), random.randrange(m)
        ds, ns = random.randrange(q), random.randrange(q)
        g1, g2 = ns + B * ds, ns + (B + L) * ds
        if gcd(g1 * g2, q) == 1:
            continue
        for d0 in range(-3, 4):
            for n0 in range(-3, 4):
                d, n = q * d0 + ds, q * n0 + ns
                if gcd((n + B * d) * (n + (B + L) * d), m) == 1:
                    bad += 1
    check("B1b if an original denominator is a non-unit mod q, the masked q-part is zero on the whole class", bad == 0)
    # B2 (AL/q^3, m1) = (AL, m1) <= (AL, m)
    bad = 0
    for _ in range(2000):
        pr = random.sample(ps, 4)
        q, m1 = pr[0], pr[1] * pr[2] * pr[3]
        AL = random.randrange(1, 10 ** 6)
        if gcd(AL * inv(q, m1) ** 3 % m1, m1) != gcd(AL, m1) or gcd(AL, m1) > gcd(AL, q * m1):
            bad += 1
    check("B2 (AL q^-3 mod m1, m1) = (AL, m1) <= (AL, m)", bad == 0)
    # B3 scale identity: bound at (D/q, N/q, m1) equals (m + N + D + ND/m)/q
    bad = 0
    for _ in range(2000):
        q, m1 = random.randint(1, 50), random.randint(1, 10 ** 4)
        m = q * m1
        N, D = F(random.randint(1, 10 ** 6), random.randint(1, 100)), F(random.randint(1, 10 ** 6), random.randint(1, 100))
        lhs = m1 + N / q + D / q + (N / q) * (D / q) / m1
        if lhs != (m + N + D + N * D / m) / q:
            bad += 1
    check("B3 m1 + N/q + D/q + (N/q)(D/q)/m1 == (m + N + D + ND/m)/q (the 1/q of (A.8))", bad == 0)
    # B4 [19] Lemma 13's bound (N/sqrt m + sqrt m)(D/sqrt m + sqrt m) == ND/m + N + D + m  (m = s^2 exact)
    bad = 0
    for _ in range(2000):
        s = F(random.randint(1, 1000), random.randint(1, 30))
        m = s * s
        N, D = F(random.randint(1, 10 ** 6), 7), F(random.randint(1, 10 ** 6), 3)
        if (N / s + s) * (D / s + s) != N * D / m + N + D + m:
            bad += 1
    check("B4 (A.8) equals [19] Lem 13's bound after expanding the product (no loss, no gain)", bad == 0)
    # B5 change of variables (d,n) -> (u,v) = (F1,F2) at p not dividing AL: the multiset of phases
    #    AL/(F1F2) + alpha d + beta n over unit F1F2 equals {AL/(uv) + a u + b v + c0} for explicit (a,b,c0)
    bad, cnt = 0, 0
    for p in primes_upto(23)[1:]:
        for _ in range(12):
            A, L = random.randrange(1, p), random.randrange(1, p)
            B, g1, g2 = random.randrange(p), random.randrange(p), random.randrange(p)
            al, be = random.randrange(p), random.randrange(p)
            # d = (v - u - g2 + g1)/L ;  n = u - B d - g1
            Li = inv(L, p)
            a = (al * (-Li) + be * (1 + B * Li)) % p
            b = (al * Li + be * (-B * Li)) % p
            c0 = (al * (-g2 + g1) * Li + be * (-B * (-g2 + g1) * Li - g1)) % p
            lhs = sorted((A * L * inv((n + B * d + g1) * (n + (B + L) * d + g2), p) + al * d + be * n) % p
                         for d in range(p) for n in range(p) if (n + B * d + g1) * (n + (B + L) * d + g2) % p)
            rhs = sorted((A * L * inv(u * v, p) + a * u + b * v + c0) % p for u in range(1, p) for v in range(1, p))
            cnt += 1
            if lhs != rhs:
                bad += 1
    check("B5 A.7's 'invertible affine change' maps the masked phase to AL/(uv)+au+bv+const exactly", bad == 0,
          info=f"{cnt} (p,A,B,L,shift,freq) instances, p <= 23")
    # B6 the sum over (u,v) with x1=au, x2=bv, x3=AL/(uv) is p*Kl3(ab AL; p) (multiset identity)
    bad = 0
    for p in primes_upto(23)[1:]:
        for _ in range(5):
            a, b, c = random.randrange(1, p), random.randrange(1, p), random.randrange(1, p)
            lhs = sorted((c * inv(u * v, p) + a * u + b * v) % p for u in range(1, p) for v in range(1, p))
            rhs = sorted((x1 + x2 + (a * b * c * inv(x1 * x2, p))) % p for x1 in range(1, p) for x2 in range(1, p))
            if lhs != rhs:
                bad += 1
    check("B6 sum_{u,v} e_p(c/(uv)+au+bv) = sum_{x1x2x3=abc} e_p(x1+x2+x3) = p Kl3(abc;p) (ab != 0)", bad == 0)
    # B6-NEG the same identity with abc replaced by c is false in general
    neg = 0
    for p in (7, 11, 13):
        a, b, c = 2, 3, 1
        lhs = sorted((c * inv(u * v, p) + a * u + b * v) % p for u in range(1, p) for v in range(1, p))
        rhs = sorted((x1 + x2 + (c * inv(x1 * x2, p))) % p for x1 in range(1, p) for x2 in range(1, p))
        neg += (lhs != rhs)
    check("B6-NEG with product c instead of abc the multiset identity fails", neg > 0, neg=True)


def section_C():
    print("[C] numerical illustration (floats, NOT exact): bounds that A.7 takes from Lemma A.4 (Deligne)")
    worst = 0.0
    worst0 = 0.0
    for p in primes_upto(31)[1:]:
        e = [cmath.exp(2j * math.pi * t / p) for t in range(p)]
        for c in (1, 2):  # by B6 the sum depends on abc only when ab != 0
            for a in range(p):
                for b in range(p):
                    s = sum(e[(c * pow(u * v, -1, p) + a * u + b * v) % p] for u in range(1, p) for v in range(1, p))
                    if a and b:
                        worst = max(worst, abs(s) / p)
                    else:
                        worst0 = max(worst0, abs(s) / p)
    check("C1 |sum_{u,v in F_p^x} e_p(c/(uv)+au+bv)| <= 3p for ab != 0, all p <= 31 (numerical)", worst <= 3 + 1e-9,
          info=f"max ratio {worst:.4f}")
    check("C2 same sum <= p when ab = 0 (direct summation), p <= 31 (numerical)", worst0 <= 1 + 1e-9,
          info=f"max ratio {worst0:.4f}")


# ---------------------------------------------------------------- [D] linearisation on p.36
def section_D():
    print("[D] A.4 p.36 linearisation of Lemmas 9-10, exact")
    ps = primes_upto(50)
    bad, cnt, forced = 0, 0, 0
    for _ in range(4000):
        pr = random.sample(ps[3:], 4)
        m = pr[0] * pr[1] * pr[2]
        w2 = pr[0] if random.random() < 0.6 else 1           # w2 | m* ; take w2 | m squarefree here
        # lambda, lambda~ with (lambda, m*) = w2 : lambda = w2 * (unit mod m)
        def unit():
            while True:
                t = random.randint(1, 60)
                if gcd(t, m) == 1:
                    return t
        lam, lamt = w2 * unit(), w2 * unit()
        s = unit()                                            # s = z1/w1, coprime to m
        B, A = random.randrange(m), random.randrange(m)
        k = w2 * random.randint(-40, 40)
        lst = gcd(lam, lamt)
        u, v = lam // lst, lamt // lst
        if (s * k) % lst:
            continue
        # u G - v F = s k / lam*
        t = s * k // lst
        F_ = (-t * pow(v, -1, u)) % u if u > 1 else 0
        if (t + v * F_) % u:
            bad += 1; continue
        G_ = (t + v * F_) // u
        Jk = s * k + (lam - lamt) * B
        for _ in range(5):
            n1, d = random.randint(-100, 100), random.randint(1, 200)
            if gcd(d, m * lam * lamt) != 1:
                continue
            n, nt = u * n1 + F_ * d, v * n1 + G_ * d
            cnt += 1
            if lam * nt != lamt * n + s * k * d:
                bad += 1
            # (G+B)/v - (F+B)/u == (Jk/w2)/((lam*/w2) u v) mod m
            lhs = ((G_ + B) * inv(v, m) - (F_ + B) * inv(u, m)) % m
            rhs = (Jk // w2) * inv((lst // w2) * u * v, m) % m
            if Jk % w2 or lhs != rhs:
                bad += 1
    check("D1 n=u n1+F d, n~=v n1+G d solve lam n~ = lam~ n + s k d and (G+B)/v-(F+B)/u == (Jk/w2)/((lam*/w2)uv) mod m",
          bad == 0 and cnt > 1000, info=f"{cnt} instances")
    # D2 w2 | k is forced: lam | lam~ n + s k d with w2 | lam, lam~, (s d, w2) = 1
    bad = 0
    for _ in range(3000):
        w2 = random.choice([3, 5, 7, 15])
        lam, lamt = w2 * random.randint(1, 30), w2 * random.randint(1, 30)
        s, d = random.choice([1, 2, 4, 8, 11]), random.choice([1, 2, 4, 13, 16])
        if gcd(s * d, w2) != 1:
            continue
        n, k = random.randint(-200, 200), random.randint(-200, 200)
        if (lamt * n + s * k * d) % lam == 0 and k % w2:
            bad += 1
    check("D2 lam | lam~ n + s k d with w2 | (lam, lam~), (sd, w2) = 1 forces w2 | k", bad == 0)
    # D3 (w2 A1 L1, m) = (Jk, m) when A1, A2 units and L1 = A2 (Jk/w2)
    bad = 0
    for _ in range(3000):
        pr = random.sample(ps[3:], 3); m = math.prod(pr)
        w2 = random.choice([1, pr[0]])
        A1 = random.choice([t for t in range(1, 50) if gcd(t, m) == 1])
        A2 = random.choice([t for t in range(1, 50) if gcd(t, m) == 1])
        Jk = w2 * random.randint(-10 ** 5, 10 ** 5)
        L1 = A2 * (Jk // w2) % m
        if gcd(w2 * A1 * L1, m) != gcd(Jk, m):
            bad += 1
    check("D3 (w2 A1 L1, m) = (Jk, m)", bad == 0)
    # D3-NEG: without the factor w2 the gcd can differ
    neg = 0
    for _ in range(300):
        pr = random.sample(ps[3:], 3); m = math.prod(pr); w2 = pr[0]
        Jk = w2 * random.randint(1, 10 ** 4)
        neg += gcd(Jk // w2, m) != gcd(Jk, m)
    check("D3-NEG (Jk/w2, m) != (Jk, m) in general", neg > 0, neg=True)


# ---------------------------------------------------------------- [E] fibres of (h1,h2) -> h1 v2* - h2 v1*
def section_E():
    print("[E] Lemma 6 fibre count, exact enumeration")
    bad, neg_hits, cnt = 0, 0, 0
    for _ in range(600):
        H = random.randint(2, 60)
        g = random.randint(1, 6)
        a1, a2 = random.randint(1, 40), random.randint(1, 40)
        if gcd(a1, a2) != 1:
            continue
        v1, v2 = g * a1, g * a2
        V = min(v1, v2)                       # v_i >= V, so H/V >= H/v_i
        K = max(F(1), F(H, V))                # K = max{1, x^{5eps} H / V} with the x^{5eps} absorbed
        fib = {}
        for h1 in range(H, 2 * H):
            for h2 in range(H, 2 * H):
                y = h1 * a2 - h2 * a1
                fib[y] = fib.get(y, 0) + 1
        mx = max(fib.values())
        cnt += 1
        if mx > 1 + F(H, a1) or mx > 2 * g * K:
            bad += 1
        if mx > 3 * g and V < H:
            neg_hits += 1
    check("E1 fibre size <= 1 + gH/v1 <= 2 g K for all tested (H, v1, v2)", bad == 0, info=f"{cnt} cases")
    check("E1-NEG with V < H the fibre exceeds [19]'s O((v1,v2)) count (3g) -- the K loss is real",
          neg_hits > 0, neg=True, info=f"{neg_hits} cases")
    # E2 number of y in L divisible by s2 (s2 | m squarefree): <= C (H^2/s2 + H); check with C = 4
    bad = 0
    for _ in range(300):
        H = random.randint(2, 40); a1, a2 = random.randint(1, 30), random.randint(1, 30)
        if gcd(a1, a2) != 1:
            continue
        s2 = random.choice([1, 2, 3, 5, 6, 7, 10, 15, 21, 30, 35, 77])
        L = {h1 * a2 - h2 * a1 for h1 in range(H, 2 * H) for h2 in range(H, 2 * H)}
        c = sum(1 for y in L if y % s2 == 0)
        if c > 4 * (F(H * H, s2) + H):
            bad += 1
    check("E2 #{y in L : s2 | y} <= 4 (H^2/s2 + H) (independent of V)", bad == 0)


# ---------------------------------------------------------------- [F] gcd sum
def section_F():
    print("[F] gcd sum ([19] Lemma 15) in A.4's form, exact")
    ps = primes_upto(40)
    bad, cnt = 0, 0
    for _ in range(1500):
        m = math.prod(random.sample(ps, random.randint(1, 4)))
        Am = random.randint(1, 500); Bm = random.randint(-500, 500)
        K = random.randint(1, 300); T = random.randint(K, 3 * K + 50)
        S = sum(gcd(Am * k + Bm, m) for k in range(-K, K + 1) if gcd(Am * k + Bm, m) <= T)
        tau = 2 ** len(pf(m))
        cnt += 1
        # intermediate bound in the proof: per divisor d<=T: (2K+1)(A,d)/... + d  <= (2K+1)(A,m) + T
        if S > tau * ((2 * K + 1) * gcd(Am, m) + T) or S > 4 * tau * gcd(Am, m) * T:
            bad += 1
    check("F1 sum_{|k|<=K,(Ak+B,m)<=T} (Ak+B,m) <= tau(m)((2K+1)(A,m)+T) <= 4 tau(m)(A,m)T (T>=K)", bad == 0,
          info=f"{cnt} cases")
    # F2 A.4's application: Jk = s k + (lam-lam~)B with k = w2 j, A = s w2, (s w2, m) = (w2, m) = s2
    bad = 0
    for _ in range(1500):
        pr = random.sample(ps, 3); m = math.prod(pr)
        w2 = random.choice([1, pr[0], pr[0] ** 2])
        s = random.choice([t for t in range(1, 60) if gcd(t, m) == 1])
        if gcd(s * w2, m) != gcd(w2, m):
            bad += 1
    check("F2 (s w2, m) = (w2, m) = s2 when (s, m) = 1 (w2 may carry prime powers of m)", bad == 0)


# ---------------------------------------------------------------- [G] exponent bookkeeping
def section_G():
    print("[G] exponent bookkeeping of A.4, exact Fractions, vertex enumeration")
    # random parameter points satisfying (2.14) for some sigma and (A.9) non-empty
    pts = []
    while len(pts) < 60:
        w = F(random.randint(1, 1300), 100000)
        de = F(random.randint(1, 400), 100000)
        eps = F(random.randint(1, 30), 10 ** 7)
        lo = max(F(1, 4) + 12 * w + 4 * de + 100 * eps, 32 * w + 10 * de + 400 * eps)
        hi = F(1, 2) - 4 * w - 2 * de - 50 * eps
        if 72 * w + 24 * de >= 1 or lo > hi:
            continue
        for gam in (lo, hi, (lo + hi) / 2, lo + (hi - lo) * F(random.randint(0, 1000), 1000)):
            pts.append((w, de, eps, gam))
    nA = nB = nC = nV = 0
    worstA = []
    badA = badB = badC = badX = badD = badH = badm = badK = badq = badT = badDel = badTay = 0
    for (w, de, eps, gam) in pts:
        mu = 1 - gam
        h0 = 4 * w + de + 7 * eps
        # sequential variables with bounds depending on earlier ones: choose lo/hi (vertices) + random interior
        def walk(choices):
            it = iter(choices)
            def pick(lo, hi):
                if lo > hi:
                    raise ValueError
                c = next(it)
                return lo if c == 0 else hi if c == 1 else lo + (hi - lo) * F(random.randint(1, 99), 100)
            rho = pick(gam - de - 4 * eps, gam - 2 * eps)                 # R0  (A.10)
            tau = pick(F(1, 2) - eps, F(1, 2) + 2 * w + eps)               # R0 Q (A.10)
            kap = pick(F(0), tau - rho)                                    # q0 <= Q
            eta = eps + 2 * tau - rho - kap - mu                           # H = x^eps R0 Q^2/(q0 M)
            if eta < 0:
                raise ValueError                                           # H < 1: nothing to sum
            nu = pick(max(F(0), eta + 5 * eps - kap), eta + de + 5 * eps)             # V (A.11)
            gg = pick(F(0), max(nu, F(0)))                                 # g = (v1,v2) <= V
            g0 = pick(F(0), kap)                                           # g0 = (q0, l)
            Dexp = gam - 50 * eps - 2 * eta
            Del = pick(Dexp - de, Dexp)                                    # Delta
            D1 = Del - 5 * eps
            w1 = pick(F(0), D1 + 5 * eps)                                  # w1 | z1 << x^{5eps} Delta1
            lam = pick(F(0), de + 5 * eps + 2 * eta - gg - w1)             # |Lambda| << x^{delta+5eps}H^2/(w1 g)
            return dict(rho=rho, tau=tau, kap=kap, eta=eta, nu=nu, gg=gg, g0=g0, Del=Del, D1=D1, w1=w1, lam=lam,
                        Dexp=Dexp)
        combos = list(itertools.product((0, 1), repeat=9)) + [tuple(random.choice((0, 1, 2)) for _ in range(9)) for _ in range(40)]
        for ch in combos:
            try:
                z = walk(ch)
            except ValueError:
                continue
            nV += 1
            rho, tau, kap, eta, nu, gg, g0, Del, D1, lam = (z[k] for k in ("rho", "tau", "kap", "eta", "nu", "gg", "g0", "Del", "D1", "lam"))
            Qe = tau - rho
            K = max(F(0), 5 * eps + eta - nu)
            m = (rho - Del) + kap + (Qe - kap - nu) + (2 * nu - gg) + (Qe - kap)   # r1 q0 u1 [v1,v2] q2
            Dst = min(gam - lam - 5 * eps, D1)
            Rr = max(de + 10 * eps + 3 * eta, 4 * eta)
            W = 2 * eta + Rr
            base = 2 * K + de + 131 * eps + W - gg - 2 * kap - g0
            A, B_, C = base - m, base - Dst, base + m - gam - Dst
            # intermediate claims of A.4 (p.35-36)
            badK += not (K <= kap)                                             # K << q0
            badH += not (eta <= h0 - kap)                                      # H << H0/q0
            badX += not (Qe - 5 * eps - eta >= kap + 2 * w + 2 * de + 43 * eps)  # X >> q0 x^{2w+2d+43eps}
            badD += not (0 <= z["Dexp"] <= de + rho)                           # 1 << D << x^delta r
            badq += not (gam - kap > 0)                                        # N/q0 >> x^eta
            badm += not (54 * eps + mu + 4 * eta - gg - gam - K <= m <= de - eps + mu + 2 * eta - gg - D1)
            badm += not (m >= rho + 2 * Qe + eta - kap - gg - K - D1 and m <= de + rho + 2 * Qe + eta - kap - gg - D1)  # (A.12)
            badDel += not (min(D1, Dst) >= gam - de - 55 * eps - 2 * eta)
            # T = max{1/s2, 1/H} x^{d+100eps} H^2 N/(g Delta1) >= x^{100 eps} w1|Lambda| N/(x^{5eps} w2 Delta1), s2 = (w2,m) <= w2
            for w2e in (F(0), eta / 2, eta, 2 * eta + 1):
                s2e = w2e
                Texp = de + 100 * eps + 2 * eta + gam - gg - D1 - min(s2e, eta)
                badT += not (Texp >= 100 * eps + z["w1"] + lam + gam - 5 * eps - w2e - D1)
            # Taylor separation: Delta1 * |d/dd phase| ~ x^{eps}/Delta * Delta1 = x^{-4 eps}
            phase_size = mu + eta - (rho + 2 * Qe - kap)     # M h / (r q0 u1 v1 q2) with h ~ H
            badTay += not (phase_size == eps)
            nA += 1
            badA += not (A <= -1 + 2 * gam + 8 * w + 3 * de + 100 * eps)
            badB += not (B_ <= 32 * w + 10 * de - gam + 400 * eps)
            badC += not (C <= 1 + 48 * w + 16 * de - 4 * gam + 400 * eps)
            worstA.append((A, kap))
    print(f"    {len(pts)} (omega,delta,eps,gamma) points, {nV} feasible vertices/interior points")
    check("G1 K << q0 at every point", badK == 0)
    check("G2 H << H0/q0, H0 = x^{4w+d+7eps} (derived from (A.10), not imposed)", badH == 0)
    check("G3 X = x^{-5eps}Q/H >> q0 x^{2w+2d+43eps} under (A.9)", badX == 0)
    check("G4 1 << D = N/(x^{50eps}H^2) << x^delta r", badD == 0)
    check("G5 N/q0 >> x^eta, eta>0 (progression remainder in Lemma 27)", badq == 0)
    check("G6 m bounds: (A.12) and x^{54eps}MH^4/(gNK) << m << x^{delta-eps}MH^2/(g Delta1)", badm == 0)
    check("G7 Delta1, Delta* >> N/(x^{delta+55eps}H^2)", badDel == 0)
    check("G8 T >> x^{100eps} w1|Lambda|N/(x^{5eps} w2 Delta1) (Lemma 15 needs T >= K)", badT == 0)
    check("G9 Taylor separation: phase of phi*_H has size x^{eps}, so Delta1^j |d^j phi| << x^{-4j eps}", badTay == 0)
    check("G10 A <= -1+2g+8w+3d+100eps", badA == 0, info=f"{nA} points")
    check("G11 B <= 32w+10d-g+400eps", badB == 0)
    check("G12 C <= 1+48w+16d-4g+400eps", badC == 0)
    # worst case is q0 = 1 (the K-loss is fully absorbed): max A over kap>0 <= max A over kap = 0 per point
    # (checked symbolically: kap + max(d+10eps+eta, 2eta) with eta <= h0-kap is maximal at kap = 0)
    ok = True
    for (w, de, eps, gam) in pts[:20]:
        h0 = 4 * w + de + 7 * eps
        for kap in [F(i, 50) * h0 for i in range(51)]:
            val = kap + max(de + 10 * eps + (h0 - kap), 2 * (h0 - kap))
            ok &= val <= max(de + 10 * eps + h0, 2 * h0)
    check("G13 A's K^3/q0^2 loss is absorbed: worst case of A is q0 = 1 (same as [19])", ok)
    # (A.9) bounds each ratio: A, B, C exponents <= 0 (with explicit margins)
    mA = min(1 - 2 * g - 8 * w - 3 * d - 100 * e for (w, d, e, g) in pts)
    mB = min(g - 32 * w - 10 * d - 400 * e for (w, d, e, g) in pts)
    mC = min(-(1 + 48 * w + 16 * d - 4 * g + 400 * e) for (w, d, e, g) in pts)
    check("G14 (A.9) => A, B, C exponents <= 0 (margins >= 0)", mA >= 0 and mB >= 0 and mC >= 0,
          info=f"min margins A {float(mA):.3g}, B {float(mB):.3g}, C {float(mC):.3g}")
    # identity: the A-bound at the (A.9) upper endpoint is exactly -delta
    w, d, e = F(1, 100), F(1, 1000), F(1, 10 ** 7)
    g = F(1, 2) - 4 * w - 2 * d - 50 * e
    check("G15 at gamma = 1/2-4w-2d-50eps the A exponent bound equals -delta exactly",
          -1 + 2 * g + 8 * w + 3 * d + 100 * e == -d)
    # NEG controls
    # N1: gamma above (A.9)'s top by 2 delta: the worst-case (q0=1, H=H0) A exponent is > 0
    w, d, e = F(1, 100), F(1, 1000), F(1, 10 ** 7)
    h0 = 4 * w + d + 7 * e
    g = F(1, 2) - 4 * w - 2 * d - 50 * e + 2 * d
    Aw = -1 + 2 * g + d + 77 * e + max(d + 10 * e + h0, 2 * h0)
    check("G-NEG1 gamma = top of (A.9) + 2 delta: worst-case A exponent > 0", Aw > 0, neg=True, info=f"{float(Aw):.3g}")
    # N2: if K could reach q0^2 (no q0^{-1} in V's lower bound cap), K^3 H/q0^2 is not << H0
    kap = h0 / 3; eta = h0 - kap
    check("G-NEG2 with K ~ q0^2 instead of K << q0, K^3 H/q0^2 exceeds H0", 6 * kap + eta - 2 * kap > h0, neg=True)
    # N3: gamma below 32w+10d+242eps: true B exponent (q0=1,H=H0, Delta* minimal) > 0
    g = 32 * w + 10 * d + 200 * e
    Bw = 2 * d + 186 * e + max(d + 10 * e + 7 * h0, 8 * h0) - g
    check("G-NEG3 gamma = 32w+10d+200eps (< (A.9) lower end): worst-case B exponent > 0", Bw > 0, neg=True,
          info=f"{float(Bw):.3g}")
    # N4: gamma below 1/4+12w+4d+81eps: worst-case C exponent > 0
    g = F(1, 4) + 12 * w + 4 * d + 60 * e
    Cw = 4 * d + 240 * e + 1 - 4 * g + max(d + 10 * e + 11 * h0, 12 * h0)
    check("G-NEG4 gamma = 1/4+12w+4d+60eps: worst-case C exponent > 0", Cw > 0, neg=True, info=f"{float(Cw):.3g}")
    # (A.9) lower end implies the side conditions [19] uses: gamma > 12w+6d (Lemma 4: D>>1), > 8w+6d (Lemma 7), < 1/2-2w-8eps
    ok = True
    for (w, d, e, g) in pts:
        ok &= g > 12 * w + 6 * d and g > 8 * w + 6 * d and g < F(1, 2) - 2 * w - 8 * e and g >= 8 * w + 2 * d + 64 * e
    check("G16 (A.9) implies [19]'s side ranges gamma in (12w+6d, 1/2-2w-8eps), gamma > 8w+6d, gamma >= 8w+2d+64eps", ok)


# ---------------------------------------------------------------- [H] A.5 against Baker-Irving [2] Lemma 3
def section_H():
    print("[H] A.5 (Lemma 2.20, first assertion) against [2] Lemma 3, exact")
    ps = primes_upto(60)
    # H1 footnote 1: c1 = z h / q2 mod delta1' = r q1 with (z, r q0 q1) = 1, (q2, r q1) = 1  =>  (c1, r q1) = (h, r q1)
    bad = neg = 0
    for _ in range(3000):
        pr = random.sample(ps, 4)
        r_, q1, q2 = pr[0], pr[1] * (pr[3] if random.random() < .4 else 1), pr[2]
        d1p = r_ * q1
        z = random.choice([t for t in range(1, 200) if gcd(t, d1p) == 1])
        h = random.randint(1, 5000)
        c1 = z * h * inv(q2, d1p) % d1p
        bad += gcd(c1, d1p) != gcd(h, d1p)
        neg += gcd(c1, d1p) != gcd(h, q1)
    check("H1 footnote 1: (c1, delta1') = (h, r q1) for c1 = z h / q2 (not (h, q1) as printed in [2])", bad == 0)
    check("H1-NEG [2]'s printed (h, q1) differs from (c1, delta1') in some cases", neg > 0, neg=True, info=f"{neg} of 3000")
    # H2 sum_{1<=h<=H} (h, m) <= H tau(m)
    bad = 0
    for _ in range(800):
        m = math.prod(random.sample(ps, random.randint(1, 4)))
        H = random.randint(1, 3000)
        bad += sum(gcd(h, m) for h in range(1, H + 1)) > H * 2 ** len(pf(m))
    check("H2 sum_{h<=H} (h,m) <= H tau(m) (squarefree m)", bad == 0)
    # H3 exponents: with RQ^2 = x^{1+4w+d}/N, M = x/N, N = x^g:
    #   q0-free first term (RQ^2)^{7/6} x^{d/6}/(M N^{1/2}) = x^{(1+28w+8d-4g)/6};  [2]'s normalisation agrees with A.5's
    bad = 0
    for _ in range(2000):
        w, d, g = F(random.randint(1, 2000), 10 ** 5), F(random.randint(1, 500), 10 ** 5), F(random.randint(20, 50), 100)
        rq2 = 1 + 4 * w + d - g
        first = F(7, 6) * rq2 + d / 6 - (1 - g) - g / 2
        bad += first != (1 + 28 * w + 8 * d - 4 * g) / 6
        # negativity iff g > 1/4 + 7w + 2d, i.e. (2.17) with sigma = 1/2 - g
        sig = F(1, 2) - g
        bad += ((first < 0) != (4 * sig + 28 * w + 8 * d < 1))
        # N/Q >> x^{2g - 1/2 - 2w - d} and > x^{12w+3d} under (2.17)
        if 4 * sig + 28 * w + 8 * d < 1:
            bad += not (2 * g - F(1, 2) - 2 * w - d > 12 * w + 3 * d)
    check("H3 A.5 exponents: first term = x^{(1+28w+8d-4g)/6}, < 0 iff (2.17); N/Q > x^{12w+3d}", bad == 0)



def main():
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
    section_G()
    section_H()
    n = len(RESULTS)
    fails = [r for r in RESULTS if not r[1]]
    negs = sum(1 for r in RESULTS if r[2])
    print(f"\nSUMMARY: {n} checks, {len(fails)} failures, {negs} negative controls; runtime {time.time() - T0:.1f} s")
    if fails:
        print("FAILED:", [f[0] for f in fails])
        sys.exit(1)


if __name__ == "__main__":
    main()
