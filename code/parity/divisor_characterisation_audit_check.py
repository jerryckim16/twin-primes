#!/usr/bin/env python3
"""Independent audit checks for route card P (notes/parity-attempts/2026-12-05-divisor-characterisation.md).

Run:  /usr/bin/python3 -I code/parity/divisor_characterisation_audit_check.py > code/parity/divisor_characterisation_audit_check.out
Standard library only. Deterministic. Written from scratch (does not import the card's script).

E1  identity sum_{(d,e)|h} 1/(d e [d,e]) = (5/2) sigma_{-3}(h)   (truncated double sums, h = 1..12)
E2  sum_{n<=x} sigma(n) sigma(n+h) / x^3  vs  (5/6) sigma_{-3}(h)    (x = 2*10^5, h = 1, 2, 3, 4, 6, 30)
E3  the cluster centres of P4(b): sigma(2^j q)/(2^j q), phi(2^j q)/(2^j q), sigma(2*3^i r)/(..), phi(2*3^i r)/(..)
E4  P5 swap bound: is (p+1)(p+3) -> new sigma(n)sigma(n+2) change >= sqrt(p)(p+3)?  minimal change is (p+1)sqrt(p+2)
E5  P3/C1: first violation of 1 - K G(n)/n <= T sits near K^2, not (2K)^2; 97967 is prime and 97969 = 313^2
E6  P3/C2: 'a non-twin with n, n+2 free of primes <= 97 has normalised vector within 0.0098 of 1' is false as a
    universal statement (max deviation over all such n <= 10^6)
E7  P6: the card's modulus B = 2*3^i*r cannot divide p+2 (p odd prime); with B = 3r:
    #{p <= y : (p+2) = 3*r*m', m' squarefree D-rough with omega(m') = 2}
    vs #{twins <= y}  (illustration only)
"""
import math
import time
from fractions import Fraction as Fr

T0 = time.time()


def sieve_sigma_phi(N):
    sig = [0] * (N + 1)
    for d in range(1, N + 1):
        for m in range(d, N + 1, d):
            sig[m] += d
    phi = list(range(N + 1))
    isp = [True] * (N + 1)
    isp[0] = isp[1] = False
    for p in range(2, N + 1):
        if isp[p]:
            for m in range(2 * p, N + 1, p):
                isp[m] = False
            for m in range(p, N + 1, p):
                phi[m] -= phi[m] // p
    return sig, phi, isp


def sigma_m3(h):
    return sum(Fr(1, d ** 3) for d in range(1, h + 1) if h % d == 0)


print("== E1 identity sum_{(d,e)|h} 1/(d e [d,e]) = (5/2) sigma_{-3}(h) ==")
L = 3000
for h in range(1, 13):
    s = 0.0
    for d in range(1, L + 1):
        for e in range(1, L + 1):
            g = math.gcd(d, e)
            if h % g == 0:
                s += g / (d * d * e * e)
    tgt = 2.5 * float(sigma_m3(h))
    # tail bound: sum over d>L or e>L of g/(d^2 e^2) <= 2 * h * zeta(2)/L  (g <= h)
    print(f"h={h:2d}: truncated sum {s:.6f}, (5/2)sigma_-3(h) = {tgt:.6f}, diff {s - tgt:+.2e} (tail <= {2*h*1.645/L:.1e})")

print("\n== E2 sum sigma(n)sigma(n+h) / x^3 vs (5/6) sigma_{-3}(h) ==")
X = 200_000
sig, phi, isp = sieve_sigma_phi(X + 40)
for h in (1, 2, 3, 4, 6, 30):
    S = sum(sig[n] * sig[n + h] for n in range(1, X + 1))
    c = 5 / 6 * float(sigma_m3(h))
    print(f"h={h:2d}: S/x^3 = {S / X**3:.6f}, (5/6)sigma_-3(h) = {c:.6f}, (S - c x^3)/(x^2 log^2 x) = {(S - c*X**3)/(X**2*math.log(X)**2):+.4f}")

print("\n== E3 cluster centres (P4 b) ==")


def sg(a):
    return Fr(sum(d for d in range(1, a + 1) if a % d == 0), a)


def ph(a):
    return Fr(sum(1 for d in range(1, a + 1) if math.gcd(a, d) == 1), a)


