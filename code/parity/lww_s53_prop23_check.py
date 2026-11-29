#!/usr/bin/env python3
"""Exact / numerical checks for LWW (arXiv:2610.20242v2), Prop. 2.3 (pp. 7-10) and Section 5.3 (pp. 69-70).
Companion to notes/parity-attempts/2026-11-29-lww-s53-prop23.md.

Run: /usr/bin/python3 -I code/parity/lww_s53_prop23_check.py      (stdlib only; fractions)

(A) (2.14) product formula for m_W, exact, toy prime sets, rho in {1/2, 1/3}: brute-force average of W(a+2) over
    units a mod P equals the printed product.  NEG: 1/p in place of 1/(p-1).
(B) (2.17) u rho^{u-1} = sum_l l (rho-1)^{l-1} binom(u,l), exact, u <= 12.  NEG: binom(u,l-1).
(C) (2.18)-(2.20): for n <= N (toy sets, V_i = the sets' own sum 1/p; N = 30031, not a multiple of the moduli, so
    the floors in sum floor(N/d) are exercised): sum_n prod binom(omega_i(n), l_i) <= N prod V_i^{l_i}/l_i! for every
    l-tuple tested; the tail bound sum_{l>R} y^{l-1}/(l-1)! <= e/R! for y < 1 (sharpness print: e/(R+1)! is violated
    somewhere; LWW do not claim that constant); (2.18) exactly.
(D) (2.21) and the CRT factorisation m_j m_k = mean(W_j W_k) for disjoint sets, exact.  NEG: overlapping sets.
(E) (2.16) algebra: over units a mod P (exact Fractions), mean(((1/b) sum_j W_j/m_j - 1)^2)
    == (1/b^2) sum_j mean((W_j/m_j)^2) - 1/b, for b = 1, 2, 3; and <= C/b with C = max_j mean((W_j/m_j)^2)... (the
    diagonal bound).  NEG: '+1/b' in place of '-1/b'.
(F) m_W -> 2^{K(rho-1)}: floating evaluation of (2.14) for the actual sets P = (e^y, e^{2y}], y = 3..8, K = 1.
    Illustration of the o(1), not a proof.
(G) (5.32) bookkeeping print (near-tautological): with A' = 2A + 8, (MN/Y * MNY L^{-A'})^{1/2} = MN L^{-A'/2} and
    L^{-A'/2} L^3 log L <= L^{-A}. Sharpness of the PRINTED count only: with L^3 triples, A' = 2A + 4 does not close;
    with the true count (<< L^{1.2+o(1)} triples) any A' = 2A + c works after renaming A.
(H) Section 5.3 final step on a model: the CS bound |sum mu (1 - avg)| <= (sum log p)^{1/2} (sum log p (1-avg)^2)^{1/2}
    on the primes x < p <= 2x (x = 1e6) with six disjoint toy prime sets (V_1 = 1/3 for {3}, the others 0.22-0.23), b = 1..6; and the
    mean square matches the diagonal prediction (1/b^2) sum_j var_j, i.e. the cross terms behave as in (2.25). Illustration only (small sets, small x; not LWW's ranges).
"""
import math, itertools, time
from fractions import Fraction as Fr

T0 = time.time()
RESULTS = []
def check(name, ok, neg=False):
    RESULTS.append((name, ok, neg))
    tag = 'NEG ' if neg else ''
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}{name}")

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def W_of(n, sets, rho, V):
    w = Fr(1)
    for S, v in zip(sets, V):
        om = sum(1 for p in S if n % p == 0)
        w *= Fr(om) * rho ** (om - 1) / v if om > 0 else Fr(0)
    return w

def units(P):
    return [a for a in range(P) if math.gcd(a, P) == 1]

# ---------------- (A) ----------------
def mW_product(sets, rho, V, shift=1):
    tot = Fr(1)
    for S, v in zip(sets, V):
        s = Fr(0)
        for p in S:
            pr = Fr(1)
            for q in S:
                if q != p: pr *= 1 - (1 - rho) / (q - shift)
            s += Fr(1, p - shift) * pr
        tot *= s / v
    return tot

