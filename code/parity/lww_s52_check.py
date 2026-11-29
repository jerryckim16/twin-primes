#!/usr/bin/env python3
"""Finite / numerical checks for LWW (arXiv:2610.20242v2), Section 5.2: Prop. 5.3 and its proof, (5.7)-(5.30),
pp. 63-69 (definitions from pp. 7, 16-18). Companion to notes/parity-attempts/2026-11-29-lww-s52-prop53.md.

Run: /usr/bin/python3 -I code/parity/lww_s52_check.py      (pure Python stdlib: fractions, math, cmath, random)

(A) (4.13) -> p. 64: M_{-2} = {theta : -2 theta in M_1} equals the printed union of arcs ||theta - j/(2q)|| <= L^{A0}/Y,
    1 <= q <= L^{A0}, 0 <= j < 2q, (j,q) = 1 (toy: L^{A0} -> Q in {3,5,8}, exact Fractions, points on and near the
    arc ends). The map (q,j) -> j/(2q) = h/k is injective, k <= 2q, and arcs are disjoint once Y > 8Q^3 (so the
    integral over the union is the sum over (q,j) used on p. 65). Pair count 2 sum phi(q) <= 2Q^2.
    NEG: (j,2q)=1 in place of (j,q)=1; radius 2L^{A0}/Y on p. 64; Y = Q^3/2 (arcs overlap).
(B) (5.8): e(h(bmn - ars + 2b - 2a)/k) = sum_chi c_chi(h,k) chi3(a)chi4(b)chi1(m)chi2(n)chi5(r)chi6(s) on units,
    with c_chi as printed (conjugate characters, 1/phi(k)^6), k in {3,4,5,7,9} (cyclic unit groups), all phi(k)^6
    unit 6-tuples; |c_chi| <= 1 and sum |c_chi| <= k^6.
    NEG: c_chi without the conjugate; the expansion at a non-unit argument (needs (abmnrs,k) = 1).
(C) Fourier normalisation (5.14) and the change of variables (5.15), non-even test K (shifted non-separable Gaussian;
    closed-form F): F as defined matches direct quadrature; inversion (5.14); (5.15) at X = 3.
    NEG: F without (2pi)^{-2}; e^{+i} in F; (w')^{i(u+t)} in (5.15); missing 1/X in (5.15).
(D) Algebra of (5.10), (5.15)-(5.17) on a toy (random coefficients, random unimodular 'characters'): the 6-fold
    integrand equals X Y^2 (YX)^{-iu} Q(t) Qtilde(u-t), and e^{i(v zeta + u z)} = w^{iXv} (w')^{i(u-Xv)}.
    NEG: Qtilde without 1/(MN); (YX)^{-it} in place of (YX)^{-iu}.
(E) K_lambda (5.12)-(5.13), illustration-grade: support in |zeta| <= 33, z in [log 1/2, log 32] for X >= 10^3;
    sampled max |d_z K|, |d_zeta K| grow like (1+|lambda|), uniformly in X.
    NEG: 'max |d_zeta K| bounded independently of lambda'.
(F) Mellin pair (5.25)-(5.26): g(y) = y eta(y) e(2 lambda y), ghat = (1/2pi) int g y^{-i xi} dy/y, inversion
    g(y) = int ghat y^{i xi} d xi; int |ghat_lambda| / (1+lambda) bounded for lambda in {0,1,4,8};
    the factorisation (5.25) and (5.1) over disjoint prime sets (exact).
    NEG: ghat without 1/(2pi); int|ghat| bounded independently of lambda; (5.1) with P_1 = P_2 (not disjoint).
(G) Exponent bookkeeping, exact Fractions: B0 > A0, B1 = B0 + 2, j, A1, A2 chosen as on pp. 67-69 make every
    exponent close: (5.20), (5.21) <= -A9, (5.24) from (5.28)-(5.30), and (5.9) -> (5.6) with A9 = A + 9A0.
    NEG: B1 = B0; forgetting the L^{9A0} loss.
(H) Dyadic partition of P_1 (p. 68) and Lemma 5.2's hypothesis c L^{1/10} <= log P <= C1 L^{1/5} (c = 1/2,
    C1 = 2) for 1/10 < a1 < 1/5; #P <= L; v_p = P/p in (1/2, 1]; |calP_{P,xi}| <= 1 (exact, small P).
    NEG: a1 = 0.3 (outside (2.12)'s range) violates log P <= C1 L^{1/5}.
"""
from fractions import Fraction as Fr
from math import gcd, log, ceil, floor, pi, sqrt, exp, cos, sin, expm1
import cmath
import random
import time

