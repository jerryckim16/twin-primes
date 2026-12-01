#!/usr/bin/env python3
"""Checks for Baker-Irving [2] Lemma 3 as used by [8] App. A.5 (first assertion of Lemma 2.20).

[2]  = R.C. Baker, A.J. Irving, "Bounded intervals containing many primes", arXiv:1505.01815v1
       (SHA-256 eafa5de75e20a226bb151fce3463de2248c05d2d455410717f1371adb0a5ef9e), pp. 4-6.
[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930),
       pp. 11-12 (Lemma 2.20, footnote 1, Prop 2.22), p. 32 (Lemma A.3), p. 37 (A.5).
[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c), Cor 4.16 (p. 37), Sec. 5.3 (pp. 42-50).
Card: notes/oai186-baker-irving-L3-check.md.

Run: /usr/bin/python3 -I code/oai186_baker_irving_L3_check.py > code/oai186_baker_irving_L3_check.out
Standard library only, no network, deterministic (seed 20261201).

Everything is exact: integers, Fractions, and phases compared as exact rationals mod 1.  Exponent bookkeeping is
done on monomials x^a N^b R^c Q^d q0^e M^f ... represented as dicts of Fraction exponents.

A negative control evaluates a deliberately wrong variant; it is reported "control OK" when the wrong variant is
refuted, and counts as a failure otherwise.
"""
import itertools
import math
import random
import sys
import time
from fractions import Fraction as F

T0 = time.time()
random.seed(20261201)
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


