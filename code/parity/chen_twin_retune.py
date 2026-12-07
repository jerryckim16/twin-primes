#!/usr/bin/env python3
"""Card M follow-up (2026-12-07): twin Chen re-tune, run 1 of 2.

Runs with /usr/bin/python3 -I.  Deterministic.  Needs mpmath, numpy, scipy.
Labels: Computed (this script) / Claimed (preprint numbers used as controls only).

Parts
  A. Linear-sieve functions F, f (Jurkat-Richert normalization F(s)=2e^g/s on (0,3], f=0 on (0,2]):
     A1 mpmath Chebyshev-spectral recursion (dps 40), A2 independent numpy grid DDE + Richardson.
  B. Twin level caps: Lichtman arXiv:2309.08522v1 (6.2), (6.4) with alpha=0 (|a|=2), theta in {0, 7/32}.
  C. CONTROL: reproduce printed twin components of R. Li arXiv:2405.05727v4 Sect. 5 (pp. 13-16)
     with our own code (one-dimensional and two-dimensional pieces, and the 3-dim G2 of (49)).
  D. Twin quadratic weight (WZS weight (5.1)-(5.2), arXiv:2612.04863v1 p. 18) with twin class endpoints:
     combinatorial Lemma 5.1-type check for the re-tuned classes (exhaustive over occupation vectors).
Everything prints PASS/FAIL lines; the summary counts them.
"""
import math, time, itertools, sys
import numpy as np
from scipy import integrate
import mpmath as mp

T0 = time.time()
NPASS = NFAIL = 0


def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(("PASS " if ok else "FAIL ") + name + ("  [" + info + "]" if info else ""))


EG = math.exp(0.57721566490153286061)  # e^gamma

# ============================================================ A1. spectral recursion (mpmath)
mp.mp.dps = 40
NCH = 56
SMAX = 64  # pieces [n, n+1] for n < SMAX; beyond SMAX use F = f = 1 (super-exponentially small error)
_xs = [mp.cos(mp.pi * j / NCH) for j in range(NCH + 1)]  # Chebyshev-Lobatto nodes on [-1,1]


def _vals_to_coef(vals):
    N = NCH
    c = []
    for k in range(N + 1):
        s = mp.mpf(0)
        for j in range(N + 1):
            w = mp.mpf(1) / 2 if j in (0, N) else mp.mpf(1)
            s += w * vals[j] * mp.cos(mp.pi * j * k / N)
        s *= mp.mpf(2) / N
        if k in (0, N):
            s /= 2
        c.append(s)
    return c


def _clenshaw(c, x):
    b1 = b2 = mp.mpf(0)
    for ck in reversed(c[1:]):
        b1, b2 = 2 * x * b1 - b2 + ck, b1
    return x * b1 - b2 + c[0]


def _antideriv(c):
    """Chebyshev coefficients of the antiderivative vanishing at x=-1 (in x)."""
    N = len(c) - 1
    cc = list(c) + [mp.mpf(0), mp.mpf(0)]
    C = [mp.mpf(0)] * (N + 2)
    for k in range(1, N + 2):
        ckm1 = cc[k - 1] * (2 if k - 1 == 0 else 1)
        C[k] = (ckm1 - cc[k + 1]) / (2 * k)
    # fix constant so that value at x=-1 is 0
    v = sum(((-1) ** k) * C[k] for k in range(1, N + 2))
    C[0] = -v
    return C


def build_pieces():
    """Return dicts Fp[n], fp[n] of Chebyshev coefficient lists on [n,n+1] (variable x in [-1,1], s=n+(x+1)/2)."""
    Fp, fp = {}, {}
    e = mp.e ** mp.euler
    for n in range(1, 3):  # F = 2e^g/s on [1,3]
        Fp[n] = _vals_to_coef([2 * e / (n + (x + 1) / 2) for x in _xs])
    for n in range(0, 2):
        fp[n] = [mp.mpf(0)] * (NCH + 1)
    Fp[0] = None
    for n in range(2, SMAX):
        # s f(s) = n f(n) + int_n^s F(t-1) dt ;  F piece on [n-1,n]
        if n >= 2:
            A = _antideriv(Fp[n - 1])  # in x; dt = dx/2
            nf_n = 0 if n == 2 else n * _clenshaw(fp[n - 1], mp.mpf(1))
            vals = [(nf_n + _clenshaw(A, x) / 2) / (n + (x + 1) / 2) for x in _xs]
            fp[n] = _vals_to_coef(vals)
        if n >= 3:
            A = _antideriv(fp[n - 1])
            nF_n = n * _clenshaw(Fp[n - 1], mp.mpf(1))
            vals = [(nF_n + _clenshaw(A, x) / 2) / (n + (x + 1) / 2) for x in _xs]
            Fp[n] = _vals_to_coef(vals)
    return Fp, fp