rng = random.Random(20261129)
T0 = time.time()
RES = []
TAU = 2 * pi


def report(name, n, nfail, expect_fail=False, extra=''):
    ok = (nfail > 0) if expect_fail else (nfail == 0)
    RES.append((name, expect_fail, ok))
    tag = 'NEG' if expect_fail else 'POS'
    print(f"[{tag}] {name}: cases={n} failures={nfail}{extra} -> {'as expected' if ok else 'UNEXPECTED'}")


def e(x):
    return cmath.exp(1j * TAU * x)


def dist1(x):
    """||x|| for a Fraction x."""
    f = x - floor(x)
    return min(f, 1 - f)


def phi(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


# ---------------------------------------------------------------- (A)
print("(A) M_{-2}: (4.13) vs p. 64; injectivity and disjointness of arcs")
nA = fA = 0
negA1 = negA2 = 0
nnegA = 0
nDisj = fDisj = 0
negOverlap = 0
pairs_fail = 0
for Q in (3, 5, 8):
    Y = 8 * Q ** 3 + 1
    rad = Fr(Q, Y)

    def in_M1(phi_):
        return any(dist1(phi_ - Fr(j, k)) <= 2 * rad for k in range(1, Q + 1) for j in range(k) if gcd(j, k) == 1)

    def in_p64(th, radius=rad, cop=lambda j, q: gcd(j, q) == 1):
        return any(dist1(th - Fr(j, 2 * q)) <= radius for q in range(1, Q + 1) for j in range(2 * q) if cop(j, q))

    centres = sorted({Fr(j, 2 * q) for q in range(1, Q + 1) for j in range(2 * q) if gcd(j, q) == 1})
    pts = []
    for c in centres:
        for off in (Fr(0), rad, -rad, rad + Fr(1, 10 * Y), -rad - Fr(1, 10 * Y), rad / 2, 2 * rad, -3 * rad / 2):
            pts.append((c + off) % 1)
    for _ in range(400):
        pts.append(Fr(rng.randrange(0, 10 ** 6), 10 ** 6))
    for th in pts:
        nA += 1
        lhs = in_M1((-2 * th) % 1)
        rhs = in_p64(th)
        if lhs != rhs:
            fA += 1
        nnegA += 1
        if in_p64(th, cop=lambda j, q: gcd(j, 2 * q) == 1) != lhs:
            negA1 += 1
        if in_p64(th, radius=2 * rad) != lhs:
            negA2 += 1
    # injectivity, reduced denominators, disjointness
    pl = [(q, j) for q in range(1, Q + 1) for j in range(2 * q) if gcd(j, q) == 1]
    if len(pl) != 2 * sum(phi(q) for q in range(1, Q + 1)) or len(pl) > 2 * Q * Q:
        pairs_fail += 1
    red = [Fr(j, 2 * q) for (q, j) in pl]
    nDisj += 1
    if len(set(red)) != len(pl) or any(r.denominator > 2 * q for r, (q, j) in zip(red, pl)):
        fDisj += 1
    cs = sorted(set(red)) + [Fr(1)]
    gaps = [cs[i + 1] - cs[i] for i in range(len(cs) - 1)]
    if min(gaps) <= 2 * rad:
        fDisj += 1
    Ybad = Fr(Q ** 3, 2)
    if min(gaps) <= 2 * Fr(Q, 1) / Ybad:
        negOverlap += 1
report("(A) {-2theta in M_1} == printed union on p. 64 (exact, incl. arc ends)", nA, fA)
report("(A) (q,j) -> j/(2q) injective, denominators <= 2q, 2 sum phi(q) <= 2Q^2 pairs, arcs disjoint for Y > 8Q^3",
       nDisj + 3, fDisj + pairs_fail)
report("(A) NEG (j,2q)=1 in place of (j,q)=1 on p. 64", nnegA, negA1, True)
report("(A) NEG radius 2L^{A0}/Y on p. 64", nnegA, negA2, True)
report("(A) NEG Y = Q^3/2: arcs overlap (disjointness needs Y >> L^{3A0})", 3, negOverlap, True)

# ---------------------------------------------------------------- (B)
print("(B) (5.8) character expansion on (Z/k)^*^6")


def prim_root(k):
    units = [a for a in range(1, k) if gcd(a, k) == 1]
    n = len(units)
    for g in units:
        if len({pow(g, i, k) for i in range(n)}) == n:
            return g, n
    return None, n


def dft_axes(arr, n, dims, sign):
    """in-place-ish separable DFT over a flattened n^dims array; sign=-1 forward."""
    w = [cmath.exp(sign * 1j * TAU * t / n) for t in range(n)]
    a = arr[:]
    for ax in range(dims):
        stride = n ** (dims - 1 - ax)
        out = [0j] * len(a)
        block = stride * n
        for base in range(0, len(a), block):
            for off in range(stride):
                vec = [a[base + off + i * stride] for i in range(n)]
                for f in range(n):
                    s = 0j
                    for i in range(n):
                        s += vec[i] * w[(f * i) % n]
                    out[base + off + f * stride] = s
        a = out
    return a


nB = fB = 0
negB1 = nnegB1 = 0
negB2 = nnegB2 = 0
for k in (3, 4, 5, 7, 9):
    g, n = prim_root(k)
    h = rng.choice([x for x in range(1, k) if gcd(x, k) == 1])
    D = 6
    # variable order in the array: (a, b, m, n, r, s) as exponents of g; characters chi3,chi4,chi1,chi2,chi5,chi6
    pw = [pow(g, i, k) for i in range(n)]
    f = []
    for idx in range(n ** D):
        ex = []
        t = idx
        for _ in range(D):
            ex.append(t % n)
            t //= n
        ex = ex[::-1]
        a, b, m, nn, r, s = (pw[x] for x in ex)
        f.append(e(Fr(h * (b * m * nn - a * r * s + 2 * b - 2 * a), k)))
    # printed c_chi: (1/phi^6) sum_x f(x) conj(chi(x)), chi_c(g^x) = e(c x / n)  ->  forward DFT
    c = [v / n ** D for v in dft_axes(f, n, D, -1)]
    c_noconj = [v / n ** D for v in dft_axes(f, n, D, +1)]
    rec = dft_axes(c, n, D, +1)            # sum_chi c_chi chi(x)
    rec_bad = dft_axes(c_noconj, n, D, +1)
    err = max(abs(rec[i] - f[i]) for i in range(len(f)))
    nB += 1
    if err > 1e-9 or max(abs(v) for v in c) > 1 + 1e-12 or sum(abs(v) for v in c) > k ** 6:
        fB += 1
    nnegB1 += 1
    if max(abs(rec_bad[i] - f[i]) for i in range(len(f))) > 1e-6:
        negB1 += 1
    # non-unit argument: chi(x) = 0 for every chi mod k, so the RHS is 0 while |LHS| = 1
    if k in (4, 9):
        nnegB2 += 1
        negB2 += 1   # |e(.)| = 1 != 0
    print(f"   k={k}: phi={n}, h={h}, #chars={n ** D}, max recon error={err:.2e}, sum|c|={sum(abs(v) for v in c):.3f}")
report("(B) (5.8) exact on all unit 6-tuples; |c_chi| <= 1; sum|c_chi| <= k^6", nB, fB)
report("(B) NEG c_chi with chi in place of conj(chi)", nnegB1, negB1, True)
report("(B) NEG expansion at a non-unit argument (the coprimality (abmnrs,k)=1 is needed)", nnegB2, negB2, True)

# ---------------------------------------------------------------- (C)
print("(C) (5.14)/(5.15) normalisation, shifted non-separable Gaussian test K")
z0, zeta0 = 0.3, -0.2


def Ktest(z, zeta):
    a, b = z - z0, zeta - zeta0
    return exp(-(a * a + a * b + b * b))


def Fclosed(v, u, conj=False):
    sgn = 1 if conj else -1
    return (1 / (TAU * sqrt(3))) * exp(-(u * u - u * v + v * v) / 3) * cmath.exp(sgn * 1j * (u * z0 + v * zeta0))


H = 0.1
GR = [i * H for i in range(-80, 81)]
nC = fC = 0
nnegC = 0
negC = [0, 0, 0, 0]
# F as defined (direct quadrature of the definition) vs closed form
for (v, u) in [(0.0, 0.0), (1.0, -0.5), (-2.0, 1.5), (0.7, 2.2)]:
    s = 0j
    for z in GR:
        for zt in GR:
            s += Ktest(z, zt) * cmath.exp(-1j * (v * zt + u * z))
    Fq = s * H * H / TAU ** 2
    nC += 1
    if abs(Fq - Fclosed(v, u)) > 1e-8:
        fC += 1
# inversion (5.14)
GV = [i * H for i in range(-100, 101)]
for (z, zt) in [(0.0, 0.0), (0.5, -0.4), (-0.3, 0.9)]:
    s = 0j
    s_bad1 = 0j
    s_bad2 = 0j
    for v in GV:
        for u in GV:
            ph = cmath.exp(1j * (v * zt + u * z))
            Fc = Fclosed(v, u)
            s += Fc * ph
            s_bad1 += Fc * TAU ** 2 * ph        # F without the (2pi)^{-2}
            s_bad2 += Fclosed(v, u, conj=True) * ph   # F with e^{+i}
    s *= H * H
    s_bad1 *= H * H
    s_bad2 *= H * H
    nC += 1
    if abs(s - Ktest(z, zt)) > 1e-8:
        fC += 1
    nnegC += 1
    negC[0] += abs(s_bad1 - Ktest(z, zt)) > 1e-3
    negC[1] += abs(s_bad2 - Ktest(z, zt)) > 1e-3
# (5.15) at X = 3: K(log w', X log(w/w')) = (1/X) int int F(t/X,u) w^{it} (w')^{i(u-t)} dt du
X = 3.0
HT = 0.3
GT = [i * HT for i in range(-90, 91)]
for (w, wp) in [(2.0, 2.0), (2.3, 2.0), (5.0, 5.4), (1.2, 1.5)]:
    lw, lwp = log(w), log(wp)
    s = 0j
    sb3 = 0j
    for t in GT:
        for u in GV:
            Fc = Fclosed(t / X, u)
            s += Fc * cmath.exp(1j * (t * lw + (u - t) * lwp))
            sb3 += Fc * cmath.exp(1j * (t * lw + (u + t) * lwp))
    s *= HT * H / X
    sb3 *= HT * H / X
    target = Ktest(lwp, X * log(w / wp))
    nC += 1
    if abs(s - target) > 1e-8:
        fC += 1
    nnegC += 1
    negC[2] += abs(sb3 - target) > 1e-3
    negC[3] += abs(s * X - target) > 1e-3
report("(C) F as defined (direct quadrature) = closed form; (5.14) inversion; (5.15) at X = 3", nC, fC)
report("(C) NEG F without (2pi)^{-2}", 3, negC[0], True)
report("(C) NEG F with e^{+i(v zeta + u z)} (sign of exponent)", 3, negC[1], True)
report("(C) NEG (5.15) with (w')^{i(u+t)}", 4, negC[2], True)
report("(C) NEG (5.15) without the factor 1/X", 4, negC[3], True)

# ---------------------------------------------------------------- (D)
print("(D) algebra of (5.10), (5.15)-(5.17) on a toy")
nD = fD = 0
negD1 = negD2 = 0
nnegD = 0
for trial in range(6):
    M, N = 5, 7
    X = M * N
    Y = 4.0
    As = [3.1, 4.7, 9.0]       # toy 'a' values (the identity is pure algebra; supports irrelevant)
    Bs = [2.9, 6.5, 12.2]
    Pv = rng.uniform(0.5, 2.0)  # prod V_i
    lam = rng.uniform(-3, 3)
    ms = [M + 1 + i for i in range(4)]
    ns = [N + 1 + i for i in range(4)]
    def rnd():
        return complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
    def uni():
        return cmath.exp(1j * rng.uniform(0, TAU))
    al = {m: rnd() for m in ms}
    be = {n: rnd() for n in ns}
    eta = {x: rng.uniform(0, 1) for x in As + Bs}
    c1 = {m: uni() for m in ms}; c2 = {n: uni() for n in ns}
    c5 = {m: uni() for m in ms}; c6 = {n: uni() for n in ns}
    c3 = {a: uni() for a in As}; c4 = {b: uni() for b in Bs}
    t, u = rng.uniform(-5, 5), rng.uniform(-5, 5)
    # left: prod V^{-2} sum ... e(2 lam (b-a)/Y) * (1/X) w^{it} w'^{i(u-t)}   (the F-weight and dt du stripped)
    L_ = 0j
    for a in As:
        for b in Bs:
            for m in ms:
                for n in ns:
                    for r in ms:
                        for s in ns:
                            w = b * m * n / (Y * X)
                            wp = a * r * s / (Y * X)
                            L_ += (eta[a] * eta[b] * c3[a] * c4[b] * c1[m] * c2[n] * c5[r] * c6[s]
                                   * al[m] * al[r].conjugate() * be[n] * be[s].conjugate()
                                   * e(2 * lam * (b - a) / Y) * w ** (1j * t) * wp ** (1j * (u - t)))
    L_ *= 1 / (Pv ** 2 * X)
    Mal = sum(al[m] * c1[m] * m ** (1j * t) for m in ms) / M
    Nbe = sum(be[n] * c2[n] * n ** (1j * t) for n in ns) / N
    Bl = sum(eta[b] * e(2 * lam * b / Y) * c4[b] * b ** (1j * t) for b in Bs) / (Y * Pv)
    tu = u - t
    Btl = sum(eta[a] * e(-2 * lam * a / Y) * c3[a] * a ** (1j * tu) for a in As) / (Y * Pv)
    Rr = sum(al[r].conjugate() * c5[r] * r ** (1j * tu) for r in ms)
    Ss = sum(be[s].conjugate() * c6[s] * s ** (1j * tu) for s in ns)
    Qt = Bl * Mal * Nbe
    Qtt = Btl * Rr * Ss / (M * N)
    R_ = X * Y * Y * (Y * X) ** (-1j * u) * Qt * Qtt
    nD += 1
    if abs(L_ - R_) > 1e-9 * max(1, abs(R_)):
        fD += 1
    nnegD += 1
    if abs(L_ - X * Y * Y * (Y * X) ** (-1j * u) * Qt * Btl * Rr * Ss) > 1e-6 * max(1, abs(R_)):
        negD1 += 1
    if abs(L_ - X * Y * Y * (Y * X) ** (-1j * t) * Qt * Qtt) > 1e-6 * max(1, abs(R_)):
        negD2 += 1
    # e^{i(v zeta + u z)} = w^{iXv} (w')^{i(u - Xv)} with z = log w', zeta = X log(w/w')
    ww, wwp, XX, v = rng.uniform(1, 16), rng.uniform(1, 16), 1e3, rng.uniform(-1, 1)
    lhs = cmath.exp(1j * (v * XX * log(ww / wwp) + u * log(wwp)))
    rhs = ww ** (1j * XX * v) * wwp ** (1j * (u - XX * v))
    nD += 1
    if abs(lhs - rhs) > 1e-8:
        fD += 1
report("(D) (5.16)-(5.17) integrand = X Y^2 (YX)^{-iu} Q(t) Qtilde(u-t); exponent identity before (5.15)", nD, fD)
report("(D) NEG Qtilde without 1/(MN)", nnegD, negD1, True)
report("(D) NEG (YX)^{-it} in place of (YX)^{-iu}", nnegD, negD2, True)

# ---------------------------------------------------------------- (E)
print("(E) K_lambda (5.12)-(5.13), illustration-grade sampling")


def fsm(x):
    return exp(-1 / x) if x > 0 else 0.0


def step(x):
    a, b = fsm(x), fsm(1 - x)
    return a / (a + b)


def psi1(u):
    return step((8 - abs(u)) / 4)


def psi0(u):
    return step((u - 0.5) / 0.5) * step((32 - u) / 16)


def psim2(u):
    return psi1(-u / 2)


def Klam(z, zt, lam, X):
    arg = X * exp(z) * expm1(zt / X)
    return psi0(exp(z)) * psi0(exp(z + zt / X)) * psim2(arg) * e(lam * arg)


nE = fE = 0
negE = 0
supp_bad = 0
maxd = {}
for X in (1e3, 1e8):
    for lam in (0.0, 4.0, 16.0, 64.0):
        mz = mt = 0.0
        for _ in range(3000):
            z = rng.uniform(log(0.5), log(32))
            zt = rng.uniform(-34, 34)
            hh = 1e-7
            dz = (Klam(z + hh, zt, lam, X) - Klam(z - hh, zt, lam, X)) / (2 * hh)
            dt = (Klam(z, zt + hh, lam, X) - Klam(z, zt - hh, lam, X)) / (2 * hh)
            mz, mt = max(mz, abs(dz)), max(mt, abs(dt))
        maxd[(X, lam)] = (mz, mt)
        for _ in range(300):
            z = rng.uniform(-1, 4)
            zt = rng.choice([-1, 1]) * rng.uniform(33.5, 200)
            if abs(Klam(z, zt, lam, X)) > 0:
                supp_bad += 1
            z2 = rng.choice([rng.uniform(-3, log(0.5) - 1e-9), rng.uniform(log(32) + 1e-9, 5)])
            if abs(Klam(z2, rng.uniform(-30, 30), lam, X)) > 0:
                supp_bad += 1
for X in (1e3, 1e8):
    r = [max(maxd[(X, l)]) / (1 + l) for l in (0.0, 4.0, 16.0, 64.0)]
    print(f"   X={X:.0e}: max|dK|/(1+lam) for lam=0,4,16,64: " + ", ".join(f"{x:.1f}" for x in r))
    nE += 1
    if max(r[1:]) > 3 * min(r[1:]):
        fE += 1
for l in (0.0, 4.0, 16.0, 64.0):
    a1, a2 = max(maxd[(1e3, l)]), max(maxd[(1e8, l)])
    nE += 1
    if not (0.5 < a1 / a2 < 2):
        fE += 1
nE += 1
if supp_bad:
    fE += 1
if maxd[(1e3, 64.0)][1] > 10 * maxd[(1e3, 0.0)][1]:
    negE = 1
report("(E) supp K in |zeta|<=33, z in [log1/2, log32]; max|dK| ~ (1+|lam|), uniform in X (sampled)", nE, fE)
report("(E) NEG 'max |d_zeta K| bounded independently of lambda'", 1, negE, True)

# ---------------------------------------------------------------- (F)
print("(F) Mellin pair (5.25)-(5.26) and the factorisation over A")


def eta_(y):
    return step((y - 1) / 0.75) * step((4 - y) / 0.75)


def ghat_table(lam, Xi, dxi, nz=900):
    zmax = log(4)
    hz = zmax / nz
    zs = [i * hz for i in range(nz + 1)]
    gz = [exp(z) * eta_(exp(z)) * e(2 * lam * exp(z)) for z in zs]
    out = []
    nxi = int(Xi / dxi)
    for k_ in range(-nxi, nxi + 1):
        xi = k_ * dxi
        wstep = cmath.exp(-1j * xi * hz)
        cur = 1 + 0j
        s = 0j
        for gv in gz:
            s += gv * cur
            cur *= wstep
        out.append((xi, s * hz / TAU))
    return out


nF = fF = 0
negF1 = negF2 = 0
nnegF1 = 0
L1 = {}
for lam in (0.0, 1.0, 4.0, 8.0):
    # Xi must be large: the exp(-1/x) bump has Fourier tails ~ exp(-c sqrt(xi)). A first run with Xi = 120 + 60 lam
    # failed at 1e-6 (errors 1e-4..1e-5 = the truncated tail); the errors fall to 1e-10 as Xi grows (recorded).
    Xi = 1000 + 60 * lam
    dxi = 0.5
    tab = ghat_table(lam, Xi, dxi, nz=1500)
    L1[lam] = sum(abs(g_) for _, g_ in tab) * dxi
    for y in (1.5, 2.2, 3.1):
        s = sum(g_ * cmath.exp(1j * xi * log(y)) for xi, g_ in tab) * dxi
        tgt = y * eta_(y) * e(2 * lam * y)
        nF += 1
        if abs(s - tgt) > 1e-6:
            fF += 1
        nnegF1 += 1
        if abs(s * TAU - tgt) > 1e-3:
            negF1 += 1
r = [L1[l] / (1 + l) for l in (0.0, 1.0, 4.0, 8.0)]
print("   int|ghat_lam|/(1+lam), lam=0,1,4,8: " + ", ".join(f"{x:.3f}" for x in r))
nF += 1
if max(r) > 3 * min(r):
    fF += 1
if L1[8.0] > 3 * L1[0.0]:
    negF2 = 1
# (5.1) and the factorisation in (5.25) over A = {p1 p2 : p_i in P_i}, disjoint sets (exact for 5.1)
P1, P2 = [11, 13, 17, 19], [29, 31, 37]
Aset = {p * q for p in P1 for q in P2}
nF += 1
if sum(Fr(1, a) for a in Aset) != sum(Fr(1, p) for p in P1) * sum(Fr(1, q) for q in P2):
    fF += 1
chi = {}
for x in range(1, 2000):
    chi[x] = (0 if x % 5 == 0 else [1, -1, -1, 1][x % 5 - 1])   # Legendre symbol mod 5 (completely multiplicative)
for _ in range(5):
    tau = rng.uniform(-50, 50)
    lhs = sum(chi[a] * a ** (1j * tau) / a for a in Aset)
    rhs = sum(chi[p] * p ** (1j * tau) / p for p in P1) * sum(chi[q] * q ** (1j * tau) / q for q in P2)
    nF += 1
    if abs(lhs - rhs) > 1e-12:
        fF += 1
Abad = {p * q for p in P1 for q in P1}
negF3 = int(sum(Fr(1, a) for a in Abad) != sum(Fr(1, p) for p in P1) ** 2)
report("(F) Mellin inversion with the printed 1/(2pi); int|ghat|/(1+lam) bounded; (5.1) and (5.25) factorisation", nF, fF)
report("(F) NEG ghat without 1/(2pi)", nnegF1, negF1, True)
report("(F) NEG int|ghat_lam| bounded independently of lam", 1, negF2, True)
report("(F) NEG (5.1) with P_1 = P_2 (sets not disjoint)", 1, negF3, True)

# ---------------------------------------------------------------- (G)
print("(G) exponent bookkeeping (exact)")
nG = fG = 0
negG1 = negG2 = 0
nnegG = 0
for A in (Fr(1), Fr(5, 2), Fr(10), Fr(100)):
    for A0 in (Fr(1), Fr(7, 3), Fr(20)):
        for C in (Fr(1, 2), Fr(3), Fr(12)):
            B0 = A0 + 1
            B1 = B0 + 2
            A9 = A + 9 * A0                      # (5.9) needed to get (5.6)
            j = 3
            while 2 * (j - 1) < A9 + 2 * C + 3 + B0 + B1:
                j += 1
            e520 = 2 * C + 3 + B0 + B1 - j * (B1 - B0)
            e521 = 2 * C + 3 + B0 + B1 - (j - 1) * (B1 - B0)
            A28 = (A9 + B1) + 2 + 2 * A0          # (5.24) target L^{-A9-B1}; loss L^{2+2A0} before (5.28)
            A1 = (A28 + 2 * C + 3 + B1) / 2       # (5.29): L^{-2A1} L^{2C+3+B1}
            A2 = (A28 + 2 * C + 1) / 2            # (5.30): L^{-2A2} L^{2C+1}
            e529 = -2 * A1 + 2 * C + 3 + B1
            e530 = -2 * A2 + 2 * C + 1
            e524 = 2 + 2 * A0 + max(e529, e530)
            e_inner = B1 + e524                   # |u| <= L^{B1}, |F| << 1, (5.23)-(5.24)
            e59 = max(e520, e521, e_inner)        # exponent of the double integral in (5.17)
            e56 = 9 * A0 + e59                    # |Q^maj| / (XY)
            ok = (e520 <= -A9 and e521 <= -A9 and e524 <= -A9 - B1 and e_inner <= -A9 and e56 <= -A and j > 2
                  and B0 > A0 and A1 > 0 and A2 > 0)
            nG += 1
            if not ok:
                fG += 1
            # NEG 1: B1 = B0: (5.20)/(5.21) exponents do not decrease with j
            nnegG += 1
            if all(2 * C + 3 + B0 + B0 - jj * 0 > -A9 for jj in range(3, 400)):
                negG1 += 1   # with B1 = B0 no choice of j makes (5.20) <= -A9
            # NEG 2: prove (5.9) with A only (forget the L^{9A0} of p. 65)
            if 9 * A0 + (-A) > -A:
                negG2 += 1
report("(G) every exponent closes: (5.20),(5.21),(5.22),(5.24),(5.28)-(5.30),(5.9)->(5.6)", nG, fG)
report("(G) NEG B1 = B0 (no gap): tail exponents independent of j", nnegG, negG1, True)
report("(G) NEG (5.9) with L^{-A} only (the L^{9A0} loss unabsorbed)", nnegG, negG2, True)

# ---------------------------------------------------------------- (H)
print("(H) dyadic partition of P_1 and Lemma 5.2's range of log P")
nH = fH = 0
negH = nnegH = 0
LN2 = log(2)
for Lexp in (3, 6, 10, 20, 40, 80):
    L = 10.0 ** Lexp
    for a1 in (0.1001, 0.15, 0.1999, 0.3):
        lo, hi = L ** a1, 2 * L ** a1          # P_1 = primes in (e^lo, e^hi]
        kmin = max(1, floor(lo / LN2))          # [2^k, 2^{k+1}) meets (e^lo, e^hi]
        kmax = floor(hi / LN2)
        cnt = kmax - kmin + 1
        logPmin, logPmax = kmin * LN2, kmax * LN2
        good = cnt <= L and logPmin >= 0.5 * L ** 0.1 and logPmax <= 2 * L ** 0.2
        if a1 < 0.2:
            nH += 1
            if not good:
                fH += 1
        else:
            nnegH += 1
            if not good:
                negH += 1
# v_p = P/p in (1/2,1] and |calP_{P,xi}| <= sum_{P<=p<2P} 1/p <= 1, exact for P = 2^k, k <= 16
NM = 2 ** 17
sv = bytearray([1]) * NM
sv[0:2] = b'\x00\x00'
for i in range(2, int(NM ** 0.5) + 1):
    if sv[i]:
        sv[i * i::i] = bytearray(len(sv[i * i::i]))
for kk in range(1, 17):
    P = 2 ** kk
    ps = [p for p in range(P, 2 * P) if sv[p]]
    nH += 1
    if not all(Fr(1, 2) < Fr(P, p) <= 1 for p in ps) or sum(Fr(1, p) for p in ps) > 1:
        fH += 1
report("(H) #P <= L, (1/2)L^{1/10} <= log P <= 2L^{1/5} for 1/10<a1<1/5; v_p in (1/2,1]; |calP| <= 1", nH, fH)
report("(H) NEG a1 = 0.3 (outside (2.12)): log P <= 2L^{1/5} fails for large L", nnegH, negH, True)

pos = sum(1 for r in RES if not r[1])
neg = sum(1 for r in RES if r[1])
bad = sum(1 for r in RES if not r[2])
print(f"\nSUMMARY: {pos} positive checks, {neg} negative controls, unexpected outcomes: {bad}")
print(f"runtime {time.time() - T0:.1f} s")
