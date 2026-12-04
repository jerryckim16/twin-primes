#!/usr/bin/env python3
"""Independent recomputation of ingredients of eq. (65)/(66) of Song-Yue arXiv:2612.03693v1 (H_1 <= 176, Claimed).
Audit of code/news/sy176_eq66_check.py (fresh context, 2026-12-04).  Written from pp. 51-58 and p. 224-225 of the
PDF, NOT from the audited script: own Dickman cell masses (closed form via Li2 -- a different method from the
script's Taylor + Gauss-Legendre), own g^2 and Z0 (mpmath, 50 digits), own exact truncated products on the 2^-256
grid (flint), own B-spline evaluation (Cox-de Boor, eq. (207), mpmath) and own shell/cap logic (table on p. 224
typed in here, not read from sy176_coeffs.json).  Only the 66 empty-signature coefficients v_{a,(),j} are read from
sy176_coeffs.json (the transcription is not what is audited here).

Checks, for the cap c = 141720:
 (A) segment moments sum_{r in J} y^(d falling) [z^r] A_{c,0}^38 and [z^r] A_{c,0}^36 A_{c,8}^2 (d = 0, 6), against the
     script's cached products /tmp/claude-sy176/run/moments_P256.pkl;
 (B) the cap-141720 contribution of the empty-signature-only profile (all other 1386 coefficients set to 0), i.e.
     sum_r W_{c,()}(r) [z^r] A_{c,0}^38 with my own W, against the script's exact_W_contract on the same zeroed table
     (the script is imported ONLY to produce that comparison number).
usage: /usr/bin/python3 -I code/news/sy176_eq66_audit_indep.py
"""
import json, os, sys, time, pickle, bisect, functools
print = functools.partial(print, flush=True)
from fractions import Fraction as Fr
import mpmath as mp
import flint

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 50
N = 393216; K = 38; n = N - K
S = Fr(1379373467, 1312494500); h = S / N
c = 141720
COMP = [141720, 177528, 246256]                      # p. 225 column order
OUTER = [(0, 352698, 246256), (352699, 376450, 196608), (376451, 393177, 186253)]   # p. 224, index r, inclusive
KN = [(Fr(3, 20), 4), (Fr(1, 4), 1), (Fr(7, 20), 1), (Fr(9, 20), 1), (Fr(11, 20), 1), (Fr(13, 20), 1), (Fr(3, 4), 1),
      (Fr(33, 40), 1), (Fr(7, 8), 1), (Fr(37, 40), 1), (Fr(324809441462533, 344528493755500), 4), (Fr(49, 50), 1),
      (Fr(16262888471886818524688913778251703267, 16161921199408696007503616565983946000), 4), (S, 4)]  # p. 224-225
KNOTS = [k for k, m in KN for _ in range(m)]
assert len(KNOTS) == 26
P = 256

def mpq(f): return mp.mpf(f.numerator) / f.denominator

# ---------------- weights: g(t_j)^2 R_c(j) / Z0, all in mpmath
hm = mpq(h)
def g(t): return mp.mpf(2659) / 25000 / (1 + t / 100) + (1 - mp.mpf(2659) / 25000) / (1 + 709 * t / 4)
g2 = [g((j + mp.mpf(1) / 2) * hm) ** 2 for j in range(n)]
Z0 = mp.fsum(g2)
print("Z0 = sum_{j<n} g(t_j)^2 =", mp.nstr(Z0, 30))

L2_HALF = mp.polylog(2, mp.mpf(1) / 2)
LOG2 = mp.log(2)
def rho(u):   # Dickman rho on [0,3], closed form
    if u <= 1: return mp.mpf(1)
    if u <= 2: return 1 - mp.log(u)
    lu = mp.log(u)
    return 1 - lu + (lu * lu - LOG2 * LOG2) / 2 + mp.polylog(2, 1 / u) - L2_HALF
def Gint(x):  # int (1 - log x) dx on [1,2]
    return 2 * x - x * mp.log(x)
def cellmass(j):  # c * int_{j/c}^{(j+1)/c} rho, via (u rho(u))' = rho(u) - rho(u-1)
    if j < c: return mp.mpf(1)
    a = mp.mpf(j) / c; b = mp.mpf(j + 1) / c
    if b <= 2: inner = b - a
    else: inner = Gint(b - 1) - Gint(a - 1)
    return c * (b * rho(b) - a * rho(a) + inner)
# spot check against direct quadrature at two cells
for jj in (200000, 390000):
    q = c * mp.quad(rho, [mp.mpf(jj) / c, mp.mpf(jj + 1) / c])
    print("cell %d: closed form %s, quad rel diff %s" % (jj, mp.nstr(cellmass(jj), 25), mp.nstr(cellmass(jj) / q - 1, 3)))
t1 = time.time()
rhoc = {}
R = [mp.mpf(1)] * c
for j in range(c, n):
    R.append(cellmass(j))
