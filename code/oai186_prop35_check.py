#!/usr/bin/env python3
"""Rung 186: exact checks for the rest of [8] Prop 3.5's proof (pp. 16-17), Prop 2.14 (p. 9), Prop 2.23 / (2.27)
(pp. 12-13), Lemma 3.9 (p. 21) and the CRT structure of Prop 3.10 (pp. 21-22) of
OpenAI, "Improved short gaps between primes" (30 Aug 2026), SHA-256 456f05e0...0b930.
Report: notes/oai186-prop35-check.md.  Run: python3.13 -I code/oai186_prop35_check.py

Everything is exact (fractions.Fraction / int).  Toy models are finite stand-ins: they check finite identities and
inequalities used verbatim in the proofs, not the asymptotics.

[A] Toy model of the mixed sieve sum (3.12): k = 4, H = (0,2,6,8), detected coordinate i = 0, W = 6, b0 = 5,
    coefficient primes {5,7,11,13} (the "primes <= R^zeta, not dividing W"), random signed arrays y, z.
    A1  expansion: sum_n c(n+h_i) B_y(n) B_z(n) = sum*_{d,e} lam_d(y) lam_e(z) sum_{m = a_q (q)} c(m), exactly,
        with c = prime indicator; non-coprime [d_j,e_j] give empty congruence systems.
    A2  every compatible class a_q mod q = W[D,E] is primitive and lies in the image of A_i.
    A3  per q: #{(d,e)} = (3(k-1))^t, #{classes} = (k-1)^t = m(q).
    A4  mean + discrepancy: the main part equals (sum c / phi(W)) * M(y,z) exactly (phi(q) = phi(W) prod phi([d_j,e_j])).
    A5  M(y,z) (asterisk sum) = local-factor formula; local weights = the paper's moments E_{p,i} (average over
        a != -h_i mod p) of U_{p,j}; telescoping bound |M - main| <= B^-2m |y||z| sum_p S1(p) prod_{q!=p} Smax(q).
    A6  k = 40 closed forms: p^2 S1(p) and p^2 (Smax(p) - 1 - (k-1)/(p-1)) bounded (O_k(p^-2) claims).
[B] Prop 2.14 (2.9) on the toy modulus M = 30030 with A = A_i, arbitrary f and weights; Cauchy-Schwarz of Prop 2.11.
[C] Loss factor [3(k-1)^2]^t for k = 40 as a fixed divisor power.
[D] Prop 2.23 (2.27): all down-sets E of rank pairs; brute-force counts of b1, b2 assignments; 12/5 sharp;
    random exact configurations (log-sizes in units 1e-5) with all defining inequalities of (2.20)-(2.21).
[E] Lemma 3.9 Selberg identities (W = 6, Z = 200); L_Z(t) = 1 on rough t; L_Z(t/pq) = L_Z(t) for p, q > Z.
Negative controls are labelled NEG and must FAIL the property they test (they count as passes when they fail).
"""
from fractions import Fraction as Fr
from itertools import product, permutations, combinations
from math import gcd, prod, log2
import random
import time

T0 = time.time()
CHECKS = []


def check(name, ok, info=""):
    CHECKS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))


def neg(name, prop_holds, info=""):
    """Negative control: passes iff the tested property FAILS."""
    check("NEG " + name, not prop_holds, info)


def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def mobius(n):
    m, p, s = n, 2, 1
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            s = -s
        p += 1
    return -s if m > 1 else s


def lcm(a, b):
    return a // gcd(a, b) * b


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = bytearray(len(s[p * p::p]))
    return s


SIEVE = primes_upto(200000)

# ----------------------------------------------------------------------------------------------------------------
print("=== [A] toy model of Prop 3.5 (k=4, H=(0,2,6,8), i=0, W=6, b0=5, primes {5,7,11,13}) ===")
H = (0, 2, 6, 8)
k = len(H)
I_DET = 0
JC = [j for j in range(k) if j != I_DET]       # retained coordinates
m_dim = k - 1
W, B0 = 6, 5
PR = [5, 7, 11, 13]
BR = Fr(7, 3)                                  # arbitrary normalisation constant B_R
rng = random.Random(186035)

assert all(gcd(B0 + h, W) == 1 for h in H)
assert all((H[a] - H[b]) % p != 0 for p in PR for a in range(k) for b in range(k) if a != b)