t1 = time.time()
FP, FPL = build_pieces()
print(f"A1 spectral pieces built (N={NCH}, dps={mp.mp.dps}, s<= {SMAX}) in {time.time()-t1:.1f}s")

# float64 copies for fast vectorized evaluation
FPc = {n: np.array([float(v) for v in FP[n]]) for n in FP if FP[n] is not None}
fPc = {n: np.array([float(v) for v in FPL[n]]) for n in FPL}


def _evalpieces(P, s, low_formula, low_cut):
    s = np.asarray(s, dtype=float)
    out = np.ones_like(s)
    m = s <= low_cut
    out[m] = low_formula(s[m])
    big = s >= SMAX
    out[big] = 1.0
    mid = (~m) & (~big)
    if np.any(mid):
        sm = s[mid]
        n = np.floor(sm).astype(int)
        x = 2 * (sm - n) - 1
        res = np.empty_like(sm)
        for k in np.unique(n):
            sel = n == k
            res[sel] = np.polynomial.chebyshev.chebval(x[sel], P[k])
        out[mid] = res
    return out


def Fv(s):
    return _evalpieces(FPc, s, lambda u: 2 * EG / u, 3.0)


def fv(s):
    return _evalpieces(fPc, s, lambda u: np.zeros_like(u), 2.0)


def F1(s):
    return float(Fv(np.array([s]))[0])


def f1(s):
    return float(fv(np.array([s]))[0])


# ---- A0: closed forms on [3,5]/[2,4] (Literature: standard; e.g. Li p.7 DDE) vs A1
e = mp.e ** mp.euler
for s in [mp.mpf('2.5'), mp.mpf('3.7'), mp.mpf('3.99')]:
    ex = 2 * e * mp.log(s - 1) / s
    check(f"A0 f({float(s)}) closed form 2e^g log(s-1)/s", abs(f1(float(s)) - float(ex)) < 1e-13,
          f"{f1(float(s)):.15f}")
for s in [mp.mpf('3.5'), mp.mpf('4.6')]:
    ex = 2 * e / s * (1 + mp.quad(lambda t: mp.log(t - 1) / t, [2, s - 1]))
    check(f"A0 F({float(s)}) closed form", abs(F1(float(s)) - float(ex)) < 1e-13, f"{F1(float(s)):.15f}")
# high-precision self-consistency: continuity at integer joints (spectral pieces)
mx = 0
for n in range(3, 30):
    a = _clenshaw(FP[n - 1], mp.mpf(1)); b = _clenshaw(FP[n], mp.mpf(-1))
    c = _clenshaw(FPL[n - 1], mp.mpf(1)); d = _clenshaw(FPL[n], mp.mpf(-1))
    mx = max(mx, abs(a - b), abs(c - d))
check("A1 joints continuous to 1e-30", mx < mp.mpf('1e-30'), mp.nstr(mx, 3))
# DDE residual check at random points: (sF)'(s) = f(s-1), (sf)' = F(s-1) via mp.diff
mx = 0
for s in [mp.mpf(v) for v in ('4.3', '5.71', '7.2', '9.9', '13.4')]:
    def gF(u):
        n = int(mp.floor(u)); x = 2 * (u - n) - 1
        return u * _clenshaw(FP[n], x)
    def gf(u):
        n = int(mp.floor(u)); x = 2 * (u - n) - 1
        return u * _clenshaw(FPL[n], x)
    n1 = int(mp.floor(s - 1)); x1 = 2 * (s - 1 - n1) - 1
    mx = max(mx, abs(mp.diff(gF, s) - _clenshaw(FPL[n1], x1)), abs(mp.diff(gf, s) - _clenshaw(FP[n1], x1)))