def sqfree(n):
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def tau(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def inv(a, m):
    return pow(a, -1, m)


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


# ------------------------------------------------------------------ Part A: CRT phase merge and Cor 4.16 data
print("Part A: [2] p. 5 phase merge, Cor 4.16 parameters, gcd factors (exact, small moduli)")

SQF = [n for n in range(1, 40) if sqfree(n)]


def tuples(limit_total, count, rng):
    """Random (r, q0, q1, q2) pairwise coprime squarefree with r q0 q1 q2 <= limit_total."""
    out = []
    while len(out) < count:
        r, q0, q1, q2 = (rng.choice(SQF) for _ in range(4))
        prod = r * q0 * q1 * q2
        if prod > limit_total or prod < 2:
            continue
        if not sqfree(prod):  # pairwise coprime and squarefree
            continue
        out.append((r, q0, q1, q2))
    return out


TUP = tuples(4000, 400, random)


def frac_mod1(num, den):
    return F(num % den, den)


# A1: e_r(ah/(n q0 q1 q2)) e_{q0q1}(b1 h/(n r q2)) = e_{r q0 q1}(z h/(n q2)), z = a (mod r), z = b1 (mod q0 q1)
cnt = 0
okA1 = True
okA1z = True
badA1N = 0
totA1N = 0
for (r, q0, q1, q2) in TUP:
    m1 = r * q0 * q1
    s = q0 * q1
    units_m1 = [u for u in range(1, m1 + 1) if math.gcd(u, m1) == 1]
    a = random.choice([u for u in range(1, r + 1) if math.gcd(u, r) == 1]) if r > 1 else 1
    b1 = random.choice([u for u in range(1, s + 1) if math.gcd(u, s) == 1]) if s > 1 else 1
    # z by CRT
    z = None
    for t in range(m1):
        if (r == 1 or t % r == a % r) and (s == 1 or t % s == b1 % s):
            z = t
            break
    if math.gcd(z, m1) != 1:
        okA1z = False
    zwrong = (a * b1) % m1
    for n in random.sample(units_m1, min(6, len(units_m1))):
        if math.gcd(n, q2) != 1:
            continue
        for h in (1, 2, 3, 5, 7, 12):
            lhs = 0
            if r > 1:
                lhs += frac_mod1(a * h * inv(n * q0 * q1 * q2 % r, r), r)
            if s > 1:
                lhs += frac_mod1(b1 * h * inv(n * r * q2 % s, s), s)
            lhs = lhs - math.floor(lhs)
            rhs = frac_mod1(z * h * inv(n * q2 % m1, m1), m1) if m1 > 1 else F(0)
            rw = frac_mod1(zwrong * h * inv(n * q2 % m1, m1), m1) if m1 > 1 else F(0)
            cnt += 1
            if lhs != rhs:
                okA1 = False
            totA1N += 1
            if lhs != rw:
                badA1N += 1
check("A1", okA1 and okA1z,
      f"[2] p.5: e_r(ah/(nq0q1q2)) e_q0q1(b1h/(nrq2)) = e_rq0q1(zh/(nq2)) with z = a (r), z = b1 (q0q1), "
      f"(z, rq0q1) = 1; {cnt} exact phase identities over {len(TUP)} moduli tuples")
control("A1N", badA1N == 0,
        f"z := a*b1 in place of the CRT lift: phase identity fails in {badA1N}/{totA1N} cases")

# A2: Cor 4.16 data. d = q0, d1 = r q0 q1, d2 = q2: (d1, d2) = 1, [d1, d2] = r q0 q1 q2, delta_i = d_i,
#     delta_1' = d1/(d, d1) = r q1, delta_2' = d2/(d, d2) = q2, d | [d1, d2].
okA2 = True
for (r, q0, q1, q2) in TUP:
    d, d1, d2 = q0, r * q0 * q1, q2
    g = math.gcd(d1, d2)
    L = d1 * d2 // g
    dl1, dl2 = d1 // g, d2 // g
    dp1, dp2 = dl1 // math.gcd(d, dl1), dl2 // math.gcd(d, dl2)
    if not (g == 1 and L == r * q0 * q1 * q2 and dl1 == d1 and dl2 == d2 and dp1 == r * q1 and dp2 == q2
            and L % d == 0):
        okA2 = False
check("A2", okA2, f"[2] p.5 items 2-4 / [8] A.5 (d,d1,d2) = (q0, rq0q1, q2): (d1,d2)=1, [d1,d2]=rq0q1q2, "
                  f"delta_i=d_i, delta1'=rq1, delta2'=q2, d | [d1,d2]; {len(TUP)} tuples")
# control: drop squarefreeness of r q0 q2 (q2 shares a prime with q0): then (d1, d2) > 1
bad = [(r, q0, q1, q2) for (r, q0, q1, q2) in [(1, 3, 1, 3), (5, 2, 1, 6), (1, 7, 2, 7)]
       if math.gcd(r * q0 * q1, q2) == 1]
control("A2N", len(bad) == 3, "(q0, q2) > 1 (r q0 q2 not squarefree): (d1, d2) = 1 claimed; fails in 3/3 examples")

# A3: gcd factors. c1 = z h / q2 (mod r q0 q1): (c1, delta1') = (h, r q1) and (c1, delta1) = (h, r q0 q1);
#     c2 = b2 h / (r q0 q1) (mod q2): (c2, delta2') = (h, q2).  [2] prints (c1, delta1) = (h, q1).
okA3 = True
n_q1_wrong = 0
nA3 = 0
for (r, q0, q1, q2) in TUP:
    m1 = r * q0 * q1
    s = q0 * q1
    zs = [t for t in range(m1) if math.gcd(t, m1) == 1][:3] if m1 > 1 else [0]
    for z in zs:
        for h in range(1, 61):
            c1 = (z * h * inv(q2 % m1, m1)) % m1 if m1 > 1 else 0
            nA3 += 1
            if math.gcd(c1, r * q1) != math.gcd(h, r * q1):
                okA3 = False
            if math.gcd(c1, m1) != math.gcd(h, m1):
                okA3 = False
            if math.gcd(c1, r * q1) != math.gcd(h, q1):
                n_q1_wrong += 1
            if q2 > 1:
                for b2 in (1, q2 - 1):
                    if math.gcd(b2, q2) != 1:
                        continue
                    c2 = (b2 * h * inv(m1 % q2, q2)) % q2
                    if math.gcd(c2, q2) != math.gcd(h, q2):
                        okA3 = False
check("A3", okA3, f"(c1, delta1') = (h, rq1), (c1, delta1) = (h, rq0q1), (c2, delta2') = (h, q2); "
                  f"{nA3} (tuple, z, h) cases")
control("A3N", n_q1_wrong == 0,
        f"[2]'s printed (h, q1) in place of (h, rq1): differs in {n_q1_wrong}/{nA3} cases (MISPRINT M1)")

# A4: footnote 1 of [8]: sum_{1<=h<=H} (h, m) <= H tau(m)
okA4 = True
worst = F(0)
for m in range(1, 301):
    t = tau(m)
    acc = 0
    for H in range(1, 301):
        acc += math.gcd(H, m)
        if acc > H * t:
            okA4 = False
        worst = max(worst, F(acc, H * t))
check("A4", okA4, f"[8] fn. 1: sum_(1<=h<=H) (h,m) <= H tau(m) for all m, H <= 300 (max ratio {float(worst):.4f})")
viol = sum(1 for m in range(1, 301) for H in [300]
           if sum(math.gcd(h, m) for h in range(1, H + 1)) > H * 2)
control("A4N", viol == 0, f"with tau(m) replaced by 2 (no divisor loss): violated for {viol}/300 values of m (H = 300)")

# A5: C(n) = 1_{b1/n = b2/(n+l r) (q0)} is a union of <= (q0, l) classes mod q0 ([15] p. 48; [2] (2.4))
okA5 = True
nA5 = 0
for q0 in range(2, 61):
    if not sqfree(q0):
        continue
    units = [u for u in range(1, q0) if math.gcd(u, q0) == 1]
    for r in (1, 7, 11):
        if math.gcd(r, q0) != 1:
            continue
        for l in range(1, 31):
            for b1 in units[:3]:
                for b2 in units[-3:]:
                    cnt_cls = sum(1 for n in range(q0) if math.gcd(n, q0) == 1 and math.gcd(n + l * r, q0) == 1
                                  and (b1 * (n + l * r) - b2 * n) % q0 == 0)
                    nA5 += 1
                    if cnt_cls > math.gcd(q0, l):
                        okA5 = False
check("A5", okA5, f"C(n) cuts out <= (q0, l) classes mod q0 (the (q0,l) factor in [2] (2.4)); {nA5} cases")

# A0: [15] (5.29) (used by [2] via (5.28)): for gamma = a/n (r), b1/n (q0 q1), b2/(n+lr) (q2) one has
#     e_{r q0 q1 q2}(gamma h) = e_r(ah/(n q0q1q2)) e_{q0q1}(b1 h/(n r q2)) e_{q2}(b2 h/((n+lr) r q0 q1)),
#     and [q0 q1, q0 q2] r = r q0 q1 q2 for (q1, q2) = 1 (the 1/H = q0 M/(x^eps R Q^2) normalisation of (5.27)).
okA0 = True
nA0 = 0
for (r, q0, q1, q2) in TUP[:150]:
    m = r * q0 * q1 * q2
    s = q0 * q1
    if (q0 * q1 * q0 * q2) // math.gcd(q0 * q1, q0 * q2) * r != m:
        okA0 = False
    if q2 == 1:
        continue
    units = [u for u in range(1, m + 1) if math.gcd(u, m) == 1]
    a, b1, b2 = units[1 % len(units)], units[-1], units[len(units) // 2]
    for n in units[:4]:
        for l in (1, 2, 5):
            if math.gcd(n + l * r, q2) != 1:
                continue
            gam = None
            for t in range(m):
                if (t * n - a) % r == 0 and (t * n - b1) % s == 0 and (t * (n + l * r) - b2) % q2 == 0:
                    gam = t
                    break
            for h in (1, 3, 4):
                lhs = frac_mod1(gam * h, m)
                rhs = F(0)
                if r > 1:
                    rhs += frac_mod1(a * h * inv(n * q0 * q1 * q2 % r, r), r)
                if s > 1:
                    rhs += frac_mod1(b1 * h * inv(n * r * q2 % s, s), s)
                rhs += frac_mod1(b2 * h * inv((n + l * r) * r * q0 * q1 % q2, q2), q2)
                rhs -= math.floor(rhs)
                nA0 += 1
                if lhs != rhs:
                    okA0 = False
check("A0", okA0, f"[15] (5.29): CRT split of e_[q1,q2]r(gamma h) into Phi_l, and [q0q1,q0q2]r = rq0q1q2; {nA0} cases")

# A6: [15] Lemma 1.4 form used after (5.31): sum_{1<=l<=L} (q0, l) <= tau(q0) L
okA6 = all(sum(math.gcd(q0, l) for l in range(1, L + 1)) <= tau(q0) * L for q0 in range(1, 121) for L in range(1, 121))
check("A6", okA6, "sum_{1<=l<=L} (q0, l) <= tau(q0) L for q0, L <= 120 (the l-sum after (5.31); l = 0 excluded)")
viol6 = sum(1 for q0 in range(1, 121) if q0 > 1 and sum(math.gcd(q0, l) for l in range(0, 11)) <= tau(q0) * 10)
control("A6N", viol6 == 119, f"with l = 0 included the term (q0, 0) = q0 breaks the bound for q0 > 10 tau(q0) "
                          f"(holds for only {viol6} of 119 q0)")

# ------------------------------------------------------------------ Part B: exponent bookkeeping in [2] pp. 5-6
print("Part B: [2] pp. 5-6 and [8] A.5 exponent bookkeeping (exact Fractions)")


def mono(**kw):
    return {k: F(v) for k, v in kw.items() if F(v) != 0}


def mul(*ms):
    out = {}
    for m in ms:
        for k, v in m.items():
            out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v != 0}


def pw(m, e):
    return {k: v * F(e) for k, v in m.items() if v * F(e) != 0}


RQ2 = mono(R=1, Q=2)
# first Cor 4.16 term: q0^{-1/2} N^{1/2} (r q0 q1 q2)^{1/6} x^{delta/6}, r ~ R, q_i ~ Q/q0 => [r q0 q1 q2] ~ R Q^2 / q0
modulus = mono(R=1, Q=2, q0=-1)
t1a = mul(mono(q0=F(-1, 2), N=F(1, 2), xd=F(1, 6)), pw(modulus, F(1, 6)))
t1b = mul(mono(q0=F(-2, 3), N=F(1, 2), xd=F(1, 6)), pw(RQ2, F(1, 6)))
# second term: q0^{-1} N / (r q1 q2), r q1 q2 ~ R Q^2 / q0^2  => q0 N / (R Q^2)
t2a = mul(mono(q0=-1, N=1), pw(mono(R=1, Q=2, q0=-2), -1))
t2b = mono(q0=1, N=1, R=-1, Q=-2)
check("B1", t1a == t1b and t2a == t2b,
      "[2] p.5 line 1 -> line 2: q0^{-1/2}(RQ^2/q0)^{1/6} = q0^{-2/3}(RQ^2)^{1/6}; q0^{-1}N/(RQ^2/q0^2) = q0 N/(RQ^2)")
# summing over h (H = x^eps Q^2 R/(q0 M) terms), q1, q2 ((Q/q0)^2 terms)
count = mul(mono(xe=1, Q=2, R=1, q0=-1, M=-1), mono(Q=2, q0=-2))
pref = mono(xe=1, Q=4, R=1, q0=-3, M=-1)
pref2 = mono(xe=1, Q=2, q0=-2)
s1 = mul(count, t1b)
s1_target = mul(pref2, mono(q0=F(-5, 3), N=F(1, 2), xd=F(1, 6), M=-1), pw(RQ2, F(7, 6)))
s2 = mul(count, t2b)
s2_target = mul(pref2, mono(N=1, M=-1))
check("B2", count == pref and s1 == s1_target and s2 == s2_target,
      "[2] p.5 last display: x^eps Q^4 R/(q0^3 M) (q0^{-2/3}N^{1/2}(RQ^2)^{1/6}x^{d/6} + q0N/(RQ^2)) "
      "= x^eps Q^2/q0^2 (q0^{-5/3}N^{1/2}(RQ^2)^{7/6}x^{d/6}/M + N/M)")
wrong = mul(pref2, mono(q0=F(-2, 3), N=F(1, 2), xd=F(1, 6), M=-1), pw(RQ2, F(7, 6)))
control("B2N", s1 == wrong, "q0^{-2/3} kept (no extra q0 from the h-count): the identity fails")
# [8] A.5 normalisation: divide [2]'s display by g0 Q^2 N / q0^2 (g0 = (q0, l) cancels)
norm = mono(Q=2, N=1, q0=-2)
n1 = mul(s1_target, pw(norm, -1))
n1_8 = mul(mono(xe=1, q0=F(-5, 3), xd=F(1, 6)), pw(RQ2, F(7, 6)), mono(M=-1, N=F(-1, 2)))
n2 = mul(s2_target, pw(norm, -1))
check("B3", n1 == n1_8 and n2 == mono(xe=1, M=-1),
      "[8] p.37 display = [2] p.5 last display / (g0 Q^2 N/q0^2): x^eps{q0^{-5/3}(RQ^2)^{7/6}x^{d/6}/(M N^{1/2}) + 1/M}")

# Exponents in log_x. Variables: w (omega), d (delta), e (eps), s (sigma), g (gamma); a linear form is a dict.


def lf(**kw):
    return {k: F(v) for k, v in kw.items() if F(v) != 0}


def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v != 0}