sets_A = [[3, 5], [7, 11]]
for rho in (Fr(1, 2), Fr(1, 3)):
    V = [sum(Fr(1, p) for p in S) for S in sets_A]
    P = 3 * 5 * 7 * 11
    U = units(P)
    brute = sum(W_of(a + 2, sets_A, rho, V) for a in U) / len(U)
    check(f"(A) (2.14) product formula, rho={rho}", brute == mW_product(sets_A, rho, V))
    check(f"(A) NEG 1/p instead of 1/(p-1), rho={rho}", brute != mW_product(sets_A, rho, V, shift=0), neg=True)

# ---------------- (B) ----------------
okB = True; negB = False
for rho in (Fr(1, 2), Fr(2, 7)):
    for u in range(1, 13):
        lhs = u * rho ** (u - 1)
        rhs = sum(l * (rho - 1) ** (l - 1) * math.comb(u, l) for l in range(1, u + 1))
        okB &= (lhs == rhs)
        bad = sum(l * (rho - 1) ** (l - 1) * math.comb(u, l - 1) for l in range(1, u + 1))
        negB |= (lhs != bad)
check("(B) (2.17) identity, u<=12", okB)
check("(B) NEG binom(u,l-1) breaks it", negB, neg=True)

# ---------------- (C) ----------------
sets_C = [[3, 5, 7], [11, 13]]
V_C = [sum(Fr(1, p) for p in S) for S in sets_C]
N = 30031  # not a multiple of 3*5*7*11*13 = 15015 (audit F13)
okC = True
for ls in itertools.product(range(0, 4), range(0, 3)):
    lhs = sum(math.prod(math.comb(sum(1 for p in S if n % p == 0), l) for S, l in zip(sets_C, ls))
              for n in range(1, N + 1))
    rhs = N * math.prod(v ** l / math.factorial(l) for v, l in zip(V_C, ls))
    okC &= (lhs <= rhs)
check("(C) sum_n prod binom(omega_i(n), l_i) <= N prod V_i^l_i / l_i!  (all l-tuples tested)", okC)
okT = True; negT = False
for R in range(1, 9):
    for y in [Fr(k, 20) for k in range(1, 20)]:
        tail = sum(float(y) ** (l - 1) / math.factorial(l - 1) for l in range(R + 1, R + 60))
        okT &= tail <= math.e / math.factorial(R) + 1e-15
        negT |= tail > math.e / math.factorial(R + 1)
check("(C) tail sum_{l>R} y^{l-1}/(l-1)! <= e/R! for y<1, R<=8", okT)
print(f"    (C) sharpness print (LWW do not claim e/(R+1)!; not a negative control): e/(R+1)! violated: {negT}")
# truncation identity (2.18) exactly: F - F_R equals the sum over tuples with max l_i > R
rho = Fr(1, 2); okT2 = True
for n in range(1, 3000):
    oms = [sum(1 for p in S if n % p == 0) for S in sets_C]
    def Fsum(R):
        return math.prod(sum(l * (rho - 1) ** (l - 1) * math.comb(om, l) for l in range(1, R + 1)) / v
                         for om, v in zip(oms, V_C))
    full = Fsum(10)
    for R in (1, 2):
        tup = sum(math.prod(Fr(l) * (rho - 1) ** (l - 1) * math.comb(om, l) / v for l, om, v in zip(ls, oms, V_C))
                  for ls in itertools.product(range(1, 11), repeat=2) if max(ls) > R)
        okT2 &= (full - Fsum(R) == tup)
    okT2 &= (full == W_of(n, sets_C, rho, V_C))
check("(C) (2.18) exact: F - F_R = sum over l-tuples with max l_i > R; F = W via (2.17)", okT2)

# ---------------- (D) ----------------
rho = Fr(1, 3)
sj, sk = [[3], [5]], [[7], [11]]
Vj = [Fr(1, 3), Fr(1, 5)]; Vk = [Fr(1, 7), Fr(1, 11)]
P = 3 * 5 * 7 * 11; U = units(P)
mj = sum(W_of(a + 2, sj, rho, Vj) for a in U) / len(U)
mk = sum(W_of(a + 2, sk, rho, Vk) for a in U) / len(U)
mjk = sum(W_of(a + 2, sj, rho, Vj) * W_of(a + 2, sk, rho, Vk) for a in U) / len(U)
check("(D) CRT: mean(W_j W_k) = m_j m_k for disjoint prime sets", mjk == mj * mk)
okd = all(Fr(sum(1 for a in U if (a + 2) % d == 0), len(U)) == Fr(1, math.prod(p - 1 for p in [q for q in (3, 5, 7, 11) if d % q == 0]))
          for d in (3, 5, 7, 11, 15, 21, 33, 35, 105, 1155))