def tuples_over(primes):
    """all m_dim-tuples with squarefree product built from `primes` (each prime in <= 1 coordinate)."""
    out = []
    for assign in product(range(m_dim + 1), repeat=len(primes)):
        t = [1] * m_dim
        for p, c in zip(primes, assign):
            if c:
                t[c - 1] *= p
        out.append(tuple(t))
    return out


RT = tuples_over(PR)                           # R_{k-1} in the toy (256 tuples)


def rand_array():
    return {r: Fr(rng.randint(-60, 60), 60) for r in RT}


Y, Z = rand_array(), rand_array()
YN = max(abs(v) for v in Y.values())
ZN = max(abs(v) for v in Z.values())
PHI = {r: prod(phi(x) for x in r) for r in RT}


def lam(arr):
    out = {}
    for d in RT:
        s = Fr(0)
        for r in RT:
            if all(rj % dj == 0 for rj, dj in zip(r, d)):
                s += arr[r] / PHI[r]
        out[d] = s * prod(mobius(x) * x for x in d) / BR ** m_dim
    return out


LY, LZ = lam(Y), lam(Z)


def compat(d, e):
    ls = [lcm(a, b) for a, b in zip(d, e)]
    return all(gcd(ls[a], ls[b]) == 1 for a in range(m_dim) for b in range(a + 1, m_dim)), ls


def crt(res):
    """res: list of (a, q) pairwise coprime; returns (a mod Q, Q)."""
    a, Q = 0, 1
    for b, q in res:
        # solve x = a (Q), x = b (q)
        t = ((b - a) * pow(Q, -1, q)) % q
        a, Q = a + Q * t, Q * q
    return a % Q, Q


def cls(d, e):
    _, ls = compat(d, e)
    res = [(B0 + H[I_DET], W)] + [((H[I_DET] - H[j]) % l, l) for j, l in zip(JC, ls) if l > 1]
    return crt(res)


# A1: exact expansion of the sieve sum.
N0, N1 = 100000, 130000
c = lambda mm: 1 if (N0 <= mm < N1 and SIEVE[mm]) else 0
PP = prod(PR)


def Bsum(lam_, n):
    g = tuple(gcd(n + H[j], PP) for j in JC)
    return g


cacheB = {}


def Bval(which, g):
    key = (which, g)
    if key not in cacheB:
        lam_ = LY if which == 'y' else LZ
        cacheB[key] = sum((v for d, v in lam_.items() if all(gj % dj == 0 for gj, dj in zip(g, d))), Fr(0))
    return cacheB[key]


LHS = Fr(0)
LHS_all = Fr(0)
for n in range(N0, N1):
    if n % W != B0:
        continue
    g = Bsum(None, n)
    bb = Bval('y', g) * Bval('z', g)
    LHS += c(n + H[I_DET]) * bb
    LHS_all += bb

primes_in = [mm for mm in range(N0, N1) if SIEVE[mm]]
ints_in = list(range(N0, N1))
SC = len(primes_in)
cnt_cache = {}


def S_class(a, q, seq):
    key = (a, q, id(seq))
    if key not in cnt_cache:
        cnt_cache[key] = sum(1 for mm in seq if mm % q == a)
    return cnt_cache[key]


RHS = Fr(0)
MAIN = Fr(0)
DISC = Fr(0)
noncompat_nonempty = 0
pairs_by_q = {}
classes_by_q = {}
prim_ok = True
image_ok = True
M_star = Fr(0)
M_all = Fr(0)
RHS_all_wrong = Fr(0)
for d in RT:
    for e in RT:
        ok, ls = compat(d, e)
        w = LY[d] * LZ[e]
        M_all += w / prod(phi(l) for l in ls)
        if not ok:
            # the congruence system n = -h_j mod [d_j,e_j] has no solution: some prime p in two coordinates
            for a_ in range(m_dim):
                for b_ in range(a_ + 1, m_dim):
                    g_ = gcd(ls[a_], ls[b_])
                    if g_ > 1 and (H[JC[a_]] - H[JC[b_]]) % g_ == 0:
                        noncompat_nonempty += 1
            continue
        a, q = cls(d, e)
        Q = q // W
        pairs_by_q[q] = pairs_by_q.get(q, 0) + 1
        classes_by_q.setdefault(q, set()).add(a)
        prim_ok &= gcd(a, q) == 1
        image_ok &= (a % W == (B0 + H[I_DET]) % W) and all(
            (a % p) in {(H[I_DET] - H[j]) % p for j in JC} for p in PR if Q % p == 0)
        Sq = S_class(a, q, primes_in)
        RHS += w * Sq
        mean = Fr(SC, phi(q))                    # primes in range are coprime to q
        MAIN += w * mean
        DISC += w * (Sq - mean)
        M_star += w / prod(phi(l) for l in ls)
        # wrong version for the NEG control: c = all integers but mean taken as (sum_m c)/phi(q)
        RHS_all_wrong += w * (Fr(len(ints_in), phi(q)) + (S_class(a, q, ints_in)
                              - Fr(sum(1 for mm in ints_in if gcd(mm, q) == 1), phi(q))))

