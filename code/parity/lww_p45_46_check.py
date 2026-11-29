#!/usr/bin/env python3
"""Finite / exact checks for LWW (arXiv:2610.20242v2), Prop. 4.5(ii) / (4.96), pp. 37 and 45-46.
Companion to notes/parity-attempts/2026-11-29-lww-p45-46-prop45ii.md.

Run: /usr/bin/python3 -I code/parity/lww_p45_46_check.py     (pure Python, fractions; no numpy/sympy)

(A) p. 46, F_1 and H_{1,p}, exact (Fractions), toy K = 1, J = 1, P_1 = {3,5,7,11}, all 2,304 line tuples,
    rho in {1/4, 1/9} (sqrt rho rational): z0 = (1,0), z1 = (h,k) primitive with h odd; p = (p1,p2), p' = (p1,p'),
    D = p1, b = p2, a = p'.
    (A1) rho^{(w(z0)+w(z1))/2} = prod_p (1 - H_{1,p}(l_p)) for every l;
    (A2) 0 <= H_{1,p} < 1 and (1/(p+1)) sum_l H_{1,p}(l) <= 2/(p+1) (exact value 2(1-sqrt rho)/(p+1) or (1-rho)/(p+1));
    (A3) F_1(l) = C * prod_{p|abD} 1[l_p = lambda_p] * prod_{p !| abD} (1 - H_{1,p}(l_p)) with a constant C in [0,1],
         and the l-average of F_1 equals the closed product form;
    (A4) truncation at B (q !| abD): pointwise |F_1 - F_{1,<B}| <= F_{1,0} e_B(H) and, on average,
         <= C (sum_{q !| abD} 2/(q+1))^B / B!.
    NEG: H with exponent m instead of m/2; "average H <= 1/(p+1)" at rho = 1/9; e_{B+1} in place of e_B.
(B) p. 35 / (4.88) main term, exact enumeration over SL2(Z/2S), S in {3,5,7,15,21}: the map g0 -> (l_p(g0))_{p|S},
    l_p = {u0 xi1 - 2 c0 xi2 = 0}, restricted to first column = (1,1) mod 2, hits EVERY line tuple exactly
    2 prod p(p-1) times, i.e. density 1/(3 prod (p+1)) of |SL2(Z/2S)|. (This is the fact that lets (4.88) be
    applied with arbitrary line tuples, and the F_1 -> Sigma_l F_1 / prod(p+1) step of p. 46.)
    NEG: density 1/(3 prod p).
(C) pp. 35-37, 45-46 geometry, exact: det g~ = 1; g~z0 = (u,(u-v)/2) in Omega' <=> (s,t0) in [1,16]x[1,2]
    (so B_0's z0-condition is vacuous); r_{g~z0} = tau(w0)/tau(z0) = -2r mod 1 for every complement w0;
    g~z1 in Omega' <=> (4.105) for z1 (with tau(z1) > 0); and then |h| <= 16 + 2|k|.
    Integer P: g' = g~(u,v,c/u) in SL2(Z), g'z0 = TP, r_{TP} (from (4.25) directly) = -2c/u mod 1,
    [z0]_p = l_p(g') <=> p | u.
    NEG: r_{g~z0} = +2r; Omega' with u + 2v in place of u - 2v.
(D) p. 46, boundary equations for B_1: a tau(w0)/tau(z0) = n +- theta is -2ar = n -+ theta + integer; exact count of
    roots in [0,1) is 4|a| for 0 < theta < 1/2, and the (4.26)-type indicator ||m(-2r)|| > theta is constant between
    consecutive roots (exact rational sampling). Variant at (g~z1, p'): on {tau(z1) >= 1/16} the root count per
    (a, theta) is <= 2(2X+3), X = 16|a|(|w1|+2|w2|) (p. 41 bound), never degenerate.
    NEG: "<= 2|a| roots" for the z0 equations.
(E) bookkeeping (floats, log domain): log S <= (K(J+2)+B) 2 L^{0.2} <= 3 L^{0.95} (p. 46); ell-side truncation
    (2K)^B/B! <= exp(-L^{3/4}); (z1,p,p') count x weights x that tail; P-side error exp(O(L^{0.95})) x^{-c/8}
    <= x^{-c/16} for c = 1/1000 at L = 10^100, 10^200 (asymptotic; NOT at L = 10^30, recorded).
    NEG: B = ceil(L^{1/2}) (tail not <= exp(-L^{3/4})); B = ceil(L^{0.8}) (log S not o(L^{0.98})).
(F) illustration only (not counted): V(y) = sum_{e^y < p <= e^{2y}} 1/p for y = 2..8 against log 2.
"""
from fractions import Fraction as Fr
from itertools import product as iproduct, combinations, permutations
from math import gcd, log, ceil, floor, lgamma, factorial, exp
import random
import time

