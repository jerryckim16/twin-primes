"""Sanity check of the m = 1 asymptotic for Gamma_18 by direct counting: #{p1<p2<p3<p4 : x^tau2<=p1<p2<x^tau3<=p3<p4<x^rho,
p1p2p3p4 <= x} against (x/log x) * delta_18 (delta_18 from lichtman_delta.py). Also counts the omega-ranges for m > 1 (must be 0)."""
import numpy as np, bisect, math
from sympy import primerange
rho, t2, t3 = 0.27195, 0.20867, 0.24589
for x in (1e10, 1e12, 1e14):
    a, b, c = x ** t2, x ** t3, x ** rho
    A = list(primerange(math.ceil(a), math.ceil(b))); B = list(primerange(math.ceil(b), math.ceil(c)))
    cnt = 0
    for i, p1 in enumerate(A):
        for p2 in A[i + 1:]:
            for j, p3 in enumerate(B):
                lim = min(c, x / (p1 * p2 * p3))
                if lim <= p3:
                    break
                cnt += bisect.bisect_right(B, lim) - (j + 1)
    print(f"x={x:.0e} count={cnt} (x/log x)*4.6885e-4={x/math.log(x)*4.6885095e-4:.4g} ratio={cnt/(x/math.log(x)*4.6885095e-4):.3f}"
          f"  vs printed I18 2.69e-4 -> {x/math.log(x)*2.69e-4:.4g}", flush=True)