def sc(f, c):
    return {k: v * F(c) for k, v in f.items() if v * F(c) != 0}


ONE = lf(c=1)
# [15] (5.12)-(5.13): R >~ x^{-3e-d} N, RQ <~ x^{1/2+2w}.  RQ^2 = (RQ)^2/R <~ x^{1+4w+3e+d} N^{-1}  ([2] p.4 and p.6)
logN = lf(g=1)
logRQ2 = add(sc(lf(c=F(1, 2), w=2), 2), sc(add(lf(e=-3, d=-1), logN), -1))
check("B4", logRQ2 == add(lf(c=1, w=4, e=3, d=1), sc(logN, -1)),
      "[2] p.4/p.6: RQ^2 = (RQ)^2/R <~ x^{1+4w+3e+d}/N from (5.12)-(5.13)")
# with N >~ x^{1/2-s}: RQ^2 <~ x^{1/2+s+4w+d+3e}; (5.15) needs exponent < 1 <=> 2s+8w+2d < 1 (e -> 0)
rq2_s = add(lf(c=1, w=4, e=3, d=1), sc(lf(c=F(1, 2), s=-1), -1))
check("B5", rq2_s == lf(c=F(1, 2), s=1, w=4, d=1, e=3)
      and add(sc(add(rq2_s, lf(c=-1)), 2), lf(e=-6)) == add(lf(s=2, w=8, d=2), lf(c=-1)),
      "[2] p.4: RQ^2 <~ x^{1/2+s+4w+d+3e}; (5.15) <=> 2s+8w+2d < 1 (up to e)")