rng = random.Random(20261129)
T0 = time.time()
RES = []


def report(name, n, nfail, expect_fail=False, extra=''):
    ok = (nfail > 0) if expect_fail else (nfail == 0)
    RES.append((name, expect_fail, ok))
    tag = 'NEG' if expect_fail else 'POS'
    print(f"[{tag}] {name}: cases={n} failures={nfail}{extra} -> {'as expected' if ok else 'UNEXPECTED'}")


def line_of(z, p):
    """[z]_p in P^1(F_p): 'inf' for (0,1), else xi with z ~ (1, xi). z primitive => z !== 0 mod p."""
    z1, z2 = z[0] % p, z[1] % p
    assert (z1, z2) != (0, 0)
    if z1 == 0:
        return 'inf'
    return (z2 * pow(z1, -1, p)) % p


def lines(p):
    return ['inf'] + list(range(p))


def esym(xs, k):
    """elementary symmetric polynomial e_k(xs), exact."""
    e = [Fr(1)] + [Fr(0)] * k
    for x in xs:
        for j in range(k, 0, -1):
            e[j] += e[j - 1] * x
    return e[k]


# ---------------------------------------------------------------- (A)
print("(A) F_1, H_{1,p}, truncation (p. 46), toy K=1, J=1, P_1 = {3,5,7,11}")
PR = [3, 5, 7, 11]
ALL_L = list(iproduct(*[lines(p) for p in PR]))
nA = fA = 0
nA2 = fA2 = 0
nA4 = fA4 = 0
negA1 = nnegA1 = 0
negA2 = nnegA2 = 0
negA3 = nnegA3 = 0
for s in (Fr(1, 2), Fr(1, 3)):           # sqrt(rho)
    rho = s * s
    configs = []
    for (p1, p2, pp) in permutations(PR, 3):
        configs.append((p1, p2, pp))
    rng.shuffle(configs)
    for (p1, p2, pp) in configs[:6]:
        D, b, a = p1, p2, pp
        for trial in range(3):
            # z1 = (h,k): primitive, h odd; usually D | k (else F_1 == 0), sometimes not
            while True:
                k = rng.randrange(-60, 61)
                if trial < 2:
                    k = D * rng.randrange(-12, 13)
                h = rng.randrange(-61, 62)
                if h % 2 == 1 and gcd(h, k) == 1:
                    break
            z0, z1 = (1, 0), (h, k)
            L0 = {p: line_of(z0, p) for p in PR}
            L1 = {p: line_of(z1, p) for p in PR}
            abD = {D, a, b}
            # (A2) per-prime H and its average
            for p in PR:
                Hs = [1 - s ** ((l == L0[p]) + (l == L1[p])) for l in lines(p)]
                avg = sum(Hs) / (p + 1)
                exact = (1 - rho) / (p + 1) if L0[p] == L1[p] else 2 * (1 - s) / (p + 1)
                nA2 += 1
                if not (all(0 <= x < 1 for x in Hs) and avg <= Fr(2, p + 1) and avg == exact):
                    fA2 += 1
                nnegA2 += 1
                if avg > Fr(1, p + 1):
                    negA2 += 1
            # constant C and target lines lambda_p for p | abD
            lam = {}
            C = Fr(1)
            dead = False
            for p in abD:
                need = []
                if p in (D, b):
                    need.append(L0[p])
                if p in (D, a):
                    need.append(L1[p])
                if len(set(need)) > 1:
                    dead = True
                lam[p] = need[0]
                C *= s ** ((need[0] == L0[p]) + (need[0] == L1[p]))
            qs = [p for p in PR if p not in abD]
            totF = Fr(0)
            totFB = {B: Fr(0) for B in range(0, 4)}
            totE = {B: Fr(0) for B in range(0, 5)}
            for ell in ALL_L:
                lp = dict(zip(PR, ell))
                ind = all(lp[p] == L0[p] for p in (D, b)) and all(lp[p] == L1[p] for p in (D, a))
                w = sum(lp[p] == L0[p] for p in PR) + sum(lp[p] == L1[p] for p in PR)
                F1 = s ** w if ind else Fr(0)
                Hl = {p: 1 - s ** ((lp[p] == L0[p]) + (lp[p] == L1[p])) for p in PR}
                prodH = Fr(1)
                for p in PR:
                    prodH *= (1 - Hl[p])
                nA += 1
                # (A1)
                if s ** w != prodH:
                    fA += 1
                # NEG A1: exponent m instead of m/2
                prodH2 = Fr(1)
                for p in PR:
                    prodH2 *= rho ** ((lp[p] == L0[p]) + (lp[p] == L1[p]))
                nnegA1 += 1
                if prodH2 != s ** w:
                    negA1 += 1
                # (A3) pointwise factorisation
                F0 = (C if (not dead and all(lp[p] == lam[p] for p in abD)) else Fr(0))
                rest = Fr(1)
                for q in qs:
                    rest *= (1 - Hl[q])
                if F1 != F0 * rest:
                    fA += 1
                totF += F1
                xs = [Hl[q] for q in qs]
                for B in range(0, 4):
                    FB = F0 * sum((-1) ** kk * esym(xs, kk) for kk in range(B))
                    totFB[B] += FB
                    nA4 += 1
                    if abs(F1 - FB) > F0 * esym(xs, B):
                        fA4 += 1
                    nnegA3 += 1
                    if abs(F1 - FB) > F0 * esym(xs, B + 1):
                        negA3 += 1
            Ntot = 1
            for p in PR:
                Ntot *= (p + 1)
            avgF = totF / Ntot
            closed = C if not dead else Fr(0)
            for p in abD:
                closed /= (p + 1)
            for q in qs:
                avgH = (1 - rho) / (q + 1) if L0[q] == L1[q] else 2 * (1 - s) / (q + 1)
                closed *= (1 - avgH)
            if avgF != closed:
                fA += 1
            sig = sum(Fr(2, q + 1) for q in qs)
            for B in range(0, 4):
                diff = abs(avgF - totFB[B] / Ntot)
                nA4 += 1
                bound = (C if not dead else 0) * sig ** B / factorial(B)
                for p in abD:
                    bound /= (p + 1)
                if diff > bound:
                    fA4 += 1