ok = True
for j in range(2, 6):
    for q in (5, 7, 11, 13):
        a = 2 ** j * q
        ok &= sg(a) - 1 == (2 - Fr(1, 2 ** j)) * (1 + Fr(1, q)) - 1
        ok &= 1 - ph(a) == Fr(1, 2) + Fr(1, 2 * q)
for i in range(1, 5):
    for r in (5, 7, 11, 13):
        b = 2 * 3 ** i * r
        ok &= sg(b) == Fr(3, 2) * (Fr(3, 2) - Fr(1, 2 * 3 ** i)) * (1 + Fr(1, r))
        ok &= 1 - ph(b) == 1 - (1 - Fr(1, r)) / 3
print(f"left/right centre formulas of the card exact for j=2..5, i=1..4, q,r in {{5,7,11,13}}: {ok}")
print(f"example: left centre j=2,q=5: u = {float(sg(20)-1):.3f} (> 1, so nodes lie outside [0,1]^4; harmless, K only needs the twin points)")

print("\n== E4 P5 swap bound ==")
bad = [p for p in range(3, 10 ** 5) if (p + 1) * math.sqrt(p + 2) < math.sqrt(p) * (p + 3)]
print(f"n in [3,1e5) (all n, not only primes) with (p+1)sqrt(p+2) < sqrt(p)(p+3): {len(bad)} (first {bad[:3]}); "
      "i.e. making n+2 = p+2 composite can change sigma(n)sigma(n+2) by less than the card's sqrt(p)(p+3)")

print("\n== E5 first violations of 1 - K G(n)/n <= T ==")


def G(n):
    return sig[n] - n - 1 + sig[n + 2] - n - 3


for K in (10, 30, 100, 300):
    first = next(n for n in range(3, X + 1) if not (isp[n] and isp[n + 2]) and 1 - K * G(n) / n > 1e-12)
    print(f"K={K}: first violation n={first}, n prime: {isp[first]}, sqrt(n+2)={math.sqrt(first+2):.2f}; K^2={K*K}, (2K)^2={4*K*K}")
print(f"97967 prime: {isp[97967]}; 313^2 = {313**2}; 103^2 = {103**2}; 10607 prime: {isp[10607]}")

print("\n== E6 deviation of 97-rough non-twins from (1,1,1,1) ==")
small = [p for p in range(2, 98) if isp[p]]
worst = (0, None)
cnt = 0
for n in range(99, X + 1):
    if all(n % p and (n + 2) % p for p in small) and not (isp[n] and isp[n + 2]):
        cnt += 1
        dev = max(sig[n] / n - 1, 1 - phi[n] / n, sig[n + 2] / (n + 2) - 1, 1 - phi[n + 2] / (n + 2))
        if dev > worst[0]:
            worst = (dev, n)
print(f"#97-rough non-twins n <= {X}: {cnt}; max deviation {worst[0]:.4f} at n={worst[1]} (card: 'within 0.0098')")

print("\n== E7 prime-slice cluster vs twins (illustration) ==")
Y = X
D = 23
twins = sum(1 for p in range(3, Y + 1) if isp[p] and isp[p + 2])
for r in (5, 7):
    B = 3 * r  # must be odd: p+2 is odd for p prime, so the card's B = 2*3^i*r gives an EMPTY slice
    c2 = 0
    c_even = sum(1 for p in range(3, Y + 1) if isp[p] and (p + 2) % (2 * B) == 0)
    for p in range(5, Y + 1):
        if not isp[p] or (p + 2) % B or (p + 2) % 9 == 0 or (p + 2) % (B * r) == 0:
            continue
        m = (p + 2) // B
        fac = []
        mm = m
        q = 2
        okm = True
        while q * q <= mm:
            if mm % q == 0:
                if q <= D or mm % (q * q) == 0:
                    okm = False
                    break
                fac.append(q)
                mm //= q
            q += 1
        if okm and mm > 1:
            if mm <= D:
                okm = False
            else:
                fac.append(mm)
        if okm and len(fac) == 2:
            c2 += 1
    print(f"card's modulus 2*{B}: #{{p<={Y} prime: 2*{B} | p+2}} = {c_even} (empty, as p+2 is odd)")
    print(f"B={B}: #{{p<={Y}: (p+2)/B squarefree {D}-rough with exactly 2 prime factors}} = {c2}; twins <= {Y}: {twins}")
print(f"\nTOTAL time {time.time() - T0:.1f}s")