# (2.2) implies 2s+8w+2d<1: (4s+28w+8d) - (2s+8w+2d) = 2s+20w+6d >= 0
check("B6", add(lf(s=4, w=28, d=8), sc(lf(s=2, w=8, d=2), -1)) == lf(s=2, w=20, d=6),
      "[2] p.4: (2.2) 4s+28w+8d<1 implies the (5.15) condition 2s+8w+2d<1 (difference 2s+20w+6d >= 0)")
# p.6: need N^{1/2}(RQ^2)^{7/6}x^{d/6}/M <= x^{-2e} N, MN = x  <=>  N^3 (RQ^2)^7 <= x^{6-d-12e}
lhs = add(sc(logN, F(1, 2)), sc(lf(rq=1), F(7, 6)), lf(d=F(1, 6)), sc(add(lf(c=1), sc(logN, -1)), -1))
rhs = add(lf(e=-2), logN)
diff6 = sc(add(lhs, sc(rhs, -1)), 6)  # <= 0 required
target = add(sc(logN, 3), lf(rq=7), sc(lf(c=6, d=-1, e=-12), -1))
check("B7", diff6 == target, "[2] p.6: first-term requirement <=> N^3 (RQ^2)^7 <~ x^{6-d-12e}")
# substitute rq = 1+4w+3e+d - g : N^3 (RQ^2)^7 <~ N^{-4} x^{7+28w+21e+7d}
subst = add(sc(logN, 3), sc(add(lf(c=1, w=4, e=3, d=1), sc(logN, -1)), 7))
check("B8", subst == add(sc(logN, -4), lf(c=7, w=28, e=21, d=7)),
      "[2] p.6: N^3 (RQ^2)^7 <~ N^{-4} x^{7+28w+21e+7d}")
