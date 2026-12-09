"""Audit driver v2: R(mu) = int_t K(t) dt/t, K(t) = int_u inner(t,u)/u du.
u: scipy quad with a breakpoint at u = mu0 - t (theta(t+u) peaks at mu0 = 25/107 for all v: kink of the
u-integrand); t: composite 8-point Gauss-Legendre, nt panels, with a break at t = mu0/2.
Usage: python3 run_q.py nt"""
import sys, time
import numpy as np
from scipy.integrate import quad
import R_audit as R
MU0 = (1 - R.TH) / (4 - 3 * R.TH)
nt = int(sys.argv[1]); X, W = np.polynomial.legendre.leggauss(8)
def K(t):
    a, b = max(R.eps, (1 - t) / 34), t
    pts = [p for p in (MU0 - t,) if a < p < b]
    return quad(lambda u: R.inner(t, u, R.eps, u) / u, a, b, points=pts or None, epsabs=1e-10, epsrel=1e-10,
                limit=300)[0]
T0 = time.time(); tot = 0.0
segs = [(0.025, MU0 / 2), (MU0 / 2, R.mu)]
for a, b in segs:
    n = max(2, round(nt * (b - a) / (R.mu - 0.025)))
    e = np.linspace(a, b, n + 1)
    for c, d in zip(e[:-1], e[1:]):
        h, m = (d - c) / 2, (c + d) / 2
        tot += sum(w * h * K(m + h * x) / (m + h * x) for x, w in zip(X, W))
print(f"nt={nt}: R(mu) = {tot:.12f}  G(mu) = {1 / R.mu + tot:.12f}  ({time.time() - T0:.0f}s)", flush=True)
