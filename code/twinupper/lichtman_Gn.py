"""Pilot (float64) recomputation of Lichtman's G(c), G_0..G_8, G_2^Wu and the constant (arXiv:2109.02851v2,
(6.2)-(6.6), (6.21)-(6.24)). Program 1 (main session). Not a certificate.

Exact reductions used (F = f = 1 wherever the argument is >= 99, true to < 1e-100):
  G(c) = 1/c + R(c)                                   (c <= 1/5),
  G_0  = -A/rho' + R_0,                     A = log(0.2/rho'),
  G(c) = -log(5c)/rho' + int_{1/5}^c int_eps^{rho'} (F(s)-1) du dt/(t u^2),  s=(theta(t)-t-u)/u   (c > 1/5),
  G_5  = A^2/(2 rho') + (1/rho') int_{1/5}^{tau2} int_{rho'}^t F((theta(t)-t-u)/rho') du dt/(tu) + R_5,
  G_6  = (1/rho') int_{tau2}^{tau3} int_{rho'}^{tau1} F((theta(t)-t-u)/rho') du dt/(tu),
  G_7  = A7/rho' - 1/rho' + 1/tau1 + R_7,   A7 = log(tau1/rho'),
  G_8  = a (1/rho' - 1/tau1) + int_{1/5}^{tau2} int_{rho'}^{tau1} F((theta(t)-t-u)/u) du dt/(t u^2) + R_8,  a = log(0.2/tau1),
where every R is the triple integral of (1 - f((theta(t,u,v)-t-u-v)/v)) dv du dt/(t u v^2) over the triple domain
of the corresponding f-term in the paper."""
import numpy as np
from scipy.integrate import quad
from sieve_functions import F, f, EG2, f_fast

rho, rhop, t1, t2, t3, eps = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589, 0.002
GL_X, GL_W = np.polynomial.legendre.leggauss(24)
TOL = dict(epsabs=1e-10, epsrel=1e-10, limit=200)


def th1(t):
    return (1 + t) / 2 if t <= 0.2 else (2 - t) / 3


def lin_pieces(t, u):
    """theta(t,u,v) as max of linear functions of v (alpha + beta v), with validity intervals."""
    P = [((0.6, -0.2), (-np.inf, np.inf)), ((th1(t), 0.0), (-np.inf, np.inf)), ((th1(u), 0.0), (-np.inf, np.inf)),
         ((th1(t + u), 0.0), (-np.inf, np.inf))]
    for s0 in (t + u, t, u):  # theta(s0 + v)
        b = 0.2 - s0
        P.append((((1 + s0) / 2, 0.5), (-np.inf, b)))
        P.append((((2 - s0) / 3, -1 / 3), (b, np.inf)))
    return P


def theta3(t, u, v):
    return max((3 - v) / 5, th1(t), th1(u), th1(t + u + v), th1(t + u), th1(t + v), th1(u + v))


def th1v(t):
    return np.where(t <= 0.2, (1 + t) / 2, (2 - t) / 3)


def theta3v(t, u, v):
    return np.maximum.reduce([(3 - v) / 5, np.full_like(v, th1(t)), np.full_like(v, th1(u)), th1v(t + u + v),
                              np.full_like(v, th1(t + u)), th1v(t + v), th1v(u + v)])


def inner_v(lo, hi, t, u):
    """int_lo^hi (1 - f((theta(t,u,v)-t-u-v)/v)) dv / v^2, piecewise Gauss-Legendre."""
    if hi <= lo:
        return 0.0
    P = lin_pieces(t, u)
    cuts = {lo, hi}
    for (ab, (a, b)) in P:
        for e in (a, b):
            if lo < e < hi:
                cuts.add(e)
    for i in range(len(P)):
        for j in range(i):
            (a1, b1), (a2, b2) = P[i][0], P[j][0]
            if b1 != b2:
                v = (a2 - a1) / (b1 - b2)
                if lo < v < hi and abs(a1 + b1 * v - theta3(t, u, v)) < 1e-13:
                    cuts.add(v)
    cuts = sorted(cuts)
    pts = set(cuts)
    for a, b in zip(cuts[:-1], cuts[1:]):
        m = 0.5 * (a + b)
        th = theta3(t, u, m)
        # identify active linear piece at midpoint
        best = None
        for (al, be), (x0, x1) in P:
            if x0 <= m <= x1 and abs(al + be * m - th) < 1e-13:
                best = (al, be)
        al, be = best
        # arg = (al - t - u + (be-1) v)/v = k  <=> v = (al-t-u)/(k + 1 - be)
        for k in (2, 3, 4, 5, 6, 8, 16):
            den = k + 1 - be
            v = (al - t - u) / den
            if a < v < b:
                pts.add(v)
    pts = np.array(sorted(pts))
    a, b = pts[:-1], pts[1:]
    keep = b - a > 1e-16
    a, b = a[keep], b[keep]
    x = (0.5 * (b - a))[:, None] * GL_X[None, :] + (0.5 * (a + b))[:, None]
    th = theta3v(t, u, x)
    g = (1 - f_fast((th - t - u - x) / x)) / (x * x)
    return float(np.sum((0.5 * (b - a))[:, None] * GL_W[None, :] * g))