check("A1 DDE residual < 1e-25", mx < mp.mpf('1e-25'), mp.nstr(mx, 3))
# monotone limits: F decreasing to 1, f increasing to 1
grid = np.linspace(0.5, 40, 4000)
FF, ff = Fv(grid), fv(grid)
check("A1 F decreasing, f nondecreasing, f<=1<=F", bool(np.all(np.diff(FF) <= 1e-15) and np.all(np.diff(ff) >= -1e-15)
                                                         and np.all(ff <= 1 + 1e-15) and np.all(FF >= 1 - 1e-15)))
check("A1 |F-1|,|f-1| < 1e-20 at s=40", abs(float(_clenshaw(FP[40], mp.mpf(-1))) - 1) < 1e-20 and
      abs(float(_clenshaw(FPL[40], mp.mpf(-1))) - 1) < 1e-20,
      f"F(40)-1={mp.nstr(_clenshaw(FP[40], mp.mpf(-1))-1, 3)}, f(40)-1={mp.nstr(_clenshaw(FPL[40], mp.mpf(-1))-1, 3)}")


# ============================================================ A2. independent grid DDE (numpy) + Richardson
def grid_dde(h, smax=16.0):
    n = int(round(smax / h)); s = np.arange(n + 1) * h
    G = np.zeros(n + 1); g = np.zeros(n + 1)  # G = sF, g = sf
    one = int(round(1 / h)); i2 = int(round(2 / h)); i3 = int(round(3 / h))
    G[: i3 + 1] = 2 * EG  # sF = 2e^g on (0,3]
    g[: i2 + 1] = 0.0
    for i in range(i2 + 1, n + 1):
        # sf(s_i) = sf(s_{i-1}) + int F(t-1) dt (trapezoid), F(t-1) = G[i-one]/s[i-one]
        Fa = G[i - 1 - one] / s[i - 1 - one]; Fb = G[i - one] / s[i - one]
        g[i] = g[i - 1] + h * (Fa + Fb) / 2
        if i > i3:
            fa = g[i - 1 - one] / s[i - 1 - one]; fb = g[i - one] / s[i - one]
            G[i] = G[i - 1] + h * (fa + fb) / 2
    return s, G, g


def a2_values(pts):
    outF, outf = [], []
    res = {}
    for h in (1 / 400, 1 / 800, 1 / 1600):
        s, G, g = grid_dde(h)
        idx = [int(round(p / h)) for p in pts]
        res[h] = (np.array([G[i] / s[i] for i in idx]), np.array([g[i] / s[i] for i in idx]))
    # Richardson (trapezoid, error O(h^2))
    Fr = (4 * res[1 / 1600][0] - res[1 / 800][0]) / 3
    fr = (4 * res[1 / 1600][1] - res[1 / 800][1]) / 3
    return Fr, fr


pts = [2.5, 3.25, 4.0, 4.75, 5.5, 6.0, 7.25, 8.5, 10.0, 12.0]
Fr, fr = a2_values(pts)
dF = np.max(np.abs(Fr - Fv(np.array(pts)))); df = np.max(np.abs(fr - fv(np.array(pts))))
check("A2 grid DDE (Richardson) agrees with A1 to 2e-7", max(dF, df) < 2e-7, f"max dF={dF:.1e}, df={df:.1e}")
print("   F(4),f(4),F(6),f(6) =", F1(4.0), f1(4.0), F1(6.0), f1(6.0))


# ============================================================ B. twin level caps (Lichtman (6.2),(6.4), alpha=0)
def cap1(t, th):
    """Lichtman (6.2) with alpha=0 (|a|=2): min((1+t)/2, (1-(3/2-2th)t)/(1+th), 1-3t/2)."""
    return min((1 + t) / 2, (1 - (1.5 - 2 * th) * t) / (1 + th), 1 - 1.5 * t)


def psi(a, b):
    return a if a >= b else 0.0


def wcap(t1, t2, t3, th):
    return psi(min(((5 - 4 * th) - (3 - 4 * th) * t3) / (8 - 6 * th), (5 - 3 * t3) / 8, 1 - 2 * t2), (1 + t1) / 2)


