#!/usr/bin/env python3
"""Checks for [8] p. 34: Lemma A.6 (a gcd average) and the paragraph applying it to [15] Sec. 7.3.

[8]  = OpenAI, "Improved short gaps between primes" (short_gaps.pdf, SHA-256 456f05e0...0b930), p. 34 (Claimed preprint).
[15] = D.H.J. Polymath, arXiv:1402.0811v3 (SHA-256 f4b4556f...b65c), Sec. 7.3, pp. 90-93; Lemma 1.4 (pp. 7-8).
Card: notes/oai186-lemmaA6-check.md.

Run: /usr/bin/python3 -I code/oai186_lemmaA6_check.py > code/oai186_lemmaA6_check.out
Standard library only, no network.

Exactness.  Every inequality between sums of square roots is decided in integers: sqrt(g) is enclosed as
lo(g)/SC <= sqrt(g) <= up(g)/SC with SC = 2^50, lo = isqrt(g SC^2), up = lo + (0 if g is a square else 1).
A claimed bound X <= Y is PASSED only if (upper bound of X) <= (lower bound of Y); a negative control
"X <= Y fails" is PASSED only if (lower bound of X) > (upper bound of Y).  Ties are never decided by rounding.
Only the printed "max ratio" figures are floats (illustrative, not used for any verdict).
"""
import math
import sys
import time
from math import gcd, isqrt

T0 = time.time()
RESULTS = []
SC = 1 << 50


def check(cid, ok, text, neg=False):
    RESULTS.append((cid, bool(ok), neg))
    tag = "PASS" if ok else "FAIL"
    if neg:
        tag += " (negative control: the wrong claim was refuted as intended)" if ok else " (negative control)"
    print(f"[{tag}] {cid}: {text}")
    sys.stdout.flush()


_lo, _up = {}, {}


def lo(g):
    if g not in _lo:
        _lo[g] = isqrt(g * SC * SC)
    return _lo[g]


def up(g):
    if g not in _up:
        r = lo(g)
        _up[g] = r if r * r == g * SC * SC else r + 1
    return _up[g]


def tau(n):
    n = abs(n)
    return sum((1 if k * k == n else 2) for k in range(1, isqrt(n) + 1) if n % k == 0)


def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def squarefree(n):
    return all(n % (p * p) for p in range(2, isqrt(n) + 1))


# ===================================================================== Part A: Lemma A.6
# Statement ([8] p. 34): D >= 1, c1, c2 >= 0 integers, (c1, D) = 1, I, J integer intervals of cardinalities
# L_I, L_J.  Then  sum_{m in I, n in J} (D, c1 m - c2 n)^{1/2} <= tau(D) (L_I L_J + L_J sqrt(D)).
# (D, 0) = D.

def lhs_bounds(D, c1, c2, a, LI, b, LJ):
    """literal double sum; returns (lower, upper) * SC"""
    l = u = 0
    for n in range(b, b + LJ):
        for m in range(a, a + LI):
            g = gcd(D, c1 * m - c2 * n)
            l += lo(g)
            u += up(g)
    return l, u


def rhs_bounds(D, LI, LJ, t=None):
    t = tau(D) if t is None else t
    return t * (LI * LJ * SC + LJ * lo(D)), t * (LI * LJ * SC + LJ * up(D))


# A1: literal brute force of the full statement (no reduction), small D, all residues of c1 (units), c2 (all,
# including negative and non-coprime), all starting points a, b mod D, all L_I <= D + 2, L_J in {1, 2, 3, D+1}.
cnt, bad, worst = 0, [], 0.0
for D in list(range(1, 13)) + [16, 18]:
    units = [c for c in range(0, max(D, 2)) if gcd(c, D) == 1]
    for c1 in units:
        for c2 in range(-D, D):
            for a in range(D):
                for b in range(D):
                    for LJ in sorted({1, 2, 3, D + 1}):
                        for LI in range(1, D + 3):
                            if D >= 16 and (LI not in (1, 2, D, D + 2) or LJ not in (1, D + 1) or a % 3 or b % 3):
                                continue
                            l, u = lhs_bounds(D, c1, c2, a, LI, b, LJ)
                            rl, ru = rhs_bounds(D, LI, LJ)
                            cnt += 1
                            if u > rl:
                                bad.append((D, c1, c2, a, LI, b, LJ))
                            worst = max(worst, l / ru)
