#!/usr/bin/env python3
"""Rung 186: exact checks for [8] App. A.6 (Lemmas A.8, A.9) and the minorant length window of Prop 2.22.
[8] = OpenAI, "Improved short gaps between primes", SHA-256 456f05e0...0b930.  Report: notes/oai186-appA6-check.md.

Sources (statements transcribed by hand from the PDFs; pages in the note):
  [8]  Prop 2.22 and its proof (pp. 12-13, footnotes 2-4), Lemma 2.20 (p. 11), (2.18), (2.19)-(2.22),
       App. A.6: Lemma A.8 and Lemma A.9 (pp. 37-38).
  [19] Stadlmann, arXiv:2309.00425v3: Lemma 18 (pp. 34-35), Lemma 19 (p. 35), Section 4.4 (4.2)-(4.5) (p. 36),
       Lemma 20 and the set B (pp. 36-37), Lemma 21 (pp. 37-38), Lemma 22 (pp. 38-39), Section 4.8 (p. 39).
  [2]  Baker-Irving, arXiv:1505.01815v1: Lemmas 4-5 (pp. 6-7; Lemma 5 assumes alpha Siegel-Walfisz).
All arithmetic is exact (fractions.Fraction, integers).  Random points use a fixed seed.

Sections
  [A] constants and the elementary inequalities used in A.6, Lemma 19-22 of [19], footnote 2
  [B] the length window: Lemma 2.20 + Type II (with interchange) + (2.18) cover every smooth length >= x^(c-tau)
  [C] Lemma A.8 first-crossing factorisation d0 = h d: exhaustive integer model (existence, uniqueness, ranges);
      the Moebius identity psi(v,z) = sum_{d|v, P+(d)<z} mu(d)
  [D] Lemma 19 partitions (I-sum < a, J-sum < zeta) on the six regions, with footnote 3's corrected region (6)
  [E] Lemma 20 (set B): every Heath-Brown piece configuration of Gamma_0 is Type I, II or III (random exact)
  [F] Lemma 22 / A.9: b2 (Prop 2 form) = Lemma 22 form under p2<->p4; b2 subset U3; U3 minus b2 is central
      except on p3 = p4 (random exact points, with sum alpha = log_x n slightly above 1)
  [G] footnote 2: reversal identity P(n1) = psi(n1,Z) - 1[n1 = p5 p6, Z <= p5 <= p6] (exhaustive integers);
      [19]'s printed cutoff (x instead of 2x) fails on the boundary (NEG); complementary-cutoff difference
  [H] A.9 power savings at level Q = x^0.53: repeated-prime diagonals D_{k,P}, prime squares, Lambda/log
  [N] negative controls (each stated condition must be FALSE)
usage: python3.13 -I code/oai186_appA6_check.py > code/oai186_appA6_check.out
"""
import time, random, itertools
from fractions import Fraction as F

T0 = time.time()
NCHECK, FAILS, NNEG = [0], [], [0]


def check(name, cond, detail=""):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(name)
    print(f"  {'PASS' if cond else 'FAIL'} {name}" + (f"   [{detail}]" if detail else ""))


def neg(name, cond_that_must_be_false, detail=""):
    NNEG[0] += 1
    check("NEG " + name, not cond_that_must_be_false, detail)


def fl(x):
    return f"{float(x):.10g}"


a, b, c, xi, u = F(40481, 100000), F(59519, 100000), F(33856, 100000), F(19038, 100000), F(23848, 100000)
zeta = 1 - c - a
lam = b - a
TAU = F(1, 10**10)
rng = random.Random(20261130)