def cap3(t1, t2, t3, th):
    """Lichtman (6.4), alpha=0; valid for t1 <= mu = (1-th)/(4-3th)."""
    c = cap1
    return max(c(t1, th), c(t2, th), c(t1 + t2, th), c(t1 + t2 + t3, th), wcap(t1, t2, t3, th), wcap(t1, t3, t2, th),
               psi(c(t1 + t3, th), t1 + 2 * t2 + t3), psi(c(t2 + t3, th), 2 * t1 + t2 + t3))


from fractions import Fraction as Fr_


def cap1_exact(t, th):
    return min((1 + t) / 2, (1 - (Fr_(3, 2) - 2 * th) * t) / (1 + th), 1 - Fr_(3, 2) * t)


th7 = Fr_(7, 32)
check("B (32-34t)/39 is Lichtman's middle entry at theta=7/32",
      all((1 - (Fr_(3, 2) - 2 * th7) * t) / (1 + th7) == (32 - 34 * t) / 39 for t in [Fr_(k, 97) for k in range(50)]))
check("B balance point theta=7/32: 25/107; theta=0: 1/4",
      cap1_exact(Fr_(25, 107), th7) == (1 + Fr_(25, 107)) / 2 == (32 - 34 * Fr_(25, 107)) / 39
      and cap1_exact(Fr_(1, 4), 0) == Fr_(5, 8))
check("B r=0 level with u=1/500 (Li Lemma 2.3): w(t,t,1/500) at theta=0 = 2497/4000",
      abs(wcap(1 / 500, 1 / 500, 1 / 500, 0.0) - 2497 / 4000) < 1e-15)
check("B theta=7/32 peak level 66/107", cap1_exact(Fr_(25, 107), th7) == Fr_(66, 107))
# negative control: Goldbach entry 57/64-3t/2 (alpha=1) must differ from the twin cap at t=0.3
check("B control: alpha=1 Goldbach cap differs from twin cap at t=0.3",
      abs(min(0.65, (32 - 34 * .3) / 39, 57 / 64 - .45) - cap1(.3, 7 / 32)) > 1e-3)

# ============================================================ C. CONTROL: R. Li twin components (Claimed numbers)
quad = lambda fn, a, b, **kw: integrate.quad(fn, a, b, limit=400, epsabs=1e-13, epsrel=1e-12, **kw)[0]

# (51),(52)  p. 16
S9 = 12 / EG * quad(lambda t: F1(t) / (24 - t), (11 / 20 - 29 / 100) * 12, (4 / 7 - 2 / 7) * 12, points=[3.0])
S10 = 12 / EG * quad(lambda t: F1(t) / (11 / 20 * 12 - t), (11 / 20 - 1 / 3) * 12, (11 / 20 - 29 / 100) * 12, points=[3.0])
check("C Li (51) S9' <= 0.111039", 0 < 0.111039 - S9 < 2e-6, f"ours {S9:.7f}")
check("C Li (52) S10' <= 1.169696", 0 < 1.169696 - S10 < 2e-6, f"ours {S10:.7f}")
# (44)-(46) given printed G2 < 5.81637
G2p = 5.81637
S12 = G2p / EG * quad(lambda t: math.log(2 - 3 / (t + 1)) / t, 2, 11)
S13 = G2p / EG * quad(lambda t: math.log(2.5 - 3.5 / (t + 1)) / t, 2.5, 6.2)
S14 = G2p / EG * quad(lambda t: math.log(t - 1) / t, 2, 2.5)
check("C Li (44) S12' = 1.960955 (with printed G2 upper bound; diff < 3e-6)", abs(1.960955 - S12) < 3e-6, f"ours {S12:.7f}")
check("C Li (45) S13' = 1.699112 (with printed G2 upper bound; diff < 3e-6)", abs(1.699112 - S13) < 3e-6, f"ours {S13:.7f}")
check("C Li (46) S14' <= 0.152213 (with printed G2; 6-digit rounding)", abs(0.152213 - S14) < 1e-6, f"ours {S14:.7f}")

