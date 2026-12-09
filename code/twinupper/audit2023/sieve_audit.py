"""Audit (Session 93 G-audit): own linear-sieve F, f from the DDE (sF)'=f(s-1), (sf)'=F(s-1), sF=2e^g on [1,3],
f=0 on (0,2]. Per unit interval [n,n+1] Chebyshev series of s*F(s), s*f(s), integrated exactly. Written for the
audit; no repo code used."""
import numpy as np
from numpy.polynomial import Chebyshev as Ch
EG2 = 2 * np.exp(0.5772156649015329)
DEG, NMAX = 36, 40
sF, sf = {}, {}          # n -> Chebyshev of s*F(s) / s*f(s) on [n, n+1]
sF[1] = Ch.interpolate(lambda s: EG2 + 0 * s, 1, [1, 2]); sF[2] = Ch.interpolate(lambda s: EG2 + 0 * s, 1, [2, 3])
sf[1] = Ch.interpolate(lambda s: 0 * s, 1, [1, 2])
def shifted(d, n):      # function x -> (s*G)(x-1)/(x-1) on [n,n+1], from piece n-1
    p = d[n - 1]
    return Ch.interpolate(lambda x: p(x - 1) / (x - 1), DEG, [n, n + 1])
for n in range(2, NMAX):
    g = shifted(sF, n).integ(lbnd=n)                       # int_n^s F(x-1) dx
    base = sf[n - 1](n) if n > 2 else 0.0
    sf[n] = g + base
    if n >= 3:
        h = shifted(sf, n).integ(lbnd=n)
        sF[n] = h + sF[n - 1](n)
def one_minus_f(s):
    s = np.asarray(s, float); out = np.zeros_like(s)
    out[s <= 2] = 1.0
    m = (s > 2) & (s < NMAX)
    n = np.floor(s[m]).astype(int)
    vals = np.empty(n.size)
    for k in np.unique(n):
        sel = n == k
        vals[sel] = 1 - sf[k](s[m][sel]) / s[m][sel]
    out[m] = vals
    return out
def F(s):
    s = np.asarray(s, float); n = np.clip(np.floor(s).astype(int), 1, NMAX - 1)
    return np.array([sF[k](x) / x for k, x in zip(np.atleast_1d(n), np.atleast_1d(s))])
if __name__ == "__main__":
    import math
    print("f(4) check", 1 - one_minus_f([4.0])[0], EG2 * math.log(3) / 4)
    print("f(3) check", 1 - one_minus_f([3.0])[0], EG2 * math.log(2) / 3)
    print("F(4)", F([4.0])[0], "continuity f at 5:", sf[4](5) - sf[5](5), "F at 5:", sF[4](5) - sF[5](5))
    for s in (5, 6, 8, 10, 12, 15, 20, 25, 30, 35): print(s, one_minus_f([s])[0], 1 - F([s])[0])