# ---------------------------------------------------------------------------------------------------------
print("[A] constants and elementary inequalities")
check("b = 1-a, xi = 1-2a, u = 1-4xi ([8] (2.19))", b == 1 - a and xi == 1 - 2 * a and u == 1 - 4 * xi)
check("zeta = 1-c-a = 0.25663 ([19] L19, [8] A.6)", zeta == F(25663, 100000))
check("lambda = b-a = xi ([19] L19)", lam == xi)
check("A.8: H z = x^(a+xi) = x^b", a + xi == b)
check("A.8: M0/H = x^(1-c-a) = x^zeta ([19] L19: S < M x^-alpha)", (1 - c) - a == zeta)
check("A.8: x/(rh) in (x^(1-b), x^(1-a)] = (x^a, x^b]", 1 - b == a and 1 - a == b)
check("A.8: Type I free factor x/M0 = x^c", 1 - (1 - c) == c)
check("A.9 grouping gap 1: 1-c-3a/2 = 0.054225 > 0", 1 - c - F(3, 2) * a == F(54225, 1000000))
check("A.9 grouping gap 2: zeta-(1-4xi) = 0.01815 > 0", zeta - (1 - 4 * xi) == F(1815, 100000))
check("[19] L20 version of gap 1: 1-c-0.21 = 0.45144 > a", 1 - c - F(21, 100) == F(45144, 100000) and F(45144, 100000) > a)
check("a/2 <= 0.21 ([19]: mu3 <= 0.21 from mu2+mu3 <= a)", a / 2 <= F(21, 100))
check("[19] L20 case 1: b - 0.19 = 0.40519 > a (contradiction gap 0.00038)", b - F(19, 100) - a == F(38, 100000))
check("[19] L20: 4 zeta > 1 (n3 prime)", 4 * zeta > 1)
check("6 xi > 1 (at most 5 rough factors; fn 2: at most 2 in n1)", 6 * xi > 1)
check("5 xi < 1 (five-prime configurations exist)", 5 * xi < 1)
check("n1 <= x^(1-3xi): 3 rough factors need 3xi > 1-3xi", 3 * xi > 1 - 3 * xi)
check("3 xi > a (triples of rough primes exceed a)", 3 * xi > a)
check("2u < b (pair sums of five rough primes are below b)", 2 * u < b)
check("fn 2: no central pair => alpha_i < a - xi < u", a - xi < u, fl(a - xi))
check("[19] L19(3): a/2 < zeta", a / 2 < zeta)
check("[19] L21: (4/3) b + 2 xi > 1 (n5 prime)", F(4, 3) * b + 2 * xi > 1)
check("[19] L22: b + 3 xi > 1 (n4 prime)", b + 3 * xi > 1)
check("[19] L22: alpha1 < 1-3xi < b", 1 - 3 * xi < b)
check("[19] L22: b > 0.59519 and zeta > alpha2 => alpha1 > alpha2 (b - zeta > zeta)", b - zeta > zeta)
check("[19] 4.8 mass: 3e-7 + 1e-5 = 1.03e-5 <= 2e-5", F(3, 10**7) + F(1, 10**5) == F(103, 10**7) and F(103, 10**7) <= F(2, 10**5))
# [audit S68] the former check here was the tautology 2B*(1/2) == B; it is kept only as a recorded identity
# (log T >= sqrt(L) => (log T)^(2B) >= L^B) and no longer counted as a check.

# ---------------------------------------------------------------------------------------------------------
print("[B] the length window (x^(1/2), x^(1/2+2w+eps0)) and coverage of all smooth lengths >= x^(c-tau)")


def p222_ok(w, d, tau):
    """[8] (2.24) with the three upper bounds decreased by tau, and 1/2+2w < b."""
    return (F(1, 4) + 7 * w + 2 * d < c - tau and F(1, 18) + F(28, 9) * w + F(2, 9) * d < F(19, 200) - tau
            and F(1, 2) + 2 * w < b - tau and 0 < w < F(1, 12) and 0 < d < F(1, 4) + w)


def l220_ok(w, d, sig):            # [8] Lemma 2.20 first assertion: 4 sigma + 28 w + 8 d < 1
    return 4 * sig + 28 * w + 8 * d < 1


def covered(intervals, lo, hi):
    """exact: union of closed intervals covers [lo, hi]"""
    iv = sorted(intervals)
    cur = lo
    for (s, e) in iv:
        if s > cur:
            continue
        if e >= cur:
            cur = e
    # second pass for intervals that start after cur was advanced
    changed = True
    while changed:
        changed = False
        for (s, e) in iv:
            if s <= cur < e:
                cur = e
                changed = True
    return cur >= hi


def routes(w, d, tau, swap=True, use220=True, use218=True):
    th = F(1, 2) + 2 * w
    eps0 = (b - th) / 2
    ivs = []
    if use220:
        sig = F(1, 2) - c + tau
        if l220_ok(w, d, sig):
            ivs.append((c - tau, F(1, 2)))          # smooth length N in [x^(1/2-sigma), x^(1/2)]
    ivs.append((a - tau, F(1, 2)))                  # Type II, smooth factor is the shorter (SW) factor
    if swap:                                        # cofactor of length x^(1-g) in [x^(a-tau), x^(1/2)]
        ivs.append((F(1, 2), 1 - (a - tau)))
    if use218:
        ivs.append((th + eps0, F(1)))               # (2.18): N >= x^(theta+eps0)
    return ivs, th, eps0


