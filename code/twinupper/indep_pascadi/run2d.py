"""2-d parts: Gbar(c) (7.6), the 2-d terms of G5, G6, G8, and H2^Wu (7.9)."""
import sys, json
import numpy as np
from twod import integrate2, s_u, s_r, Hwu, F_SING, H_STEPS
from sieve2 import P

rho, t3, mu, rhop, t2, t1, eps = 0.275, 0.24589, 0.210, 0.12313, 0.211, 0.163, 0.002
K = lambda c: (lambda t: c)
ID = lambda t: t

def parts(m):
    out = {}
    # Gbar(c) = -log(c/mu)/rho' + C(c),  C(c) = int_mu^c int_eps^rho' (F(s)-1)/(t u^2), s=(vt-t-u)/u
    gC = lambda t, u: P(s_u(t, u)) / (t * u * u)
    for name, c in [("rho", rho), ("tau2", t2), ("tau3", t3)]:
        Cc = integrate2(mu, c, K(eps), K(rhop), gC, F_SING, None, m)
        out[f"C({name})"] = Cc
        out[f"Gbar({name})"] = -np.log(c / mu) / rhop + Cc
    # G5 2-d term: (1/rho') int_mu^tau2 int_rho'^t F((vt-t-u)/rho')/(tu)
    gR = lambda t, u: (1.0 + P(s_r(t, u, rhop))) / (t * u)
    out["M5"] = integrate2(mu, t2, K(rhop), ID, gR, F_SING, rhop, m) / rhop
    # G6
    out["G6"] = integrate2(t2, t3, K(rhop), K(t1), gR, F_SING, rhop, m) / rhop
    # G8 2-d term: int_mu^tau2 int_rho'^tau1 F((vt-t-u)/u)/(t u^2)
    gU = lambda t, u: (1.0 + P(s_u(t, u))) / (t * u * u)
    out["M8"] = integrate2(mu, t2, K(rhop), K(t1), gU, F_SING, None, m)
    # H2^Wu
    gH = lambda t, u: (1.0 + P(s_u(t, u))) * Hwu(s_u(t, u)) / (t * u * u)
    out["H2Wu"] = integrate2(mu, rho, K(eps), K(rhop), gH, list(H_STEPS) + F_SING, None, m)
    return out

if __name__ == "__main__":
    ms = [int(a) for a in sys.argv[1:]] or [10, 16]
    res = {m: parts(m) for m in ms}
    for k in res[ms[0]]:
        vals = [res[m][k] for m in ms]
        print(f"{k:12s} " + "  ".join(f"{v:.15f}" for v in vals) + f"   diff {abs(vals[-1]-vals[0]):.1e}")
    json.dump({str(m): res[m] for m in ms}, open("out_2d.json", "w"), indent=1)
