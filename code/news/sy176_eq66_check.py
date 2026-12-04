#!/usr/bin/env python3
"""Reproduction of eq. (66) of Song-Yue, arXiv:2612.03693v1 (claims H_1 <= 176;
status: Claimed).  Lemma 6.10 (p. 58): I38/N_plain in [4.7986595980624831, 4.7986595980624888]e-11,
with inner contraction interval 1e38*L >= 4798659598062483107549283221 (Lemma 6.10 proof, p. 58).

What is computed (our reading of §6.2-§6.5, pp. 51-58; see notes/sy176-eq66-check.md):
  value := I_lambda / H^38 = sum_{c,theta} sum_{r<n} W_{c,theta}(r) [z^r] (A_{c,0}^{38-|theta|} prod_{e in theta} A_{c,e})
  (Lemma 6.9, eq. (65), p. 57), with
  A_{c,e}(z) = sum_j g(t_j)^2/Z0 * t_j^e * R_c(j) z^j,  t_j = (j+1/2)h,  R_c(j) = normalized Dickman cell mass of
               the fragment measure capped at c*h, i.e. c * int_{j/c}^{(j+1)/c} rho(u) du (Lemma 6.3 a_{m,j}, m=c);
  W_{c,theta}(r) = (38)_{|theta|} sum_{(a,sigma),(b,tau) ordered, min(c_a,c_b,c_out(s(r)))=c}
                   f_{a,sigma}(r) f_{b,tau}(r) m(sigma u tau, theta),
  f_{a,sigma}(r) = sum_j v_{a,sigma,j} 38^{sum sigma - |sigma|} B_{j,3}((r+19)h),
  c_out(s(r)) = cap of the Outer shell row of Lemma C.14 containing r (the 1_HO mask).
  In floating point the directed reference measure of Lemma 6.5 collapses to the true cell masses (r_b = M_b - M_{b-1},
  so R_c = M_c) and Z0 = z- = Z_plain, so value approximates both L and I38/N_plain.

Implementation: (i) the products [z^r](...) are computed EXACTLY on the dyadic grid 2^-256 (python-flint fmpz_poly
mul_low + floor, as in the Lemma 6.10 proof), 4 worker processes, ~22 min; they are cached as moments in
$SY176_SCRATCH (default /tmp/claude-sy176/run/moments_P256.pkl; --recompute forces recomputation);
(ii) the radial weights W are degree-6 polynomials per segment, evaluated from exact B-spline pieces at 200 digits;
(iii) a float64 FFT version of the same reading (functions run/W_and_contract) is run at the end to show that
double precision fails (the radial weights cancel catastrophically: f_{a,sigma} reaches ~1e14).
usage:  /usr/bin/python3 -I code/news/sy176_eq66_check.py [--recompute] [--no-controls] [--no-f64]
"""
import json, sys, time, os
from fractions import Fraction as Fr
from functools import lru_cache
from collections import defaultdict
import numpy as np
import scipy.fft as sfft
import mpmath as mp

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "sy176_coeffs.json")))
LD = "--ld" in sys.argv
DT = np.longdouble if LD else np.float64
ok = True
def report(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + extra if extra else ""), flush=True)
def info(*a):
    print("   info:", *a, flush=True)

# ---------------------------------------------------------------- printed targets (p. 58)
mp.mp.dps = 50   # before parsing the printed decimals
W66 = (mp.mpf("4.7986595980624831e-11"), mp.mpf("4.7986595980624888e-11"))
WI38 = (mp.mpf("3.7800704617437516e-74"), mp.mpf("3.7800704617437561e-74"))
L_IN = mp.mpf("4798659598062483107549283221e-38")
U_IN = mp.mpf("4798659598062483107549358475e-38")

# ---------------------------------------------------------------- parameters (Lemma 6.2, p. 51)
K = 38
N = D["N"]; n = N - K
S = Fr(*D["S"]); h = S / N
SIGS = [tuple(s) for s in D["signatures"]]
COMP = D["component_caps"]                                   # a = 0,1,2
OUTER = [(r0, r1, m) for (nm, d, r0, r1, m) in D["shells"] if nm == "Outer"]
KNOTS = []
for p, q, mult in D["knots"]:
    KNOTS += [Fr(p, q)] * mult
assert len(KNOTS) == 26

def ldfrac(f):  # Fraction -> DT (two roundings at most)
    return DT(f.numerator) / DT(f.denominator) if LD else float(f)

