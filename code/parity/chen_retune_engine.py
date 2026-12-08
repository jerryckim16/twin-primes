#!/usr/bin/env python3
"""Shared engine for card M run 2 (2026-12-08): normalized linear-sieve functions and Lichtman caps.

Normalization as in WZS arXiv:2612.04863v1 p. 3:  sF(s) = 1 on [1,3], f(s) = 0 on s <= 2,
(sF)' = f(s-1) (s>3), (sf)' = F(s-1) (s>2).  So F = F_JR/(2e^g), f = f_JR/(2e^g), both -> e^{-g}/2.
Units: an unmarked root sifted to N^z at level T has density 4 f(T/z)/z in units of H_N (WZS (3.37)).

F, f are built by the Chebyshev-spectral recursion of run 1 (code/parity/chen_twin_retune.py, part A1),
in mpmath (dps 30), then tabulated on a uniform grid of step 1/4000 on [0, 64] and linearly interpolated
(interpolation error <= h^2/8 * max|F''| <= 3/8 * 6.25e-8 < 3e-8 per piece; the grid is aligned with the
integer kinks).  Beyond s = 64 both are set to their limit e^{-g}/2 (error below 1e-35, run 1).
"""
import math
import numpy as np
import mpmath as mp

EG = math.exp(0.57721566490153286061)
LIM = 1 / (2 * EG)

mp.mp.dps = 30
NCH = 40
SMAX = 64
_xs = [mp.cos(mp.pi * j / NCH) for j in range(NCH + 1)]


def _v2c(vals):
    N = NCH
    c = []
    for k in range(N + 1):
        s = mp.mpf(0)
        for j in range(N + 1):
            w = mp.mpf(1) / 2 if j in (0, N) else 1
            s += w * vals[j] * mp.cos(mp.pi * j * k / N)
        s *= mp.mpf(2) / N
        if k in (0, N):
            s /= 2
        c.append(s)
    return c


def _clen(c, x):
    b1 = b2 = mp.mpf(0)
    for ck in reversed(c[1:]):
        b1, b2 = 2 * x * b1 - b2 + ck, b1
    return x * b1 - b2 + c[0]


def _anti(c):
    N = len(c) - 1
    cc = list(c) + [mp.mpf(0), mp.mpf(0)]
    C = [mp.mpf(0)] * (N + 2)
    for k in range(1, N + 2):
        C[k] = (cc[k - 1] * (2 if k == 1 else 1) - cc[k + 1]) / (2 * k)
    C[0] = -sum(((-1) ** k) * C[k] for k in range(1, N + 2))
    return C


def _build():
    """normalized pieces: sF = 1 on [1,3], sf = 0 on [0,2]"""
    Fp, fp = {}, {}
    for n in (1, 2):
        Fp[n] = _v2c([1 / (n + (x + 1) / 2) for x in _xs])
    for n in (0, 1):
        fp[n] = [mp.mpf(0)] * (NCH + 1)
    for n in range(2, SMAX):
        A = _anti(Fp[n - 1])
        nf = 0 if n == 2 else n * _clen(fp[n - 1], mp.mpf(1))
        fp[n] = _v2c([(nf + _clen(A, x) / 2) / (n + (x + 1) / 2) for x in _xs])
        if n >= 3:
            A = _anti(fp[n - 1])
            nF = n * _clen(Fp[n - 1], mp.mpf(1))
            Fp[n] = _v2c([(nF + _clen(A, x) / 2) / (n + (x + 1) / 2) for x in _xs])
    return Fp, fp


_FP, _fP = _build()
H = 1 / 4000
_grid = np.arange(0, SMAX * 4000 + 1) * H
_Ftab = np.empty_like(_grid)
_ftab = np.empty_like(_grid)
for n in range(0, SMAX):
    sl = slice(n * 4000, (n + 1) * 4000 + 1)
    x = 2 * (_grid[sl] - n) - 1
    if n == 0:
        _Ftab[sl] = 0.0  # unused (F only for s >= 1)
        _ftab[sl] = 0.0
        continue
    _Ftab[sl] = np.polynomial.chebyshev.chebval(x, np.array([float(c) for c in _FP[n]])) if n >= 1 else 0
    _ftab[sl] = np.polynomial.chebyshev.chebval(x, np.array([float(c) for c in _fP[n]]))
_Ftab[:4000] = 1.0 / np.maximum(_grid[:4000], 1e-300)  # s in (0,1): extend 1/s (never used on legal domains)


def Fn(s):
    s = np.asarray(s, dtype=float)
    out = np.interp(s, _grid, _Ftab)
    return np.where(s >= SMAX, LIM, np.where(s < 1, 1 / np.maximum(s, 1e-300), out))


def fn(s):
    s = np.asarray(s, dtype=float)
    out = np.interp(s, _grid, _ftab)
    return np.where(s >= SMAX, LIM, np.where(s <= 2, 0.0, out))


def fn_exact(s):
    """mpmath value from the spectral pieces (for checks)."""
    s = mp.mpf(s)
    if s <= 2:
        return mp.mpf(0)
    n = int(mp.floor(s))
    return _clen(_fP[n], 2 * (s - n) - 1)


def Fn_exact(s):
    s = mp.mpf(s)
    if s <= 3:
        return 1 / s
    n = int(mp.floor(s))
    return _clen(_FP[n], 2 * (s - n) - 1)


# ------------------------------------------------------------------ Lichtman caps (arXiv:2309.08522v1 (6.2),(6.4))
class Caps:
    """a = 1: Goldbach (|a| ~ x, entry 1-(theta+3t)/2);  a = 0: twins (|a| = 2, entry 1 - 3t/2).
    theta = 7/32 (Kim-Sarnak) or 0 (Pascadi's theta-free levels as used by R. Li arXiv:2405.05727v4)."""

    def __init__(self, theta, a):
        self.th, self.a = theta, a
        th = theta
        self.mu = (1 - th) / (4 - 3 * th) if a == 0 else None
        if a == 1:
            # balance point of (1+t)/2 with 1-(th+3t)/2:  t = (1-th)/4
            self.mu = min((1 - th) / (4 - 3 * th), (1 - th) / 4)

    def v(self, t):
        th, a = self.th, self.a
        return np.minimum(np.minimum((1 + t) / 2, (1 - (1.5 - 2 * th) * t) / (1 + th)), 1 - (a * th + 3 * t) / 2)

    def w(self, x, y, z):
        th, a = self.th, self.a
        m = np.minimum(np.minimum(((5 - 4 * th) - (3 - 4 * th) * z) / (8 - 6 * th), (5 - a * th - 3 * z) / 8), 1 - 2 * y)
        return np.where(m >= (1 + x) / 2, m, 0.0)

    def V(self, x, y, z):
        v = self.v
        psi = lambda A, B: np.where(A >= B, A, 0.0)
        return np.maximum.reduce([v(x), v(y), v(x + y), v(x + y + z), self.w(x, y, z), self.w(x, z, y),
                                  psi(v(x + z), x + 2 * y + z), psi(v(y + z), 2 * x + y + z)])