def R_triple(tlo, thi, ulo, uhi_fn, vhi_fn):
    """int_{tlo}^{thi} dt/t int_{ulo}^{uhi(t)} du/u int_eps^{vhi(t,u)} (1-f)/v^2 dv"""
    def ft(t):
        return quad(lambda u: inner_v(eps, vhi_fn(t, u), t, u) / u, ulo, uhi_fn(t), **TOL)[0] / t
    return quad(ft, tlo, thi, **TOL)[0]


def Rc(c):  # G(c), c <= 1/5: eps < v < u < t < c
    return R_triple(eps, c, eps, lambda t: t, lambda t, u: u)


def q2(fn, tlo, thi, ulo, uhi_fn):
    return quad(lambda t: quad(lambda u: fn(t, u), ulo, uhi_fn(t), **TOL)[0], tlo, thi, **TOL)[0]


def Fs(s):
    return F(np.array([s]))[0]


def G_big(c):  # c > 1/5
    I = q2(lambda t, u: (Fs((th1(t) - t - u) / u) - 1) / (t * u * u), 0.2, c, eps, lambda t: rhop)
    return -np.log(5 * c) / rhop + I


def G_big_Wu(c, H):
    """G(c) with F(s) -> F(s) - (2e^g/s) H(s) for t >= 1/4 (s = (theta(t)-t-u)/u)."""
    def integrand(t, u):
        s = (th1(t) - t - u) / u
        val = Fs(s) - 1
        if t >= 0.25:
            val -= EG2 / s * H(s)
        return val / (t * u * u)
    # split t at 1/4
    I = q2(integrand, 0.2, 0.25, eps, lambda t: rhop) + q2(integrand, 0.25, c, eps, lambda t: rhop)
    return -np.log(5 * c) / rhop + I


H47 = [(2.0, 2.1, 0.0287118), (2.1, 2.2, 0.0280509), (2.2, 2.3, 0.0264697), (2.3, 2.4, 0.0241936),
       (2.4, 2.5, 0.0214619), (2.5, 2.6, 0.0183875), (2.6, 2.7, 0.0149960), (2.7, 2.8, 0.0117724),
       (2.8, 2.9, 0.0094724), (2.9, 3.0, 0.0090024)]


def H(s):
    for a, b, h in H47:
        if (a <= s <= b) if a == 2.0 else (a < s <= b):
            return h
    return 0.0


if __name__ == "__main__":
    import time
    T0 = time.time()
    A = np.log(0.2 / rhop)
    out = {}
    out["G(1/5)"] = 5 + Rc(0.2); print("G(1/5)", out["G(1/5)"], "printed <= 5.99237", flush=True)
    out["G(rho')"] = 1 / rhop + Rc(rhop); print("G(rho')", out["G(rho')"], flush=True)
    out["G(tau1)"] = 1 / t1 + Rc(t1); print("G(tau1)", out["G(tau1)"], flush=True)
    R0 = R_triple(rhop, 0.2, eps, lambda t: rhop, lambda t, u: u)
    out["G0"] = -A / rhop + R0; print("G0", out["G0"], flush=True)
    for nm, c in (("G(rho)", rho), ("G(tau2)", t2), ("G(tau3)", t3)):
        out[nm] = G_big(c); print(nm, out[nm], flush=True)
    G = {}
    G[1] = 4 * out["G(rho')"] + out["G(tau1)"]
    G[2] = out["G0"] + out["G(rho)"]
    G[3] = out["G0"] + out["G(tau2)"]
    G[4] = out["G0"] + out["G(tau3)"]
    R5 = R_triple(rhop, 0.2, rhop, lambda t: t, lambda t, u: rhop)
    G[5] = A * A / (2 * rhop) + q2(lambda t, u: Fs((th1(t) - t - u) / rhop) / (t * u), 0.2, t2, rhop, lambda t: t) / rhop + R5
    G[6] = q2(lambda t, u: Fs((th1(t) - t - u) / rhop) / (t * u), t2, t3, rhop, lambda t: t1) / rhop
    A7 = np.log(t1 / rhop)
    R7 = R_triple(rhop, t1, rhop, lambda t: t, lambda t, u: u)
    G[7] = A7 / rhop - 1 / rhop + 1 / t1 + R7
    a = np.log(0.2 / t1)
    R8 = R_triple(t1, 0.2, rhop, lambda t: t1, lambda t, u: u)
    G[8] = a * (1 / rhop - 1 / t1) + q2(lambda t, u: Fs((th1(t) - t - u) / u) / (t * u * u), 0.2, t2, rhop, lambda t: t1) + R8
    PR = {1: 39.00163, 2: -5.591009, 3: -3.986553, 4: -5.060499, 5: 1.864133, 6: 0.741181, 7: 0.453663, 8: 0.923736}
    for n in range(1, 9):
        print(f"G{n} {G[n]:.9f} printed {PR[n]} diff {G[n]-PR[n]:+.2e}", flush=True)
    G2Wu = out["G0"] + G_big_Wu(rho, H)
    print(f"G2Wu {G2Wu:.9f} printed <= -5.598667")
    S8 = sum(G.values())
    print(f"sum G {S8:.9f} printed <= 28.34581")
    import json
    json.dump({"G": G, "aux": out, "G2Wu": G2Wu, "sumG": S8}, open("lichtman_Gn.out.json", "w"), indent=1)
    print("time", time.time() - T0)
