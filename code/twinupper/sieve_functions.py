"""Linear-sieve functions F, f and Buchstab omega, piecewise Chebyshev per unit interval (float64 pilot).

Definitions (standard; Lichtman arXiv:2109.02851v2, Thm 2.10 and Sec. 6.1):
  F(s) = 2e^g/s on (0,3], f(s) = 0 on (0,2];  (sF(s))' = f(s-1) (s>3),  (sf(s))' = F(s-1) (s>2).
  omega(u) = 1/u on [1,2], (u omega(u))' = omega(u-1) (u>2), omega = 0 for u < 1.
Note: the paper's p.29 line "F(s) = 2e^g/s [1 + int_2^{s-1} f]" is a misprint for sF(s) = 2e^g + int_2^{s-1} f
(the printed form does not tend to 1); we use the standard definition of its Theorem 2.10 (Iwaniec).
"""
import numpy as np
from numpy.polynomial import chebyshev as C

EG2 = 2 * np.exp(np.euler_gamma)
DEG = 48
SMAX = 40  # F, f tabulated on [1, SMAX]; beyond, |F-1|, |f-1| < 1e-30 (super-exponential decay)
_x = np.cos(np.pi * (np.arange(DEG + 1) + 0.5) / (DEG + 1)) * 0.5 + 0.5  # nodes in [0,1]


def _fit(vals):
    return C.chebfit(2 * _x - 1, vals, DEG)


def _ev(c, x):
    return C.chebval(2 * x - 1, c)


def _integ_from0(c):
    """antiderivative in x in [0,1] (variable x), value 0 at x=0."""
    ci = C.chebint(c, lbnd=-1) * 0.5  # dx = d(2x-1)/2
    return ci


def _build(first_k, init_fn, k_end, recur_other, self_at_k):
    pass


class Tables:
    def __init__(self):
        # F on [k,k+1] for k=1..SMAX-1 ; f likewise ; omega on [1, 8]
        self.F = {}
        self.f = {}
        for k in (1, 2):
            self.F[k] = _fit(EG2 / (k + _x))
        self.f[1] = _fit(0 * _x)
        self.f[2] = _fit(EG2 * np.log(1 + _x) / (2 + _x))
        Fk = {k: None for k in range(SMAX)}
        for k in range(3, SMAX):
            # sF(s) = kF(k) + int_{k-1}^{s-1} f ; s f(s) = k f(k) + int_{k-1}^{s-1} F
            Fk_val = _ev(self.F[k - 1], 1.0)
            fk_val = _ev(self.f[k - 1], 1.0)
            IF = _integ_from0(self.f[k - 1])
            If = _integ_from0(self.F[k - 1])
            self.F[k] = _fit((k * Fk_val + _ev(IF, _x)) / (k + _x))
            self.f[k] = _fit((k * fk_val + _ev(If, _x)) / (k + _x))
        self.w = {1: _fit(1 / (1 + _x))}
        for k in range(2, 12):
            wk = _ev(self.w[k - 1], 1.0)
            Iw = _integ_from0(self.w[k - 1])
            self.w[k] = _fit((k * wk + _ev(Iw, _x)) / (k + _x))

    def _eval(self, tab, s, lo, hi, below, above):
        s = np.asarray(s, dtype=float)
        out = np.empty_like(s)
        k = np.floor(s).astype(int)
        out[s < lo] = below(s[s < lo]) if callable(below) else below
        out[s >= hi] = above
        mid = (s >= lo) & (s < hi)
        for kk in np.unique(k[mid]):
            m = mid & (k == kk)
            out[m] = _ev(tab[kk], s[m] - kk)
        return out

    def Ff(self, s):
        return self._eval(self.F, s, 1.0, SMAX, lambda t: EG2 / np.maximum(t, 1e-300), 1.0)

    def ff(self, s):
        return self._eval(self.f, s, 1.0, SMAX, 0.0, 1.0)

    def omega(self, u):
        return self._eval(self.w, u, 1.0, 12, 0.0, np.exp(-np.euler_gamma))


T = Tables()
F = T.Ff
f = T.ff
omega = T.omega

if __name__ == "__main__":
    import mpmath as mp
    # spot checks against closed forms
    print("F(2.5)", F(np.array([2.5]))[0], EG2 / 2.5)
    print("f(3.5)", f(np.array([3.5]))[0], EG2 * np.log(2.5) / 3.5)
    print("omega(2.5)", omega(np.array([2.5]))[0], (1 + np.log(1.5)) / 2.5)
    print("F(10), f(10)", F(np.array([10.0]))[0], f(np.array([10.0]))[0])
    print("omega(8)", omega(np.array([8.0]))[0], np.exp(-np.euler_gamma))
    # continuity at integers
    for k in range(3, 8):
        print(k, _ev(T.F[k - 1], 1.0) - _ev(T.F[k], 0.0), _ev(T.f[k - 1], 1.0) - _ev(T.f[k], 0.0))
    # omega(3.5) by mpmath directly: 3.5 w = 1 + int_1^2 dt/t + int_2^2.5 (1+log(t-1))/t
    v = (1 + mp.log(2) + mp.quad(lambda t: (1 + mp.log(t - 1)) / t, [2, 2.5])) / 3.5
    print("omega(3.5)", omega(np.array([3.5]))[0], float(v))


# ---- fast evaluation: per-cell cubic Hermite on a grid of step 1/1000 aligned with the integers (kinks of F, f
# ---- at integers are cell boundaries; each cell uses one-sided derivatives from its own Chebyshev piece).
def _hermite_table(tab, lo, hi, h=1e-3):
    from numpy.polynomial import chebyshev as C
    n_per = int(round(1 / h))
    V0, V1, D0, D1 = [], [], [], []
    for k in range(lo, hi):
        c = tab[k]; dc = C.chebder(c) * 2.0  # d/dx of c(2x-1)
        x = np.arange(n_per + 1) / n_per
        v = C.chebval(2 * x - 1, c); d = C.chebval(2 * x - 1, dc)
        V0.append(v[:-1]); V1.append(v[1:]); D0.append(d[:-1]); D1.append(d[1:])
    return lo, h, np.concatenate(V0), np.concatenate(V1), np.concatenate(D0), np.concatenate(D1)


def _hermite_eval(tb, s):
    lo, h, V0, V1, D0, D1 = tb
    y = (s - lo) / h
    i = np.clip(np.floor(y).astype(int), 0, len(V0) - 1)
    x = y - i
    x2, x3 = x * x, x * x * x
    return ((2 * x3 - 3 * x2 + 1) * V0[i] + (x3 - 2 * x2 + x) * h * D0[i] + (-2 * x3 + 3 * x2) * V1[i]
            + (x3 - x2) * h * D1[i])


_FT = _hermite_table(T.f, 1, SMAX)


def f_fast(s):
    s = np.asarray(s, dtype=float)
    out = np.where(s >= SMAX, 1.0, 0.0)
    m = (s >= 2.0) & (s < SMAX)
    out[m] = _hermite_eval(_FT, s[m])
    return out