check("A1 exact expansion: sum_n c(n) B_y B_z = sum* lam lam #{m = a_q (q)}", LHS == RHS,
      f"LHS = {float(LHS):.6e}")
check("A1 incompatible pairs (non-coprime [d_j,e_j]) have empty congruence systems", noncompat_nonempty == 0)
check("A2 every compatible class is primitive mod q = W[D,E]", prim_ok)
check("A2 every compatible class lies in the image of A_i (a = b0+h_i mod W, a mod p in {h_i-h_j})", image_ok)


def omega(n):
    return sum(1 for p in PR if n % p == 0)


ok3 = all(pairs_by_q[q] == (3 * (k - 1)) ** omega(q // W) for q in pairs_by_q)
ok3b = all(len(classes_by_q[q]) == (k - 1) ** omega(q // W) for q in classes_by_q)
check("A3 #(d,e) per modulus q = (3(k-1))^t, t = omega(q/W)  [all 16 moduli]", ok3 and len(pairs_by_q) == 16)
check("A3 #compatible classes per q = (k-1)^t = m(q)  (Prop 2.14 factor)", ok3b)
neg("A3 'at most (k-1)^t pairs per modulus' (forgetting the 3 membership patterns)",
    all(pairs_by_q[q] <= (k - 1) ** omega(q // W) for q in pairs_by_q))
check("A4 main part: sum* lam lam (sum c)/phi(q) == (sum c/phi(W)) M(y,z)", MAIN == Fr(SC, phi(W)) * M_star)
check("A4 decomposition LHS = main + sum* lam lam Delta(c; a_q mod q)", LHS == MAIN + DISC)
neg("A4 'common mean' with c = all integers (support not coprime to the moduli)", LHS_all == RHS_all_wrong)
neg("A1 dropping the asterisk changes M (pairs sharing a prime across coordinates)", M_all == M_star)

# A5: local factor formula and moments.
FSG = {}


def local_factor(p, jr, js):
    """jr, js: coordinate index (0..m-1) holding p in r resp. s, or None."""
    if jr is None and js is None:
        return Fr(1)
    if js is None or jr is None:
        return Fr(-1, p - 1)
    if jr == js:
        return Fr(p * p - p - 1, p - 1)
    return Fr(-(p + 1), p - 1)


def where(p, t):
    for j, x in enumerate(t):
        if x % p == 0:
            return j
    return None


M_loc = Fr(0)
MAIN_D = Fr(0)
TEL = Fr(0)
for r in RT:
    for s in RT:
        f = prod((local_factor(p, where(p, r), where(p, s)) for p in PR), start=Fr(1))
        M_loc += Y[r] * Z[s] * f / (PHI[r] * PHI[s])
    MAIN_D += Y[r] * Z[r] / PHI[r]
M_loc /= BR ** (2 * m_dim)
MAIN_D /= BR ** (2 * m_dim)
check("A5 M(y,z) (asterisk sum of lam lam / prod phi([d_j,e_j])) == local-factor formula", M_loc == M_star)


def weights(p, kk):
    """local weights w_c (including 1/phi(p) per occurrence) and independent model v_c, as multiset lists."""
    a = p - 1
    w = {'none': (Fr(1), Fr(1), 1),
         'r_only': (Fr(-1, a * a), Fr(0), kk - 1),
         's_only': (Fr(-1, a * a), Fr(0), kk - 1),
         'same': (Fr(p * p - p - 1, a ** 3), Fr(1, a), kk - 1),
         'diff': (Fr(-(p + 1), a ** 3), Fr(0), (kk - 1) * (kk - 2))}
    return w


def moments_paper(p, Hs, idet):
    """E_{p,i} over a != -h_i (mod p) of U_{p,j}, U_{p,j}^2, U_{p,j}U_{p,l}, U = (1 - p 1[a = -h_j])/(p-1)."""
    js = [j for j in range(len(Hs)) if j != idet]
    av = [a for a in range(p) if (a + Hs[idet]) % p != 0]
    U = lambda j, a: Fr(1 - p * ((a + Hs[j]) % p == 0), p - 1)
    E = lambda f: sum((f(a) for a in av), Fr(0)) / len(av)
    j, l = js[0], js[1]
    return E(lambda a: U(j, a)), E(lambda a: U(j, a) ** 2), E(lambda a: U(j, a) * U(l, a))


okm = True
for p in PR + [17, 19, 101]:
    w = weights(p, k)
    e1, e2, e11 = moments_paper(p, H, I_DET)
    a = p - 1
    okm &= (w['r_only'][0] == e1 == Fr(-1, a * a) and w['same'][0] == e2 == Fr(1, a) + Fr(1, a * a) - Fr(1, a ** 3)
            and w['diff'][0] == e11 == -Fr(1, a * a) - Fr(2, a ** 3))
check("A5 local weights == paper's moments E_{p,i}U, E U^2, E U_jU_l (primes 5..101)", okm)


def S1(p, kk):
    return sum(abs(wc - vc) * mult for wc, vc, mult in weights(p, kk).values())


def Smax(p, kk):
    return sum(max(abs(wc), abs(vc)) * mult for wc, vc, mult in weights(p, kk).values())


Y_inf, Z_inf = YN, ZN
bound = Fr(0)
for p in PR:
    term = S1(p, k)
    for q in PR:
        if q != p:
            term *= Smax(q, k)
    bound += term
bound *= Y_inf * Z_inf / BR ** (2 * m_dim)
check("A5 telescoping bound |M - B^-2m sum y_r z_r/phi(r)| <= B^-2m |y||z| sum_p S1(p) prod_{q!=p} Smax(q)",
      abs(M_star - MAIN_D) <= bound, f"|M-main| = {float(abs(M_star - MAIN_D)):.3e} <= {float(bound):.3e}")
neg("A5 M(y,z) equals its diagonal main term exactly (the O(sum p^-2) error is genuine)", M_star == MAIN_D)

# A6: closed forms for k = 40.
K40 = 40
okc = True
mx1 = mx2 = Fr(0)
for p in [5, 7, 11, 101, 1009, 10007, 100003]:
    a = p - 1
    s1 = S1(p, K40)
    s1_closed = Fr(2 * (K40 - 1), a * a) + Fr((K40 - 1) * (a - 1), a ** 3) + Fr((K40 - 1) * (K40 - 2) * (a + 2), a ** 3)
    okc &= s1 == s1_closed
    mx1 = max(mx1, s1 * p * p)
    mx2 = max(mx2, (Smax(p, K40) - 1 - Fr(K40 - 1, a)) * p * p)
check("A6 S1(p) closed form (k=40): 2(k-1)/a^2 + (k-1)(a-1)/a^3 + (k-1)(k-2)(a+2)/a^3", okc)
check("A6 p^2 S1(p) bounded (k=40): max over tested p <= 4(k^2-1); limit p->oo is k^2-1", mx1 <= 4 * (K40 ** 2 - 1),
      f"max p^2 S1 = {float(mx1):.2f}, k^2-1 = {K40**2-1}")
check("A6 p^2 (Smax(p) - 1 - (k-1)/(p-1)) bounded (k=40) [equals p^2 S1(p) identically]", mx2 <= 4 * (K40 ** 2 - 1), f"max = {float(mx2):.2f}")
neg("A6 S1(p) = O(p^-2) with constant independent of k (k=40 vs k=4 at p=100003)",
    S1(100003, 40) * 100003 ** 2 <= 2 * S1(100003, 4) * 100003 ** 2)

# NEG: largeness convention violated (W = 2, prime 3 divides h_j - h_l but not W)
A3bad = {(H[I_DET] - H[j]) % 3 for j in JC}
neg("A2 with W = 2 and coefficient prime 3 (3 | h_j - h_l): |A_3| = k-1 and all classes primitive",
    len(A3bad) == k - 1 and 0 not in A3bad, f"A_3 = {sorted(A3bad)}")

# ----------------------------------------------------------------------------------------------------------------
print("=== [B] Prop 2.14, (2.9), and Prop 2.11's Cauchy-Schwarz (toy modulus M = 30030) ===")
MOD = W * PP
Ap = {p: {(H[I_DET] - H[j]) % p for j in JC} for p in PR}
A_set = [a for a in range(MOD) if a % W == (B0 + H[I_DET]) % W and all(a % p in Ap[p] for p in PR)]
check("B |A_i| = prod |A_p| = (k-1)^4 and A_i consists of primitive classes",
      len(A_set) == (k - 1) ** 4 and all(gcd(a, MOD) == 1 for a in A_set))
QS = [W * prod(sub) for t in range(5) for sub in combinations(PR, t)]
L0, LEN = 300000, 60060


def delta_table(fvals, q):
    tot = [0] * q
    for idx, v in enumerate(fvals):
        tot[(L0 + idx) % q] += v
    cop = sum(v for idx, v in enumerate(fvals) if gcd(L0 + idx, q) == 1)
    return {b: Fr(tot[b]) - Fr(cop, phi(q)) for b in range(q) if gcd(b, q) == 1}


def test_29(fvals, wts, with_m=True):
    lhs = Fr(0)
    rhs = Fr(0)
    ident = True
    for q in QS:
        D = delta_table(fvals, q)
        mq = prod(len(Ap[p]) for p in PR if q % p == 0)
        img = {a % q for a in A_set}
        lhs += wts[q] * max(abs(D[a % q]) for a in A_set)
        sA = sum((abs(D[a % q]) for a in A_set), Fr(0))
        ident &= sA == Fr(len(A_set), mq) * sum((abs(D[b]) for b in img), Fr(0)) and len(img) == mq
        rhs += wts[q] * (mq if with_m else 1) * sA / len(A_set)
    return lhs, rhs, ident


f1 = [rng.randint(-5, 9) for _ in range(LEN)]
wts = {q: rng.randint(1, 5) for q in QS}
l1, r1, id1 = test_29(f1, wts)
check("B CRT identity: sum_{a in A}|Delta(a mod q)| = (|A|/m(q)) sum_{images}|Delta|, m(q) images", id1)
check("B (2.9) holds for random signed f and weights", l1 <= r1, f"{float(l1):.1f} <= {float(r1):.1f}")
f2 = [1 if (L0 + idx) % MOD == A_set[0] else 0 for idx in range(LEN)]
l2, r2, _ = test_29(f2, wts)
check("B (2.9) holds for f concentrated on one class", l2 <= r2, f"{float(l2):.3f} <= {float(r2):.3f}")
l3, r3, _ = test_29(f2, wts, with_m=False)
neg("B (2.9) without the factor m(q)", l3 <= r3, f"{float(l3):.3f} vs {float(r3):.3f}")
# Prop 2.11 core inequality (sum tau^B E)^2 <= (sum E)(sum tau^2B E) on the Delta values of f1 (B = 3/2 -> use B=1,2)
Es = []
for q in QS:
    D = delta_table(f1, q)
    Es.append((2 ** (omega(q // W) + 2), abs(D[A_set[0] % q])))
for Bexp in (1, 2, 3):
    lhs = sum(t ** Bexp * e for t, e in Es) ** 2
    rhs = sum(e for _, e in Es) * sum(t ** (2 * Bexp) * e for t, e in Es)
    check(f"B Prop 2.11 Cauchy-Schwarz step, B = {Bexp}", lhs <= rhs)

# ----------------------------------------------------------------------------------------------------------------
print("=== [C] loss factor [3(k-1)^2]^t, k = 40 ===")
k0 = 40
L = 3 * (k0 - 1) ** 2
check("C 3(k-1)^2 = 4563 for k = 40 and 2^12 < 4563 < 2^13", L == 4563 and 2 ** 12 < L < 2 ** 13)
check("C [3(k-1)^2]^t <= tau(q/W)^13 = 2^(13t) for t <= 200 (fixed divisor power)",
      all(L ** t <= 2 ** (13 * t) for t in range(201)))
neg("C [3(k-1)^2]^t <= tau(q/W)^12", all(L ** t <= 2 ** (12 * t) for t in range(1, 201)))
check("C (k-1)^t = tau(q/W)^{log2(k-1)} (Prop 2.14: m(q) <= tau(q)^{log2 K}), K = 39: 2^5 < 39 < 2^6",
      2 ** 5 < 39 < 2 ** 6 and all(39 ** t <= 2 ** (6 * t) for t in range(201)))
check("C with the Lemma 3.2 sizes (D/phi(D))(E/phi(E)) <= 4^t: total <= [12(k-1)^2]^t <= tau(q/W)^15",
      4 * L == 18252 and 18252 < 2 ** 15)
print(f"    log2(3*39^2) = {log2(L):.6f}")

# ----------------------------------------------------------------------------------------------------------------
print("=== [D] Prop 2.23, (2.27): b(n) <= (12/5) N2(n) on squarefree n ===")
PAIRS = [(r, s) for r in range(1, 6) for s in range(r + 1, 6)]


def is_down(E):
    return all((r2, s2) in E for (r, s) in E for (r2, s2) in PAIRS if r2 <= r and s2 <= s)


DOWN = [frozenset(E) for nbits in range(1 << 10)
        for E in [{PAIRS[b] for b in range(10) if nbits >> b & 1}] if is_down(E)]


def brute_b1(E):
    # variables p1,p2,p3,p4,m5 -> distinct ranks; p4<p3<p2<p1, m5>p4, {p1,p2} in E
    n_ = 0
    for perm in permutations(range(1, 6)):
        p1, p2, p3, p4, m5 = perm
        if p4 < p3 < p2 < p1 and m5 > p4 and (min(p1, p2), max(p1, p2)) in E:
            n_ += 1
    return n_


def brute_b2(E):
    # variables p2,p3,p4,p5,p6; p3<p2, p3<p4, {p2,p4} in E, p5<p6
    n_ = 0
    for perm in permutations(range(1, 6)):
        p2, p3, p4, p5, p6 = perm
        if p3 < p2 and p3 < p4 and (min(p2, p4), max(p2, p4)) in E and p5 < p6:
            n_ += 1
    return n_


def formula(E):
    bb1 = 2 * ((4, 5) in E) + ((3, 5) in E) + ((3, 4) in E)
    bb2 = 2 * sum(r - 1 for (r, s) in E)
    return bb1, bb2


okf = okr = True
case_ok = True
ratios = []
for E in DOWN:
    b1f, b2f = formula(E)
    okf &= (brute_b1(E) == b1f and brute_b2(E) == b2f)
    tot = b1f + b2f
    if E:
        ratios.append((Fr(tot, len(E)), len(E)))
    okr &= 5 * tot <= 12 * len(E)
    if (4, 5) in E:
        case_ok &= len(E) == 10 and tot == 24
    elif (3, 5) in E:
        case_ok &= len(E) == 9 and tot == 16
    elif (3, 4) in E:
        case_ok &= len(E) >= 6 and tot <= 11
    else:
        case_ok &= b1f == 0 and b2f <= 2 * len(E)
check(f"D {len(DOWN)} down-sets of rank pairs enumerated; brute-force counts == 2*1(4,5)+1(3,5)+1(3,4), 2*sum(r-1)",
      okf)
check("D case analysis: (4,5): |E|=10, sum 24; (3,5): |E|=9, 16; (3,4): |E|>=6, <=11; else b1=0, b2<=2|E|", case_ok)
check("D b1+b2 bound <= (12/5)|E| for every down-set", okr)
mr = max(ratios)
check("D 12/5 is the sharp constant of the counting bound (attained only at |E| = 10)",
      mr[0] == Fr(12, 5) and all(n_ == 10 for rr, n_ in ratios if rr == Fr(12, 5)))
neg("D (11/5)|E| would suffice", all(5 * sum(formula(E)) <= 11 * len(E) for E in DOWN))

# realised configurations: integer log-sizes in units 1e-5 (a*, b*, xi*, u* are exact 5-decimal numbers).
AS, BS, XS, US = 40481, 59519, 19038, 23848
U5 = 100000


def actual_b(al):
    """al: 5 distinct ints (log_x p * 1e5) summing to U5.  Count configurations of (2.20), (2.21)."""
    b1 = 0
    for perm in permutations(al):
        a1, a2, a3, a4, a5 = perm   # a5 = m5
        if XS <= a4 < a3 < a2 < a1 < AS and a1 + a2 < AS and a2 + a3 + a4 > BS and a5 >= a4:
            b1 += 1
    b2 = 0
    for perm in permutations(al):
        a2, a3, a4, a5, a6 = perm
        if (all(XS <= v <= US for v in perm) and a2 > a3 and a4 > a3 and a2 + a4 < AS
                and a2 + a3 + a5 > BS and a6 >= a5):
            b2 += 1
    return b1, b2


def N2(al):
    return sum(1 for u, v in combinations(al, 2) if u >= XS and v >= XS and u + v < AS)


okreal = True
npos = 0
best = (Fr(0), None)
rr = random.Random(2023)
for trial in range(6000):
    spread = rr.choice([300, 1000, 2500, 4500])
    while True:
        dlt = [rr.randint(-spread, spread) for _ in range(4)]
        last = -sum(dlt)
        vals = [20000 + v for v in dlt] + [20000 + last]
        if len(set(vals)) == 5 and min(vals) >= XS:
            break
    b1, b2 = actual_b(vals)
    if b1 + b2:
        npos += 1
        nn = N2(vals)
        okreal &= 5 * (b1 + b2) <= 12 * nn
        if Fr(b1 + b2, nn) > best[0]:
            best = (Fr(b1 + b2, nn), (vals, b1, b2, nn))
check(f"D realised configurations: b <= (12/5) N2 in all {npos} of 6000 samples with b > 0", okreal and npos > 100)
print(f"    largest realised ratio b/N2 = {best[0]} at {best[1]}")
check("D the ratio 12/5 is realised (b = 24, N2 = 10) by an actual configuration", best[0] == Fr(12, 5))
# NEG: drop psi(m5, p4) (allow m5 below p4): the count formula for b1 breaks
E_full = frozenset(PAIRS)
cnt = sum(1 for perm in permutations(range(1, 6)) if perm[3] < perm[2] < perm[1] < perm[0]
          and (min(perm[0], perm[1]), max(perm[0], perm[1])) in E_full)
neg("D b1 count without the roughness condition psi(m5,p4) still equals 2*1(4,5)+1(3,5)+1(3,4)",
    cnt == formula(E_full)[0], f"count {cnt} vs {formula(E_full)[0]}")

# ----------------------------------------------------------------------------------------------------------------
print("=== [E] Lemma 3.9 (Selberg, W = 6, Z = 200) and the marked-pair step of Prop 3.10 ===")
WZ, ZZ = 6, 200
adm = [a for a in range(1, ZZ + 1) if gcd(a, WZ) == 1 and mobius(a) != 0]
G = sum((Fr(1, phi(a)) for a in adm), Fr(0))
lamZ = {d: Fr(mobius(d) * d) / G * sum((Fr(1, phi(a)) for a in adm if a % d == 0), Fr(0)) for d in adm}
zz = {a: mobius(a) * phi(a) * sum((lamZ[d] / d for d in adm if d % a == 0), Fr(0)) for a in adm}
check("E z_a = mu(a)phi(a) sum_{a|d} lam_d/d = 1/G_Z on squarefree a <= Z coprime to W", all(v == 1 / G for v in zz.values()))
check("E lam_1 = 1 and |lam_d| <= d/phi(d)", lamZ[1] == 1 and all(abs(v) <= Fr(d, phi(d)) for d, v in lamZ.items()))
quad = sum((lamZ[d] * lamZ[e] / lcm(d, e) for d in adm for e in adm), Fr(0))
check("E sum lam_d lam_e/[d,e] = sum z_a^2/phi(a) = 1/G_Z", quad == sum((v * v / phi(a) for a, v in zz.items()), Fr(0)) == 1 / G)


def LZf(t):
    return sum((v for d, v in lamZ.items() if t % d == 0), Fr(0))


rough = [211 * 223, 211, 227 * 229 * 233, 1]
check("E L_Z(t) = 1 on t all of whose prime factors exceed Z", all(LZf(t) == 1 for t in rough))
okinv = all(LZf(mm * 211 * 223) == LZf(mm) for mm in range(1, 400))
check("E L_Z(t/pq) = L_Z(t) when p, q > Z (marked primes exceed the cap), 399 cofactors", okinv)
neg("E L_Z(t) = 1 also for t with a prime factor <= Z (t = 7*211, 35*211)", all(LZf(t) == 1 for t in (7 * 211, 35 * 211)),
    f"L_Z(7*211) = {float(LZf(7*211)):.4f}")

# ----------------------------------------------------------------------------------------------------------------
npass = sum(ok for _, ok in CHECKS)
nneg = sum(1 for n_, _ in CHECKS if n_.startswith("NEG"))
print(f"\n{len(CHECKS)} checks, {len(CHECKS) - npass} failures, of which {nneg} negative controls "
      f"(failing as required); runtime {time.time() - T0:.1f} s")