w0 = F(253, 20000)
for d0 in (F(1, 10**7), F(9, 10**7)):
    ok = p222_ok(w0, d0, TAU)
    ivs, th, eps0 = routes(w0, d0, TAU)
    check(f"example w=253/20000, d={fl(d0)}: (2.24) - tau holds", ok)
    check(f"  Lemma 2.20 at sigma = 1/2-c+tau: 4s+28w+8d < 1 <=> 1/4+7w+2d+tau < c",
          l220_ok(w0, d0, F(1, 2) - c + TAU) == (F(1, 4) + 7 * w0 + 2 * d0 + TAU < c) and l220_ok(w0, d0, F(1, 2) - c + TAU),
          fl(1 - 4 * (F(1, 2) - c + TAU) - 28 * w0 - 8 * d0))
    check(f"  window (1/2, theta+eps0) = ({fl(F(1,2))}, {fl(th+eps0)}) lies in swapped Type II [1/2, b+tau]",
          th + eps0 <= b + TAU)
    check("  cofactor of a window factor has length in [x^(a-tau), x^(1/2)]",
          1 - (th + eps0) >= a - TAU and 1 - F(1, 2) <= F(1, 2))
    check("  union covers every smooth length [c-tau, 1]", covered(ivs, c - TAU, F(1)))
    ivs_ns, _, _ = routes(w0, d0, TAU, swap=False)
    neg("  coverage WITHOUT interchanging the factors", covered(ivs_ns, c - TAU, F(1)),
        f"gap ({fl(F(1,2))}, {fl(th+eps0)})")
    # [audit S68] the interchanged factor pair is handled by Prop 2.18 (r = 3) at sigma = sigma_m + tau:
    # (2.14) must hold there; its third inequality is the binding one (margin 2e-5 - 20 d - 2 tau)
    sg = F(1, 2) - a + TAU
    c214 = (72 * w0 + 24 * d0 < 1, 48 * w0 + 16 * d0 + 4 * sg < 1, 64 * w0 + 20 * d0 + 2 * sg < 1)
    check("  [audit] Prop 2.18 hypothesis (2.14) at sigma = sigma_m + tau", all(c214),
          f"third margin {fl(1 - 64 * w0 - 20 * d0 - 2 * sg)}")
    ivs_n2, _, _ = routes(w0, d0, TAU, use220=False)
    neg("  coverage WITHOUT Lemma 2.20 (only Type II from a-tau)", covered(ivs_n2, c - TAU, F(1)))

# random admissible (w, d): coverage holds whenever (2.24) - tau holds
cnt, good = 0, 0
for _ in range(3000):
    w = F(rng.randint(1, 13000), 10**6)
    d = F(rng.randint(1, 20000), 10**7)
    if not p222_ok(w, d, TAU):
        continue
    cnt += 1
    ivs, th, eps0 = routes(w, d, TAU)
    if covered(ivs, c - TAU, F(1)) and th + eps0 <= b + TAU and l220_ok(w, d, F(1, 2) - c + TAU):
        good += 1
check("random (w,d) satisfying (2.24)-tau: window inside swapped Type II and full coverage", cnt > 100 and good == cnt,
      f"{good}/{cnt}")
# [2] Lemma 5 (Lit): three ranges, Type II (Lemma 4) in the middle needs alpha SW; coverage at [19]'s eta
eta = F(138825, 10**7)
lo2 = F(199, 600) + F(119, 240) * eta
neg("[audit] (2.14) third inequality at sigma_m + tau with d = 1e-6 (the cap of [8]'s example)",
    64 * w0 + 20 * F(1, 10**6) + 2 * (F(1, 2) - a + TAU) < 1)
check("[19] L18(I): 0.33856 > 199/600 + 119 eta/240 at eta = 0.0138825", c > lo2, fl(c - lo2))
check("[2] L5 ranges cover [x^(199/600+119eta/240), x]: [.., 2/5+eta] L3, [2/5+eta, 3/5-eta] L4 (SW both), [3/5-eta, 1] Type 0",
      covered([(lo2, F(2, 5) + eta), (F(2, 5) + eta, F(3, 5) - eta), (F(3, 5) - eta, F(1))], lo2, F(1)))
