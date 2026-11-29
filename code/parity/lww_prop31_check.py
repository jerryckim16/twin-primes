#!/usr/bin/env python3
"""Checks for LWW (arXiv:2610.20242v2), Prop. 3.1 and its proof, pp. 10-14 (Type I sums with the weight W).
Companion to notes/parity-attempts/2026-11-29-lww-prop31.md.
Run: /usr/bin/python3 -I code/parity/lww_prop31_check.py     (stdlib only; a few seconds)

Exact checks of the finite/algebraic steps; analytic inputs (BV (3.1)) are argument only.
(A) T_2 regrouping with varpi_q = sum_{dl=q, d<=U, l<=V} mu(d)Lambda(l) (p. 10-11), toy U, V, Z, random G;
    |varpi_q| <= log q.  NEG: varpi without d <= U.  NEG (sharpness only): 0.99 log q fails.
(B) R_Z(k) = sum_{r|k, r sqfree, p|r => 2<p<=Z} mu(r) for odd k; tail identity sum_{j>R0} (-1)^j C(s,j) =
    (-1)^{R0+1} C(s-1,R0) <= C(s,R0+1) (3.3); truncation error <= #{r|k: omega(r)=R0+1} on integers.
    NEG: the product formula fails for even k; NEG: sign (-1)^{R0}.
(C) Taylor bound p. 12: |u rho^{u-1} - sum_{j<=R0} j(rho-1)^{j-1}C(u,j)| <= (R0+1)C(u,R0+1), exact rationals.
    NEG: dropping the factor (R0+1) (with (1-rho)^{R0} kept) fails for rho near 1.
(D) the product-difference bound for |W - sum c'_d| (p. 12), exact rationals, K = 2, 3.  NEG: C(w_i,R0+2) for
    C(w_i,R0+1).  (Replacing (1-rho)^{-2(K-i)} by 1 was tried as a control and did NOT fail on this grid: the bound
    is loose by (1-rho)^{-R0}; recorded, not used.)
(E) truncated W = sum_{d|n} c'_d with c'_d = prod_i omega(d_i)(rho-1)^{omega(d_i)-1}/V_i, 1 <= omega(d_i) <= R0
    (toy prime sets); (2.17) exactly; (3.6) |W - sum c'_d| <= sum_{d|n} e_d.  NEG: omega(d_i) <= R0+1.
(F) mu(dv) = mu(d) sum_{a|v, p|a => p|d} mu(v/a), d squarefree.  NEG: a | d only.
(G) (3.7) exactly, and (da, 2qr) = 1, (qr+2, 2qr) = 1.  NEG: congruence mod qr (drops 2 ∤ j).
(H) CRT count #{k: x<qk<=2x, 2∤k, r|k, d|qk+2} <= x/(qrd) + 1, empty if (r,d) > 1.  Illustration.
(I) T_1 partial summation (p. 14) with the integral computed from the step function S(y).  NEG: drop log q term.
(J) parameter arithmetic: 2/5 - 19/40 = -3/40; threshold L for 2L^{a_K} < L^{0.24}; the choice C log(C/e) > A+2.
    NEG: C < e fails.  (Asymptotic statements: illustrations.)
(K) Rankin bounds (3.9) and sum_{m<=Q} tau(m)^2/m <= (log Q + 1)^4: illustrations only.
"""
import math, random, time, itertools
from fractions import Fraction as Fr
from math import comb
T0 = time.time(); RES = []
def check(name, ok, neg=False):
    RES.append((name, ok, neg)); print(f"[{'PASS' if ok else 'FAIL'}] {'NEG ' if neg else ''}{name}")

N = 120_000
spf = list(range(N + 1))
for i in range(2, int(N ** .5) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 1, i):
            if spf[j] == j: spf[j] = i
def factor(n):
    f = {}
    while n > 1:
        p = spf[n]; f[p] = f.get(p, 0) + 1; n //= p
    return f
mu = [0] * (N + 1); mu[1] = 1; Lam = [0.0] * (N + 1)
for n in range(2, N + 1):
    f = factor(n)
    mu[n] = 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)
    if len(f) == 1: Lam[n] = math.log(next(iter(f)))
def RZ(n, Z): return 1 if n == 1 or min(factor(n)) > Z else 0
rnd = random.Random(31)