# ---------------------------------------------------------------- Dickman rho (u <= 3) in long double
mp.mp.dps = 40
def _rho_taylor(u0=mp.mpf("2.5"), nt=70):
    # rho'(u) = -rho(u-1)/u = -(1 - log(u-1))/u on (2,3); series in x = u - u0
    l = [mp.log(u0 - 1)] + [(-1) ** (k + 1) / (k * (u0 - 1) ** k) for k in range(1, nt)]
    inv = [(-1) ** k / u0 ** (k + 1) for k in range(nt)]
    one_minus_l = [1 - l[0]] + [-x for x in l[1:]]
    dser = [-sum(one_minus_l[i] * inv[k - i] for i in range(k + 1)) for k in range(nt)]
    r0 = 1 - mp.log(u0) + mp.quad(lambda t: mp.log(t - 1) / t, [2, u0])
    return [r0] + [dser[k - 1] / k for k in range(1, nt + 1)]
RHO_T = np.array([np.longdouble(mp.nstr(c, 30)) for c in _rho_taylor()], dtype=np.longdouble)
def rho_ld(u):
    u = np.asarray(u, dtype=np.longdouble)
    out = np.ones_like(u)
    m1 = (u > 1) & (u <= 2); out[m1] = 1 - np.log(u[m1])
    m2 = u > 2
    x = u[m2] - np.longdouble(2.5); acc = np.zeros_like(x)
    for c in RHO_T[::-1]:
        acc = acc * x + c
    out[m2] = acc
    return out
def _gl_nodes(k=6):
    # high-precision Gauss-Legendre nodes/weights on [-1,1]
    xs, ws = [], []
    for i in range(1, k + 1):
        x = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (k + mp.mpf(1) / 2))
        for _ in range(60):
            p0, p1 = mp.mpf(1), x
            for j in range(2, k + 1):
                p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
            dp = k * (x * p1 - p0) / (x * x - 1)
            x = x - p1 / dp
        xs.append(x); ws.append(2 / ((1 - x * x) * dp * dp))
    return (np.array([np.longdouble(mp.nstr(v, 30)) for v in xs]), np.array([np.longdouble(mp.nstr(v, 30)) for v in ws]))
GLX, GLW = _gl_nodes(6)

@lru_cache(None)
def cell_mass(c, nn):
    """R_c(j) = c * int_{j/c}^{(j+1)/c} rho(u) du, j < nn (normalized cell mass of the cap-c fragment measure)."""
    j = np.arange(nn, dtype=np.longdouble)
    out = np.ones(nn, dtype=np.longdouble)
    sel = j >= c
    js = j[sel]
    acc = np.zeros(js.shape, dtype=np.longdouble)
    for x, w in zip(GLX, GLW):
        acc += w * rho_ld((js + (1 + x) / 2) / c)
    out[sel] = acc / 2
    return out

# ---------------------------------------------------------------- set partitions / thetas (Lemma 6.9)
def setparts(lst):
    if not lst:
        yield []; return
    f, rest = lst[0], lst[1:]
    for p in setparts(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] + f] + p[i + 1:]
        yield p + [f]
@lru_cache(None)
def mcount(mu):
    cnt = defaultdict(int)
    for p in setparts(list(mu)):
        cnt[tuple(sorted(p))] += 1
    return dict(cnt)
def falling(a, b):
    r = 1
    for i in range(b):
        r *= a - i
    return r

# ---------------------------------------------------------------- B-splines (Lemma C.14 knots), long double de Boor
def bspline_basis(xfr_ok, x, knots):
    """x: array of DT; returns (span index i (>=3) or -1, 4 basis values B_{i-3..i})."""
    kv = np.array([ldfrac(k) for k in knots], dtype=DT)
    nb = len(knots) - 4
    span = np.searchsorted(kv, x, side="right") - 1
    valid = (x >= kv[3]) & (x < kv[nb]) & xfr_ok
    span = np.clip(span, 3, nb - 1)
    Nv = np.zeros((len(x), 4), dtype=DT); Nv[:, 0] = 1
    left = np.zeros((len(x), 4), dtype=DT); right = np.zeros((len(x), 4), dtype=DT)
    for jj in range(1, 4):
        left[:, jj] = x - kv[span + 1 - jj]
        right[:, jj] = kv[span + jj] - x
        saved = np.zeros(len(x), dtype=DT)
        for rr in range(jj):
            temp = Nv[:, rr] / (right[:, rr + 1] + left[:, jj - rr])
            Nv[:, rr] = saved + right[:, rr + 1] * temp
            saved = left[:, jj - rr] * temp
        Nv[:, jj] = saved
    Nv[~valid] = 0
    return span, Nv, valid