check("[2] L5 case 1 condition 1/2+7/300+17eta/120 < 3/5-eta at eta = 0.0138825 (eta < 46/685)",
      F(1, 2) + F(7, 300) + F(17, 120) * eta < F(3, 5) - eta and eta < F(46, 685))
check("[2] L5 level at eta: 1/2 + 7/300 + 17 eta/120 = 0.5253 (approx; [19] 'to get theta = 0.5253')",
      abs(F(1, 2) + F(7, 300) + F(17, 120) * eta - F(5253, 10000)) < F(1, 10**6),
      fl(F(1, 2) + F(7, 300) + F(17, 120) * eta))

# ---------------------------------------------------------------------------------------------------------
print("[C] Lemma A.8: first-crossing factorisation (exhaustive integer model) and the Moebius identity")


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def factor(n):
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def mu(n):
    f = factor(n)
    return 0 if len(set(f)) < len(f) else (-1) ** len(f)


def psi(n, y):                      # [19]: 1 if every prime p | n has p >= y
    return 1 if all(p >= y for p in factor(n)) else 0


PR = primes_upto(5000)
# Moebius identity psi(v,z) = sum_{d | v, P+(d) < z} mu(d), exhaustive
bad = 0
for z in (5, 7, 11, 13):
    for v in range(1, 3001):
        sm = sum(mu(dd) for dd in range(1, v + 1) if v % dd == 0 and all(p < z for p in factor(dd)))
        if sm != psi(v, z):
            bad += 1
check("psi(v,z) = sum_{d|v, P+(d)<z} mu(d) for v <= 3000, z in {5,7,11,13}", bad == 0)
badneg = 0
for v in range(1, 400):
    sm = sum(mu(dd) for dd in range(1, v + 1) if v % dd == 0 and all(p <= 11 for p in factor(dd)))
    if sm != psi(v, 11):
        badneg += 1
neg("same identity with P+(d) <= z (z = 11)", badneg == 0, f"{badneg} failures")

# first crossing: z, H, M0 small; r < H, s < M0/H named-prime products; d0 squarefree, P+(d0) < z, r s d0 > M0
z, H, M0 = 50, 2000, 60000
small = [p for p in PR if p < z]


def sqfree_smooth(limit):
    out = []

    def rec(i, prod, fs):
        out.append((prod, fs))
        for j in range(i, len(small)):
            if prod * small[j] > limit:
                break
            rec(j + 1, prod * small[j], fs + [small[j]])
    rec(0, 1, [])
    return out