check("A1", not bad, f"exact, literal double sum, {cnt} cases (D <= 12 and D in {{16, 18}} (non-squarefree D = 4, 8, 9, 12, 16, 18 "
      f"included); c1 a unit in [0, D); c2 in [-D, D) (includes c2 < 0, c2 = 0 and (c2, D) > 1); intervals starting at "
      f"every a, b mod D (a, b = 0 mod 3 for D >= 16); L_I <= D + 2; L_J in {{1, 2, 3, D+1}}): Lemma A.6 holds; "
      f"max LHS/RHS = {worst:.4f} (float)")

# A2: exhaustive in all parameters for D <= DMAX, via the reduction [P]:
#  (i) for (c1, D) = 1 and fixed n, (D, c1 m - c2 n) = (D, m - t) with t = c1^{-1} c2 n mod D, so the n-th row sum
#      is a window sum of f(m) = (D, m)^{1/2} of length L_I;  hence LHS <= L_J * W(L_I), W(L) := max_a sum_{a<=m<a+L} f(m).
#  (ii) W(L + D) = S_D + W(L) with S_D = sum_{m mod D} f(m).
# So "W(L) <= tau(D)(L + sqrt D) for 1 <= L <= D" and "S_D <= tau(D) D" give the lemma for every L_I, L_J, c1, c2, I, J
# (induction on L).  L_J = 1 shows that the window bound is also necessary.
DMAX = 500
fails, maxratio, arg, ncase, max0, arg0 = [], 0.0, None, 0, 0.0, None
W_store = {}
for D in range(1, DMAX + 1):
    t = tau(D)
    fu = [up(gcd(D, m)) for m in range(2 * D)]
    pre = [0]
    for v in fu:
        pre.append(pre[-1] + v)
    SDu = pre[D]
    if SDu > t * D * SC:
        fails.append((D, "period"))
    loD = lo(D)
    for L in range(1, D + 1):
        Wu = max(pre[a + L] - pre[a] for a in range(D))
        ncase += D
        if Wu > t * (L * SC + loD):
            fails.append((D, L))
        if D >= 2:
            r = Wu / (t * (L * SC + loD))
            if r > maxratio:
                maxratio, arg = r, (D, L)
            r0 = Wu / (L * SC + loD)
            if r0 > max0:
                max0, arg0 = r0, (D, L)
    if D in (6, 30, 210, 5, 12):
        W_store[D] = pre
check("A2", not fails, f"exact, exhaustive for every D <= {DMAX} (all c1 with (c1,D) = 1, all c2 in Z, all intervals I, J, "
      f"all L_I, L_J, via the reduction in the script, [P]): {ncase} windows (L <= D, every start mod D) and the period "
      f"bound S_D <= tau(D) D; over 2 <= D <= {DMAX}: max W(L)/(tau(D)(L + sqrt D)) = {maxratio:.4f} at (D, L) = {arg}, "
      f"max W(L)/(L + sqrt D) = {max0:.4f} at (D, L) = {arg0} (floats, illustrative)")