def radial_functions(nn, hh, coeffs, shift=19, pow38=True):
    """f[a][s] arrays of length nn: f_{a,sigma_s}(r) = sum_j c_{a,s,j} B_{j,3}((r+shift)h)."""
    r = np.arange(nn)
    x = (r.astype(DT) + DT(shift)) * hh
    # exact side check vs knots (no grid point coincides with a knot of multiplicity > 1)
    span, Nv, valid = bspline_basis(np.ones(nn, bool), x, KNOTS)
    f = np.zeros((3, len(SIGS), nn), dtype=DT)
    for s, sig in enumerate(SIGS):
        fac = DT(38) ** (sum(sig) - len(sig)) if pow38 else DT(1)
        for a in range(3):
            cvec = np.array([DT(coeffs[s][j][a][0]) * DT(2.0) ** coeffs[s][j][a][1] for j in range(22)], dtype=DT) * fac
            val = np.zeros(nn, dtype=DT)
            for q in range(4):
                val += Nv[:, q] * cvec[span - 3 + q]
            val[~valid] = 0
            f[a, s] = val
    return f

def check_knot_coincidence(nn, hh_fr, shift=19):
    bad = []
    for k in sorted(set(KNOTS)):
        rr = k / hh_fr - shift
        if rr.denominator == 1 and 0 <= rr < nn:
            bad.append((k, rr))
    return bad

# ---------------------------------------------------------------- truncated products (Lemma 6.9 (c))
class Conv:
    def __init__(self, nn):
        self.nn = nn; self.L = 1 << int(np.ceil(np.log2(2 * nn - 1))); self.count = 0
    def spec(self, a):
        return sfft.rfft(a, self.L, workers=4)
    def mul(self, A, B):  # spectra -> truncated coefficients
        self.count += 1
        return sfft.irfft(A * B, self.L, workers=4)[: self.nn]

def products_for_cap(c, thetas, nn, hh, g2Z, Rc, conv):
    """Return dict theta -> coefficient array of A_0^{38-|theta|} prod A_e, truncated below nn."""
    t = (np.arange(nn, dtype=DT) + DT(0.5)) * hh
    base = g2Z * Rc
    es = sorted({e for th in thetas for e in th})
    tp = {0: np.ones(nn, dtype=DT)}
    A = {0: base}
    for e in es:
        A[e] = base * t ** e
    SA = {e: conv.spec(A[e]) for e in A}
    # powers of A_0 for exponents 38-|theta| (binary powering to the smallest, then step by A_0)
    need = sorted({K - len(th) for th in thetas})
    sq = {1: (A[0], SA[0])}
    k = 1
    while 2 * k <= need[0]:
        a2 = conv.mul(sq[k][1], sq[k][1]); sq[2 * k] = (a2, conv.spec(a2)); k *= 2
    acc = None; rem = need[0]
    for p in sorted(sq, reverse=True):
        if rem >= p:
            if acc is None:
                acc = sq[p]
            else:
                a2 = conv.mul(acc[1], sq[p][1]); acc = (a2, conv.spec(a2))
            rem -= p
    assert rem == 0
    P0 = {need[0]: acc}
    for k2 in range(need[0] + 1, need[-1] + 1):
        a2 = conv.mul(P0[k2 - 1][1], SA[0]); P0[k2] = (a2, conv.spec(a2))
    # trie over sorted theta prefixes
    out = {}
    Q = {(): None}
    for th in sorted(thetas, key=lambda x: (len(x), x)):
        for i in range(1, len(th) + 1):
            pre = th[:i]
            if pre in Q:
                continue
            par = th[: i - 1]
            if par == ():
                Q[pre] = (A[th[0]], SA[th[0]])
            else:
                q = conv.mul(Q[par][1], SA[th[i - 1]]); Q[pre] = (q, conv.spec(q))
    for th in thetas:
        k2 = K - len(th)
        if th == ():
            out[th] = P0[k2][0]
        else:
            out[th] = conv.mul(Q[th][1], P0[k2][1])
    return out

# ---------------------------------------------------------------- main contraction
def setup(nn, hh, caps_comp=COMP, outer=OUTER):
    hh_d = ldfrac(hh)
    t = (np.arange(nn, dtype=DT) + DT(0.5)) * hh_d
    if LD:
        g = (DT(2659) / DT(25000)) / (1 + t / DT(100)) + (1 - DT(2659) / DT(25000)) / (1 + DT(709) * t / DT(4))
    else:
        g = (2659 / 25000) / (1 + t / 100) + (1 - 2659 / 25000) / (1 + 709 * t / 4)
    g2 = g * g
    Z0 = g2.sum(dtype=DT)
    cout = np.zeros(nn, dtype=np.int64)
    for r0, r1, m in outer:
        cout[r0: min(r1, nn - 1) + 1] = m
    return hh_d, g2, Z0, cout