D0 = sqfree_smooth(4 * 10**6)
rs_pairs = [(r, s) for r in (1, 53, 59 * 61, 101 * 13, 1009, 1999) for s in (1, 7, 29) if r < H and s < M0 // H]
n_cases, n_exist, n_unique, n_range, n_neg_multi, n_neg2 = 0, 0, 0, 0, 0, 0
for (r, s) in rs_pairs:
    for (d0, fs) in D0:
        if r * s * d0 <= M0:
            continue
        n_cases += 1
        # all factorisations d0 = h d (h > 1) with r h / P-(h) < H <= r h and P+(d) < P-(h)
        sols, sols_noord = [], []
        k = len(fs)
        for mask in range(1, 1 << k):
            hs = [fs[i] for i in range(k) if mask >> i & 1]
            ds = [fs[i] for i in range(k) if not mask >> i & 1]
            h = 1
            for p in hs:
                h *= p
            Pm = min(hs)
            cond_cross = (r * h) < H * Pm and H <= r * h
            if cond_cross:
                sols_noord.append(h)
                if all(p < Pm for p in ds):
                    sols.append(h)
        if len(sols) >= 1:
            n_exist += 1
        if len(sols) == 1:
            n_unique += 1
            h = sols[0]
            if H <= r * h < H * z:
                n_range += 1
        if len(sols_noord) > 1:
            n_neg_multi += 1
        # greedy construction of [8]: order primes decreasingly, stop at first rh >= H
        h, hs = 1, []
        for p in sorted(fs, reverse=True):
            h *= p
            hs.append(p)
            if r * h >= H:
                break
        if not (len(sols) == 1 and sols[0] == h):
            n_neg2 += 1
check(f"A.8: for every (r,s,d0) with rsd0 > M0, a factorisation exists (r d0 > H since s < M0/H)",
      n_exist == n_cases, f"{n_exist}/{n_cases}")
check("A.8: the factorisation d0 = h d is unique", n_unique == n_cases, f"{n_unique}/{n_cases}")
check("A.8: it is the greedy one (largest primes first, stop at first rh >= H)", n_neg2 == 0)
check("A.8: H <= rh < H z (= x^a .. x^b)", n_range == n_cases)
neg("A.8 uniqueness WITHOUT the condition P+(d) < P-(h)", n_neg_multi == 0, f"{n_neg_multi} cases with >1")
check("A.8: model is non-trivial (cases >= 10000)", n_cases >= 10000, f"{n_cases} cases, {len(rs_pairs)} (r,s) pairs")

# ---------------------------------------------------------------------------------------------------------
print("[D] [19] Lemma 19 partitions with footnote 3's corrected region (6)")


def rnd(lo, hi):
    return lo + (hi - lo) * F(rng.randint(0, 10**6), 10**6)


def reg(k, al):
    """[19] Lemma 19 regions; al is dict index -> exponent.  (6) per [8] footnote 3."""
    A = al
    if k == 2:
        return xi <= A[1] < a
    if k == 3:
        return xi <= A[2] < A[1] < a and A[1] + A[2] < a
    if k == 4:
        return xi <= A[2] < A[1] < a and A[1] + A[2] > b and A[2] < zeta
    if k == 5:
        return xi <= A[3] < A[2] < A[1] < a and A[1] + A[2] < a and A[3] < zeta
    if k == 6:
        return xi <= A[3] < A[2] < a and A[3] + A[4] < a and A[2] < zeta and A[4] >= A[3]
    return True


PART = {2: ({1}, set()), 3: ({1}, {2}), 4: ({1}, {2}), 5: ({1, 2}, {3}), 6: ({3, 4}, {2})}
for k, (I, J) in PART.items():
    idx = sorted(I | J | ({1, 2, 3} if k == 5 else set()))
    n_in, n_ok = 0, 0
    box = {2: {1: (xi, a)}, 3: {1: (xi, a - xi), 2: (xi, a - xi)}, 4: {1: (xi, a), 2: (xi, zeta)},
           5: {1: (xi, a - xi), 2: (xi, a - xi), 3: (xi, a - xi)},
           6: {2: (xi, zeta), 3: (xi, a - xi), 4: (xi, a - xi)}}[k]
    for _ in range(20000):
        al = {i: rnd(*box.get(i, (xi, a))) for i in range(1, 5)}
        if not reg(k, al):
            continue
        n_in += 1
        if sum(al[i] for i in I) < a and sum(al[i] for i in J) < zeta:
            n_ok += 1
    check(f"L19({k}): I={sorted(I)} sum < a, J={sorted(J)} sum < zeta on the region", n_in > 200 and n_ok == n_in,
          f"{n_ok}/{n_in}")
# printed (6) region is empty (a4 < a3 and a4 >= a3); corrected one is not
n6p = sum(1 for _ in range(5000) if (lambda A: xi <= A[4] < A[3] < A[2] < a and A[3] + A[4] < a and A[2] < zeta
                                       and A[4] >= A[3])({i: rnd(xi, a) for i in range(1, 5)}))
neg("L19(6) as printed in [19] is non-empty", n6p > 0)
bad6 = 0
for _ in range(20000):
    al = {1: rnd(xi, a), 2: rnd(xi, zeta), 3: rnd(xi, a - xi), 4: rnd(xi, a - xi)}
    if reg(6, al) and not (al[2] + al[3] < a and al[4] < zeta):
        bad6 += 1
neg("L19(6) with the other grouping I={2,3}, J={4} also works", bad6 == 0, f"{bad6} failures")

# ---------------------------------------------------------------------------------------------------------
print("[E] [19] Lemma 20, set B: every piece configuration of Gamma_0 is Type I, II or III ([8] A.9, tau)")


def classify(pieces, tau, t2lo=None, t2hi=None, use3=True):
    """pieces: list of exponents (sum 1).  pieces >= 1/10 are smooth ([19] B(2)).
    Type I : a smooth piece >= c - tau (Lemma 2.20 / swapped Type II / (2.18), see [B]).
    Type II: some sub-multiset sum in [a - tau, b + tau] (both sides SW by Lemma A.8 / B(3)).
    Type III: three smooth pieces in [0.19 - tau, 0.405 + tau] with pairwise sums >= 0.595 - tau."""
    lo = a - tau if t2lo is None else t2lo
    hi = b + tau if t2hi is None else t2hi
    if any(p >= F(1, 10) and p >= c - tau for p in pieces):
        return "I"
    n = len(pieces)
    for m in range(1, 1 << n):
        s = sum(pieces[i] for i in range(n) if m >> i & 1)
        if lo <= s <= hi:
            return "II"
    if use3:
        sm = [p for p in pieces if p >= F(1, 10) and F(19, 100) - tau <= p <= F(405, 1000) + tau]
        for t in itertools.combinations(sm, 3):
            if all(t[i] + t[j] >= F(595, 1000) - tau for i in range(3) for j in range(i + 1, 3)):
                return "III"
    return None


def gamma0_point():
    """(alpha1, alpha2, alpha3) in Gamma_0: xi<=a2<a1<a, a1+a2>b, a3>=a2>=zeta, sum 1."""
    while True:
        a1 = rnd(zeta, a)
        a2 = rnd(zeta, a)
        a3 = 1 - a1 - a2
        if xi <= a2 < a1 < a and a1 + a2 > b and a3 >= a2 >= zeta:
            return [a1, a2, a3]


def split(al):
    k = rng.choice([1, 1, 2, 2, 3, 4])
    if k == 1:
        return [al]
    cuts = sorted(rnd(F(0), al) for _ in range(k - 1))
    pts = [F(0)] + cuts + [al]
    return [pts[i + 1] - pts[i] for i in range(k) if pts[i + 1] > pts[i]]


n_e, n_bad, types = 0, 0, {"I": 0, "II": 0, "III": 0}
for _ in range(4000):
    al = gamma0_point()
    pieces = [p for x_ in al for p in split(x_)]
    t = classify(pieces, TAU)
    n_e += 1
    if t is None:
        n_bad += 1
    else:
        types[t] += 1
# deterministic extreme points
extremes = [[F(1, 3)] * 3, [a - F(1, 10**6), b - a + F(2, 10**6), 1 - b - F(1, 10**6)],
            [F(3, 10), F(3, 10), F(4, 10)], [zeta + F(1, 10**5), zeta + F(1, 10**5)]]
extremes[3].append(1 - sum(extremes[3]))
ext_ok = 0
for al in extremes:
    if classify(al, TAU) is not None:
        ext_ok += 1
check("L20/B: 4000 random Gamma_0 configurations split into 1-4 pieces per prime are all Type I/II/III",
      n_bad == 0, f"types {types}")
check("L20/B: deterministic configurations (1/3,1/3,1/3 etc.) classified", ext_ok == len(extremes))
neg("L20/B without Type III (all three primes 1/3)", classify([F(1, 3)] * 3, TAU, use3=False) is not None)
# shrink the Type II window by 0.02 on each side: a bad configuration must appear
nb2 = 0
for _ in range(4000):
    al = gamma0_point()
    pieces = [p for x_ in al for p in split(x_)]
    if classify(pieces, TAU, t2lo=a + F(2, 100), t2hi=b - F(2, 100)) is None:
        nb2 += 1
neg("L20/B with Type II window shrunk to [a+0.02, b-0.02] still covers all", nb2 == 0, f"{nb2} uncovered")

# ---------------------------------------------------------------------------------------------------------
print("[F] Lemma 22 / A.9: b2 versus U3 (= [19]'s Upsilon_3), the p3 = p4 diagonal")


def b2_prop2(A):     # [8] (2.21) = [19] Prop 2 form; A indexed 2..6
    return (all(xi <= A[i] <= u for i in range(2, 7)) and A[2] > A[3] and A[4] > A[3] and A[2] + A[4] < a
            and A[2] + A[3] + A[5] > b and A[6] >= A[5])


def b2_l22(A):       # [19] Lemma 22 statement form
    return (all(xi <= A[i] <= u for i in range(2, 7)) and A[2] > A[3] and A[4] > A[3] and A[2] + A[4] < a
            and A[3] + A[4] + A[5] > b and A[6] >= A[5])


def U3(A):           # [19] Upsilon_3 (p. 39)
    return (xi <= A[3] < A[2] < a and A[3] + A[4] < a and A[2] < zeta and A[4] >= A[3] and xi <= A[5] <= A[6])


def central(A):
    ks = range(2, 7)
    for m in range(1, 6):
        for S in itertools.combinations(ks, m):
            if a <= sum(A[i] for i in S) <= b:
                return True
    return False


def five_point(total):
    while True:
        A = {i: rnd(xi, u + F(1, 100)) for i in (2, 3, 4, 5)}
        A[6] = total - sum(A.values())
        if A[6] >= xi:
            return A


n_pts, sym_ok, sub_ok, comp_ok, n_out, diag_found = 0, 0, 0, 0, 0, 0
for it in range(30000):
    tot = 1 + (F(rng.randint(0, 10**6), 10**9) if it % 2 else F(0))   # log_x n in [1, 1.001)
    A = five_point(tot)
    if it % 7 == 0:
        A[4] = A[3]
        A[6] = tot - A[2] - A[3] - A[4] - A[5]
        if A[6] < xi:
            continue
    n_pts += 1
    Asw = dict(A)
    Asw[2], Asw[4] = A[4], A[2]
    if b2_prop2(A) == b2_l22(Asw):
        sym_ok += 1
    if (not b2_l22(A)) or U3(A):
        sub_ok += 1
    if U3(A) and not b2_l22(A):
        n_out += 1
        if central(A) or A[3] == A[4]:
            comp_ok += 1
        if A[3] == A[4] and not central(A):
            diag_found += 1
    else:
        comp_ok += 1
check("b2 (Prop 2 form) under p2<->p4 = b2 ([19] Lemma 22 form) on all points", sym_ok == n_pts, f"{sym_ok}/{n_pts}")
check("b2 (Lemma 22 form) is a subfamily of U3", sub_ok == n_pts)
check("U3 minus b2 has a central indexed subset sum, except where alpha3 = alpha4", comp_ok == n_pts,
      f"{n_out} points of U3 \\ b2 tested")
neg("U3 minus b2 is central everywhere (the p3 = p4 diagonal is a genuine exception)", diag_found == 0,
    f"{diag_found} diagonal non-central points")
# no-central => every pair < a and every alpha_i < a - xi (fn 2), with total in [1, 1.001)
n_nc, ok_nc = 0, 0
for it in range(20000):
    A = five_point(1 + F(rng.randint(0, 10**6), 10**9))
    if central(A):
        continue
    n_nc += 1
    if all(A[i] + A[j] < a for i in range(2, 7) for j in range(i + 1, 7)) and all(A[i] < a - xi for i in range(2, 7)):
        ok_nc += 1
check("no central subset => all pair sums < a and all alpha_i < a - xi < u", n_nc > 100 and ok_nc == n_nc,
      f"{ok_nc}/{n_nc}")

# ---------------------------------------------------------------------------------------------------------
print("[G] footnote 2: reversal identity, [19]'s printed cutoff, complementary cutoff")
PRS = set(primes_upto(20000))
for Z in (7, 11, 13):
    bad_fn2 = 0
    for n1 in range(Z, Z ** 3):
        if not psi(n1, Z):
            continue
        fs = factor(n1)
        rhs = 1 - (1 if (len(fs) == 2 and Z <= fs[0] <= fs[1]) else 0)
        if rhs != (1 if n1 in PRS else 0):
            bad_fn2 += 1
    check(f"fn 2: P(n1) = psi(n1,Z) - 1[n1 = p5 p6, Z <= p5 <= p6] for Z <= n1 < Z^3 (Z = {Z})", bad_fn2 == 0)
# [19]'s printed Buchstab line: cutoff p5 < (X')^(1/2) where n1 in [X', 2X')  (X' = x/(p2 p3 p4))
Z = 11
bad19, bad19fix = 0, 0
for Xp in range(130, 600, 7):
    for n1 in range(Xp, 2 * Xp):
        if n1 >= Z ** 3:
            continue
        rhs_print = psi(n1, Z) - sum(psi(n1 // p, p) for p in PR if Z <= p and p * p < Xp and n1 % p == 0)
        rhs_fix = psi(n1, Z) - sum(psi(n1 // p, p) for p in PR if Z <= p and p * p < 2 * Xp and n1 % p == 0)
        truth = 1 if n1 in PRS else 0
        bad19 += rhs_print != truth
        bad19fix += rhs_fix != truth
neg("[19] p. 38 Buchstab with alpha5 < (1-a2-a3-a4)/2 (cutoff from x, n1 up to 2x/(p2p3p4)) is exact",
    bad19 == 0, f"{bad19} boundary failures")
check("same line with the cutoff (2x/(p2p3p4))^(1/2) of the line above is exact", bad19fix == 0)
# [audit S68] [19] (4.2): one Buchstab step 1_P(n) = psi(n,z) - sum_{z<=p<W, p|n} psi(n/p,p) on [x,2x];
# printed range alpha1 < 0.5 (W = x^(1/2)) versus psi(n,(3x)^(1/2)) (W = (3x)^(1/2)); x = 10^4, z = 6
X42, z42 = 10**4, 6
bad42p, bad42f = 0, 0
for n in range(X42, 2 * X42 + 1):
    tr = 1 if n in PRS else 0
    divs = [p for p in PR if z42 <= p and n % p == 0]
    bad42p += (psi(n, z42) - sum(psi(n // p, p) for p in divs if p * p < X42)) != tr
    bad42f += (psi(n, z42) - sum(psi(n // p, p) for p in divs if p * p < 3 * X42)) != tr
neg("[audit] [19] (4.2) Buchstab step with alpha1 < 0.5 is exact on [x,2x]", bad42p == 0,
    f"{bad42p} failures (n = p1 p2, x^(1/2) <= p1 <= p2)")
check("[audit] same step with p1 < (3x)^(1/2) is exact on [x,2x]", bad42f == 0)
# complementary cutoff: with sum = log_x n in [1, 1+e) (e = log_x 2), {a1+a2 > b} and {a3+a4 < a} differ
# only on {a3+a4 in [a, a+e)} (and the other difference is empty)
e = F(1, 50)
d1, d2 = 0, 0
for _ in range(20000):
    tot = 1 + e * F(rng.randint(0, 10**6 - 1), 10**6)
    A = {i: rnd(xi, a) for i in (2, 3, 4)}
    A[1] = tot - A[2] - A[3] - A[4]
    p1 = A[1] + A[2] > b
    p2 = A[3] + A[4] < a
    if p1 and not p2 and not (a <= A[3] + A[4] < a + e):
        d1 += 1
    if p2 and not p1:
        d2 += 1
check("fn 2: {a1+a2>b} minus {a3+a4<a} lies in a3+a4 in [a, a+log_x 2) (p3p4 in [x^a, 2x^a))", d1 == 0)
check("fn 2: {a3+a4<a} minus {a1+a2>b} is empty (n >= x)", d2 == 0)

# ---------------------------------------------------------------------------------------------------------
print("[H] A.9 power savings at Q = x^0.53")
Q = F(53, 100)
check("A.9 level 0.53 >= 0.5253", Q >= F(5253, 10000))
for k in (4, 5):
    Pmax = (1 - (k - 2) * xi) / 2
    check(f"D_(k={k},P): x/P <= x^(1-xi) and QP <= x^(0.53+(1-(k-2)xi)/2) both < x",
          1 - xi < 1 and Q + Pmax < 1, f"max exponent {fl(max(1 - xi, Q + Pmax))}")
check("D_(5,P) range for the p3 = p4 diagonal: p3 <= (x/(p2 p5 p6))^(1/2), so P <= x^((1-3xi)/2), and the range is non-empty",
      (1 - 3 * xi) / 2 > xi and 2 * ((1 - 3 * xi) / 2) + 3 * xi == 1, fl((1 - 3 * xi) / 2))
check("prime squares: (sqrt x + Q) L^O(1) is a power saving", F(1, 2) < 1 and Q < 1)
check("Lambda/log at scale N in [x^zeta, x^a]: x N^(-1/2) and Q N^(1/2) both a power saving",
      1 - zeta / 2 < 1 and Q + a / 2 < 1, f"{fl(1 - zeta / 2)}, {fl(Q + a / 2)}")
neg("D_(k,P) bound without the upper limit on P (P up to x^(1/2)) is a power saving at Q = x^0.53",
    Q + F(1, 2) < 1)
neg("Lambda/log replacement for N up to x^0.95 at Q = x^0.53", Q + F(95, 100) / 2 < 1)

# ---------------------------------------------------------------------------------------------------------
print()
print(f"{NCHECK[0]} checks, {len(FAILS)} failures, {NNEG[0]} negative controls")
if FAILS:
    print("FAILED:", FAILS)
print(f"runtime {time.time() - T0:.2f} s")
