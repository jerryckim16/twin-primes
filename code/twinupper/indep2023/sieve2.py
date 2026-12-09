"""Linear-sieve functions in *deviation form*  P(s) = F(s) - 1,  Q(s) = f(s) - 1.

  F(s) = 2e^g/s on (0,3],   (sF)' = f(s-1)  (s > 3)   <=>  (sP)' = Q(s-1)
  f(s) = 0 on (0,2],        (sf)' = F(s-1)  (s > 2)   <=>  (sQ)' = P(s-1)
  closed forms:  P = 2e^g/s - 1 on (0,3];  Q = 2e^g log(s-1)/s - 1 on [2,4].

On each unit interval [k,k+1] (k >= 3 for P, k >= 4 for Q) we store the Chebyshev
coefficients of g(s) = s*P(s) (resp. s*Q(s)), obtained by integrating the Chebyshev
interpolant of the right-hand side exactly (chebint).  Working with P, Q instead of
F, f keeps the *absolute* error at the size of the (tiny) values for large s.
Beyond SMAX the deviations are set to 0 (|P|,|Q| < 1e-30 there).
F, f are analytic on each (k, k+1) and on [2,4]; F is singular only at odd
integers >= 3, f only at even integers >= 2 (smoothness increasing with s).
"""
import numpy as np
from numpy.polynomial import chebyshev as C

EG2 = 2.0 * np.exp(np.euler_gamma)
DEG = 44
SMAX = 30

def _nodes(k, deg=DEG):
    j = np.arange(deg + 1)
    y = np.cos(np.pi * (j + 0.5) / (deg + 1))
    return y, k + 0.5 * (y + 1.0)

def _P_exact(s):  return EG2 / s - 1.0
def _Q_exact(s):  return EG2 * np.log(s - 1.0) / s - 1.0

_gP, _gQ = {}, {}

def P(s):
    s = np.asarray(s, float); out = np.zeros_like(s)
    m = s <= 3; out[m] = _P_exact(s[m])
    k = np.floor(s).astype(int)
    for kk in range(3, SMAX):
        mm = (k == kk) & (s > 3) & (s < SMAX)
        if mm.any():
            out[mm] = C.chebval(2 * (s[mm] - kk) - 1, _gP[kk]) / s[mm]
    return out

def Q(s):
    s = np.asarray(s, float); out = np.full_like(s, -1.0)
    m = (s > 2) & (s <= 4); out[m] = _Q_exact(s[m])
    k = np.floor(s).astype(int)
    for kk in range(4, SMAX):
        mm = (k == kk) & (s > 4) & (s < SMAX)
        if mm.any():
            out[mm] = C.chebval(2 * (s[mm] - kk) - 1, _gQ[kk]) / s[mm]
    out[s >= SMAX] = 0.0
    return out

def _step(k, val_k, h):
    # g(s) = k*val_k + int_k^s h(x-1) dx   on [k, k+1]
    y, s = _nodes(k)
    c = C.chebfit(y, h(s - 1.0), DEG)
    ci = 0.5 * C.chebint(c, lbnd=-1)
    ci[0] += k * val_k
    return ci

def _build():
    # order: P3 (needs Q on [2,3]), Q4 (needs P on [3,4]), P4 (Q on [3,4]), Q5 (P4), ...
    # the initial value at k is taken from the right end of the previous piece.
    for k in range(3, SMAX):
        vP = _P_exact(3.0) if k == 3 else float(C.chebval(1.0, _gP[k - 1]) / k)
        _gP[k] = _step(k, vP, Q)
        kq = k + 1
        if kq < SMAX:
            vQ = _Q_exact(4.0) if kq == 4 else float(C.chebval(1.0, _gQ[kq - 1]) / kq)
            _gQ[kq] = _step(kq, vQ, P)
_build()

def F(s): return 1.0 + P(s)
def f(s): return 1.0 + Q(s)

if __name__ == "__main__":
    import mpmath as mp
    mp.mp.dps = 30
    e2 = 2 * mp.e ** mp.euler
    fe = lambda t: e2 * mp.log(t - 1) / t                      # f on [2,4]
    Fe = lambda s: (e2 + mp.quad(fe, [2, s - 1])) / s          # F on [3,5]: sF = 2e^g + int_2^{s-1} f
    print("check P on [3,5] against mpmath (sF(s) = 2e^g + int_2^{s-1} f):")
    for s in [3.2, 3.7, 4.0, 4.5, 4.99]:
        print(f"  s={s}: P={P(np.array([s]))[0]:+.16e}  mp={float(Fe(mp.mpf(s)) - 1):+.16e}")
    print("check Q on [4,6]: s f(s) = 4 f(4) + int_4^s F(x-1) dx")
    for s in [4.3, 5.0, 5.8]:
        v = (4 * fe(mp.mpf(4)) + mp.quad(lambda x: Fe(x - 1), [4, s])) / s
        print(f"  s={s}: Q={Q(np.array([s]))[0]:+.16e}  mp={float(v - 1):+.16e}")
    # continuity at integers
    jmp = max(abs(C.chebval(1.0, _gP[k - 1]) - C.chebval(-1.0, _gP[k])) / k for k in range(4, SMAX))
    jmq = max(abs(C.chebval(1.0, _gQ[k - 1]) - C.chebval(-1.0, _gQ[k])) / k for k in range(5, SMAX))
    print("max jump at integers  P:", jmp, " Q:", jmq)
    import sys; sys.path.insert(0, "../indep")
    try:
        import sievefun as SF
        ss = np.linspace(0.5, 24.9, 2000)
        print("max |F-F_sievefun|, |f-f_sievefun| on [0.5,24.9]:",
              np.abs(F(ss) - SF.F(ss)).max(), np.abs(f(ss) - SF.f(ss)).max())
    except Exception as ex:
        print("sievefun comparison skipped:", ex)
    s = np.arange(2.0, 31.0, 2.0)
    print("s, P, Q:"); [print(f"  {a:4.0f} {b:+.3e} {c:+.3e}") for a, b, c in zip(s, P(s), Q(s))]
