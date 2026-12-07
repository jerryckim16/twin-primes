"""Exploration (Session 87, 7 Dec 2026): Sato-Tate angles of elliptic curves at twin primes.

Question: do the normalised Hecke eigenvalues x_p = a_p(E)/(2 sqrt p) at the two members of a twin pair (p, p+2)
correlate?  Statistic: mean of U1(x_p) U1(x_{p+2}) = 4 x_p x_{p+2} (Chebyshev U_1(cos t) = 2 cos t), and of
U2(x)U2(x') with U2(c) = 4c^2 - 1, over (i) twin pairs, (ii) pairs (p, p+6) both prime, (iii) consecutive primes,
compared with 0 (independent Sato-Tate; each U_j has mean 0, variance 1 under ST for non-CM curves).
Positive control: the CM curve 32a2 (y^2 = x^3 - x), a_p = 0 for p = 3 mod 4, so U1 U1 = 0 identically on twins > 3.

Usage: python3.13 -I sato_tate_twins.py N      (needs cypari2, numpy; N = 10**8 takes a few minutes)
Heuristic / exploratory.  Not a result.
"""
import sys, math
import numpy as np
import cypari2

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9, silent=True)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**7
CURVES = {"11a1": [0, -1, 1, -10, -20], "37a1": [0, 0, 1, -1, 0], "5077a1": [0, 0, 1, -7, 6],
          "32a2(CM)": [0, 0, 0, -1, 0]}

sieve = np.ones(N + 7, dtype=bool); sieve[:2] = False
for i in range(2, int((N + 6) ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
primes = np.nonzero(sieve)[0]
primes = primes[(primes >= 5) & (primes <= N)]
print(f"N = {N}, primes 5..N: {len(primes)}")

def stats(name, x1, x2):
    u1 = 4 * x1 * x2
    u2 = (4 * x1 ** 2 - 1) * (4 * x2 ** 2 - 1)
    n = len(x1)
    return (f"  {name:12s} n={n:8d}  <U1U1>={u1.mean():+.5f} (se {u1.std()/math.sqrt(n):.5f})"
            f"  <U2U2>={u2.mean():+.5f} (se {u2.std()/math.sqrt(n):.5f})")

for cname, coeffs in CURVES.items():
    E = pari.ellinit(coeffs)
    cond = int(pari.ellglobalred(E)[0])
    allp = primes[np.nonzero(cond % primes)[0]] if True else primes
    # a_p for every prime needed (p and p+2, p+6): compute for all primes up to N+6
    ps = np.nonzero(sieve)[0]; ps = ps[ps >= 5]
    ap = {}
    for p in ps:
        p = int(p)
        if cond % p == 0:
            continue
        ap[p] = int(pari.ellap(E, p))
    def x(p):
        return ap[p] / (2 * math.sqrt(p))
    # sanity: Hasse bound and mean of U1, U2 over all primes
    xs = np.array([x(int(p)) for p in ps if int(p) in ap and p <= N])
    assert np.all(np.abs(xs) <= 1), "Hasse bound violated"
    print(f"{cname}: conductor {cond}; over all primes <U1>={2*xs.mean():+.5f} <U2>={(4*xs**2-1).mean():+.5f}")
    for label, shift in (("twins", 2), ("p,p+6", 6), ("p,p+4", 4)):
        pairs = [int(p) for p in ps if p <= N and sieve[p + shift] and int(p) in ap and int(p) + shift in ap]
        a = np.array([x(p) for p in pairs]); b = np.array([x(p + shift) for p in pairs])
        print(stats(label, a, b))
    cons = [(int(p), int(q)) for p, q in zip(ps[:-1], ps[1:]) if p <= N and int(p) in ap and int(q) in ap]
    a = np.array([x(p) for p, _ in cons]); b = np.array([x(q) for _, q in cons])
    print(stats("consecutive", a, b))
    # mod-5 Galois control for 11a1 (rational 5-torsion: a_p = 1 + p mod 5)
    if cname == "11a1":
        bad = sum(1 for p in ap if (ap[p] - 1 - p) % 5)
        print(f"  check a_p = 1+p mod 5 for 11a1: {bad} violations")