print("cell masses: %.0f s" % (time.time() - t1))
w = [g2[j] * R[j] / Z0 for j in range(n)]
TWO = mp.mpf(2) ** P
def fl(x): return int(mp.floor(x * TWO))
X0 = flint.fmpz_poly([fl(v) for v in w])
X8 = flint.fmpz_poly([fl(w[j] * (mp.mpf(2 * j + 1) / (2 * N)) ** 8) for j in range(n)])   # A_8 / S^8
SC = 1 << P
def mul(a, b): return a.mul_low(b, n) // SC
t1 = time.time()
p2 = mul(X0, X0); p4 = mul(p2, p2); p8 = mul(p4, p4); p16 = mul(p8, p8); p32 = mul(p16, p16)
p36 = mul(p32, p4); p38 = mul(p36, p2)
q88 = mul(p36, mul(X8, X8))
print("9 exact truncated products: %.0f s" % (time.time() - t1))

# ---------------- segments: reuse the script's segment list only to index its cached moments
MOM, _ = pickle.load(open("/tmp/claude-sy176/run/moments_P256.pkl", "rb"))
sys.argv = ["x"]
import importlib.util
spec = importlib.util.spec_from_file_location("chk", os.path.join(HERE, "sy176_eq66_check.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
segs = M.segments(n, h)
c38 = [int(x) for x in p38.coeffs()] + [0] * n; c88 = [int(x) for x in q88.coeffs()] + [0] * n
def ffmom(co, L, U, d):
    s = 0
    for y in range(U - L):
        v = co[L + y]
        if v:
            f = 1
            for i in range(d): f *= (y - i)
            s += f * v
    return s
worst = {(): 0, (8, 8): 0}
for Ji, (L, U) in enumerate(segs):
    for th, co in (((), c38), ((8, 8), c88)):
        for d in (0, 6):
            mine = ffmom(co, L, U, d); theirs = MOM[c][th][Ji][d]
            if theirs:
                rel = mp.mpf(mine) / theirs - 1
                worst[th] = max(worst[th], abs(rel))
print("(A) segment moments, cap %d, d in {0,6}, %d segments: max |mine/script - 1| theta=(): %s ; theta=(8,8): %s"
      % (c, len(segs), mp.nstr(worst[()], 3), mp.nstr(worst[(8, 8)], 3)))
print("    (script normalizes by its long-double Z0; its own Z0 correction factor^(1/38)-1 = 2.0e-20, i.e. 7.7e-19 on a 38-fold product)")

# ---------------- (B) empty-signature-only contribution of cap c, own W
D = json.load(open(os.path.join(HERE, "sy176_coeffs.json")))
v0 = [[Fr(D["coeffs"][0][j][a][0]) * Fr(2) ** D["coeffs"][0][j][a][1] for j in range(22)] for a in range(3)]
v0m = [[mpq(x) for x in row] for row in v0]
KM = [mpq(k) for k in KNOTS]
KF = [float(k) for k in KNOTS]
for k in set(KNOTS):     # no grid point (r+19)h equals a knot
    rr = k / h - 19
    assert not (rr.denominator == 1 and 0 <= rr < n)
def basis(x, xf):
    """nonzero cubic B-splines at x: (span i, [B_{i-3},...,B_i]) by Cox-de Boor (eq. (207), half-open)."""
    if xf < KF[0] or xf >= KF[-1]: return None
    i = bisect.bisect_right(KF, xf) - 1
    while KM[i] > x: i -= 1
    while KM[i + 1] <= x: i += 1
    if i < 3 or i > 21: return None
    B = [mp.mpf(1)]
    for p in range(1, 4):
        nb = [mp.mpf(0)] * (p + 1)
        for k in range(p + 1):         # B_{i-p+k, p}
            jj = i - p + k
            val = mp.mpf(0)
            if k >= 1:                   # term with B_{jj,p-1} (index k-1 in B)
                d1 = KM[jj + p] - KM[jj]
                if d1 != 0: val += (x - KM[jj]) / d1 * B[k - 1]
            if k <= p - 1:               # term with B_{jj+1,p-1} (index k in B)
                d2 = KM[jj + p + 1] - KM[jj + 1]
                if d2 != 0: val += (KM[jj + p + 1] - x) / d2 * B[k]
            nb[k] = val
        B = nb
    return i, B
mp.mp.dps = 40
t1 = time.time()
total = mp.mpf(0)
for r in range(n):
    pr = c38[r]
    if not pr: continue
    x = (r + 19) * hm
    bs = basis(x, float(x))
    if bs is None: continue
    i, B = bs
    f = [mp.fsum(v0m[a][i - 3 + q] * B[q] for q in range(4)) for a in range(3)]
    cout = [m for r0, r1, m in OUTER if r0 <= r <= r1][0]
    W = mp.fsum(f[a] * f[b] for a in range(3) for b in range(3) if min(COMP[a], COMP[b], cout) == c)
    total += W * pr
mine_B = total / TWO
print("own radial pass: %.0f s" % (time.time() - t1))
co = [[[x for x in cell] for cell in row] for row in D["coeffs"]]
for s in range(1, 22):
    for j in range(22):
        for a in range(3): co[s][j][a] = [0, 0]
_, _, per, _ = M.exact_W_contract(MOM, segs, co)
mp.mp.dps = 40
theirs_B = per[c]
print("(B) empty-signature-only, cap %d contribution: mine %s ; script (uncorrected Z0) %s ; rel diff %s"
      % (c, mp.nstr(mine_B, 25), mp.nstr(theirs_B, 25), mp.nstr(mine_B / theirs_B - 1, 3)))
print("done (%.0f s)" % (time.time() - T0))
