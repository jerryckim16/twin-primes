"""Rigorous (interval) enclosures of the linear-sieve functions F, f on [1, SMAX]  (Program A, Session 94).

Definitions (Iwaniec; Lichtman arXiv:2109.02851v2 Thm 2.10, as used in code/twinupper/sieve_functions.py):
  F(s) = 2e^g/s on (0,3],  f(s) = 0 on (0,2],  (sF(s))' = f(s-1) for s > 3,  (sf(s))' = F(s-1) for s > 2.
Hence f(s) = 2e^g log(s-1)/s on [2,4] (closed form, used directly), and for s > 3 (resp. s > 4)
  sF(s) = 3F(3) + int_3^s f(t-1) dt,     sf(s) = 4f(4) + int_4^s F(t-1) dt.

Method (python-flint arb, outward-rounded ball arithmetic; every quantity is an enclosure):
  grid s_j = j/N (aligned with the integers, where the derivatives of F, f jump), cells [s_j, s_{j+1}].
  * Node values: the integrals are accumulated cell by cell by the trapezoid rule WITH its exact remainder
        int_a^b g = h (g(a)+g(b))/2 - h^3/12 g''(xi),  xi in (a,b),
    valid because g is C^2 on the open cell (all kinks are at integers); g'' is enclosed on the cell.
  * Cell ranges (needed for g''): F(s) for s in the cell lies in (3F(3) + I(s_j) + [0,h]*range(f(.-1) on cell))/[s_j,s_{j+1}]
    (the integral over a partial cell lies in [0,h]*range), likewise for f. No circularity: only earlier cells are used.
  * Derivatives from the delay equations (valid on open cells): for s > 2:  f' = (F(s-1) - f(s))/s,
    F'(s) = (f(s-1) - F(s))/s for s > 0 (f(s-1) = 0 for s < 3, so this is also -F/s there),
    f'' = (F'(s-1) - 2 f'(s))/s,  F'' = (f'(s-1) - 2F'(s))/s, with f' = 0 on (0,2).
Output: node enclosures and cell-range enclosures; evaluation of F, f on a ball argument (hull over cells met).
Tail: not needed here (SMAX = 20 covers every argument where |F-1|, |1-f| exceed the enclosure widths; beyond SMAX
callers must supply their own bound).  Used by certify_Gbig_2023.py and certify_R_2023.py (Session 94).
"""
import sys
from flint import arb, ctx

ctx.prec = 160


def hull(a, b):
    lo = min(a.lower(), b.lower())
    hi = max(a.upper(), b.upper())
    return arb(lo).union(arb(hi))


def intersect(a, b):
    lo = max(a.lower(), b.lower())
    hi = min(a.upper(), b.upper())
    if lo > hi:
        raise ValueError("empty intersection: enclosures inconsistent")
    return arb(lo).union(arb(hi))


