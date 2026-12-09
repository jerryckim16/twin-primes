"""Audit: independent float recomputation of R(mu) and R0 of Lichtman arXiv:2309.08522v1 (7.5), (7.7), with
theta(t,u,v) transcribed from (7.2)-(7.3) (alpha=0, theta=7/32, all terms incl. 1-3t/2 and (5-3v)/8; second w term
as printed, w(t,v,u)). R = int (1-f(s)) dv du dt/(t u v^2), s=(Th(t,u,v)-t-u-v)/v.
Inner v: non-smooth points located by a state signature on a log grid + vectorised bisection, then Gauss-Legendre
per piece. Outer (t,u): scipy quad. Usage: python3 R_audit.py Rmu|R0 [npts] [tol]"""
import sys, math, time
import numpy as np
from scipy.integrate import quad
from sieve_audit import one_minus_f
TH = 7 / 32
rho, t3, t2, mu, t1, rhop, eps = 0.275, 0.24589, 0.211, 0.210, 0.163, 0.12313, 0.002
NPTS = int(sys.argv[2]) if len(sys.argv) > 2 else 16
TOL = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-10
GX, GW = np.polynomial.legendre.leggauss(NPTS)

def th_parts(x):
    return np.stack([(1 + x) / 2, (1 - (1.5 - 2 * TH) * x) / (1 + TH), 1 - 1.5 * x])
def th(x):
    P = th_parts(x); return P.min(0), P.argmin(0)
def Wlin(x):
    return np.stack([((5 - 4 * TH) - (3 - 4 * TH) * x) / (8 - 6 * TH), (5 - 3 * x) / 8])

def state(t, u, v):
    """Theta(t,u,v) and an integer code of the smooth piece containing v."""
    v = np.asarray(v, float); z = np.zeros_like(v)
    c1 = th(np.array(t))[0] + z; c2 = th(np.array(u))[0] + z; c3 = th(np.array(t + u))[0] + z
    c4, i4 = th(t + u + v)
    m5p = np.vstack([Wlin(v), (1 - 2 * u) + z[None, :]]); m5 = m5p.min(0); i5 = m5p.argmin(0)
    f5 = m5 >= (1 + t) / 2
    m6p = np.vstack([Wlin(np.array(u))[:, None] + z[None, :], (1 - 2 * v)[None, :]]); m6 = m6p.min(0); i6 = m6p.argmin(0)
    f6 = m6 >= (1 + t) / 2
    c7, i7 = th(t + v); f7 = c7 >= t + 2 * u + v
    c8, i8 = th(u + v); f8 = c8 >= 2 * t + u + v
    C = np.stack([c1, c2, c3, c4, m5 * f5, m6 * f6, c7 * f7, c8 * f8])
    T = C.max(0); am = C.argmax(0)
    s = (T - t - u - v) / v
    k = np.clip(np.floor(s), 1, 45).astype(np.int64)
    code = am + 8 * (i4 + 3 * (i5 + 3 * (i6 + 3 * (i7 + 3 * (i8 + 3 * (f5 + 2 * (f6 + 2 * (f7 + 2 * (f8 + 2 * k)))))))))
    return T, code

def g(t, u, v):
    T, _ = state(t, u, v)
    s = (T - t - u - v) / v
    return one_minus_f(s) / (v * v)