need = add(lf(c=6, d=-1, e=-12), sc(lf(c=7, w=28, e=21, d=7), -1))  # N^{-4} <~ x^{need}
check("B9", need == lf(c=-1, w=-28, d=-8, e=-33),
      "[2] p.6: requirement is N^{-4} <~ x^{-1-28w-8d-33e}, i.e. N >~ x^{1/4+7w+2d+33e/4}")
control("B9N", need == lf(c=-1, w=-28, d=-8, e=-31),
        "[2]'s printed coefficient 31e (MISPRINT M2): 6-d-12e-(7+28w+21e+7d) has e-coefficient -33, not -31")
# with N = x^{1/2-s}: need 1/2 - s > 1/4 + 7w + 2d  <=>  (2.2)
gap = add(lf(c=F(1, 2), s=-1), sc(lf(c=F(1, 4), w=7, d=2), -1))
check("B10", sc(gap, -4) == add(lf(s=4, w=28, d=8), lf(c=-1)),
      "[2] p.6: 1/2-s > 1/4+7w+2d  <=>  4s+28w+8d < 1 = (2.2) = [8] (2.17)")
# [8] A.5: substituting RQ^2 = x^{1+4w+d}/N, M = x/N, N = x^g into (RQ^2)^{7/6} x^{d/6} / (M N^{1/2})
e8 = add(sc(add(lf(c=1, w=4, d=1), lf(g=-1)), F(7, 6)), lf(d=F(1, 6)), sc(add(lf(c=1), lf(g=-1)), -1), lf(g=F(-1, 2)))
check("B11", e8 == sc(lf(c=1, w=28, d=8, g=-4), F(1, 6)),
      "[8] p.37: first brace term = x^{(1+28w+8d-4g)/6}; negative iff g > 1/4+7w+2d")