report("(A1)+(A3) rho^{(w0+w1)/2} = prod(1-H); F_1 = C prod_{abD} 1[l=lambda] prod(1-H); avg F_1 closed form", nA, fA)
report("(A2) 0 <= H < 1, avg H <= 2/(p+1), exact avg", nA2, fA2)
report("(A4) |F_1 - F_{1,<B}| <= F_{1,0} e_B pointwise; avg diff <= C (sum 2/(q+1))^B/B!", nA4, fA4)
report("(A) NEG H with exponent m (not m/2)", nnegA1, negA1, True)
report("(A) NEG avg H <= 1/(p+1) (fails for rho = 1/9 when [z0]!=[z1])", nnegA2, negA2, True)
report("(A) NEG bound by e_{B+1} instead of e_B", nnegA3, negA3, True)

# ---------------------------------------------------------------- (B)
print("(B) equidistribution of (l_p(g0))_{p|S} over g0 in SL2(Z/2S), first column (1,1) mod 2")
nB = fB = 0
negB = nnegB = 0
for S in (3, 5, 7, 15, 21):
    m = 2 * S
    ps = [p for p in (3, 5, 7) if S % p == 0]
    hist = {}
    total_sl2 = 0
    rngm = range(m)
    for u0 in rngm:
        for c0 in rngm:
            if gcd(gcd(u0, c0), m) != 1:
                continue
            for v0 in rngm:
                for d0 in rngm:
                    if (u0 * d0 - c0 * v0) % m != 1:
                        continue
                    total_sl2 += 1
                    if u0 % 2 == 1 and v0 % 2 == 1:
                        # l_p(g0) = {u0 xi1 - 2 c0 xi2 = 0} = span of (2 c0, u0)
                        key = tuple(line_of((2 * c0, u0), p) for p in ps)
                        hist[key] = hist.get(key, 0) + 1
    target = 2
    sl2 = 6
    ntup = 1
    prodp = 1
    for p in ps:
        target *= p * (p - 1)
        sl2 *= p * (p * p - 1)
        ntup *= (p + 1)
        prodp *= p
    nB += 1
    ok = (total_sl2 == sl2 and len(hist) == ntup and all(v == target for v in hist.values()))
    dens = Fr(target, sl2)
    ok = ok and dens == Fr(1, 3 * ntup)
    if not ok:
        fB += 1
    nnegB += 1
    if dens != Fr(1, 3 * prodp):
        negB += 1
    print(f"   S={S}: |SL2(Z/{m})|={total_sl2} (6 prod p(p^2-1) = {sl2}); line tuples hit {len(hist)}/{ntup}; "
          f"counts {sorted(set(hist.values()))} (2 prod p(p-1) = {target})")