def all_thetas():
    T = set()
    pair_mu = {}
    for s1, a in enumerate(SIGS):
        for s2, b in enumerate(SIGS):
            mu = tuple(sorted(a + b)); pair_mu[(s1, s2)] = mu
            T |= set(mcount(mu))
    return sorted(T), pair_mu

def W_and_contract(f, cout, caps_needed, P, caps_comp=COMP, ho=True):
    """sum_{c,theta,r} W_{c,theta}(r) P[c][theta][r]; also sum |W P| for the condition estimate."""
    thetas, pair_mu = all_thetas()
    nn = f.shape[2]
    co = cout if ho else np.full(nn, 10 ** 9)
    capab = {(a, b): np.minimum(min(caps_comp[a], caps_comp[b]), co) for a in range(3) for b in range(3)}
    total = DT(0); abssum = DT(0); per_cap = {}
    for c in caps_needed:
        G = defaultdict(lambda: np.zeros(nn, dtype=DT))
        masks = {ab: (capab[ab] == c) for ab in capab}
        if not any(m.any() for m in masks.values()):
            continue
        for (s1, s2), mu in pair_mu.items():
            acc = np.zeros(nn, dtype=DT); hit = False
            for (a, b), m in masks.items():
                if m.any():
                    acc += np.where(m, f[a, s1] * f[b, s2], 0); hit = True
            if hit:
                G[mu] += acc
        inv = defaultdict(list)
        for mu in G:
            for th, mc in mcount(mu).items():
                inv[th].append((mu, mc))
        sc = DT(0)
        for th, lst in inv.items():
            W = np.zeros(nn, dtype=DT)
            for mu, mc in lst:
                W += DT(mc) * G[mu]
            W *= DT(falling(K, len(th)))
            Pt = P[c][th]
            sc += np.dot(W, Pt)
            abssum += np.dot(np.abs(W), np.abs(Pt))
        per_cap[c] = sc; total += sc
    return total, abssum, per_cap

def run(nn, hh, coeffs, caps_comp=COMP, outer=OUTER, shift=19, pow38=True, ho=True, label="main", P=None,
        cellcap_override=None):
    hh_d, g2, Z0, cout = setup(nn, hh, caps_comp, outer)
    co_eff = cout if ho else np.full(nn, 10 ** 9)
    caps_needed = sorted({int(x) for a in range(3) for b in range(3)
                          for x in np.unique(np.minimum(min(caps_comp[a], caps_comp[b]), co_eff))})
    thetas, _ = all_thetas()
    conv = Conv(nn)
    if P is None:
        P = {}
        for c in caps_needed:
            mc = cellcap_override(c) if cellcap_override else c
            Rc = cell_mass(mc, nn).astype(DT)
            P[c] = products_for_cap(c, thetas, nn, hh_d, g2 / Z0, Rc, conv)
    f = radial_functions(nn, hh_d, coeffs, shift=shift, pow38=pow38)
    val, ab, per = W_and_contract(f, cout, caps_needed, P, caps_comp, ho)
    return val, ab, per, P, conv.count, Z0, caps_needed


# ======================================================================== exact fixed-point pipeline
# Float64 fails (the signed sum cancels by ~40 orders of magnitude, see notes).  As in Lemma 6.10 we evaluate
# (65) with exact integer convolutions on a dyadic grid 2^-P (python-flint fmpz_poly), with
#   A_{c,e}[j] = S^e * X_e[j] / 2^P,  X_e[j] = floor(wfix_j * (2j+1)^e / ((2N)^e 2^64)),  t_j = S (2j+1)/(2N),
# wfix_j / 2^(P+64) = the exact dyadic value of the long-double weight g(t_j)^2 R_c(j)/Z0 (one common positive
# weight per cell, so its rounding only perturbs the positive measure; the powers t_j^e are exact).
# The radial weights W_{c,theta}(r) are degree <= 6 polynomials in y = r - L_J on segments J (Lemma 6.10 proof),
# computed exactly (Fractions) / at 200 digits; sum_r W P = sum_d w_d * sum_{y} y^d P(L_J + y).
import flint
EXP = 256