class SieveArb:
    def __init__(self, N=1000, SMAX=20):
        self.N, self.SMAX = N, SMAX
        h = arb(1) / N
        self.h = h
        EG2 = 2 * arb.const_euler().exp()
        self.EG2 = EG2
        J = SMAX * N
        Fn = [None] * (J + 1)   # node values at s_j, j >= N  (s >= 1)
        fn = [None] * (J + 1)
        Fr = [None] * J         # cell ranges on [s_j, s_{j+1}]
        fr = [None] * J
        dF = [None] * J         # F' range on cell
        df = [None] * J         # f' range on cell (only s >= 1)
        def s_(j):
            return arb(j) / N
        def cell(j):
            return arb(j).union(arb(j + 1)) / N
        # closed forms: F on [1,3], f on [1,4]
        for j in range(N, 3 * N + 1):
            Fn[j] = EG2 / s_(j)
        for j in range(N, 4 * N + 1):
            fn[j] = arb(0) if j <= 2 * N else EG2 * (s_(j) - 1).log() / s_(j)
        for j in range(N, 3 * N):
            c = cell(j)
            Fr[j] = EG2 / c
        for j in range(N, 4 * N):
            if j < 2 * N:
                fr[j] = arb(0)
            else:
                c = cell(j)
                # log(s-1)/s on the cell: log(s-1) in [log(s_j-1), log(s_{j+1}-1)] (s_j-1 >= 1 > 0)
                lo = (s_(j) - 1).log() if j > 2 * N else arb(0)
                fr[j] = EG2 * hull(lo, (s_(j + 1) - 1).log()) / c
        # derivative ranges on a cell, from the delay equations (only for cells whose ranges are known)
        def dF_cell(j):
            c = cell(j)
            fprev = fr[j - N] if j - N >= N else arb(0)   # f(s-1); f = 0 for s-1 < 2
            return (fprev - Fr[j]) / c
        def df_cell(j):
            if j < 2 * N:
                return arb(0)
            c = cell(j)
            return (Fr[j - N] - fr[j]) / c
        def d2F_cell(j):   # F'' = (f'(s-1) - 2F'(s))/s
            c = cell(j)
            return (df[j - N] - 2 * dF[j]) / c
        def d2f_cell(j):   # f'' = (F'(s-1) - 2 f'(s))/s, s > 2
            c = cell(j)
            return (dF[j - N] - 2 * df[j]) / c
        for j in range(N, 3 * N):
            dF[j] = dF_cell(j) if j >= 2 * N else (-Fr[j] / cell(j))
        for j in range(N, 4 * N):
            if j < 2 * N:
                df[j] = arb(0)
        # f' on [2,3]: needs Fr on [1,2]: fine; on [3,4]: needs Fr on [2,3]: fine
        for j in range(2 * N, 4 * N):
            df[j] = df_cell(j)
        for j in range(N, 3 * N):
            Fr[j] = intersect(Fr[j], Fn[j] + h.union(arb(0)) * dF[j])
        for j in range(2 * N, 4 * N):
            fr[j] = intersect(fr[j], fn[j] + h.union(arb(0)) * df[j])
        # march
        IF = arb(0)   # int_3^{s} f(t-1) dt
        If = arb(0)   # int_4^{s} F(t-1) dt
        F3, f4 = Fn[3 * N], fn[4 * N]
        jF, jf = 3 * N, 4 * N   # next cell to process for F, f
        while jF < J or jf < J:
            # process F cell jF (needs f data on cell jF-N), then f cell jf (needs F data on cell jf-N)
            if jF < J and (jF - N) < jf:
                j = jF
                # ensure dF of cell j-N... trapezoid for int over [s_j, s_{j+1}] of f(t-1): g = f(.-1), g'' = f''(cell j-N)
                g2 = d2f_cell(j - N)
                c = cell(j)
                Fr[j] = (3 * F3 + IF + h.union(arb(0)) * fr[j - N]) / c
                IF = IF + h * (fn[j - N] + fn[j - N + 1]) / 2 - h ** 3 / 12 * g2
                Fn[j + 1] = (3 * F3 + IF) / s_(j + 1)
                dF[j] = dF_cell(j)
                for _ in range(2):  # mean-value tightening: F(s) in F(s_j) + [0,h] F'(cell); both are enclosures
                    Fr[j] = intersect(Fr[j], Fn[j] + h.union(arb(0)) * dF[j])
                    dF[j] = dF_cell(j)
                jF += 1
            elif jf < J:
                j = jf
                g2 = d2F_cell(j - N)
                c = cell(j)
                fr[j] = (4 * f4 + If + h.union(arb(0)) * Fr[j - N]) / c
                If = If + h * (Fn[j - N] + Fn[j - N + 1]) / 2 - h ** 3 / 12 * g2
                fn[j + 1] = (4 * f4 + If) / s_(j + 1)
                df[j] = df_cell(j)
                for _ in range(2):
                    fr[j] = intersect(fr[j], fn[j] + h.union(arb(0)) * df[j])
                    df[j] = df_cell(j)
                jf += 1
            else:
                raise RuntimeError("scheduling")
        self.Fn, self.fn, self.Fr, self.fr, self.dF, self.df = Fn, fn, Fr, fr, dF, df
        # F'' cell ranges (cells with s >= 2, so that f'(s-1) is defined by the table; f' = 0 below 2)
        d2F = [None] * J
        for j in range(2 * N, J):
            d2F[j] = d2F_cell(j)
        self.d2F = d2F
        d2f = [None] * J
        for j in range(2 * N, J):
            d2f[j] = d2f_cell(j) if j >= 2 * N else arb(0)
        self.d2f = d2f
        # Phi(s) = int_2^s (1 - f(x)) dx at the nodes s_j >= 2 (trapezoid, exact remainder +h^3/12 f''(xi))
        Phi = [None] * (J + 1)
        Phi[2 * N] = arb(0)
        for j in range(2 * N, J):
            Phi[j + 1] = Phi[j] + h * (2 - fn[j] - fn[j + 1]) / 2 + h ** 3 / 12 * d2f[j]
        self.Phi = Phi
        # block hulls (64 cells) of f, f' cell ranges for fast range queries
        B = 64
        self.B = B
        self.fr_blk, self.df_blk = {}, {}
        for b0 in range(N, J, B):
            hf = fr[b0]; hd = df[b0]
            for j in range(b0 + 1, min(b0 + B, J)):
                hf = hull(hf, fr[j]); hd = hull(hd, df[j])
            self.fr_blk[(b0 - N) // B] = hf
            self.df_blk[(b0 - N) // B] = hd
        # Psi(s) = int_2^s (F(x) - 1) dx at the nodes s_j >= 2: trapezoid with exact remainder -h^3/12 F''(xi)
        Psi = [None] * (J + 1)
        Psi[2 * N] = arb(0)
        for j in range(2 * N, J):
            Psi[j + 1] = Psi[j] + h * (Fn[j] + Fn[j + 1] - 2) / 2 - h ** 3 / 12 * d2F[j]
        self.Psi = Psi

    def _cells(self, x):
        """indices of cells meeting the ball x (x within [1, SMAX])."""
        N = self.N
        lo = float(x.lower()) * N
        hi = float(x.upper()) * N
        import math
        if lo < N or hi >= self.SMAX * N:   # S94 audit fix 6: no silent clipping
            raise ValueError("argument outside the table [1, SMAX)")
        a = max(N, math.floor(lo) - 1)
        b = min(self.SMAX * N - 1, math.floor(hi) + 1)
        return range(a, b + 1)

    def dF_ball(self, x):
        """enclosure of F'(x) for a ball x in [2, SMAX] (hull of cell ranges met)."""
        out = None
        for j in self._cells(x):
            out = self.dF[j] if out is None else hull(out, self.dF[j])
        return out

    def Psi_ball(self, x):
        """enclosure of Psi(x) = int_2^x (F-1) for a ball x in [2, SMAX): Taylor at the node s_j <= x.lower()
        with Lagrange remainder (x-s_j)^2/2 * F'(xi), F' enclosed on the cells between s_j and x.upper()."""
        import math
        N = self.N
        j = math.floor(float(x.lower()) * N)
        while not (arb(j) / N <= x.lower()):   # guard (S94 audit fix 5: step down unless certified <=)
            j -= 1
        k = math.floor(float(x.upper()) * N)
        if j < 2 * N or k >= self.SMAX * N:
            raise ValueError("Psi_ball: argument outside [2, SMAX)")
        dFr = self.dF[j]
        for i in range(j + 1, k + 1):
            dFr = hull(dFr, self.dF[i])
        d = x - arb(j) / N
        return self.Psi[j] + d * (self.Fn[j] - 1) + d * d / 2 * dFr

    def range_hull(self, which, j0, j1):
        """hull of the cell ranges of f ('f') or f' ('df') over cells j0..j1 (inclusive)."""
        R = self.fr if which == "f" else self.df
        Bk = self.fr_blk if which == "f" else self.df_blk
        B = self.B
        out = None
        j = j0
        while j <= j1:
            if (j - self.N) % B == 0 and j + B - 1 <= j1 and ((j - self.N) // B) in Bk:   # S94 audit fix 2
                x = Bk[(j - self.N) // B]; j += B
            else:
                x = R[j]; j += 1
            out = x if out is None else hull(out, x)
        return out

    def eval(self, which, x):
        """enclosure of F(x) or f(x) for a ball x in [1, SMAX] (hull of the cell ranges met; conservative)."""
        R = self.Fr if which == "F" else self.fr
        out = None
        for j in self._cells(x):
            out = R[j] if out is None else hull(out, R[j])
        return out


if __name__ == "__main__":
    import time
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    t0 = time.time()
    S = SieveArb(N=N, SMAX=20)
    print(f"# N = {N}, SMAX = 20, prec = {ctx.prec}, time {time.time() - t0:.1f}s")
    for s in (3, 4, 5, 6, 7, 8, 10, 12, 15, 20):
        j = s * N
        print(f"s={s:2d}  F-1 = {S.Fn[j] - 1}  rad {float(S.Fn[j].rad()):.2e}   1-f = {1 - S.fn[j]}  rad {float(S.fn[j].rad()):.2e}")
    # certified monotonicity on the grid cells: F' < 0 on (1, SMAX), f' > 0 on (2, SMAX); and f < 1 < F
    badF = [j for j in range(N, 20 * N) if not (S.dF[j] < 0)]
    badf = [j for j in range(2 * N, 20 * N) if not (S.df[j] > 0)]
    badFf = [j for j in range(N, 20 * N) if not (S.Fr[j] > 1 and S.fr[j] < 1)]
    print("cells where F' < 0 not certified:", len(badF), (badF[:3], badF[-3:]) if badF else "")
    print("cells where f' > 0 not certified:", len(badf), (badf[:3], badf[-3:]) if badf else "")
    print("cells where f < 1 < F not certified:", len(badFf), (badFf[:3], badFf[-3:]) if badFf else "")
    maxrad = max(float(S.Fn[j].rad()) for j in range(N, 20 * N + 1)), max(float(S.fn[j].rad()) for j in range(N, 20 * N + 1))
    print("max node radius F, f:", maxrad)
    print("max cell-range width F, f on [3,20]:", max(float(S.Fr[j].rad()) for j in range(3 * N, 20 * N)),
          max(float(S.fr[j].rad()) for j in range(4 * N, 20 * N)))
