"""Independent piecewise-Chebyshev construction of the linear sieve functions F, f
and the Buchstab function omega.  Each function is represented on unit intervals
[k, k+1] (k integer) by a Chebyshev series of degree DEG, built by integrating the
delay-differential equations exactly in Chebyshev space.
  F(s) = 2e^g/s (0<s<=3),  (sF)' = f(s-1)  (s>3)
  f(s) = 0 (s<=2),         (sf)' = F(s-1)  (s>2)      [f = 2e^g log(s-1)/s on [2,4]]
  omega(u) = 0 (u<1), 1/u (1<=u<=2), (u omega)' = omega(u-1) (u>2)
Beyond SMAX the functions are replaced by their limits (F=f=1, omega=e^{-g}).
"""
import numpy as np
from numpy.polynomial import chebyshev as C

EG = np.exp(np.euler_gamma)
DEG = 40
SMAX = 25

def _fit(func, a, b, deg=DEG):
    # Chebyshev interpolant on [a,b] at Chebyshev points of the first kind
    k = np.arange(deg + 1)
    x = np.cos(np.pi * (k + 0.5) / (deg + 1))
    s = 0.5 * (a + b) + 0.5 * (b - a) * x
    return C.chebfit(x, func(s), deg)

def _ev(coefs, a, s):
    return C.chebval(2 * (s - a) - 1, coefs)

class Piecewise:
    """g on [k,k+1] for k=K0..SMAX-1 stored as cheb coefs; outside use callables."""
    def __init__(self):
        self.pieces = {}
    def __call__(self, s):
        pass

def build(deg=DEG, smax=SMAX):
    Fp, fp, wp = {}, {}, {}
    def Fval(s):
        s = np.asarray(s, float); out = np.empty_like(s)
        m = s <= 3; out[m] = 2 * EG / s[m]
        for k in range(3, smax):
            mm = (s > k) & (s <= k + 1)
            if mm.any(): out[mm] = _ev(Fp[k], k, s[mm])
        out[s > smax] = 1.0
        return out
    def fval(s):
        s = np.asarray(s, float); out = np.zeros_like(s)
        m = (s > 2) & (s <= 4); out[m] = 2 * EG * np.log(s[m] - 1) / s[m]
        for k in range(4, smax):
            mm = (s > k) & (s <= k + 1)
            if mm.any(): out[mm] = _ev(fp[k], k, s[mm])
        out[s > smax] = 1.0
        return out
    def wval(u):
        u = np.asarray(u, float); out = np.zeros_like(u)
        m = (u >= 1) & (u <= 2); out[m] = 1 / u[m]
        for k in range(2, smax):
            mm = (u > k) & (u <= k + 1)
            if mm.any(): out[mm] = _ev(wp[k], k, u[mm])
        out[u > smax] = np.exp(-np.euler_gamma)
        return out
    # integrate (s g(s))' = h(s-1) on [k,k+1]:  s g(s) = k g(k) + int_k^s h(x-1) dx
    def step(prev_val_at_k, k, h):
        c = _fit(lambda s: h(s - 1), k, k + 1, deg)        # in variable x in [-1,1]
        ci = C.chebint(c, lbnd=-1) * 0.5                  # d s = 0.5 dx
        gk = prev_val_at_k
        return _fit(lambda s: (k * gk + _ev(ci, k, s)) / s, k, k + 1, deg)
    for k in range(3, smax):
        # F on [k,k+1] needs f on [k-1,k] ; f on [k+1,k+2] needs F on [k,k+1]
        Fk = Fval(np.array([float(k)]))[0]
        Fp[k] = step(Fk, k, fval)
        if k + 1 < smax and k + 1 >= 4:
            fk = fval(np.array([float(k + 1)]))[0]
            fp[k + 1] = step(fk, k + 1, Fval)
    for k in range(2, smax):
        wk = wval(np.array([float(k)]))[0]
        wp[k] = step(wk, k, wval)
    return Fval, fval, wval

F, f, omega = build()

if __name__ == "__main__":
    s = np.array([1., 2., 2.5, 3., 3.5, 4., 5., 6., 8., 10., 15., 20., 30., 50.])
    for a, b, c in zip(s, F(s), f(s)):
        print(f"s={a:5.1f}  F-1={b-1:+.3e}  f-1={c-1:+.3e}")
    u = np.array([1.5, 2.5, 3., 4., 5., 10., 30.])
    print("omega", omega(u), "e^-g", np.exp(-np.euler_gamma))
    # checks: F(s)=2e^g/s*(1+int_2^{s-1} f) at s=5 via quadrature; f(4)=2e^g log3/4
    from scipy.integrate import quad
    print("F(5) check", F(np.array([5.]))[0], 2*EG/5*(1+quad(lambda t: f(np.array([t]))[0], 2, 4)[0]))
    print("omega(2.5) exact", (1+np.log(1.5))/2.5, omega(np.array([2.5]))[0])