# (41) S5' >= 0.282826, one-variable cap theta=0 at the larger prime t2
th0 = 0.0
def s5_inner(t1):
    hi = min(2 / 7, 17 / 42 - t1)
    return quad(lambda t2: f1(12 * (cap1(t2, th0) - t1 - t2)) / (t1 * t2), 1 / 4, hi, points=[])
S5 = 12 / EG * quad(s5_inner, 1 / 12, 1 / 7.2)
check("C Li (41) S5' >= 0.282826", 0 <= S5 - 0.282826 < 2e-6, f"ours {S5:.7f}")
S5_7 = 12 / EG * quad(lambda t1: quad(lambda t2: f1(12 * (cap1(t2, 7 / 32) - t1 - t2)) / (t1 * t2), 1 / 4,
                                       min(2 / 7, 17 / 42 - t1)), 1 / 12, 1 / 7.2)
print(f"   (41) with theta=7/32 caps instead: {S5_7:.6f}  (control: theta matters)")
check("C control: theta=7/32 gives a different (smaller) S5'", S5_7 < S5 - 1e-3)

print(f"[time so far {time.time()-T0:.1f}s]")


# ---- vectorized caps (alpha = 0) for the 3-dimensional Buchstab pieces
def cap1v(t, th):
    return np.minimum(np.minimum((1 + t) / 2, (1 - (1.5 - 2 * th) * t) / (1 + th)), 1 - 1.5 * t)


def psiv(a, b):
    return np.where(a >= b, a, 0.0)


def wcapv(t1, t2, t3, th):
    return psiv(np.minimum(np.minimum(((5 - 4 * th) - (3 - 4 * th) * t3) / (8 - 6 * th), (5 - 3 * t3) / 8), 1 - 2 * t2),
                (1 + t1) / 2)


def cap3v(t1, t2, t3, th):
    c = cap1v
    r = np.maximum.reduce([c(t1, th), c(t2, th), c(t1 + t2, th), c(t1 + t2 + t3, th), wcapv(t1, t2, t3, th),
                           wcapv(t1, t3, t2, th), psiv(c(t1 + t3, th), t1 + 2 * t2 + t3),
                           psiv(c(t2 + t3, th), 2 * t1 + t2 + t3)])
    return r


rng_chk = np.random.default_rng(7)
tt = np.sort(rng_chk.uniform(0.002, 0.25, (2000, 3)), axis=1)[:, ::-1]
mism = max(abs(cap3v(tt[i, 0], tt[i, 1], tt[i, 2], 0.0) - cap3(tt[i, 0], tt[i, 1], tt[i, 2], 0.0)) for i in range(2000))
check("B vectorized cap3 = scalar cap3 (2000 random ordered triples)", mism < 1e-15)


def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return (a + b) / 2 + (b - a) / 2 * x, (b - a) / 2 * w