# A3: the counting step of [8]'s proof: for k | D, (c1, k) = 1, every n, #{m in I : c1 m = c2 n (mod k)} <= L_I/k + 1,
# and (D, x)^{1/2} <= sum_{k | (D, x)} sqrt(k).  Exhaustive small range, exact integers.
ok3, n3 = True, 0
for D in range(1, 61):
    ks = divisors(D)
    for c1 in [c for c in range(D) if gcd(c, D) == 1][:6] or [0]:
        for c2 in range(D):
            for n in range(3):
                for a in range(0, D, max(1, D // 7)):
                    for LI in (1, 2, 3, 5, 8, D - 1, D, D + 1, 2 * D + 3):
                        if LI < 1:
                            continue
                        for k in ks:
                            c = sum(1 for m in range(a, a + LI) if (c1 * m - c2 * n) % k == 0)
                            n3 += 1
                            if k * c > LI + k:
                                ok3 = False
for x in range(-200, 201):
    for D in range(1, 61):
        g = gcd(D, x)
        if lo(g) > sum(up(k) for k in divisors(g)):
            ok3 = False
check("A3", ok3, f"exact: the proof's count #{{m in I: c1 m = c2 n (k)}} <= L_I/k + 1 ({n3} cases, k | D <= 60) and "
      f"(D,x)^1/2 <= sum_{{k|(D,x)}} sqrt k (|x| <= 200, D <= 60); with sum_{{k|D}} sqrt k (L_I/k + 1) <= tau(D)(L_I + sqrt D) termwise [P]")

# ---- Negative controls for Part A (each searches the data for a certified counterexample)
# A1N: drop (c1, D) = 1 (keep (c1, c2, D) = 1).
found = None
for D in range(2, 40):
    for c1 in range(D):
        if gcd(c1, D) == 1:
            continue
        for c2 in range(D):
            if gcd(gcd(c1, c2), D) != 1:
                continue
            for LI in (10, 30, 60):
                l, u = lhs_bounds(D, c1, c2, 0, LI, 0, 1)
                rl, ru = rhs_bounds(D, LI, 1)
                if l > ru:
                    found = (D, c1, c2, LI, l / SC, ru / SC)
                    break
            if found:
                break
        if found:
            break
    if found:
        break
check("A1N", found is not None, "without (c1, D) = 1 (even with (c1, c2, D) = 1) the bound FAILS: "
      + (f"D = {found[0]}, c1 = {found[1]}, c2 = {found[2]}, I = [0, {found[3]}), J = {{0}}: LHS = {found[4]:.3f} > "
         f"RHS = {found[5]:.3f}" if found else "no counterexample found"), neg=True)

# A2N: drop the factor tau(D).
found = None
for D in range(2, 61):
    pre_f = [lo(gcd(D, m)) for m in range(2 * D)]
    for L in range(1, D + 1):
        Wl = max(sum(pre_f[a:a + L]) for a in range(D))
        if Wl > L * SC + up(D):
            found = (D, L, Wl / SC, L + math.sqrt(D))
            break
    if found:
        break
check("A2N", found is not None, "without tau(D) the bound FAILS: "
      + (f"D = {found[0]}, c1 = c2 = 1, L_I = {found[1]}, L_J = 1 (best start): LHS = {found[2]:.3f} > L_I + sqrt D = "
         f"{found[3]:.3f}" if found else "no counterexample found"), neg=True)

# A3N: drop the L_J sqrt(D) term.
found = None
for D in range(2, 100):
    l, u = lhs_bounds(D, 1, 1, 0, 1, 0, 1)
    if l > tau(D) * SC:
        found = (D, l / SC, tau(D))
        break
check("A3N", found is not None, "without the L_J sqrt(D) term the bound FAILS: "
      + (f"D = {found[0]}, I = J = {{0}}: LHS = {found[1]:.3f} > tau(D) L_I L_J = {found[2]}" if found else "none"), neg=True)

# A4N: the proof's count with L_I/k in place of L_I/k + 1 fails.
found = None
for D in range(2, 30):
    for k in divisors(D):
        for LI in range(1, 2 * k):
            c = sum(1 for m in range(0, LI) if m % k == 0)
            if k * c > LI:
                found = (D, k, LI, c)
                break
        if found:
            break
    if found:
        break
check("A4N", found is not None, "the count without '+1' FAILS: "
      + (f"k = {found[1]}, I = [0, {found[2]}): {found[3]} solution(s) > L_I/k" if found else "none"), neg=True)

# ===================================================================== Part B: the application paragraph
# [15] p. 90: Kl3(a l b1b2b3 / (b^3 m_i); r_i s), so a_i = A * inv(m_i) mod r_i s with A = a b1 b2 b3 inv(b)^3 a unit
# mod r1 r2 s ([15] p. 91), (m_i, b r_i s) = 1 ([15] p. 90), r_i, s squarefree (S_I, Def. 2.2, p. 8; s | d with d in D_I, a subset of S_I), (r_i, s) = 1.
# [8]: d = (r1, r2), u_i = r_i/d, Delta = m1 u1^3 - m2 u2^3, T = m1 r1^3 - m2 r2^3 = d^3 Delta,
#      G^2 := (a2 u1^3 - a1 u2^3, d)(a2 r1^3 - a1 r2^3, s)  (Lemma A.5)  should equal (d, Delta)(s, T).
sqf = [n for n in range(1, 31) if squarefree(n)]
nB1, okB1, diff15, inst = 0, True, 0, None
for s in sqf:
    for r1 in sqf:
        if gcd(s, r1) != 1:
            continue
        for r2 in sqf:
            if gcd(s, r2) != 1:
                continue
            d = gcd(r1, r2)
            u1, u2 = r1 // d, r2 // d
            mod = r1 * r2 * s
            Alist = [A for A in (1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37) if gcd(A, mod) == 1][:3]
            for A in Alist:
                for m1 in range(1, 25):
                    if gcd(m1, r1 * s) != 1:
                        continue
                    a1 = A * pow(m1, -1, r1 * s) % (r1 * s)
                    for m2 in range(1, 25):
                        if gcd(m2, r2 * s) != 1:
                            continue
                        a2 = A * pow(m2, -1, r2 * s) % (r2 * s)
                        G2 = gcd(a2 * u1 ** 3 - a1 * u2 ** 3, d) * gcd(a2 * r1 ** 3 - a1 * r2 ** 3, s)
                        Delta = m1 * u1 ** 3 - m2 * u2 ** 3
                        T = m1 * r1 ** 3 - m2 * r2 ** 3
                        nB1 += 1
                        if T != d ** 3 * Delta or G2 != gcd(d, Delta) * gcd(s, T):
                            okB1 = False
                        if T != 0 and gcd(d, Delta) > gcd(gcd(r1, r2), m1 - m2):
                            diff15 += 1
                            if inst is None:
                                inst = (s, r1, r2, m1, m2, gcd(d, Delta), gcd(gcd(r1, r2), m1 - m2))
check("B1", okB1, f"exact, {nB1} cases (squarefree s, r1, r2 <= 30, (s, r1 r2) = 1, A unit, m_i <= 24 coprime to r_i s): "
      f"T = d^3 Delta and, with a_i = A m_i^-1, G^2 = (d, Delta)(s, T) ('cancelling A m1^-1 m2^-1')")
check("B1b", diff15 > 0 and inst is not None, f"info (not a control): off the diagonal (T != 0), [8]'s (d, Delta) EXCEEDS "
      f"[15]'s printed factor (r1, r2, m1 - m2) in {diff15} of these cases, e.g. (s, r1, r2, m1, m2) = {inst[:5]}: "
      f"(d, Delta) = {inst[5]}, (r1, r2, m1 - m2) = {inst[6]}: the printed [15] factor is the smaller one there, so the "
      f"replacement is a real change (that [15]'s printed bound then actually fails is the Lemma 6.25 counterexample, "
      f"hyper-Kloosterman card D6; not re-checked here)")

# B1N: the cancellation needs A to be a unit; with p | (A, d) the identity fails.
found = None
for r1, r2 in ((10, 15), (6, 21), (14, 35), (5, 5)):
    d = gcd(r1, r2)
    u1, u2 = r1 // d, r2 // d
    A = d
    for m1 in range(1, 20):
        for m2 in range(1, 20):
            if gcd(m1, r1) != 1 or gcd(m2, r2) != 1:
                continue
            a1 = A * pow(m1, -1, r1) % r1
            a2 = A * pow(m2, -1, r2) % r2
            Delta = m1 * u1 ** 3 - m2 * u2 ** 3
            if gcd(a2 * u1 ** 3 - a1 * u2 ** 3, d) != gcd(d, Delta):
                found = (r1, r2, A, m1, m2)
                break
        if found:
            break
    if found:
        break
check("B1N", found is not None, "with A not a unit mod d the identity (a2u1^3 - a1u2^3, d) = (d, Delta) FAILS: "
      + (f"(r1, r2, A, m1, m2) = {found}" if found else "none"), neg=True)

# B2: off the diagonal, sum_{1<=s<=K} (T, s)^{1/2} <= K tau(|T|)  ([8]; cf. [15] Lemma 1.4, which has (k,q) <= ...).
okB2, nB2 = True, 0
for T in range(1, 2001):
    t = tau(T)
    acc = 0
    for K in range(1, 301):
        acc += up(gcd(T, K))
        nB2 += 1
        if acc > K * t * SC:
            okB2 = False
check("B2", okB2, f"exact, all 1 <= |T| <= 2000 and 1 <= K <= 300 ({nB2} cases): sum_{{s<=K}} (T, s)^1/2 <= K tau(|T|) "
      f"(the sum depends on |T| only)")
found = None
for T in range(1, 100):
    for K in range(1, 50):
        if sum(lo(gcd(T, s)) for s in range(1, K + 1)) > K * SC:
            found = (T, K)
            break
    if found:
        break
check("B2N", found is not None, "without tau(|T|) (i.e. sum_{s<=K} (T,s)^1/2 <= K) it FAILS: "
      + (f"T = {found[0]}, K = {found[1]}" if found else "none"), neg=True)

# B3: the displayed application: sum_{m1, m2 in [M, 2M]} (d, m1 u1^3 - m2 u2^3)^{1/2} <= tau(d)((M+1)^2 + (M+1) sqrt d),
# for squarefree d, squarefree u_i coprime to d and to each other (r_i = d u_i squarefree).
Ms = (1, 2, 3, 4, 6, 9, 13, 20, 30)
okB3, nB3, worst3, arg3 = True, 0, 0.0, None
dl = [d for d in range(1, 106) if squarefree(d)]
ul = [u for u in range(1, 16) if squarefree(u)]
for d in dl:
    t = tau(d)
    tab_u = [up(gcd(d, x)) for x in range(d)]
    tab_l = [lo(gcd(d, x)) for x in range(d)]
    for u1 in ul:
        if gcd(u1, d) != 1:
            continue
        c1 = u1 ** 3 % d
        for u2 in ul:
            if gcd(u2, d) != 1 or gcd(u1, u2) != 1:
                continue
            c2 = u2 ** 3 % d
            for M in Ms:
                rows = [[(c1 * m1 - c2 * m2) % d for m1 in range(M, 2 * M + 1)] for m2 in range(M, 2 * M + 1)]
                U = sum(tab_u[x] for row in rows for x in row)
                L = M + 1
                nB3 += 1
                if U > t * (L * L * SC + L * lo(d)):
                    okB3 = False
                Lw = sum(tab_l[x] for row in rows for x in row)
                r = Lw / SC / (t * (M * M + M * math.sqrt(d))) if d > 1 else 0.0
                if r > worst3:
                    worst3, arg3 = r, (d, u1, u2, M)
check("B3", okB3, f"exact, {nB3} cases (squarefree d <= 105, squarefree u_i <= 15 with (u_i, d) = (u1, u2) = 1, "
      f"M in {Ms}, m_i in [M, 2M]): the displayed sum <= tau(d)((M+1)^2 + (M+1) sqrt d), i.e. Lemma A.6 with "
      f"c_i = u_i^3; over d > 1, max LHS/(tau(d)(M^2 + M sqrt d)) = {worst3:.3f} at (d, u1, u2, M) = {arg3} (float)")

# B3N: with c_i = u_i^3 non-units mod d (u1 = u2 = d = p) the bound FAILS. This instance is not of the form
# d = (r1, r2) (it has (u1, u2) = p); it only shows that Lemma A.6's hypothesis (c1, D) = 1 is needed.
found = None
for p in (5, 7, 11, 13):
    for M in (10, 20, 40, 80):
        L = M + 1
        l = sum(lo(gcd(p, m1 * p ** 3 - m2 * p ** 3)) for m1 in range(M, 2 * M + 1) for m2 in range(M, 2 * M + 1))
        if l > tau(p) * (L * L * SC + L * up(p)):
            found = (p, M, l / SC, tau(p) * (L * L + L * math.sqrt(p)))
            break
    if found:
        break
check("B3N", found is not None, "with u1 = u2 = d = p (so (u_i, d) > 1) the bound FAILS: "
      + (f"p = {found[0]}, M = {found[1]}: LHS = {found[2]:.1f} > {found[3]:.1f}" if found else "none"), neg=True)

# B4: [15]'s own m-sum (p. 93), sum (r1, r2, m1 - m2)^{1/2} << M^2 + M (r1, r2)^{1/2}, is Lemma A.6 with c1 = c2 = 1;
# checked here with the explicit constant tau(r).
okB4, nB4 = True, 0
for r in range(1, 106):
    t = tau(r)
    for M in Ms:
        L = M + 1
        U = sum(up(gcd(r, m1 - m2)) for m1 in range(M, 2 * M + 1) for m2 in range(M, 2 * M + 1))
        nB4 += 1
        if U > t * (L * L * SC + L * lo(r)):
            okB4 = False
check("B4", okB4, f"exact, {nB4} cases (r <= 105, M in {Ms}): [15] p. 93's m-sum with constant tau(r): same shape "
      f"M^2 + M r^1/2 as [8]'s replacement, so the rest of [15]'s proof of Lemma 7.4 is unchanged up to x^o(1)")

# ------------------------------------------------------------ summary
n = len(RESULTS)
fails = sum(1 for r in RESULTS if not r[1])
negs = sum(1 for r in RESULTS if r[2])
print(f"\nSUMMARY: {n} checks, {fails} failures, {negs} negative controls (all data-sensitive: each searches computed "
      f"sums for a certified counterexample), runtime {time.time() - T0:.1f} s")