def segments(nn, hh_fr, shifts=(19, 38)):
    import math
    br = {0, nn}
    for r0, r1, m in OUTER:
        if 0 < r0 < nn: br.add(r0)
        if 0 < r1 + 1 < nn: br.add(r1 + 1)
    for sh in shifts:
        for k in set(KNOTS):
            rr = k / hh_fr - sh
            rc = math.ceil(rr)
            if 0 < rc < nn: br.add(rc)
    b = sorted(br)
    return list(zip(b[:-1], b[1:]))

def _worker(args):
    c, P, thetas, segs, nn, cell_cap = args
    t0 = time.time()
    global DT, LD
    DT = np.longdouble; LD = True
    hh = DT(S.numerator) / DT(S.denominator) / DT(N)
    t = (np.arange(nn, dtype=DT) + DT(0.5)) * hh
    g = (DT(2659) / DT(25000)) / (1 + t / DT(100)) + (1 - DT(2659) / DT(25000)) / (1 + DT(709) * t / DT(4))
    g2 = g * g; Z0 = g2.sum(dtype=DT)
    w = g2 / Z0 * cell_mass(cell_cap, nn)
    wfix = []
    for v in w:
        a, b = v.as_integer_ratio()
        wfix.append((a << (P + 64)) // b)
    D2 = 2 * N
    es = sorted({e for th in thetas for e in th})
    fm = flint.fmpz_poly
    SC = 1 << P
    X = {0: fm([x >> 64 for x in wfix])}
    for e in es:
        den = (D2 ** e) << 64
        X[e] = fm([(x * (2 * j + 1) ** e) // den for j, x in enumerate(wfix)])
    cnt = [0]
    def mul(a, b):
        cnt[0] += 1
        return a.mul_low(b, nn) // SC
    need = sorted({K - len(th) for th in thetas})
    sq = {1: X[0]}; k = 1
    while 2 * k <= need[0]:
        sq[2 * k] = mul(sq[k], sq[k]); k *= 2
    acc = None; rem = need[0]
    for p_ in sorted(sq, reverse=True):
        if rem >= p_:
            acc = sq[p_] if acc is None else mul(acc, sq[p_]); rem -= p_
    del sq
    P0 = {need[0]: acc}
    for k2 in range(need[0] + 1, need[-1] + 1):
        P0[k2] = mul(P0[k2 - 1], X[0])
    def moments(poly):
        co = poly.coeffs(); co = co + [0] * (nn - len(co))
        out = []
        for L, U in segs:
            q = fm(co[L:U]); fmom = []
            for d in range(7):
                fmom.append(int(q(1)) if q.length() else 0)
                q = q.derivative()
            out.append(fmom)
        return out
    res = {}
    thset = set(thetas)
    # DFS over the prefix trie of sorted thetas, keeping only the current path
    children = defaultdict(set)
    for th in thetas:
        for i in range(len(th)):
            children[th[:i]].add(th[i])
    def dfs(pre, Q):
        if pre in thset:
            Pt = P0[K - len(pre)] if pre == () else mul(Q, P0[K - len(pre)])
            res[pre] = moments(Pt)
        for e in sorted(children.get(pre, ())):
            Q2 = X[e] if pre == () else mul(Q, X[e])
            dfs(pre + (e,), Q2)
    dfs((), None)
    return c, res, cnt[0], time.time() - t0

_YS = {}
def stirling2(d, k):
    from math import comb, factorial
    return sum((-1) ** i * comb(k, i) * (k - i) ** d for i in range(k + 1)) // factorial(k)

def bspline_polys(span):
    """Exact Cox-de Boor: list of (j, poly in x as Fraction coefficient list) on knot span `span`."""
    T = KNOTS; nb = len(T) - 4
    B = {k: ([Fr(1)] if k == span else [Fr(0)]) for k in range(len(T) - 1)}
    def padd(a, b):
        m = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)]
    def pmul_lin(a, c0, c1):  # a * (c0 + c1 x)
        out = [Fr(0)] * (len(a) + 1)
        for i, v in enumerate(a):
            out[i] += v * c0; out[i + 1] += v * c1
        return out
    for p in range(1, 4):
        nB = {}
        for k in range(len(T) - 1 - p):
            acc = [Fr(0)]
            d1 = T[k + p] - T[k]
            if d1 != 0:
                acc = padd(acc, pmul_lin(B[k], -T[k] / d1, 1 / d1))
            d2 = T[k + p + 1] - T[k + 1]
            if d2 != 0:
                acc = padd(acc, pmul_lin(B[k + 1], T[k + p + 1] / d2, -1 / d2))
            nB[k] = acc
        B = nB
    return [(j, B[j]) for j in range(nb) if any(B[j])]

def compose_linear(poly, a0, a1):
    """poly(x) with x = a0 + a1*y -> coefficient list in y (exact)."""
    out = [Fr(0)] * len(poly)
    for i in reversed(range(len(poly))):
        # out = out * (a0 + a1 y) + poly[i]
        new = [Fr(0)] * len(poly)
        for k, v in enumerate(out):
            if v:
                new[k] += v * a0
                if k + 1 < len(poly): new[k + 1] += v * a1
        new[0] += poly[i]
        out = new
    return out

def exact_W_contract(MOM, segs, coeffs, shift=19, pow38=True, ho=True, outer=OUTER, dps=200, P=EXP):
    mp.mp.dps = dps
    thetas, pair_mu = all_thetas()
    span_cache = {}
    kvals = sorted(set(KNOTS))
    total = mp.mpf(0); abssum = mp.mpf(0); errb = mp.mpf(0); per = defaultdict(lambda: mp.mpf(0))
    Sm = mp.mpf(S.numerator) / S.denominator
    cvals = {}
    for s_, sig in enumerate(SIGS):
        fac = 38 ** (sum(sig) - len(sig)) if pow38 else 1
        for a in range(3):
            cvals[(a, s_)] = [Fr(coeffs[s_][j][a][0]) * Fr(2) ** coeffs[s_][j][a][1] * fac for j in range(22)]
    S2 = [[stirling2(d, k) for k in range(7)] for d in range(7)]
    for Ji, (L, U) in enumerate(segs):
        x0 = (L + shift) * h; x1 = (U - 1 + shift) * h
        if x0 < KNOTS[3] or x0 >= KNOTS[-4]:
            assert x1 < KNOTS[3] or x0 >= KNOTS[-4]
            continue  # all radial functions vanish (outside spline support)
        span = max(i for i in range(len(KNOTS) - 1) if KNOTS[i] <= x0 and KNOTS[i] < KNOTS[i + 1])
        assert KNOTS[span] <= x1 < KNOTS[span + 1], (L, U)
        if span not in span_cache:
            span_cache[span] = bspline_polys(span)
        bp = [(j, compose_linear(pl + [Fr(0)] * (4 - len(pl)), (L + shift) * h, h)) for j, pl in span_cache[span]]
        cout = [m for r0, r1, m in outer if r0 <= L <= r1][0]
        assert [m for r0, r1, m in outer if r0 <= U - 1 <= r1][0] == cout
        co = cout if ho else 10 ** 9
        f = {}
        for key, cv in cvals.items():
            poly = [Fr(0)] * 4
            for j, pl in bp:
                for d in range(4):
                    poly[d] += cv[j] * pl[d]
            f[key] = [mp.mpf(v.numerator) / v.denominator for v in poly]
        capab = {(a, b): min(COMP[a], COMP[b], co) for a in range(3) for b in range(3)}
        G = defaultdict(lambda: [mp.mpf(0)] * 7)
        for (s1, s2), mu in pair_mu.items():
            for (a, b), c in capab.items():
                fa, fb = f[(a, s1)], f[(b, s2)]
                g_ = G[(c, mu)]
                for i in range(4):
                    if fa[i]:
                        for k in range(4):
                            g_[i + k] += fa[i] * fb[k]
        caps_here = sorted({c for (c, mu) in G})
        for c in caps_here:
            Wth = defaultdict(lambda: [mp.mpf(0)] * 7)
            for (c2, mu), gp in G.items():
                if c2 != c: continue
                for th, mc in mcount(mu).items():
                    wt = Wth[th]
                    for d in range(7):
                        wt[d] += mc * gp[d]
            for th, wt in Wth.items():
                if not any(wt):
                    continue
                fm_ = MOM[c][th][Ji]
                pm = [sum(S2[d][k] * fm_[k] for k in range(d + 1)) for d in range(7)]
                scale = falling(K, len(th)) * Sm ** sum(th) / mp.mpf(2) ** P
                term = scale * mp.fsum(wt[d] * pm[d] for d in range(7))
                total += term; per[c] += term
                abssum += abs(scale) * mp.fsum(abs(wt[d]) * pm[d] for d in range(7))
                ysum = [sum(y ** d for y in range(U - L)) for d in range(7)] if (L, U) not in _YS else _YS[(L, U)]
                _YS[(L, U)] = ysum
                errb += abs(scale) * 64 * mp.fsum(abs(wt[d]) * ysum[d] for d in range(7))
    return total, abssum, dict(per), errb

def exact_moments(segs, caps=(141720, 177528, 186253, 196608, 246256), P=EXP, cell_override=None, procs=4,
                  thetas=None):
    import multiprocessing as mpc
    if thetas is None:
        thetas, _ = all_thetas()
    jobs = [(c, P, thetas, segs, n, (cell_override(c) if cell_override else c)) for c in caps]
    ctx = mpc.get_context("fork")
    with ctx.Pool(min(procs, len(jobs))) as pool:
        out = pool.map(_worker, jobs, chunksize=1)
    MOM = {}; nconv = 0
    for c, res, cnt, rt in out:
        MOM[c] = res; nconv += cnt
        print("   info: cap %d: %d truncated products, %.0f s" % (c, cnt, rt), flush=True)
    return MOM, nconv

# ======================================================================== main
if __name__ == "__main__":
    import pickle
    SCR = os.environ.get("SY176_SCRATCH", "/tmp/claude-sy176/run")
    os.makedirs(SCR, exist_ok=True)
    print("sy176 eq. (66) reproduction (Song-Yue arXiv:2612.03693v1, Lemma 6.9/6.10); status of H_1<=176: Claimed",
          flush=True)
    coeffs = D["coeffs"]
    report("no grid point (r+19)h coincides with a knot", check_knot_coincidence(n, h) == [])
    def rho_mp(u):
        if u <= 1: return mp.mpf(1)
        if u <= 2: return 1 - mp.log(u)
        return 1 - mp.log(u) + mp.quad(lambda s_: mp.log(s_ - 1) / s_, [2, u])
    mp.mp.dps = 40
    errs = []
    for c, j in [(141720, 141720), (141720, 200000), (141720, 283439), (141720, 283440), (141720, 393177),
                 (246256, 393177), (186253, 390000)]:
        ex = c * mp.quad(rho_mp, [mp.mpf(j) / c, mp.mpf(j + 1) / c])
        errs.append(abs(mp.mpf(np.format_float_scientific(cell_mass(c, n)[j], precision=22)) / ex - 1))
    report("Dickman cell masses (long double, Taylor/GL) vs mpmath quad, 7 cells, rel err < 1e-17",
           max(errs) < 1e-17, "max %.1e" % float(max(errs)))
    th, pm_ = all_thetas()
    report("230 distinct theta tuples (Lemma 6.10)", len(th) == 230)
    segs = segments(n, h)
    info("%d radial segments (outer-shell and knot breakpoints for spline shifts 19 and 38)" % len(segs))

    # ---- exact fixed-point contraction (main result)
    momfile = os.path.join(SCR, "moments_P%d.pkl" % EXP)
    t1 = time.time()
    if os.path.exists(momfile) and "--recompute" not in sys.argv:
        MOM, nconv = pickle.load(open(momfile, "rb")); info("moments loaded from", momfile)
    else:
        MOM, nconv = exact_moments(segs)
        pickle.dump((MOM, nconv), open(momfile, "wb"))
    info("exact truncated products (2^-%d grid): %d (paper: 3390 convolution products); %.0f s"
         % (EXP, nconv, time.time() - t1))
    t2 = time.time()
    val, ab, per, errb = exact_W_contract(MOM, segs, coeffs)
    info("radial contraction %.0f s" % (time.time() - t2))
    # the workers normalized by the long-double sum Z0_ld; correct to the exact sum of the same g~^2 cell values
    _hh = np.longdouble(S.numerator) / np.longdouble(S.denominator) / np.longdouble(N)
    _t = (np.arange(n, dtype=np.longdouble) + np.longdouble(0.5)) * _hh
    _g = (np.longdouble(2659) / np.longdouble(25000)) / (1 + _t / np.longdouble(100)) + \
         (1 - np.longdouble(2659) / np.longdouble(25000)) / (1 + np.longdouble(709) * _t / np.longdouble(4))
    _g2 = _g * _g
    Z0ld = _g2.sum(dtype=np.longdouble)
    Zex = sum(Fr(*v.as_integer_ratio()) for v in _g2)
    corr = (mp.mpf(Fr(*Z0ld.as_integer_ratio()).numerator) / Fr(*Z0ld.as_integer_ratio()).denominator
            / (mp.mpf(Zex.numerator) / Zex.denominator)) ** 38
    info("Z0 (long double sum) / exact sum of the same cell values - 1 = %s ; correction factor^38 - 1 = %s"
         % (mp.nstr((corr) ** (mp.mpf(1) / 38) - 1, 4), mp.nstr(corr - 1, 4)))
    info("exact sum of long-double g^2 cells = %s (pilot 40-digit Z_plain = 8173.822926067712715163023)"
         % mp.nstr(mp.mpf(Zex.numerator) / Zex.denominator, 25))
    val = val * corr; per = {c: v * corr for c, v in per.items()}
    for c in sorted(per):
        info("cap %d contribution: %s" % (c, mp.nstr(per[c], 25)))
    info("value I_lambda/H^38 = %s" % mp.nstr(val, 30))
    info("printed inner [L, U] = [%s, %s]" % (mp.nstr(L_IN, 28), mp.nstr(U_IN, 28)))
    rel = val / L_IN - 1
    info("value/L - 1 = %s" % mp.nstr(rel, 5))
    info("sum |W||P| = %s ; cancellation factor sum|WP|/value = %s" % (mp.nstr(ab, 5), mp.nstr(ab / val, 5)))
    info("grid rounding bound (64 ulp per coefficient): %s (relative %s)" % (mp.nstr(errb, 5), mp.nstr(errb / val, 5)))
    dig = float(-mp.log10(abs(rel))) if rel != 0 else 99
    info("agreement with printed L: %.1f significant digits" % dig)
    report("value agrees with printed L to >= 12 significant digits", abs(rel) < 1e-12)
    report("value agrees with printed L to >= 16 significant digits (|rel| < 1e-16)", abs(rel) < 1e-16)
    report("value inside printed (66) window [4.7986595980624831, ...888]e-11", W66[0] <= val <= W66[1])
    hZ = mp.mpf(1379373467) / 1312494500 / 393216 * mp.mpf("8173.822926067712715163023")
    I38 = val * hZ ** 38
    info("value * N_plain = %s (printed I38 in [3.7800704617437516, ...561]e-74)" % mp.nstr(I38, 20))
    report("value * N_plain inside printed I38 window", WI38[0] <= I38 <= WI38[1])

    # ---- negative controls (reuse the exact products; only the radial weights change)
    if "--no-controls" not in sys.argv:
        import copy
        wid = W66[1] - W66[0]
        def ctrl(name, v, need=True):
            global ok
            far = abs(v - val) > 1e3 * wid
            print(("CTRL-OK  " if far == need else "CTRL-FAIL ") + "%s -> %s (rel change %s)"
                  % (name, mp.nstr(v, 15), mp.nstr(v / val - 1, 4)), flush=True)
            ok &= (far == need)
        c2 = copy.deepcopy(coeffs); m_, e_ = c2[0][10][2]; c2[0][10][2] = [m_ + (m_ >> 20), e_]
        ctrl("coefficient (s=0 (empty), j=10, a=2) * (1+2^-20)", exact_W_contract(MOM, segs, c2)[0])
        c3 = copy.deepcopy(coeffs); c3[15][12][1] = [c3[15][12][1][0] + 2, c3[15][12][1][1]]
        v3 = exact_W_contract(MOM, segs, c3)[0]
        info("sensitivity (not a control): mantissa + 2 (last-bit change) of (s=15 (8), j=12, a=1) -> rel change %s"
             " (window rel width %s): single last-bit transcription errors are NOT detectable by (66)"
             % (mp.nstr(v3 / val - 1, 4), mp.nstr(wid / W66[0], 3)))
        ctrl("drop the 1_HO outer-shell caps", exact_W_contract(MOM, segs, coeffs, ho=False)[0])
        ctrl("spline argument (r+38)h instead of (r+19)h", exact_W_contract(MOM, segs, coeffs, shift=38)[0])
        ctrl("omit the factor 38^(sum sigma - |sigma|)", exact_W_contract(MOM, segs, coeffs, pow38=False)[0])
        o2 = [(a, b, {196608: 186253, 186253: 196608}.get(m, m)) for a, b, m in OUTER]
        ctrl("swap the two smaller Outer-shell caps", exact_W_contract(MOM, segs, coeffs, outer=o2)[0])

    # ---- float64 FFT attempt (same reading), to quantify why double precision is not enough
    if "--no-f64" not in sys.argv:
        DT = np.float64; LD = False
        t3 = time.time()
        v64, ab64, per64, _P, nc64, _Z, _caps = run(n, h, coeffs)
        del _P
        info("float64 FFT pipeline: value %.6e, sum|WP| %.3e, %d products, %.0f s"
             % (v64, ab64, nc64, time.time() - t3))
        report("float64 FFT pipeline is unusable (|value64 - exact| > 1e3 * |exact|), as the cancellation predicts",
               abs(mp.mpf(float(v64)) - val) > 1e3 * abs(val))
    print(("ALL OK" if ok else "SOME CHECK FAILED") + " (%.1f s)" % (time.time() - T0), flush=True)