check("(D) (2.21): density of d | a+2 among units mod P is 1/phi(d)", okd)
sk2 = [[3], [11]]; Vk2 = [Fr(1, 3), Fr(1, 11)]
mk2 = sum(W_of(a + 2, sk2, rho, Vk2) for a in U) / len(U)
mjk2 = sum(W_of(a + 2, sj, rho, Vj) * W_of(a + 2, sk2, rho, Vk2) for a in U) / len(U)
check("(D) NEG overlapping sets: factorisation fails", mjk2 != mj * mk2, neg=True)

# ---------------- (E) ----------------
rho = Fr(1, 2)
groups = [[[3], [5]], [[7], [11]], [[13], [17]]]
P = 3 * 5 * 7 * 11 * 13 * 17; U = units(P)
Ws = []
for g in groups:
    Vg = [sum(Fr(1, p) for p in S) for S in g]
    vals = [W_of(a + 2, g, rho, Vg) for a in U]
    m = sum(vals) / len(U)
    Ws.append([v / m for v in vals])
okE = True; negE = False; diag_ok = True
for b in (1, 2, 3):
    lhs = sum((sum(Ws[j][t] for j in range(b)) / b - 1) ** 2 for t in range(len(U))) / len(U)
    diag = sum(sum(Ws[j][t] ** 2 for t in range(len(U))) / len(U) for j in range(b))
    rhs = diag / b ** 2 - Fr(1, b)
    okE &= (lhs == rhs)
    negE |= (lhs != diag / b ** 2 + Fr(1, b))
    C = max(sum(Ws[j][t] ** 2 for t in range(len(U))) / len(U) for j in range(3))
    diag_ok &= (lhs <= C / b)
check("(E) (2.16) algebra exact on units mod P: mean square = (1/b^2) sum_j mean((W_j/m_j)^2) - 1/b, b=1,2,3", okE)
check("(E) diagonal bound: mean square <= C/b with C = max_j mean((W_j/m_j)^2)", diag_ok)
check("(E) NEG '+1/b'", negE, neg=True)

# ---------------- (F) ----------------
print("(F) m_W vs 2^{rho-1} (K = 1), sets (e^y, e^{2y}]:")
PR = primes_upto(int(math.exp(16)) + 10)
for rho in (0.5,):
    for y in range(3, 9):
        S = [p for p in PR if math.exp(y) < p <= math.exp(2 * y)]
        V = sum(1 / p for p in S)
        lg = sum(math.log1p(-(1 - rho) / (q - 1)) for q in S)
        s = sum(1 / (p - 1) * math.exp(lg - math.log1p(-(1 - rho) / (p - 1))) for p in S)
        print(f"    y={y}: V={V:.5f}, m_W={s / V:.5f}, target 2^(rho-1)={2 ** (rho - 1):.5f}")
    check("(F) m_W within 0.01 of 2^{rho-1} at y = 8 (illustration)", abs(s / V - 2 ** (rho - 1)) < 0.01)

# ---------------- (G) ----------------
okG = True; negG = False
for A in [Fr(k, 2) for k in range(1, 21)]:
    Ap = 2 * A + 8
    # exponent of L in (MN/Y * MNY L^-A')^{1/2} / (MN) is -A'/2
    okG &= (Fr(-Ap, 2) == -A - 4)
    for L in (3.0, 10.0, 1e3, 1e6):
        okG &= (L ** float(-Ap / 2) * L ** 3 * math.log(L) <= L ** float(-A))
        Ap_bad = 2 * A + 4
        negG |= (L ** float(-Ap_bad / 2) * L ** 3 * math.log(L) > L ** float(-A))
check("(G) (5.32) bookkeeping: A' = 2A+8 gives L^{-A'/2} L^3 log L <= L^{-A} (L >= 3, A grid)", okG)
print(f"    (G) sharpness print (printed L^3 count only, not a negative control): A' = 2A+4 fails: {negG}")

# ---------------- (H) ----------------
print("(H) illustration on primes x < p <= 2x, x = 1e6, K = 1, rho = 1/2, six disjoint prime sets from [3, 200]")
print("    assigned greedily to the set with the smallest V = sum 1/q so far:")
x = 1_000_000
PP = [p for p in primes_upto(2 * x + 2) if p > x]
small = [p for p in primes_upto(200) if p > 2]
cand = [[] for _ in range(6)]; Vs = [0.0] * 6
for q in small:
    j = min(range(6), key=lambda i: Vs[i]); cand[j].append(q); Vs[j] += 1 / q