def buchstab3(Z, lower, th, n=120, u=1 / 500, lev0=None, method="gl", nqmc=2 ** 20, seed=0):
    """Li's (37)/(38)/(49) shape, in units where the e^{-gamma} factor is NOT included:
         lower=True : 500 f(500 lev0) - 500 int F(500(V(t,u,u)-t))/t + 500 intint f(500(V(t1,t2,u)-t1-t2))/(t1t2)
                      - intintint F((V(t1,t2,t3)-t1-t2-t3)/t3)/(t1 t2 t3^2)
         lower=False: same with F <-> f  (G2 of (49)).
       All t in [u, Z], ordered t1 >= t2 >= t3.  The all-ones part telescopes to exactly 1/Z (Buchstab identity,
       checked symbolically below); we integrate only the deviations (g-1), which vanish for arguments >= SMAX."""
    m, M = (fv, Fv) if lower else (Fv, fv)
    if lev0 is None:
        lev0 = float(wcapv(np.array(u), np.array(u), np.array(u), th))
    L = math.log(Z / u)
    D0 = 500 * (float(m(np.array([500 * lev0]))[0]) - 1)
    v, wv = gl(n, math.log(u), math.log(Z))
    t = np.exp(v)
    D1 = 500 * np.sum(wv * (M(500 * (cap3v(t, u + 0 * t, u + 0 * t, th) - t)) - 1))
    # 2-dim: t2 <= t1 ; log variables v2 in [log u, v1]
    D2 = 0.0
    for v1, w1 in zip(v, wv):
        v2, w2 = gl(n, math.log(u), v1)
        t1_, t2_ = math.exp(v1), np.exp(v2)
        D2 += w1 * np.sum(w2 * (m(500 * (cap3v(t1_ + 0 * t2_, t2_, u + 0 * t2_, th) - t1_ - t2_)) - 1))
    D2 *= 500
    # 3-dim
    if method == "gl":
        D3 = 0.0
        for v1, w1 in zip(v, wv):
            v2, w2 = gl(n, math.log(u), v1)
            a, b = np.polynomial.legendre.leggauss(n)
            for v2_, w2_ in zip(v2, w2):
                v3 = (math.log(u) + v2_) / 2 + (v2_ - math.log(u)) / 2 * a
                w3 = (v2_ - math.log(u)) / 2 * b
                t1_, t2_, t3_ = math.exp(v1), math.exp(v2_), np.exp(v3)
                X = (cap3v(t1_ + 0 * t3_, t2_ + 0 * t3_, t3_, th) - t1_ - t2_ - t3_) / t3_
                D3 += w1 * w2_ * np.sum(w3 * (M(X) - 1) / t3_)
    else:  # randomized QMC (scrambled Sobol) on the cube, mapped to the ordered log-simplex
        from scipy.stats import qmc
        sob = qmc.Sobol(3, scramble=True, seed=seed)
        P = sob.random(nqmc)
        lu, lZ = math.log(u), math.log(Z)
        v1 = lu + (lZ - lu) * P[:, 0]
        v2 = lu + (v1 - lu) * P[:, 1]
        v3 = lu + (v2 - lu) * P[:, 2]
        jac = (lZ - lu) * (v1 - lu) * (v2 - lu)
        t1_, t2_, t3_ = np.exp(v1), np.exp(v2), np.exp(v3)
        X = (cap3v(t1_, t2_, t3_, th) - t1_ - t2_ - t3_) / t3_
        D3 = float(np.mean(jac * (M(X) - 1) / t3_))
    return 1 / Z + D0 - D1 + D2 - D3, (D0, D1, D2, D3)


# symbolic check of the telescoping: with all sieve functions = 1 the four terms sum to 1/Z
uu, ZZ = mp.mpf(1) / 500, mp.mpf(1) / 12
LL = mp.log(ZZ / uu)
C3 = mp.quad(lambda a: 1 / a * mp.quad(lambda b: 1 / b * (1 / uu - 1 / b), [uu, a]), [uu, ZZ])
check("C telescoping: 500 - 500L + 250L^2 - C3 = 1/Z", abs(500 - 500 * LL + 250 * LL ** 2 - C3 - 1 / ZZ) < 1e-20,
      mp.nstr(500 - 500 * LL + 250 * LL ** 2 - C3, 15))

tB = time.time()
G2a = buchstab3(1 / 5, lower=False, th=0.0, n=100)[0]
G2b = buchstab3(1 / 5, lower=False, th=0.0, n=150)[0]
G2q = [buchstab3(1 / 5, lower=False, th=0.0, n=60, method="qmc", nqmc=2 ** 21, seed=sd)[0] for sd in (11, 12, 13, 14)]
G2qm, G2qs = float(np.mean(G2q)), float(np.std(G2q, ddof=1) / 2)
print(f"   G2: GL n=100 {G2a:.6f}, n=150 {G2b:.6f}; RQMC 4x2^21 mean {G2qm:.6f} +- {G2qs:.1e}  [{time.time()-tB:.1f}s]")
check("C two methods agree on G2 (|GL150 - RQMC| < 3 se + 1e-4)", abs(G2b - G2qm) < 3 * G2qs + 1e-4)
check("C Li (49) G2 < 5.81637 reproduced (ours <= printed, gap < 5e-4)", 0 <= 5.81637 - G2b < 5e-4, f"{G2b:.6f}")
S1a = buchstab3(1 / 12, lower=True, th=0.0, n=60)[0] / EG
S1b = buchstab3(1 / 12, lower=True, th=0.0, n=120)[0] / EG
S2a = buchstab3(1 / 7.2, lower=True, th=0.0, n=60)[0] / EG
S2b = buchstab3(1 / 7.2, lower=True, th=0.0, n=120)[0] / EG
print(f"   S1' GL60 {S1a:.7f} GL120 {S1b:.7f};  S2' GL60 {S2a:.7f} GL120 {S2b:.7f}")
check("C Li (37) S1' >= 6.737439 reproduced (ours >= printed, gap < 2e-4)", 0 <= S1b - 6.737439 < 2e-4, f"{S1b:.7f}")
check("C Li (38) S2' >= 4.011646 reproduced (ours >= printed, gap < 2e-4)", 0 <= S2b - 4.011646 < 2e-4, f"{S2b:.7f}")
# negative control: with theta = 7/32 caps (Lichtman's unconditional twin levels) S2' must drop
S2t = buchstab3(1 / 7.2, lower=True, th=7 / 32, n=60)[0] / EG
print(f"   S2' with theta=7/32 caps: {S2t:.6f}")
check("C control: theta=7/32 lowers S2' by > 1e-3", S2t < S2b - 1e-3)

