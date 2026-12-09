"""Program B (independent check of sieve_arb.py), Session 94: F on [3,5] and f on [4,6] from their explicit integral
forms by mpmath quadrature at 30 digits (no shared code with sieve_arb.py; not rigorous):
  sF(s) = 2e^g + int_2^{s-1} 2e^g log(x-1)/x dx            (3 <= s <= 5),
  sf(s) = 2e^g log 3 + int_3^{s-1} F(x) dx                   (4 <= s <= 6), F from the line above (nested quad).
(An earlier odefun version, s <= 13, was too slow: it ran 20 and 50 minutes without output and was replaced.)
Tests that Program A's node enclosures (N = 4000) contain these values."""
import mpmath as mp
from flint import arb
from sieve_arb import SieveArb

mp.mp.dps = 30
EG2 = 2 * mp.exp(mp.euler)


def Fmp(s):
    s = mp.mpf(s)
    if s <= 3:
        return EG2 / s
    return (EG2 + mp.quad(lambda x: EG2 * mp.log(x - 1) / x, [2, s - 1])) / s


def fmp(s):
    s = mp.mpf(s)
    return (EG2 * mp.log(3) + mp.quad(Fmp, [3, 4, s - 1] if s > 5 else [3, s - 1])) / s


if __name__ == "__main__":
    N = 4000
    A = SieveArb(N=N, SMAX=8)
    bad = n = 0
    for j in range(3 * N, 6 * N + 1, N // 8):
        s = mp.mpf(j) / N
        tests = []
        if j <= 5 * N:
            tests.append(("F", A.Fn[j], Fmp(s)))
        if j >= 4 * N:
            tests.append(("f", A.fn[j], fmp(s)))
        for nm, enc, v in tests:
            n += 1
            ok = enc.overlaps(arb(mp.nstr(v, 25), 1e-22))
            bad += (not ok)
            print(f"s={float(s):.4f} {nm} mp {mp.nstr(v, 16)} enclosure {enc.str(16, radius=True)} ok {ok}", flush=True)
    print(f"checked {n}, failures {bad}")