print("    V_j =", [round(v, 4) for v in Vs])
def mu(n):
    r, k = 1, n; d = 2
    while d * d <= k:
        if k % d == 0:
            k //= d
            if k % d == 0: return 0
            r = -r
        d += 1
    return -r if k > 1 else r
mus = {p: mu(p + 2) for p in PP}
thw = sum(math.log(p) for p in PP)
Wn = []
for S in cand:
    V = sum(1 / q for q in S)
    lg = sum(math.log1p(-0.5 / (q - 1)) for q in S)
    m = sum(1 / (q - 1) * math.exp(lg - math.log1p(-0.5 / (q - 1))) for q in S) / V
    row = {}
    for p in PP:
        om = sum(1 for q in S if (p + 2) % q == 0)
        row[p] = (om * 0.5 ** (om - 1) / V if om else 0.0) / m
    Wn.append(row)
okH = True; msqs = []; ratios = []
var = [sum(math.log(p) * (Wn[j][p] - 1) ** 2 for p in PP) / thw for j in range(6)]
print("    single-weight mean squares var_j =", [round(v, 3) for v in var])
for b in range(1, 7):
    avgs = {p: sum(Wn[j][p] for j in range(b)) / b for p in PP}
    msq = sum(math.log(p) * (avgs[p] - 1) ** 2 for p in PP) / thw
    pred = sum(var[:b]) / b ** 2          # value if the cross terms (2.25) were exactly 1
    lhs = abs(sum(mus[p] * math.log(p) * (1 - avgs[p]) for p in PP))
    rhs = math.sqrt(thw) * math.sqrt(sum(math.log(p) * (1 - avgs[p]) ** 2 for p in PP))
    okH &= lhs <= rhs + 1e-9
    msqs.append(msq); ratios.append(msq / pred)
    print(f"    b={b}: mean square {msq:.4f}, diagonal prediction sum_j var_j / b^2 = {pred:.4f} (ratio {msq / pred:.3f});"
          f"  CS: {lhs:.1f} <= {rhs:.1f}")
print(f"    (H) Cauchy-Schwarz print (a theorem; cannot fail): {okH}")
check("(H) mean square within 10% of the diagonal prediction (cross terms ~ 1 as in (2.25)), b = 1..6",
      all(abs(r - 1) < 0.1 for r in ratios))


# NEG (audit F4): every set also contains 5 and 7 (overlap) -> cross terms no longer ~ 1, prediction must fail
cand_ov = [sorted(set(S) | {5, 7}) for S in cand]
Wov = []
for S in cand_ov:
    V = sum(1 / q for q in S)
    lg = sum(math.log1p(-0.5 / (q - 1)) for q in S)
    m = sum(1 / (q - 1) * math.exp(lg - math.log1p(-0.5 / (q - 1))) for q in S) / V
    row = {}
    for p in PP:
        om = sum(1 for q in S if (p + 2) % q == 0)
        row[p] = (om * 0.5 ** (om - 1) / V if om else 0.0) / m
    Wov.append(row)
var_ov = [sum(math.log(p) * (Wov[j][p] - 1) ** 2 for p in PP) / thw for j in range(6)]
rat_ov = []
for b in range(1, 7):
    msq = sum(math.log(p) * (sum(Wov[j][p] for j in range(b)) / b - 1) ** 2 for p in PP) / thw
    rat_ov.append(msq / (sum(var_ov[:b]) / b ** 2))
print("    NEG overlapping sets (all contain 5, 7): ratios", [round(r, 3) for r in rat_ov])
check("(H) NEG overlapping sets: the diagonal prediction fails by more than 10% for some b",
      any(abs(r - 1) >= 0.1 for r in rat_ov), neg=True)

npos = sum(1 for r in RESULTS if not r[2]); nneg = sum(1 for r in RESULTS if r[2])
fails = [r[0] for r in RESULTS if not r[1]]
print(f"\nSUMMARY: {npos} positive checks, {nneg} negative controls, {len(fails)} unexpected outcomes; "
      f"{time.time() - T0:.1f} s")
for f in fails: print("  UNEXPECTED:", f)