# Li's final combination from his printed component values (p. 13-16), Lemma 3.2 coefficients (p. 6)
P = dict(S1=6.737439, S2=4.011646, S3=0.875194, S4=1.917212, S5=0.282826, S6=7.410929, S7=0.925271, S8=0.0,
         S9=0.111039, S10=1.169696, S11=0.0, S12=1.960955, S13=1.699112, S14=0.152213, S15=0.031709, S16=0.245969)
coef = dict(S1=3, S2=1, S3=1, S4=1, S5=1, S6=-2, S7=-2, S8=-1, S9=-1, S10=-1, S11=-1, S12=-1, S13=-1, S14=-2,
            S15=-1, S16=-1)
tot = sum(coef[k] * P[k] for k in P)
check("C Li final sum of printed components >= 5.1036, /4 >= 1.2759 (Pi units)", tot >= 5.1036 and tot / 4 >= 1.2759,
      f"4pi >= {tot:.6f}, pi >= {tot/4:.6f}")
check("C card-M verbatim transfer control: 1.98819/2 = 0.994 Pi", abs(1.98819 / 2 - 0.994095) < 1e-9)

# ============================================================ D. twin quadratic weight: re-tune feasibility
# WZS class endpoints (p. 18): alpha=9/100, beta=31/200, d0=25/128, sigma=29/125, tau=29/100
al, be, d0G, sg, ta = Fr_(9, 100), Fr_(31, 200), Fr_(25, 128), Fr_(29, 125), Fr_(29, 100)
mu7 = Fr_(25, 107); mu0 = Fr_(1, 4)
check("D WZS ordering alpha<beta<d0<sigma<tau holds for Goldbach", al < be < d0G < sg < ta)
check("D twin breakpoints exceed sigma: 25/107 > 29/125 and 1/4 > 29/125 (class [d0,sigma) empties)",
      mu7 > sg and mu0 > sg, f"25/107={float(mu7):.5f}, 1/4, sigma={float(sg):.5f}")
# Heuristic partial transfer (NOT a bound): keep WZS's L and J (Goldbach), replace K by Li's twin switched constant.
L_wzs, J_wzs, K_wzs = 5.20025515, 0.473563690, 6.78273257
Ktw = 2 * G2b / EG  # H-units: Li's S12'-type bounds are (G2/e^g) x mass in Pi units = 2 (G2/e^g) x mass in H units
print(f"   K_wzs = {K_wzs}, 2*G2/e^g = {Ktw:.6f};  L-KJ: Goldbach {L_wzs-K_wzs*J_wzs:.6f} H; "
      f"with K->2G2/e^g: {L_wzs-Ktw*J_wzs:.6f} H = {(L_wzs-Ktw*J_wzs)/2:.4f} Pi  [Heuristic, not asserted]")
check("D arithmetic: WZS L-KJ = 1.98819...", abs(L_wzs - K_wzs * J_wzs - 1.9881993) < 1e-6)

print(f"\nSUMMARY: {NPASS} PASS, {NFAIL} FAIL, total {time.time()-T0:.1f}s")