# (A)
x, U, V, Z = 3000, 12, 15, 5
G = {n: rnd.randint(-5, 5) for n in range(x + 1, 2 * x + 1)}
T2 = 0.0
for d in range(1, U + 1):
    for l in range(1, V + 1):
        if mu[d] == 0 or Lam[l] == 0 or not RZ(d * l, Z): continue
        for k in range(x // (d * l) + 1, 2 * x // (d * l) + 1):
            if x < d * l * k <= 2 * x and RZ(k, Z): T2 += mu[d] * Lam[l] * G[d * l * k]
def varpi(q, Ucut=True):
    return sum(mu[q // l] * Lam[l] for l in range(1, min(V, q) + 1) if q % l == 0 and (q // l <= U or not Ucut))
def regroup(Ucut):
    tot = 0.0
    for q in range(1, U * V + 1):
        if not RZ(q, Z): continue
        w = varpi(q, Ucut)
        if w == 0: continue
        tot += w * sum(G[q * k] for k in range(x // q + 1, 2 * x // q + 1) if x < q * k <= 2 * x and RZ(k, Z))
    return tot
check(f"(A) T_2 = sum_q varpi_q R_Z(q) sum_k R_Z(k) G(qk), toy x={x}, U={U}, V={V}, Z={Z}", abs(T2 - regroup(True)) < 1e-6)
check("(A) NEG varpi without d <= U differs", abs(T2 - regroup(False)) > 1e-3, neg=True)
U2 = V2 = 60
def varpi2(q): return sum(mu[q // l] * Lam[l] for l in range(1, min(V2, q) + 1) if q % l == 0 and q // l <= U2)
rat = max(abs(varpi2(q)) / math.log(q) for q in range(2, U2 * V2 + 1))
check(f"(A) |varpi_q| <= log q for q <= {U2*V2} (U=V={U2}); max ratio {rat:.4f}", rat <= 1 + 1e-12)
check("(A) NEG (sharpness only) |varpi_q| <= 0.99 log q fails", rat > 0.99, neg=True)

# (B)
okB = True; negB = False
for Z in (5, 7, 13):
    Pz = [p for p in range(3, Z + 1) if spf[p] == p]
    for k in range(1, 20001):
        s = sum(mu[r] for r in range(1, k + 1) if k % r == 0 and mu[r] != 0 and all(3 <= p <= Z for p in factor(r))) \
            if k < 3000 else sum((-1) ** m * comb(sum(1 for p in Pz if k % p == 0), m) for m in range(len(Pz) + 1))
        if k % 2: okB &= (s == RZ(k, Z))
        else: negB |= (s != RZ(k, Z))
check("(B) R_Z(k) = sum_{r|k, p|r => 2<p<=Z} mu(r) for odd k <= 2e4, Z in {5,7,13}", okB)
check("(B) NEG the same formula fails for some even k", negB, neg=True)
okT = True; negT = False
for s in range(1, 61):
    for R0 in range(0, 41):
        tail = sum((-1) ** j * comb(s, j) for j in range(R0 + 1, s + 1))
        okT &= tail == (-1) ** (R0 + 1) * comb(s - 1, R0) and comb(s - 1, R0) <= comb(s, R0 + 1)
        if comb(s - 1, R0): negT |= tail != (-1) ** R0 * comb(s - 1, R0)
check("(B) (3.3): tail = (-1)^{R0+1} C(s-1,R0) <= C(s,R0+1), s <= 60, R0 <= 40 (exact)", okT)
check("(B) NEG sign (-1)^{R0} fails", negT, neg=True)
okE = True; Z = 13; Pz = [3, 5, 7, 11, 13]
for R0 in (1, 2, 3):
    for k in range(1, 60001, 2):
        S = [p for p in Pz if k % p == 0]
        trunc = sum((-1) ** m * comb(len(S), m) for m in range(0, min(R0, len(S)) + 1))
        okE &= abs(RZ(k, Z) - trunc) <= comb(len(S), R0 + 1)
check("(B) |R_Z(k) - sum_{omega(r)<=R0} mu(r)| <= #{r|k: omega(r)=R0+1}, odd k <= 6e4, Z=13, R0=1..3", okE)

# (C)
okC = True; negC = False; rhos = [Fr(k, 10) for k in range(1, 10)] + [Fr(99, 100)]
for rho in rhos:
    for u in range(0, 41):
        for R0 in range(1, 13):
            err = abs((u * rho ** (u - 1) if u else 0)
                    - sum(j * (rho - 1) ** (j - 1) * comb(u, j) for j in range(1, min(R0, u) + 1)))
            okC &= err <= (R0 + 1) * comb(u, R0 + 1) * (1 - rho) ** R0 <= (R0 + 1) * comb(u, R0 + 1)
            negC |= err > comb(u, R0 + 1) * (1 - rho) ** R0
check("(C) Taylor: error <= (R0+1)C(u,R0+1)(1-rho)^{R0} <= (R0+1)C(u,R0+1), exact, u<=40, R0<=12", okC)
check("(C) NEG without the factor (R0+1) fails", negC, neg=True)

# (D)
def full(u, rho): return u * rho ** (u - 1) if u else Fr(0)
def trunc(u, rho, R0): return sum(j * (rho - 1) ** (j - 1) * comb(u, j) for j in range(1, min(R0, u) + 1))
def absT(u, rho, R0): return sum(j * (1 - rho) ** (j - 1) * comb(u, j) for j in range(1, min(R0, u) + 1))
okD = True; negD = False
for K in (2, 3):
    for rho in (Fr(1, 3), Fr(1, 2), Fr(9, 10)):
        for R0 in (1, 2, 4):
            for om in itertools.product(range(0, 9), repeat=K):
                lhs = abs(math.prod(full(u, rho) for u in om) - math.prod(trunc(u, rho, R0) for u in om))
                def rhs(sh):
                    return (R0 + 1) * sum(comb(om[i - 1], R0 + 1 + sh) / (1 - rho) ** (2 * (K - i))
                                          * math.prod(absT(om[h - 1], rho, R0) for h in range(1, i)) for i in range(1, K + 1))
                okD &= lhs <= rhs(0); negD |= lhs > rhs(1)
check("(D) |prod full - prod trunc| <= (R0+1) sum_i C(w_i,R0+1)(1-rho)^{-2(K-i)} prod_{h<i}(...), exact", okD)
check("(D) NEG off-by-one C(w_i,R0+2) in place of C(w_i,R0+1) fails", negD, neg=True)

# (E)
Ps = [[3, 5, 7], [11, 13, 17, 19]]; rho = Fr(1, 3); Vs = [sum(Fr(1, p) for p in P) for P in Ps]
def divs_of(P, lo, hi):
    return [(math.prod(c), m) for m in range(lo, hi + 1) for c in itertools.combinations(P, m)]
def cprime(R0, hi=None):
    hi = R0 if hi is None else hi; out = {}
    for combo in itertools.product(*[divs_of(P, 1, hi) for P in Ps]):
        d = math.prod(c[0] for c in combo)
        out[d] = math.prod(Fr(m) * (rho - 1) ** (m - 1) / Vs[i] for i, (_, m) in enumerate(combo))
    return out
def edl(R0):
    out = {}; K = len(Ps)
    for i in range(1, K + 1):
        for combo in itertools.product(*[divs_of(Ps[h], 1, R0) for h in range(i - 1)], divs_of(Ps[i - 1], R0 + 1, R0 + 1)):
            d = math.prod(c[0] for c in combo)
            val = Fr(R0 + 1) / math.prod(Vs) / (1 - rho) ** (2 * (K - i)) * \
                  math.prod(Fr(m) * (1 - rho) ** (m - 1) for (_, m) in combo[:-1])
            out[d] = out.get(d, 0) + val
    return out
ok217 = all(full(u, rho) == sum(l * (rho - 1) ** (l - 1) * comb(u, l) for l in range(1, u + 1)) for u in range(0, 30))
check("(2.17) u rho^{u-1} = sum_l l(rho-1)^{l-1} C(u,l), u < 30, rho = 1/3 (exact)", ok217)
okE1 = okE2 = True; negE = False
for R0 in (1, 2):
    cp, cpbad, ed = cprime(R0), cprime(R0, R0 + 1), edl(R0)
    for n in range(1, 60001):
        om = [sum(1 for p in P if n % p == 0) for P in Ps]
        if 0 in om:
            continue
        tr = math.prod(trunc(u, rho, R0) / Vs[i] for i, u in enumerate(om))
        W = math.prod(full(u, rho) / Vs[i] for i, u in enumerate(om))
        okE1 &= tr == sum(c for d, c in cp.items() if n % d == 0)
        negE |= tr != sum(c for d, c in cpbad.items() if n % d == 0)
        okE2 &= abs(W - tr) <= sum(e for d, e in ed.items() if n % d == 0)
check("(E) truncated W(n) = sum_{d|n} c'_d (toy P_1={3,5,7}, P_2={11,..,19}, rho=1/3, R0=1,2, n<=6e4)", okE1)
check("(E) NEG c'_d with omega(d_i) <= R0+1 differs", negE, neg=True)
check("(E) (3.6) |W(n) - sum c'_d| <= sum_{d|n} e_d (same toy data)", okE2)

# (F)
okF = True; negF = False
for d in range(1, 400):
    if mu[d] == 0: continue
    pd = set(factor(d))
    for v in range(1, 300):
        if d * v > N: break
        s = sum(mu[v // a] for a in range(1, v + 1) if v % a == 0 and set(factor(a)) <= pd)
        okF &= mu[d * v] == mu[d] * s
        negF |= mu[d * v] != mu[d] * sum(mu[v // a] for a in range(1, v + 1) if v % a == 0 and d % a == 0)
check("(F) mu(dv) = mu(d) sum_{a|v, p|a=>p|d} mu(v/a), squarefree d < 400, v < 300", okF)
check("(F) NEG a | d only fails", negF, neg=True)

# (G) and (H)
Z = 13; okG = True; negG = False; okH = True; negH = False; okcop = True
qs = [17, 19, 23, 29, 17 * 19]; rs = [1, 3, 5, 15, 3 * 13]; ds = [7, 11, 77, 3, 5 * 7]
for q in qs:
    for r in rs:
        for d in ds:
            x = rnd.randint(20000, 40000); y = rnd.randint(x + 1, 2 * x)
            if y + 2 > N: continue
            lhs = sum(mu[q * r * j + 2] for j in range(x // (q * r) + 1, y // (q * r) + 1)
                      if x < q * r * j <= y and j % 2 and (q * r * j + 2) % d == 0)
            pd = set(factor(d)); m2 = 2 * q * r
            def rhs(mod):
                tot = 0
                for a in range(1, y + 3):
                    if d * a > y + 2: break
                    if not set(factor(a)) <= pd: continue
                    if math.gcd(d * a, m2) != 1: okcop_l[0] = False
                    for t in range(-(-(x + 3) // (d * a)), (y + 2) // (d * a) + 1):
                        if x + 2 < d * a * t <= y + 2 and (d * a * t - q * r - 2) % mod == 0: tot += mu[t]
                return mu[d] * tot
            okcop_l = [True]
            if math.gcd(r, d) == 1:
                okG &= lhs == rhs(m2); negG |= lhs != rhs(q * r)
                okcop &= okcop_l[0] and math.gcd(q * r + 2, m2) == 1
            cnt = sum(1 for k in range(x // q + 1, 2 * x // q + 1) if x < q * k <= 2 * x and k % 2 and k % r == 0 and (q * k + 2) % d == 0)
            if math.gcd(r, d) > 1: okH &= cnt == 0
            else:
                okH &= cnt <= x / (q * r * d) + 1
            negH |= cnt > x / (q * r * d) if math.gcd(r, d) == 1 else False
check("(G) (3.7) exact for R_Z(q)=1, r | prod_{2<p<=13} p, d squarefree, (d,r)=1, random x<y<=2x", okG)
check("(G) (da,2qr)=1 for every d-smooth a, and (qr+2,2qr)=1", okcop)
check("(G) NEG congruence mod qr instead of 2qr fails", negG, neg=True)
check("(H) #{k} <= x/(qrd)+1, and = 0 when (r,d) > 1 (illustration)", okH)
check("(H) NEG (illustration) without the +1 fails somewhere", negH, neg=True)

# (I)
x, U, Z = 4000, 20, 5
G = {n: rnd.randint(-5, 5) for n in range(x + 1, 2 * x + 1)}
qset = [q for q in range(1, U + 1) if mu[q] and RZ(q, Z)]
T1 = sum(mu[q] * math.log(k) * G[q * k] for q in qset for k in range(x // q + 1, 2 * x // q + 1) if RZ(k, Z))
cn = [0] * (2 * x + 2)
for q in qset:
    for k in range(x // q + 1, 2 * x // q + 1):
        if RZ(k, Z): cn[q * k] += mu[q] * G[q * k]
S = [0] * (2 * x + 2)
for n in range(x + 1, 2 * x + 1): S[n] = S[n - 1] + cn[n]
integral = sum(S[n] * math.log((n + 1) / n) for n in range(x + 1, 2 * x))   # S(y) = S(floor y) on [n, n+1)
logq = sum(mu[q] * math.log(q) * G[q * k] for q in qset for k in range(x // q + 1, 2 * x // q + 1) if RZ(k, Z))
rhs = math.log(2 * x) * S[2 * x] - integral - logq
check(f"(I) T_1 = log(2x)S(2x) - int_x^{{2x}} S(y)dy/y - sum mu(q)log q R_Z(q)(...), toy x={x}", abs(T1 - rhs) < 1e-6)
check("(I) NEG dropping the log q term fails", abs(T1 - (rhs + logq)) > 1e-3, neg=True)

# (J)
okJ = Fr(2, 5) - Fr(19, 40) == Fr(-3, 40) and Fr(2, 5) + Fr(1, 20) < Fr(1, 2)
check("(J) 2/5 - 19/40 = -3/40 and 2/5 + 1/20 = 9/20 < 1/2 (exact)", okJ)
for aK in (0.19, 0.199, 0.1999):
    print(f"    a_K = {aK}: 2L^a_K < L^0.24 needs L > 2^(1/(0.24-a_K)) = {2 ** (1 / (0.24 - aK)):.3g}")
def lhs_log(L, C):   # log of L^2 M^{R0+1}/(R0+1)!, M = log L >= sum_{2<p<=Z} 1/p (large L)
    R0 = math.ceil(C * math.log(L)); M = math.log(L)
    return 2 * math.log(L) + (R0 + 1) * math.log(M) - math.lgamma(R0 + 2)
okJ2 = True; negJ2 = False
for A in (1, 5, 20):
    C = next(c / 10 for c in range(28, 10000) if (c / 10) * math.log((c / 10) / math.e) > A + 2)
    for L in (1e6, 1e12, 1e30, 1e100):
        okJ2 &= lhs_log(L, C) <= -A * math.log(L)
        negJ2 |= lhs_log(L, 2.0) > -A * math.log(L)
    print(f"    A = {A}: C = {C}; log(L^2 M^(R0+1)/(R0+1)!)/log L at L=1e30: {lhs_log(1e30, C) / math.log(1e30):.2f}")
check("(J) C log(C/e) > A+2 gives L^2 (log L)^{R0+1}/(R0+1)! <= L^{-A} (A=1,5,20; L=1e6..1e100)", okJ2)
check("(J) NEG C = 2 < e fails", negJ2, neg=True)

# (K) illustrations
okK = True
for ps in ([101, 103], [1009, 1013, 1019]):
    X = 10 ** 4; sm = [1]
    for p in ps:
        new = []
        for a in sm:
            b = a
            while b <= 10 ** 15: new.append(b); b *= p
        sm = new
    tail = sum(1 / a for a in sm if a > X)
    okK &= tail <= X ** -0.5 * math.prod(1 / (1 - p ** -0.5) for p in ps)
    Y = 10 ** 9
    okK &= sum(1 for a in sm if a <= Y) <= Y ** 0.05 * math.prod(1 / (1 - p ** -0.05) for p in ps)
Q = 100_000; tau = [0] * (Q + 1)
for a in range(1, Q + 1):
    for b in range(a, Q + 1, a): tau[b] += 1
okK &= sum(tau[m] ** 2 / m for m in range(1, Q + 1)) <= (math.log(Q) + 1) ** 4
check("(K) Rankin (3.9) for two toy d; sum_{m<=1e5} tau^2/m <= (log Q+1)^4 (illustrations)", okK)

npos = sum(1 for r in RES if not r[2]); nneg = len(RES) - npos
bad = [r[0] for r in RES if not r[1]]
print(f"\nSUMMARY: {npos} positive checks, {nneg} negative controls, {len(bad)} unexpected outcomes; {time.time() - T0:.1f} s")
for b in bad: print("  UNEXPECTED:", b)