check("B12", add(lf(c=-1), lf(g=1)) == lf(c=-1, g=1),
      "[8] p.37: 1/M = x^{g-1} <= x^{-1/2} since g <= 1/2 (trivial form check)")
# [8] p.37: N/q0 >> N/Q >> x^{2g-1/2-2w-d}: Q <~ x^{1/2+2w}/R, R >~ x^{-d} N
nq = add(lf(g=1), sc(add(lf(c=F(1, 2), w=2), sc(add(lf(d=-1), lf(g=1)), -1)), -1))
check("B13", nq == lf(g=2, c=F(-1, 2), w=-2, d=-1)
      and add(nq, sc(lf(w=12, d=3), -1)) == sc(add(lf(g=1), sc(lf(c=F(1, 4), w=7, d=2), -1)), 2),
      "[8] p.37: N/Q >~ x^{2g-1/2-2w-d}, and (2g-1/2-2w-d)-(12w+3d) = 2(g-1/4-7w-2d) > 0")
# RQ^2 << x in A.5: 1+4w+d-g < 3/4-3w-d when g > 1/4+7w+2d (pm53 card E9)
check("B14", add(lf(c=1, w=4, d=1, g=-1), sc(lf(c=F(3, 4), w=-3, d=-1), -1)) ==
      sc(add(lf(g=1), sc(lf(c=F(1, 4), w=7, d=2), -1)), -1),
      "A.5: RQ^2 exponent 1+4w+d-g = (3/4-3w-d) - (g-1/4-7w-2d) < 3/4 - 3w - d < 1")

