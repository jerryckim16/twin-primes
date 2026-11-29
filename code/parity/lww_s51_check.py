#!/usr/bin/env python3
"""Finite / numerical checks for LWW (arXiv:2610.20242v2), Section 5.1, pp. 61-63: Lemma 5.1 ((5.3)) and
Lemma 5.2 ((5.4), (5.5)), and Remark 5.  Companion to notes/parity-attempts/2026-11-29-lww-s51-lemmas51-52.md.

Run: /usr/bin/python3 -I code/parity/lww_s51_check.py      (pure Python stdlib)

(A) Lemma 5.1, coefficient identity: M_alpha(t) N_beta(t) = sum_{X<u<=4X} c_u u^{it} with c_u as printed
    (1/X normalisation, mn = u, characters mod 7 and 11), and supp c_u in (X, 4X].
    NEG: c_u without the 1/X; "supp c_u in (X, 2X]".
(B) Lemma 5.1, second inequality ("standard divisor function estimate"), via d(n)^2 <= d_4(n) and
    sum_{n<=y} d_4(n) <= y (1 + log y)^3; then sum |c_u|^2 <= Bmax^2 * 4 (1 + log 4X)^3 / X at extremal
    coefficients. NEG: sum_{n<=y} d(n)^2 <= y (1 + log y).
(C) Lemma 5.1, first inequality (Montgomery-Vaughan form), toy: exact integral of |sum a_n n^{it}|^2 over
    (t0, t0+T]; ILLUSTRATIVE explicit constant K = 3*pi in (T + K n) (the constant of [13] was NOT read).
    NEG: the bound without the O(n) term.
(D) Lemma 5.2, combinatorics: parity classes of unit intervals; chosen points 1-separated within a class;
    |u_r - u_s| <= 4W + 2 <= 5W (W = X L^B); sum_{s != r} 1/|u_r - u_s| <= 2 H_R.
    Also any 1-separated set (incl. the integer lattice). NEG: without the parity split; H_R in place of 2 H_R on
    the integer lattice (within one parity class of LWW the points are sparser, so H_R would there still hold).
(E) Lemma 5.2, a_p = p v_p chi(p) p^{i xi}/(2P): |a_p| <= 1 and sum a_p p^{-1+it} = P(t)/2; and the use on
    p. 68-69: v_p = P/p gives P(t) = sum chi(p) p^{i(t+xi)}/p. NEG: a_p without the factor 2.
(F) Lemma 5.2 / (5.5), range 1 explicit: |S_N(u)| <= 3N/sqrt(1+u^2) + 1 + |u| log(2)/2 (Euler-Maclaurin);
    duality toy: sum_r |sum_n a_n n^{iu_r}|^2 <= (max_r sum_s |G_rs|) sum |a_n|^2 for 1-separated u_r.
    NEG: |S_N(u)| <= N/|u| (no Euler-Maclaurin error); duality bound N(1 + 2 H_R) for 0.01-spaced points.
(G) bookkeeping (log domain): MR Lemma 8 in log form gives log(2+|I|) <= C L^{0.9} log L; the "o(1)" of (5.5)
    needs R * T_*^{-1/2} -> 0, i.e. C L^{0.9} log L < L/(2 log^2 L): record the threshold in L (checked at L = 1e200); the dyadic P on
    p. 68 satisfy c L^{1/10} <= log P <= C1 L^{1/5}; Remark 5 exponent: eta = min(1/2, delta^2/324) gives
    9 eta^{3/2} <= eta delta / 2 (audit: the exact exponent is (9/2) eta^{3/2}). Illustration (not a control): log P = L^{0.01}
    leaves R T_*^{-1/2} not yet small at L <= 1e200, although it tends to 0 asymptotically.
"""
import cmath
import math
import random
import time
from math import log, sqrt, pi

T0 = time.time()
rng = random.Random(20261129)
RES = []


