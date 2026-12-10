"""Verify that every 1/eps-weighted F or f in (7.5)-(7.8) has argument >= 14 on its whole
domain, so F = f = 1 there to < 1e-16 and those terms can be done in closed form.
(Lower bounds are checked on dense grids; they also follow analytically from
vt(t,u,v) >= vt(t) = (1+t)/2 for t <= mu_0 (1/4 at theta = 0; 25/107 at 7/32).)"""
import numpy as np
from level import Level, vt1
from sieve2 import P, Q

rho, t3, mu, rhop, t2, t1, eps = 0.275, 0.24589, 0.210, 0.12313, 0.211, 0.163, 0.002
for var in ["printed", "derived", "none"]:
    L = Level(var)
    th3 = lambda t, u, v: L.theta(np.c_[t, u, v])
    n = 1500
    rows = []
    # G(c): f((vt(t,eps,eps)-t)/eps), t in (eps, mu)
    t = np.linspace(eps, mu, 20001)
    rows.append(("G(c),G0  f((vt(t,e,e)-t)/e)", ((th3(t, eps + 0 * t, eps + 0 * t) - t) / eps).min()))
    # F((vt(t,u,eps)-t-u)/eps), eps<u<t<mu  (G(c), G0, G5 first terms, G8 first term)
    T, U = np.meshgrid(np.linspace(eps, mu, n), np.linspace(eps, mu, n))
    T, U = T.ravel(), U.ravel(); k = U <= T; T, U = T[k], U[k]
    rows.append(("G(c),G0,G5,G8 F((vt(t,u,e)-t-u)/e)", ((th3(T, U, eps + 0 * T) - T - U) / eps).min()))
    # G7: F((vt_eps - t - u)/eps), rho'<u<t<tau1 ; vt_eps undefined in paper: bound with vt_eps >= 1/2
    rows.append(("G7 F((1/2 - t - u)/e) [vt_eps>=1/2]", (0.5 - 2 * t1) / eps))
    rows.append(("G7 F((vt(t,u,e)-t-u)/e) alt. reading", ((th3(T, U, eps + 0 * T) - T - U) / eps)[(T <= t1) & (U >= rhop)].min()))
    # Gbar(c): f((vt(t)-t)/eps), t in (mu, rho)
    t = np.linspace(mu, rho, 20001)
    rows.append(("Gbar f((vt(t)-t)/e), mu<t<rho", ((vt1(t) - t) / eps).min()))
    print(var)
    for a, b in rows:
        print(f"   {a:42s} min arg = {b:9.2f}")
print("|F-1|,|f-1| at 14:", abs(P(np.array([14.0]))[0]), abs(Q(np.array([14.0]))[0]))