# ------------------------------------------------------------------ Part C: [8]'s numbers
print("Part C: [8]'s parameters (Prop 2.22 order-three example, Lemma 2.20 use)")
W = F(253, 20000)
CSTAR = F(33856, 100000)
ASTAR = F(40481, 100000)
TAU = F(1, 10 ** 10)
DELTAS = [F(1, 10 ** 6) - F(1, 10 ** 12), F(1, 10 ** 7), F(1, 10 ** 9)]
okC1 = True
margins = []
for dl in DELTAS:
    sig = F(1, 2) - CSTAR + TAU  # smooth factor length >= x^{c*-tau}, <= x^{1/2}
    m217 = 1 - (4 * sig + 28 * W + 8 * dl)
    m224 = CSTAR - (F(1, 4) + 7 * W + 2 * dl)
    margins.append(m217)
    if not (m217 > 0 and m224 > 0 and m217 == 4 * (m224 - TAU)):
        okC1 = False
check("C1", okC1, f"(2.17) 4s+28w+8d<1 at w=253/20000, s=1/2-c*+tau (tau=1e-10), d in (1e-6-1e-12, 1e-7, 1e-9): "
                  f"margins {', '.join(f'{float(m):.6g}' for m in margins)}; equals 4((2.24)_1 margin - tau)")
dl_bad = F(5, 10 ** 6)
sig = F(1, 2) - CSTAR + TAU
control("C1N", 4 * sig + 28 * W + 8 * dl_bad < 1, "d = 5e-6 (outside [8]'s d < 1e-6): (2.17) would hold; it fails")
# exact threshold: 1/4 + 7w = 0.33855, so (2.24)_1 needs 2d + tau < 1e-5
check("C2", F(1, 4) + 7 * W == F(33855, 100000) and CSTAR - (F(1, 4) + 7 * W) == F(1, 10 ** 5),
      "1/4 + 7w = 0.33855 exactly: (2.24)_1 and (2.17) need 2d + tau < 1e-5 (room 8e-6 at d < 1e-6, tau <= 1e-10)")
okC3 = True
for dl in DELTAS:
    for gam in (CSTAR - TAU, F(2, 5), F(1, 2)):
        # A.5 conditions at e -> 0 (strict, so small e preserves them)
        e_brace = (1 + 28 * W + 8 * dl - 4 * gam) / 6
        e_nq = 2 * gam - F(1, 2) - 2 * W - dl - (12 * W + 3 * dl)
        e_rq2 = 1 + 4 * W + dl - gam
        e_515 = F(1, 2) + (F(1, 2) - gam) + 4 * W + dl  # [2]'s RQ^2 exponent with sigma = 1/2 - gamma
        if not (e_brace < 0 and e_nq > 0 and e_rq2 < 1 and e_515 < 1 and gam <= F(1, 2)):
            okC3 = False
check("C3", okC3, "A.5 at [8]'s numbers, g in {c*-tau, 2/5, 1/2}: brace exponent < 0, N/Q exponent > 12w+3d, "
                  "RQ^2 exponent < 1 ((5.15) holds)")
gam = CSTAR - TAU
check("C4", (1 + 28 * W + 8 * DELTAS[0] - 4 * gam) / 6 < 0 and
      float(-(1 + 28 * W + 8 * DELTAS[0] - 4 * gam) / 6) < 2e-5,
      f"saving at the shortest smooth factor (g = c*-tau, d = 1e-6-1e-12) is only "
      f"x^{float((1 + 28 * W + 8 * DELTAS[0] - 4 * gam) / 6):.3e}: positive, so e must be tiny but fixed")