report("(B) every line tuple hit exactly 2 prod p(p-1) times; density 1/(3 prod(p+1))", nB, fB)
report("(B) NEG density 1/(3 prod p)", nnegB, negB, True)

# ---------------------------------------------------------------- (C)
print("(C) geometry: g~, Omega', r_{g~z0}, (4.105) for z1, integer P")


def gt(u, v, r):
    return ((u, -2 * u * r), ((u - v) / 2, r * (v - u) + 1 / u))


def mv(g, z):
    return (g[0][0] * z[0] + g[0][1] * z[1], g[1][0] * z[0] + g[1][1] * z[1])


def in_omega_p(x, A, N, plus=False):
    # Omega' = {(x1,x2): A <= x1 <= 16A, N <= x1 - 2 x2 <= 2N}, A = d0 Y M
    second = x[0] + 2 * x[1] if plus else x[0] - 2 * x[1]
    return A <= x[0] <= 16 * A and N <= second <= 2 * N


def frac(x):
    return x - floor(x)


nC = fC = 0
negC = nnegC = 0
A_, N_ = Fr(1000), Fr(700)          # toy d0 Y M and N
for _ in range(3000):
    s_ = Fr(rng.randrange(1, 4000), 200)          # s in (0, 20)
    t_ = Fr(rng.randrange(1, 600), 200)           # t0 in (0, 3)
    r = Fr(rng.randrange(0, 997), 997)
    u, v = A_ * s_, N_ * t_
    g = gt(u, v, r)
    nC += 1
    bad = False
    if g[0][0] * g[1][1] - g[0][1] * g[1][0] != 1:
        bad = True
    gz0 = mv(g, (1, 0))
    if gz0 != (u, (u - v) / 2):
        bad = True
    if in_omega_p(gz0, A_, N_) != (1 <= s_ <= 16 and 1 <= t_ <= 2):
        bad = True
    # r_{g~z0} for several complements w0 = (m, 1): tau(w0)/tau(z0) = m - 2r
    for mm in (-3, 0, 2, 7):
        tau_w = mm - 2 * r
        if frac(tau_w / 1) != frac(-2 * r):
            bad = True
        nnegC += 1
        if frac(tau_w) != frac(2 * r):
            negC += 1
    # z1 = (h,k): (4.105)
    k = rng.randrange(-40, 41)
    h = rng.randrange(-90, 91)
    tau = h - 2 * r * k
    gz1 = mv(g, (h, k))
    if gz1[0] != u * tau:
        bad = True
    # second Omega' coordinate equals v tau - 2k/u
    if gz1[0] - 2 * gz1[1] != v * tau - 2 * Fr(k) / u:
        bad = True
    inside = in_omega_p(gz1, A_, N_)
    if tau > 0:
        cond = (1 / tau <= s_ <= 16 / tau) and \
               (1 / tau + 2 * Fr(k) / (A_ * N_ * s_ * tau) <= t_ <= 2 / tau + 2 * Fr(k) / (A_ * N_ * s_ * tau))
        if inside != cond:
            bad = True
    elif inside:
        bad = True
    # tau(z1) in [1/16,16] needs BOTH g~z1 in Omega' and s in [1,16] (i.e. g~z0 in Omega'); a first version
    # tested it without s in [1,16] and failed once (s = 11/200): our error, not LWW's (B_0 contains both)
    if inside and 1 <= s_ <= 16 and not (Fr(1, 16) <= tau <= 16 and abs(h) <= 16 + 2 * abs(k)):
        bad = True
    # NEG: Omega' with u + 2v
    nnegC += 1
    if in_omega_p(gz0, A_, N_, plus=True) != (1 <= s_ <= 16 and 1 <= t_ <= 2):
        negC += 1
    if bad:
        fC += 1
