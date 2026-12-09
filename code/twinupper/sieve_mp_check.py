"""Program B (independent check of sieve_arb.py): F, f by mpmath's Taylor-series ODE solver (mp.odefun), method of steps
on unit intervals, 20 digits (KMAX = 8: s <= 8); no shared code with sieve_arb.py. Not rigorous; used only to test that Program A's
enclosures contain an independent high-precision computation.
  F' = (f(s-1) - F)/s  (s > 3),   f' = (F(s-1) - f)/s  (s > 2);   F = 2e^g/s on (0,3], f = 2e^g log(s-1)/s on [2,4].
"""
import mpmath as mp
from sieve_arb import SieveArb

mp.mp.dps = 20
EG2 = 2 * mp.exp(mp.euler)
KMAX = 8


def F0(s):
    return EG2 / s


def f0(s):
    return EG2 * mp.log(s - 1) / s if s >= 2 else mp.mpf(0)


Fs = {}   # Fs[k] solves on [k, k+1]
fs = {}
for k in range(3, KMAX):
    Fprev_f = (lambda x: f0(x)) if k - 1 < 4 else fs[k - 1]          # f on [k-1, k]
    Fstart = F0(mp.mpf(3)) if k == 3 else Fs[k - 1](mp.mpf(k))
    Fs[k] = mp.odefun(lambda s, y, g=Fprev_f: (g(s - 1) - y) / s, mp.mpf(k), Fstart)
    if k >= 4:
        Fprev = (lambda x: F0(x)) if k - 1 < 3 else Fs[k - 1]
        fstart = f0(mp.mpf(4)) if k == 4 else fs[k - 1](mp.mpf(k))
        fs[k] = mp.odefun(lambda s, y, g=Fprev: (g(s - 1) - y) / s, mp.mpf(k), fstart)


def Fmp(s):
    s = mp.mpf(s)
    return F0(s) if s <= 3 else Fs[min(int(mp.floor(s)) if s < KMAX else KMAX - 1, KMAX - 1)](s)


def fmp(s):
    s = mp.mpf(s)
    return f0(s) if s <= 4 else fs[min(int(mp.floor(s)), KMAX - 1)](s)


if __name__ == "__main__":
    from flint import arb
    N = 2000
    A = SieveArb(N=N, SMAX=20)
    bad = 0
    pts = [mp.mpf(j) / 4 for j in range(12, 4 * 8)]
    for s in pts:
        j = int(s * N)
        Fb, fb = Fmp(s), fmp(s)
        okF = A.Fn[j].contains(arb(mp.nstr(Fb, 28)))
        okf = A.fn[j].contains(arb(mp.nstr(fb, 28)))
        if not (okF and okf):
            bad += 1
        print(f"s={float(s):6.2f}  F-1 mp {mp.nstr(Fb - 1, 12):>18}  in A: {okF}   1-f mp {mp.nstr(1 - fb, 12):>18}  in A: {okf}")
    print("points:", len(pts), "not contained:", bad)
