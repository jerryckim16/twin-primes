"""Two-dimensional integrals with the one-variable level vt(t) of (6.2) (alpha=0).
Integrands are of the form  phi(s)/(t u^k)  with  s = (vt(t) - t - u)/D,  D = u or rho'.
Nested Gauss-Legendre with exact breakpoints:
  u-breaks: where s hits a singular point of phi (odd integers for F; the step points
  of H^Wu), i.e. u = (vt(t)-t)/(1+S)  (D=u)  or  u = vt(t)-t-S*rho'  (D=rho');
  t-breaks: kinks of vt (mu_0 (1/4 at theta = 0; 25/107 at 7/32), 2/7) and the t where a u-break meets a u-bound
  (vt is affine between its kinks, so these are found exactly by linear solve)."""
import numpy as np
from level import vt1, MU0, X23
from sieve2 import P

F_SING = [3.0, 5.0, 7.0, 9.0, 11.0, 13.0]
H_STEPS = np.array([2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0])
H_VALS = np.array([0.0287118, 0.0280509, 0.0264697, 0.0241936, 0.0214619, 0.0183875,
                   0.0149960, 0.0117724, 0.0094724, 0.0090024])

def Hwu(s):
    s = np.asarray(s, float)
    out = np.zeros_like(s)
    # 2.0 <= s <= 2.1 -> first value; (2.1,2.2] -> second; ... ; (2.9,3.0] -> last
    m = (s >= 2.0) & (s <= 3.0)
    k = np.clip(np.ceil((s[m] - 2.0) * 10 - 1e-12).astype(int) - 1, 0, 9)
    out[m] = H_VALS[k]
    return out

def ubreak(t, S, D):
    th = vt1(t)
    return (th - t) / (1.0 + S) if D is None else th - t - S * D

def integrate2(ta, tb, ulo, uhi, integrand, S_list, D, m=12):
    """ulo, uhi: callables of t (affine). D=None means s=(vt-t-u)/u else s=(vt-t-u)/D."""
    gx, gw = np.polynomial.legendre.leggauss(m)
    tbr = {ta, tb}
    kinks = sorted({ta, tb} | {x for x in (MU0, X23) if ta < x < tb})
    for a, b in zip(kinks[:-1], kinks[1:]):
        for S in S_list:
            for bnd in (ulo, uhi):
                g = lambda t: ubreak(t, S, D) - bnd(t)       # affine on [a,b]
                ga, gb = g(a), g(b)
                if ga * gb < 0:
                    tbr.add(a + (b - a) * ga / (ga - gb))
    tbr = np.array(sorted(tbr | set(kinks)))
    total = 0.0
    for a, b in zip(tbr[:-1], tbr[1:]):
        T = 0.5 * (a + b) + 0.5 * (b - a) * gx
        for t, wt in zip(T, gw):
            lo, hi = ulo(t), uhi(t)
            if hi <= lo: continue
            ub = [ubreak(t, S, D) for S in S_list]
            br = np.array(sorted({lo, hi} | {x for x in ub if lo < x < hi}))
            ua, ubb = br[:-1], br[1:]
            U = (0.5 * (ua + ubb)[:, None] + 0.5 * (ubb - ua)[:, None] * gx[None, :]).ravel()
            WU = (0.5 * (ubb - ua)[:, None] * gw[None, :]).ravel()
            total += 0.5 * (b - a) * wt * float(WU @ integrand(np.full(len(U), t), U))
    return total

def s_u(t, u):   return (vt1(t) - t - u) / u
def s_r(t, u, rp): return (vt1(t) - t - u) / rp