# integer P
nC2 = fC2 = 0
for _ in range(3000):
    while True:
        uu = rng.randrange(1, 3000) * 2 + 1
        vv = rng.randrange(1, 3000) * 2 + 1
        if gcd(uu, vv) == 1:
            break
    # c, d with uu d - vv c = 1, 0 <= c < uu
    c = (-pow(vv, -1, uu)) % uu
    d = (1 + vv * c) // uu
    assert uu * d - vv * c == 1 and 0 <= c < uu
    g = gt(Fr(uu), Fr(vv), Fr(c, uu))
    gp = ((uu, -2 * c), ((uu - vv) // 2, d - c))
    bad = any(g[i][j] != gp[i][j] for i in range(2) for j in range(2))
    TP = (uu, Fr(uu - vv, 2))
    if mv(g, (1, 0)) != TP:
        bad = True
    # r_{TP} from (4.25): complement (c', d') with P1 d' - P2 c' = 1 for TP = (uu, (uu-vv)/2)
    P1, P2 = uu, (uu - vv) // 2
    cc = (-pow(P2 % P1, -1, P1)) % P1 if P1 > 1 else 0
    dd = Fr(1 + P2 * cc, P1)
    if dd.denominator != 1:
        bad = True
    if frac(Fr(cc, P1)) != frac(Fr(-2 * c, uu)):
        bad = True
    for p in (3, 5, 7, 11, 13):
        lp = line_of((2 * c, uu), p)           # l_p(g') = span(2c, u)
        if (line_of((1, 0), p) == lp) != (uu % p == 0):
            bad = True
    nC2 += 1
    if bad:
        fC2 += 1
report("(C) det g~ = 1; g~z0 in Omega' <=> cube; r_{g~z0} = -2r; (4.105) for z1; |h| <= 16+2|k|", nC, fC)
report("(C) integer P: g' = g~(u,v,c/u), g'z0 = TP, r_{TP} = -2c/u, [z0]_p = l_p(g') <=> p | u", nC2, fC2)
report("(C) NEG r_{g~z0} = +2r; Omega' with u+2v", nnegC, negC, True)

# ---------------------------------------------------------------- (D)
print("(D) boundary equations for B_1 (z0) and for the (g~z1, p') variant")
nD = fD = 0
negD = nnegD = 0
for _ in range(300):
    a = rng.choice([-1, 1]) * rng.randrange(1, 40)
    th = Fr(rng.randrange(1, 499), 1000)       # 0 < theta < 1/2
    roots = set()
    for n in range(-2 * abs(a) - 3, 2 * abs(a) + 4):
        for sg in (1, -1):
            r = Fr(n + sg * th, -2 * a)
            if 0 <= r < 1:
                roots.add(r)
    nD += 1
    bad = len(roots) != 4 * abs(a)
    # constancy of ||a(-2r)|| > theta between consecutive roots
    rs = sorted(roots) + [Fr(1)]
    prev = Fr(0)
    for rr in rs:
        if rr > prev:
            vals = set()
            for jj in range(1, 6):
                x = prev + (rr - prev) * Fr(jj, 6)
                y = frac(-2 * a * x)
                vals.add(min(y, 1 - y) > th)
            if len(vals) > 1:
                bad = True
        prev = rr
    if bad:
        fD += 1
    nnegD += 1
    if len(roots) > 2 * abs(a):
        negD += 1
# Moebius variant
nD2 = fD2 = 0
for _ in range(300):
    while True:
        h = rng.randrange(-60, 61)
        k = rng.randrange(-30, 31)
        if gcd(h, k) == 1 and k != 0:
            break
    # w with h w2 - k w1 = 1
    g_, x_, y_ = 0, 0, 0
    # extended gcd
    def egcd(A, B):
        if B == 0:
            return (A, 1, 0)
        g2, x2, y2 = egcd(B, A % B)
        return (g2, y2, x2 - (A // B) * y2)
    g_, x_, y_ = egcd(h, -k)        # h x - k y = g_ = +-1
    w1, w2 = y_ * g_, x_ * g_
    assert h * w2 - k * w1 == 1
    a = rng.choice([-1, 1]) * rng.randrange(1, 30)
    th = Fr(rng.randrange(1, 499), 1000)
    X = 16 * abs(a) * (abs(w1) + 2 * abs(w2))
    cnt = 0
    bad = False
    for n in range(-X - 60, X + 61):
        for sg in (1, -1):
            rhs = n + sg * th
            # a (w1 - 2 r w2) = rhs (h - 2 r k)  <=>  r (2 rhs k - 2 a w2) = rhs h - a w1
            coef = 2 * rhs * k - 2 * a * w2
            cst = rhs * h - a * w1
            if coef == 0:
                if cst == 0:
                    bad = True          # degenerate
                continue
            r = cst / coef
            if 0 <= r < 1 and h - 2 * r * k >= Fr(1, 16):
                cnt += 1
                if abs(n) > X + 1:
                    bad = True
    if cnt > 2 * (2 * X + 3):
        bad = True
    nD2 += 1
    if bad:
        fD2 += 1
report("(D) z0: exactly 4|a| roots of ||-2ar|| = theta in [0,1); indicator constant between roots", nD, fD)
report("(D) z1 variant: never degenerate, roots only for |n| <= X+1, count <= 2(2X+3)", nD2, fD2)
report("(D) NEG '<= 2|a| roots' for the z0 equations", nnegD, negD, True)

# ---------------------------------------------------------------- (E)
print("(E) bookkeeping (log domain)")
nE = fE = 0
negE = nnegE = 0
for Lexp in (8, 12, 20, 30):
    L = 10.0 ** Lexp
    J = floor(L ** 0.01)
    B = ceil(L ** 0.75)
    for K in (1, 3, 10):
        for rho in (0.25, 0.9):
            nE += 1
            bad = False
            logS = (K * (J + 2) + B) * 2 * L ** 0.2
            if not logS <= 3 * L ** 0.95:          # << L^0.95, hence <= C L^0.98 as (4.84) needs
                bad = True
            # ell-side tail: (sum 2/(q+1))^B / B! <= (2K)^B/B!  (V_i <= 1)
            logtail = B * log(2 * K) - lgamma(B + 1)
            if not logtail <= -L ** 0.75:
                bad = True
            # (z1, p, p') count and weights: log d0 <= 2KJ L^0.2, log Y <= 2K L^0.2, |P_i| <= e^{2L^0.2}
            logd0Y = 2 * K * J * L ** 0.2 + 2 * K * L ** 0.2
            logcount = 2 * (log(64) + logd0Y) + K * (J + 2) * 2 * L ** 0.2
            logweight = K * (J + 2) * log(2) + K * (J + 1) * log(1 / rho)
            if not logcount + logweight + logtail <= -0.5 * L ** 0.75:
                bad = True
            if bad:
                fE += 1
            # NEG 1: B = ceil(L^{1/2})
            B2 = ceil(L ** 0.5)
            nnegE += 1
            if B2 * log(2 * K) - lgamma(B2 + 1) > -L ** 0.75:
                negE += 1
            # NEG 2: B = ceil(L^{0.8}) -> log S not o(L^0.98)
            B3 = ceil(L ** 0.8)
            nnegE += 1
            if (K * (J + 2) + B3) * 2 * L ** 0.2 > L ** 0.98:
                negE += 1
# P-side error: #terms exp(B (log(4K) + 2 L^0.2)) times x^{-c/8} <= x^{-c/16}, x = e^L, c = 1/1000
notes = []
for Lexp in (30, 100, 200):
    L = 10.0 ** Lexp
    B = ceil(L ** 0.75)
    K = 10
    lognterms = log(B) + B * (log(4 * K) + 2 * L ** 0.2)
    c = 1e-3
    ok = lognterms - c * L / 8 <= -c * L / 16
    notes.append((Lexp, ok))
    if Lexp >= 100:
        nE += 1
        if not ok:
            fE += 1
print("   P-side error exp(O(L^0.95)) x^{-c/8} <= x^{-c/16} with c = 1/1000, K = 10:",
      ", ".join(f"L=1e{e}: {'yes' if o else 'no'}" for e, o in notes),
      "(asymptotic only; 'x sufficiently large' is astronomically large here)")
report("(E) log S <= 3 L^0.95; (2K)^B/B! <= e^{-L^{3/4}}; count x weight x tail; P-side error (L >= 1e100)", nE, fE)
report("(E) NEG B = L^{1/2} (no e^{-L^{3/4}}); B = L^{0.8} (log S > L^{0.98})", nnegE, negE, True)

# ---------------------------------------------------------------- (F) illustration
print("(F) illustration (not counted): V(y) = sum_{e^y < p <= e^{2y}} 1/p vs log 2 = 0.6931")
NMAX = int(exp(16)) + 1
sv = bytearray([1]) * (NMAX + 1)
sv[0:2] = b'\x00\x00'
for i in range(2, int(NMAX ** 0.5) + 1):
    if sv[i]:
        sv[i * i::i] = bytearray(len(sv[i * i::i]))
for y in range(2, 9):
    lo, hi = int(exp(y)), int(exp(2 * y))
    V = sum(1.0 / p for p in range(lo + 1, hi + 1) if sv[p])
    print(f"   y={y}: V={V:.4f}  V-log2={V - log(2):+.4f}")

pos = sum(1 for r in RES if not r[1])
neg = sum(1 for r in RES if r[1])
bad = sum(1 for r in RES if not r[2])
print(f"\nSUMMARY: {pos} positive checks, {neg} negative controls, unexpected outcomes: {bad}")
print(f"runtime {time.time() - T0:.1f} s")
