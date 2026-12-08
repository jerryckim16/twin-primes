"""The m = 1 ('delta') contribution to |B| for the 4-prime switched sets of Lichtman's Gamma_16..Gamma_19
(arXiv:2109.02851v2, Lemma 6.2, (6.17)-(6.20)). For these n the omega-argument (1-t-u-v-w)/v is < 1 on all of D_n
(so the cofactor m has no prime factor >= p3 unless m = 1), and the m = 1 terms count
  #{p1 p2 p3 p4 <= x in the ranges} ~ (x/log x) * int dt du dv / (t u v w),  w = 1 - t - u - v,
over the (t,u,v) with (t,u,v,w) in D_n. Inner integral in closed form: int dv/(v(S-v)) = log(v/(S-v))/S.
Gamma_20, Gamma_21: min of t+u+v+w(+x(+y)) over D_n exceeds 1, so the sets are empty (I_20 = I_21 = 0)."""
import numpy as np
from scipy.integrate import quad
rho, rhop, t1, t2, t3 = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589
D = {16: [(t2, t3)] * 4, 17: [(t2, t3)] * 3 + [(t3, rho)], 18: [(t2, t3)] * 2 + [(t3, rho)] * 2,
     19: [(t1, t2)] + [(t3, rho)] * 3}


def delta(n):
    (tl, th), (ul, uh), (vl, vh), (wl, wh) = D[n]

    def fu(u, t):
        S = 1 - t - u
        lo = max(vl, u, S - wh)
        hi = min(vh, S - wl, S / 2)
        if hi <= lo:
            return 0.0
        return (np.log(hi / (S - hi)) - np.log(lo / (S - lo))) / S / u

    def ft(t):
        return quad(fu, max(ul, t), uh, args=(t,), epsabs=1e-15, epsrel=1e-12, limit=400)[0] / t
    return quad(ft, tl, th, epsabs=1e-15, epsrel=1e-12, limit=400)[0]


if __name__ == "__main__":
    tot = 0
    for n in D:
        d = delta(n); tot += d
        print(n, f"{d:.10e}")
    print("I20, I21: min sums", t2 + 4 * t3, 6 * t3, "> 1 -> empty")
    print("total delta 16-19", tot)