control("C4N", (1 + 28 * W + 8 * DELTAS[0] - 4 * (F(1, 4) + 7 * W + 2 * DELTAS[0])) / 6 < 0,
        "at the endpoint g = 1/4+7w+2d the brace exponent is 0 (no saving): strict inequality is needed")
# E_r <= E_1: D^(r) subset of D^(1) ([15] Lemma 2.10(0)); and smooth factors > x^{b*+tau} go to (2.18): 1/2+2w < b*
check("C5", F(1, 2) + 2 * W < 1 - ASTAR and F(1, 2) + 2 * W == F(5253, 10000),
      "Prop 2.22: 1/2 + 2w = 0.5253 < b* = 0.59519 (longer smooth factors via (2.18), not via [2] Lemma 3)")
# C6 (audit): the (2.17) margin 4(1e-5 - 2d - tau) over the admissible set 0 < d < 1e-6, 0 < tau <= 1e-10 has
#     infimum 4(8e-6 - 1e-10) = 3.19996e-5 (not attained); so "margin >= 3.2e-5" is false near the corner.
inf_m = 4 * (F(1, 10 ** 5) - 2 * F(1, 10 ** 6) - TAU)
corner = [4 * (F(1, 10 ** 5) - 2 * (F(1, 10 ** 6) - F(1, 10 ** k)) - TAU) for k in (9, 12, 15)]
check("C6", inf_m == F(319996, 10 ** 10) and all(m > inf_m for m in corner)
      and all(1 - (4 * (F(1, 2) - CSTAR + TAU) + 28 * W + 8 * (F(1, 10 ** 6) - F(1, 10 ** k))) == m
              for k, m in zip((9, 12, 15), corner)),
      f"(2.17) margin inf over d < 1e-6, tau <= 1e-10 is 4(8e-6 - 1e-10) = {float(inf_m):.6g} (exact, not attained)")
control("C6N", all(m >= F(32, 10 ** 6) for m in corner),
        "'margin >= 3.2e-5' (as first written in the card): fails at d = 1e-6 - 1e-12, tau = 1e-10")

# ------------------------------------------------------------------ Part D: q0 = 1 or q0 > D0 after moving small primes
print("Part D: the q0 >= D0 dichotomy ([15] p. 44 move of small primes; needed by [8] Lemma A.2 / (A.3))")
D0 = 7
P = primes_upto(200)
okD1 = True
nD1 = 0
cand = [n for n in range(2, 1200) if sqfree(n)]
for d in cand[:500]:
    for rr in [x for x in range(1, d + 1) if d % x == 0]:
        q = d // rr
        s = math.prod(p for p in P if p <= D0 and d % p == 0)
        g = math.gcd(q, s)
        q2_, r2_ = q // g, rr * g
        nD1 += 1
        if q2_ * r2_ != d or any(q2_ % p == 0 for p in P if p <= D0) or r2_ > rr * s:
            okD1 = False
check("D1", okD1, f"moving primes <= D0 from q to r: d = q'r' preserved, q' is D0-rough, r' <= r s ({nD1} "
                  f"factorisations, D0 = {D0})")
rough = [n for n in range(1, 400) if sqfree(n) and all(n % p for p in P if p <= D0)]
okD2 = all(math.gcd(a, b) == 1 or math.gcd(a, b) > D0 for a in rough for b in rough)
check("D2", okD2, f"for D0-rough q1, q2 ({len(rough)}^2 pairs): q0 = (q1, q2) is 1 or > D0")
allq = [n for n in range(1, 400) if sqfree(n)]
viol = sum(1 for a in allq for b in allq if 1 < math.gcd(a, b) <= D0)
control("D2N", viol == 0, f"without the move (all squarefree q): 1 < q0 <= D0 occurs in {viol} pairs")

print(f"runtime {time.time() - T0:.1f} s")
print(f"{N_CHECKS} checks, {N_FAIL} failures, {N_CTRL} controls")