def report(name, n, nfail, expect_fail=False, extra=''):
    ok = (nfail > 0) if expect_fail else (nfail == 0)
    RES.append((name, expect_fail, ok))
    tag = 'NEG' if expect_fail else 'POS'
    print(f"[{tag}] {name}: cases={n} failures={nfail}{extra} -> {'as expected' if ok else 'UNEXPECTED'}")


def characters_mod_prime(q):
    """All Dirichlet characters mod prime q as dicts n -> value (0 if q | n)."""
    g = next(g for g in range(2, q) if all(pow(g, (q - 1) // r, q) != 1
                                            for r in range(2, q) if (q - 1) % r == 0 and all(r % s for s in range(2, r))))
    ind = {}
    x = 1
    for e in range(q - 1):
        ind[x] = e
        x = x * g % q
    chars = []
    for j in range(q - 1):
        chars.append(lambda n, j=j: 0 if n % q == 0 else cmath.exp(2j * pi * j * ind[n % q] / (q - 1)))
    return chars


def rand_unit():
    return cmath.exp(2j * pi * rng.random()) * rng.random()


# ---------------------------------------------------------------- (A)
print("(A) Lemma 5.1: M_alpha N_beta = sum c_u u^{it}, supp c_u in (X, 4X]")
nA = fA = 0
negA1 = negA2 = 0
ch7, ch11 = characters_mod_prime(7), characters_mod_prime(11)
for trial in range(40):
    M, N = rng.randrange(20, 60), rng.randrange(20, 60)
    X = M * N
    m0 = rng.randrange(M + 1, 2 * M); m1 = rng.randrange(m0, 2 * M + 1)
    n0 = rng.randrange(N + 1, 2 * N); n1 = rng.randrange(n0, 2 * N + 1)
    IM, IN = range(m0, m1 + 1), range(n0, n1 + 1)
    Cexp = 2.0
    Lfake = 5.0
    al = {m: rand_unit() for m in IM}
    be = {n: rand_unit() * Lfake ** Cexp for n in IN}
    c1, c2 = rng.choice(ch7), rng.choice(ch11)
    c = {}
    for m in IM:
        for n in IN:
            c[m * n] = c.get(m * n, 0) + al[m] * be[n] * c1(m) * c2(n) / X
    if not all(X < u <= 4 * X for u in c):
        fA += 1
    if any(u > 2 * X for u in c):
        negA2 += 1
    for _ in range(5):
        t = rng.uniform(-1e4, 1e4)
        Ma = sum(al[m] * c1(m) * cmath.exp(1j * t * log(m)) for m in IM) / M
        Nb = sum(be[n] * c2(n) * cmath.exp(1j * t * log(n)) for n in IN) / N
        lhs = Ma * Nb
        rhs = sum(cu * cmath.exp(1j * t * log(u)) for u, cu in c.items())
        nA += 1
        if abs(lhs - rhs) > 1e-9 * (1 + abs(lhs)):
            fA += 1
        if abs(lhs - X * rhs) <= 1e-9 * (1 + abs(lhs)):
            pass
        else:
            negA1 += 1
report("(A) M_alpha(t)N_beta(t) = sum_u c_u u^{it}; supp c_u in (X,4X]", nA, fA)
report("(A) NEG c_u without 1/X", nA, negA1, True)
report("(A) NEG 'supp c_u in (X,2X]'", 40, negA2, True)

# ---------------------------------------------------------------- (B)
print("(B) Lemma 5.1 second inequality: d^2 <= d_4, sum d_4 <= y(1+log y)^3, sum |c_u|^2 bound")
Y = 200000
spf = list(range(Y + 1))
for i in range(2, int(Y ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, Y + 1, i):
            if spf[j] == j:
                spf[j] = i
d = [0] * (Y + 1)
d4 = [0] * (Y + 1)
d[1] = d4[1] = 1
for n in range(2, Y + 1):
    p = spf[n]
    k = 0
    m = n
    while m % p == 0:
        m //= p
        k += 1
    d[n] = d[m] * (k + 1)
    d4[n] = d4[m] * (k + 1) * (k + 2) * (k + 3) // 6
fB = 0
negB = 0
S4 = S2 = 0
for n in range(1, Y + 1):
    if d[n] ** 2 > d4[n]:
        fB += 1
    S4 += d4[n]
    S2 += d[n] ** 2
    if S4 > n * (1 + log(n)) ** 3:
        fB += 1
    if S2 > n * (1 + log(n)):
        negB += 1
report("(B) d(n)^2 <= d_4(n) and sum_{n<=y} d_4 <= y(1+log y)^3, all y <= 2e5", 2 * Y, fB)
report("(B) NEG sum_{n<=y} d(n)^2 <= y(1+log y)", Y, negB, True)
nB2 = fB2 = 0
for (M, N) in [(100, 120), (300, 150), (200, 240)]:
    X = M * N
    Bmax = 7.0
    cu = {}
    for m in range(M + 1, 2 * M + 1):
        for n in range(N + 1, 2 * N + 1):
            cu[m * n] = cu.get(m * n, 0) + Bmax / X
    s = sum(v * v for v in cu.values())
    bound = Bmax ** 2 * 4 * (1 + log(4 * X)) ** 3 / X
    nB2 += 1
    if s > bound:
        fB2 += 1
    print(f"   M={M} N={N}: X*sum|c_u|^2/Bmax^2 = {X * s / Bmax ** 2:.2f}, (log 4X)^3 = {log(4 * X) ** 3:.1f}")
report("(B) sum |c_u|^2 <= Bmax^2 4(1+log 4X)^3 / X (extremal alpha=1, beta=Bmax)", nB2, fB2)

# ---------------------------------------------------------------- (C)
print("(C) Lemma 5.1 first inequality, toy (illustrative constant 3*pi; [13] not read)")


def exact_integral(a, t0, T):
    # int_{t0}^{t0+T} |sum a_n n^{it}|^2 dt, exact
    tot = 0
    ns = list(a)
    for m in ns:
        for n in ns:
            if m == n:
                tot += abs(a[m]) ** 2 * T
            else:
                lam = log(m / n)
                tot += a[m] * a[n].conjugate() * (cmath.exp(1j * lam * (t0 + T)) - cmath.exp(1j * lam * t0)) / (1j * lam)
    return tot.real


nC = fC = negC = 0
worst = 0.0
for trial in range(60):
    N0 = rng.randrange(5, 40)
    if trial % 3 == 0:
        a = {n: 1.0 + 0j for n in range(1, N0 + 1)}
    else:
        a = {n: rand_unit() for n in range(rng.randrange(1, N0), N0 + 1)}
    for T in (1.0, 3.0, 10.0, 50.0, 200.0):
        t0 = rng.uniform(-100, 100) if trial % 3 else -T / 2
        I = exact_integral(a, t0, T)
        s2 = sum(abs(v) ** 2 for v in a.values())
        sn = sum(n * abs(v) ** 2 for n, v in a.items())
        worst = max(worst, (I - T * s2) / sn)
        nC += 1
        if I > T * s2 + 3 * pi * sn:
            fC += 1
        if I > T * s2 * (1 + 1e-12):
            negC += 1
print(f"   max over cases of (integral - T sum|a|^2)/sum n|a_n|^2 = {worst:.3f}")
report("(C) int_I |sum a_n n^{it}|^2 <= sum |a_n|^2 (T + 3 pi n)  [illustration]", nC, fC)
report("(C) NEG int <= T sum |a_n|^2 (no O(n) term)", nC, negC, True)

# ---------------------------------------------------------------- (D)
print("(D) Lemma 5.2: parity classes, separation, |u_r-u_s| <= 5W, sum 1/|u_r-u_s| <= 2 H_R")
nD = fD = 0
negD1 = negD2 = 0
for trial in range(300):
    W = rng.choice([2.0, 7.5, 40.0, 500.0])
    jlo, jhi = math.floor(-W) - 1, math.ceil(W)
    js = sorted(rng.sample(range(jlo, jhi + 1), min(jhi - jlo + 1, rng.randrange(2, 60))))
    # keep only intervals [j, j+1] meeting [-W, W]
    js = [j for j in js if j + 1 >= -W and j <= W]
    pts = {}
    for j in js:
        lo, hi = max(j, -W), min(j + 1, W)
        if trial % 4 == 0:
            pts[j] = rng.choice([j, j + 1]) if lo == j and hi == j + 1 else rng.uniform(lo, hi)
        else:
            pts[j] = rng.uniform(lo, hi)
    us = {j: rng.uniform(j, j + 1) if trial % 5 else rng.choice([float(j), float(j + 1)]) for j in js}
    for par in (0, 1):
        cls = [j for j in js if j % 2 == par]
        for arr in (pts, us):
            v = sorted(arr[j] for j in cls)
            R = len(v)
            nD += 1
            bad = False
            for a_, b_ in zip(v, v[1:]):
                if b_ - a_ < 1 - 1e-12:
                    bad = True
            for x_ in v:
                for y_ in v:
                    if abs(x_ - y_) > 4 * W + 2 + 1e-9 or 4 * W + 2 > 5 * W:
                        bad = True
            H = sum(1 / h for h in range(1, R + 1))
            mx = 0
            for r in range(R):
                srow = sum(1 / abs(v[r] - v[s]) for s in range(R) if s != r)
                mx = max(mx, srow)
                if srow > 2 * H + 1e-9:
                    bad = True
            if bad:
                fD += 1
    allv = sorted(pts[j] for j in js)
    if any(b_ - a_ < 1 for a_, b_ in zip(allv, allv[1:])):
        negD1 += 1
# general 1-separated sets (the inequality as LWW use it), including the extremal integer lattice
nD3 = fD3 = 0
for R in range(2, 80):
    for kind in range(3):
        if kind == 0:
            v = [float(i) for i in range(R)]
        elif kind == 1:
            v = sorted(set(rng.uniform(-5, 5) + i * 1.0 for i in range(R)))
            v2 = [v[0]]
            for x_ in v[1:]:
                v2.append(max(x_, v2[-1] + 1.0))
            v = v2
        else:
            v = sorted(i + rng.choice([0.0, 0.5, 1.5]) for i in range(0, 3 * R, 3))
        H = sum(1 / h for h in range(1, R + 1))
        mx = max(sum(1 / abs(v[r] - v[s]) for s in range(R) if s != r) for r in range(R))
        nD3 += 1
        if mx > 2 * H + 1e-9:
            fD3 += 1
        if kind == 0 and R >= 3 and mx > H + 1e-9:
            negD2 += 1
report("(D) same-class points 1-separated; diffs <= 4W+2 <= 5W (W>=2); row sum <= 2H_R", nD, fD)
report("(D) any 1-separated set (incl. integer lattice): row sum <= 2H_R", nD3, fD3)
report("(D) NEG no parity split (all chosen points 1-separated)", 300, negD1, True)
report("(D) NEG row sum <= H_R on the integer lattice", 77, negD2, True)

# ---------------------------------------------------------------- (E)
print("(E) Lemma 5.2: a_p normalisation; use on pp. 68-69 with v_p = P/p")


def primes_in(lo, hi):
    return [p for p in range(max(lo, 2), hi) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


nE = fE = negE = 0
ch13 = characters_mod_prime(13)
for P in (64, 128, 512, 1024):
    allp = primes_in(P, 2 * P + 1)
    Pset = [p for p in allp if p < 2 * P and rng.random() < 0.7]
    for trial in range(10):
        chi = rng.choice(ch13)
        xi = rng.uniform(-50, 50)
        vp = {p: rand_unit() for p in Pset}
        ap = {p: 0 for p in allp}
        for p in Pset:
            ap[p] = p * vp[p] * chi(p) * cmath.exp(1j * xi * log(p)) / (2 * P)
        if any(abs(x) > 1 + 1e-12 for x in ap.values()):
            fE += 1
        if any(abs(2 * x) > 1 + 1e-12 for x in ap.values()):
            negE += 1
        for _ in range(3):
            t = rng.uniform(-1e5, 1e5)
            Pt = sum(vp[p] * chi(p) * cmath.exp(1j * (t + xi) * log(p)) for p in Pset) / P
            lhs = sum(ap[p] * cmath.exp((-1 + 1j * t) * log(p)) for p in allp)
            nE += 1
            if abs(lhs - Pt / 2) > 1e-10:
                fE += 1
            # use on p. 68: v_p = P/p, |v_p| <= 1, and P(t) = sum chi(p) p^{i(t+xi)} / p
            Pt2 = sum((P / p) * chi(p) * cmath.exp(1j * (t + xi) * log(p)) for p in Pset) / P
            direct = sum(chi(p) * cmath.exp(1j * (t + xi) * log(p)) / p for p in Pset)
            if abs(Pt2 - direct) > 1e-10 or any(P / p > 1 for p in Pset) or abs(direct) > 1:
                fE += 1
report("(E) |a_p| <= 1, sum a_p p^{-1+it} = P(t)/2; v_p = P/p in [0,1], |P_{P,xi}| <= 1", nE, fE)
report("(E) NEG a_p without the 2 (|a_p| <= 1 fails)", 40, negE, True)

# ---------------------------------------------------------------- (F)
print("(F) (5.5): explicit range-1 bound for S_N(u); duality toy")


def S_N(N, u):
    return sum(cmath.exp(1j * u * log(n)) for n in range(N + 1, 2 * N + 1))


nF = fF = negF = 0
for N in (50, 200, 1000):
    for _ in range(40):
        u = rng.choice([rng.uniform(1, 10), rng.uniform(10, N), rng.uniform(N, 8 * N), 2 * pi * N * rng.uniform(0.9, 1.1)])
        u *= rng.choice([1, -1])
        s = abs(S_N(N, u))
        nF += 1
        if s > 3 * N / sqrt(1 + u * u) + 1 + abs(u) * log(2) / 2 + 1e-9:
            fF += 1
        if s > N / abs(u):
            negF += 1
report("(F) |S_N(u)| <= 3N/sqrt(1+u^2) + 1 + |u| log2/2", nF, fF)
report("(F) NEG |S_N(u)| <= N/|u|", nF, negF, True)

nF2 = fF2 = negF2 = 0
for trial in range(6):
    N = 300
    R = 20
    spaced = trial % 2 == 0
    if spaced:
        base = sorted(rng.sample(range(-3000, 3000, 2), R))
        u = [b + rng.random() for b in base]           # 1-separated (gaps >= 1)
    else:
        u = [5.0 + 0.01 * r for r in range(R)]         # clustered
    lg = [log(n) for n in range(N + 1, 2 * N + 1)]
    A = [[cmath.exp(1j * ur * l) for l in lg] for ur in u]
    G = [[sum(A[r][k] * A[s][k].conjugate() for k in range(N)) for s in range(R)] for r in range(R)]
    rowmax = max(sum(abs(G[r][s]) for s in range(R)) for r in range(R))
    H = sum(1 / h for h in range(1, R + 1))
    for it_ in range(20):
        if it_ % 2:
            a = [rand_unit() for _ in range(N)]
        else:                                          # aligned with the first point (extremal)
            a = [cmath.exp(-1j * u[0] * l) for l in lg]
        lhs = sum(abs(sum(A[r][k] * a[k] for k in range(N))) ** 2 for r in range(R))
        s2 = sum(abs(x) ** 2 for x in a)
        if spaced:
            nF2 += 1
            if lhs > rowmax * s2 * (1 + 1e-9):
                fF2 += 1
        else:
            if lhs > N * (1 + 2 * H) * s2:
                negF2 += 1
report("(F) duality: sum_r |sum a_n n^{iu_r}|^2 <= (max row sum |G|) sum|a|^2, 1-separated u", nF2, fF2)
report("(F) NEG clustered (0.01-spaced) points: bound N(1+2H_R) sum|a|^2", 60, negF2, True)

# ---------------------------------------------------------------- (G)
print("(G) bookkeeping (log domain)")
nG = fG = negG = 0
thr = {}
for Cc in (1.0, 10.0):
    for e in range(10, 301, 2):
        L = 10.0 ** e
        logR = Cc * L ** 0.9 * log(L)
        ok = logR < L / (2 * log(L) ** 2)
        if ok and Cc not in thr:
            thr[Cc] = e
for Cc, e in thr.items():
    print(f"   C = {Cc}: C L^0.9 log L < L/(2 log^2 L) first holds at L = 1e{e} (asymptotic regime)")
# MR Lemma 8 in log form, constants: T = 2 X L^B + 1 with X <= 2x, V = 2 L^{A1}, log P >= c L^{1/10}
for e in (60, 100, 200):
    L = 10.0 ** e
    for (c, A1, B) in [(0.5, 10, 10), (0.5, 50, 20), (0.1, 30, 5)]:
        logT = L + log(4) + B * log(L)
        logV = log(2) + A1 * log(L)
        logP = c * L ** 0.1
        logI = log(2) + 2 * logV * logT / logP + 2 * logV + 2 * logT / logP * log(logT)   # + O(1)
        nG += 1
        if not logI <= (4 * (A1 + 2) / c) * L ** 0.9 * log(L):
            fG += 1
        if e >= 200 and not logI + 5 - L / (2 * log(L) ** 2) < -10:
            fG += 1
        if logI + 5 - L / (2 * log(L) ** 2) < -10:
            thr.setdefault((c, A1, B), e)
        # NEG: log P = L^{0.01}
        logP2 = L ** 0.01
        logI2 = 2 * logV * logT / logP2 + 2 * logT / logP2 * log(logT)
        if not logI2 - L / (2 * log(L) ** 2) < 0:
            negG += 1
for key, e in sorted(thr.items(), key=str):
    if isinstance(key, tuple):
        print(f"   (c, A1, B) = {key}: R T_*^(-1/2) < e^-10 already at L = 1e{e} (of 1e60, 1e100, 1e200)")
# dyadic P meeting P_1 = (e^{L^a1}, e^{2 L^a1}]: L^{a1} - log 2 < log P <= 2 L^{a1}
for e in (6, 20, 100):
    L = 10.0 ** e
    for a1 in (0.1001, 0.15, 0.1999):
        lo, hi = L ** a1 - log(2), 2 * L ** a1
        nG += 1
        if not (0.5 * L ** 0.1 <= lo and hi <= 2 * L ** 0.2):
            fG += 1
# Remark 5: eta = min(1/2, delta^2/324) => 9 eta^{3/2} <= eta delta/2
for k in range(1, 200):
    delta = k / 200
    eta = min(0.5, delta * delta / 324)
    nG += 1
    if 9 * eta ** 1.5 > eta * delta / 2 * (1 + 1e-12):
        fG += 1
report("(G) log|I| << L^0.9 log L; R T_*^{-1/2} = o(1) (at L = 1e200); dyadic P in range; Remark 5 eta", nG, fG)
print(f"   (G) illustration only (audit F3, Session 65): with log P = L^0.01, R T_*^(-1/2) is not yet small at L <= 1e200 in {negG}/9 cases;"
      " asymptotically it does tend to 0 (L^0.99 = o(L/log^2 L)), so this is NOT a negative control")

pos = sum(1 for r in RES if not r[1])
neg = sum(1 for r in RES if r[1])
bad = sum(1 for r in RES if not r[2])
print(f"\nSUMMARY: {pos} positive checks, {neg} negative controls, unexpected outcomes: {bad}")
print(f"runtime {time.time() - T0:.1f} s")