NG = 1500
NSUB = 40
def inner(t, u, lo, hi):
    if hi <= lo:
        return 0.0
    grid = np.geomspace(lo, hi, NG)
    _, c = state(t, u, grid)
    idx = np.nonzero(c[1:] != c[:-1])[0]
    a = grid[idx].copy(); b = grid[idx + 1].copy(); ca = c[idx]
    for _ in range(42):
        m = 0.5 * (a + b)
        _, cm = state(t, u, m)
        same = cm == ca
        a = np.where(same, m, a); b = np.where(same, b, m)
    cuts = np.unique(np.concatenate([[lo], 0.5 * (a + b), [hi]]))
    for _ in range(4):   # verification pass: every piece must have a single state on a fine sub-grid
        A_, B_ = cuts[:-1], cuts[1:]
        S = np.linspace(0.001, 0.999, NSUB)
        P = A_[:, None] + (B_ - A_)[:, None] * S[None, :]
        _, cc = state(t, u, P.ravel()); cc = cc.reshape(P.shape)
        bad = np.nonzero(cc[:, 1:] != cc[:, :-1])
        if bad[0].size == 0:
            break
        a = P[bad[0], bad[1]].copy(); b = P[bad[0], bad[1] + 1].copy(); ca = cc[bad[0], bad[1]]
        for _ in range(48):
            m = 0.5 * (a + b)
            _, cm = state(t, u, m)
            same = cm == ca
            a = np.where(same, m, a); b = np.where(same, b, m)
        cuts = np.unique(np.concatenate([cuts, 0.5 * (a + b)]))
    A, B = cuts[:-1], cuts[1:]
    keep = B - A > 1e-16
    A, B = A[keep], B[keep]
    X = (0.5 * (B - A))[:, None] * GX[None, :] + (0.5 * (A + B))[:, None]
    val = g(t, u, X.ravel()).reshape(X.shape)
    return float(np.sum((0.5 * (B - A))[:, None] * GW[None, :] * val))

NCALL = [0]
def R(tlo, thi, ulo, uhi, vhi):
    def fu(u, t):
        NCALL[0] += 1
        return inner(t, u, eps, vhi(t, u)) / u
    def ft(t):
        return quad(fu, ulo(t), uhi(t), args=(t,), epsabs=TOL, epsrel=TOL, limit=400)[0] / t
    return quad(ft, tlo, thi, epsabs=TOL, epsrel=TOL, limit=400)

JOBS = {"Rmu": lambda: R(eps, mu, lambda t: eps, lambda t: t, lambda t, u: u),
        "R0": lambda: R(rhop, mu, lambda t: eps, lambda t: rhop, lambda t, u: u),
        "Rtau1": lambda: R(eps, t1, lambda t: eps, lambda t: t, lambda t, u: u)}
if __name__ == "__main__":
    T0 = time.time(); val, err = JOBS[sys.argv[1]]()
    extra = {"Rmu": 1 / mu, "R0": -math.log(mu / rhop) / rhop, "Rtau1": 1 / t1}[sys.argv[1]]
    name = {"Rmu": "G(mu)", "R0": "G0", "Rtau1": "G(tau1)"}[sys.argv[1]]
    print(f"{sys.argv[1]} = {val:.12f} (quad err est {err:.1e}); {name} = {val + extra:.12f}; "
          f"npts={NPTS} tol={TOL} calls={NCALL[0]} time={time.time() - T0:.0f}s", flush=True)

UBREAK = False   # True adds u-splits at the w-switch lines (tested: no jumps there); runs in the audit note used False

def R_gl(tlo, thi, ulo, uhi, vhi, nt, nu, k=8):
    """composite Gauss-Legendre (k points/panel) in t and u; integrand negligible (1-f<1e-16 for s>14) below
    t = 0.025 and below u = (1-t)/34, since s >= ((1-t)/2 - 2u)/u there."""
    X, W = np.polynomial.legendre.leggauss(k)
    def nodes(a, b, n):
        e = np.linspace(a, b, n + 1); h = (e[1:] - e[:-1]) / 2; m = (e[1:] + e[:-1]) / 2
        return (m[:, None] + h[:, None] * X).ravel(), (h[:, None] * W).ravel()
    tot = 0.0
    for t, wt in zip(*nodes(tlo, thi, nt)):
        a, b = ulo(t), uhi(t)
        if b <= a:
            continue
        # u-jumps: the v-independent branches of the two psi-cut w terms switch on/off for all v at once
        br = [(1 - t) / 4, ((5 - 4 * TH) - (4 - 3 * TH) * (1 + t)) / (3 - 4 * TH), (1 - 4 * t) / 3]
        e = sorted([a, b] + [x for x in br if a < x < b] if UBREAK else [a, b])
        su = 0.0
        for c, d in zip(e[:-1], e[1:]):
            m = max(2, int(round(nu * (d - c) / (b - a))))
            for u, wu in zip(*nodes(c, d, m)):
                su += wu * inner(t, u, eps, vhi(t, u)) / u
        tot += wt * su / t
    return tot
