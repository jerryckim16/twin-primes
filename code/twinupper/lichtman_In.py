"""Pilot (float64) recomputation of Lichtman's I_9..I_21 (arXiv:2109.02851v2, (6.1), table p.35).
Innermost variable t (smallest) by Gauss-Legendre split at the kinks of omega; outer variables by scipy quad.
Program 1 of the pilot (main session). Not a certificate."""
import sys, numpy as np
from scipy.integrate import quad
from sieve_functions import omega

rho, rhop, t1, t2, t3, eps = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589, 0.002
GL_X, GL_W = np.polynomial.legendre.leggauss(40)
EPSABS = 1e-13


def inner_t(lo, hi, S, d):
    """int_{lo}^{hi} omega((1 - S - t)/d) dt / t, split where (1-S-t)/d hits 1,2,...,11."""
    if hi <= lo:
        return 0.0
    cuts = [lo, hi] + [1 - S - k * d for k in range(1, 12)]
    cuts = sorted(c for c in cuts if lo <= c <= hi)
    tot = 0.0
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b - a < 1e-15:
            continue
        x = 0.5 * (b - a) * GL_X + 0.5 * (a + b)
        tot += 0.5 * (b - a) * np.dot(GL_W, omega((1 - S - x) / d) / x)
    return tot


def q(fn, a, b):
    if b <= a:
        return 0.0
    return quad(fn, a, b, epsabs=EPSABS, epsrel=1e-11, limit=200)[0]


# 3-variable: domain given as constraints on t<u<v ; measure dt du dv / (t u^2 v), omega((1-t-u-v)/u)
def I3(tlo, thi, ulo, uhi, vlo, vhi):
    def fv(v):
        def fu(u):
            return inner_t(max(tlo, 0), min(thi, u), u + v, u) / (u * u)
        return q(fu, ulo, min(uhi, v)) / v
    return q(fv, vlo, vhi)


D3 = {
    9: (t1, t3, t1, t3, t1, t3),
    10: (t1, t2, t1, t2, t2, rho),
    11: (t1, t2, t2, t3, t2, t3),
    12: (rhop, t1, rhop, t1, t3, rho),
    13: (rhop, t1, t1, t2, t2, rho),
    14: (rhop, t1, t2, rho, t2, rho),
    15: (t1, t2, t2, t3, t3, rho),
}


# 4-variable: t<u<v<w, omega((1-t-u-v-w)/v) dt du dv dw /(t u v^2 w)
def I4(tl, th, ul, uh, vl, vh, wl, wh):
    def fw(w):
        def fv(v):
            def fu(u):
                return inner_t(tl, min(th, u), u + v + w, v) / u
            return q(fu, ul, min(uh, v)) / (v * v)
        return q(fv, vl, min(vh, w)) / w
    return q(fw, wl, wh)


D4 = {
    16: (t2, t3, t2, t3, t2, t3, t2, t3),
    17: (t2, t3, t2, t3, t2, t3, t3, rho),
    18: (t2, t3, t2, t3, t3, rho, t3, rho),
    19: (t1, t2, t3, rho, t3, rho, t3, rho),
}

PRINTED = {9: 0.0332157, 10: 0.0228322, 11: 0.0092564, 12: 0.0150101, 13: 0.0547244, 14: 0.0260202,
           15: 0.0124636, 16: 0.0001314, 17: 0.000315, 18: 0.000269, 19: 0.000164, 20: 2.70e-6, 21: 5.50e-9}


def mc_I20_I21(N=2_000_000, seed=1):
    """Crude Monte Carlo upper-bound check for the tiny I_20, I_21 (printed only as upper bounds)."""
    rng = np.random.default_rng(seed)
    out = {}
    # I20: tau2<t<tau3<u<v<w<x<rho ; omega((1-S)/w)/(t u v w^2 x)
    t = rng.uniform(t2, t3, N); U = np.sort(rng.uniform(t3, rho, (N, 4)), axis=1)
    u, v, w, x = U.T
    vol = (t3 - t2) * (rho - t3) ** 4 / 24
    val = omega((1 - t - u - v - w - x) / w) / (t * u * v * w * w * x)
    out[20] = (vol * val.mean(), vol * val.std() / np.sqrt(N))
    U = np.sort(rng.uniform(t3, rho, (N, 6)), axis=1)
    t, u, v, w, x, y = U.T
    vol = (rho - t3) ** 6 / 720
    val = omega((1 - t - u - v - w - x - y) / x) / (t * u * v * w * x * x * y)
    out[21] = (vol * val.mean(), vol * val.std() / np.sqrt(N))
    return out


if __name__ == "__main__":
    res = {}
    for n, d in D3.items():
        res[n] = I3(*d)
        print(n, f"{res[n]:.10f}", PRINTED[n], f"diff {res[n]-PRINTED[n]:+.2e}", flush=True)
    for n, d in D4.items():
        res[n] = I4(*d)
        print(n, f"{res[n]:.10f}", PRINTED[n], f"diff {res[n]-PRINTED[n]:+.2e}", flush=True)
    for n, (m, s) in mc_I20_I21().items():
        res[n] = m
        print(n, f"MC {m:.4e} +- {s:.1e}", "printed <=", PRINTED[n])
    print("sum I9..I21 =", sum(res.values()), "(printed <= 0.174404)")
