#!/usr/bin/env python3
r"""Cheap sanity checks for the route card notes/parity-attempts/2026-11-30-ratios-route.md
(attempt B of the 30 Nov 2026 review: the Ratios-Conjecture route to prime pairs).

Run:  python3 -I code/parity/ratios_route_check.py > code/parity/ratios_route_check.out
Pure Python (no numpy), a few seconds (sieve to 1.03e8 bytes, ~100 MB).

Checks (all are checks of OUR READING of Lee arXiv:2610.32672v2 and Gou-Wang-Xu arXiv:2611.18825v1,
not independent proofs of anything conditional):
 C1  local identity (Lee Lemma 2.3 proof, p. 5; GWX (2.10), p. 7 [page corrected in audit, S68]; Conrey-Snaith (2.12), p. 6):
       (1-p^{-1-z})(1-2/p+p^{-1-z})/(1-1/p)^2 = 1-(p^{-z}-1)^2/(p-1)^2   (exact rationals)
 C2  the swapped ratios kernel is the singular-series Dirichlet series (Lee Lemma 5.1, p. 9;
     GWX (2.8)-(2.10)):  sum_k S(k) k^{-z} = zeta(z) zeta(1+z) A(z),  at z = 2.5, 3, 4.
     Negative control: the same with the local factor at p = 2 deleted from A must FAIL.
 C3  Fourier selection (Lee Lemma 3.1 and Prop. 5.3, pp. 6, 10): for u in (1, 1+1/(25h)) the
     only integer j >= 1 with j/u in supp(phi_pm) \ [-1/4,1/4] is j = h  (checked on a grid).
 C4  normalisation of Lee Thm 1.2 / Prop. 6.2: sum_p log p log(p+h) V(p/x)^2 / p
     against S(h) int V(u)^2 du/u for a bump V on (1, kappa_h), x = 1e6, 1e7, 1e8, h = 2, 6.
     (Unconditional numerics; illustrates the main-term constant only, NOT the theorem.)
 C5  size bookkeeping: the swapped (Hardy-Littlewood carrying) term of the differentiated 2/2
     moment is U^{1-2 eta}, the diagonal is U; Lee needs ratios error U^theta with
     theta + 2 eta < 1 under RH (theta < 7/8 at eta = 1/16), and theta < theta* unconditionally.
"""
import math
from fractions import Fraction as Fr

out = print


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return s


# ---------------- C1 ----------------
out("C1: local Euler-factor identity, exact rationals")
ok = True
for p in [2, 3, 5, 7, 11, 13, 101]:
    for z in [1, 2, 3, 5]:
        P = Fr(p)
        lhs = (1 - P ** (-1 - z)) * (1 - Fr(2) / P + P ** (-1 - z)) / (1 - 1 / P) ** 2
        rhs = 1 - (P ** (-z) - 1) ** 2 / (P - 1) ** 2
        ok &= (lhs == rhs)
out("  identity holds for p in {2,...,101}, z in {1,2,3,5}:", "PASS" if ok else "FAIL")

# ---------------- C2 ----------------
out("\nC2: sum_k S(k) k^{-z} = zeta(z) zeta(1+z) A(z)")
K = 200000
PMAX = 2000000
sv = primes_upto(PMAX)
plist = [i for i in range(2, PMAX + 1) if sv[i]]
C2 = 1.0
for p in plist[1:]:
    C2 *= 1.0 - 1.0 / (p - 1) ** 2
out("  C_2 (p <= 2e6) = %.10f" % C2)
# smallest-prime-factor table for S(k)
spf = list(range(K + 1))
for i in range(2, int(K ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, K + 1, i):
            if spf[j] == j:
                spf[j] = i


def S(k):
    if k % 2:
        return 0.0
    v = 2.0 * C2
    m = k
    while m > 1:
        p = spf[m]
        while m % p == 0:
            m //= p
        if p > 2:
            v *= (p - 1) / (p - 2)
    return v


Svals = [0.0] + [S(k) for k in range(1, K + 1)]
mean_S = sum(Svals[1:]) / K
out("  mean of S(k), k <= %d: %.5f (expected -> 1)" % (K, mean_S))


def zeta(s, N=100000):
    # Euler-Maclaurin with 3 correction terms, real s > 1
    t = sum(n ** -s for n in range(1, N))
    t += N ** (1 - s) / (s - 1) + 0.5 * N ** -s + s * N ** (-s - 1) / 12.0
    return t


def A(z, drop2=False):
    v = 1.0
    for p in plist:
        if drop2 and p == 2:
            continue
        v *= 1.0 - (p ** -z - 1.0) ** 2 / (p - 1.0) ** 2
    return v


for z in [2.5, 3.0, 4.0]:
    lhs = sum(Svals[k] * k ** -z for k in range(1, K + 1)) + K ** (1 - z) / (z - 1)  # tail ~ mean 1
    rhs = zeta(z) * zeta(1 + z) * A(z)
    bad = zeta(z) * zeta(1 + z) * A(z, drop2=True)
    out("  z=%.1f  sum S(k)k^-z = %.9f   zeta(z)zeta(1+z)A(z) = %.9f   rel.diff %.1e   %s"
        % (z, lhs, rhs, abs(lhs / rhs - 1), "PASS" if abs(lhs / rhs - 1) < 1e-5 else "FAIL"))
    out("         negative control (A without p=2): %.9f   rel.diff %.1e   %s"
        % (bad, abs(lhs / bad - 1), "control FAILS as it should" if abs(lhs / bad - 1) > 1e-3 else "CONTROL DID NOT FAIL"))

# ---------------- C3 ----------------
out("\nC3: Fourier selection of the single difference j = h")
allok = True
for h in range(2, 41, 2):
    kap = 1 + 1 / (25 * h)
    for i in range(1, 400):
        u = 1 + (kap - 1) * i / 400
        hits = [j for j in range(1, 3 * h + 3)
                if (abs(j / u) <= 0.25) or (abs(j / u - h) <= 0.25) or (abs(j / u + h) <= 0.25)]
        if hits != [h]:
            allok = False
    # wider window (negative control): kappa = 1 + 1/h should admit j = h+1 for some u
kapbad = 1 + 1 / 2.0
hitsbad = set()
for i in range(1, 400):
    u = 1 + (kapbad - 1) * i / 400
    for j in range(1, 10):
        if abs(j / u - 2) <= 0.25:
            hitsbad.add(j)
out("  h = 2..40, u in (1, 1+1/(25h)): only j = h is selected:", "PASS" if allok else "FAIL")
out("  negative control h = 2, u in (1, 1.5): selected j =", sorted(hitsbad), "(more than one, as expected)")

# ---------------- C4 ----------------
out("\nC4: smoothed prime-pair sum vs S(h) int V^2 du/u (unconditional numerics)")


def bump(u, a, b):
    if u <= a or u >= b:
        return 0.0
    return math.exp(-1.0 / ((u - a) * (b - u)) * (b - a) ** 2 / 4.0)


def S_exact(h):
    v = 2.0 * C2
    m = h
    p = 3
    while m % 2 == 0:
        m //= 2
    while m > 1:
        if m % p == 0:
            v *= (p - 1) / (p - 2)
            while m % p == 0:
                m //= p
        p += 2
    return v


XMAX = 10 ** 8
big = primes_upto(int(XMAX * 1.03) + 10)
for h in [2, 6]:
    kap = 1 + 1 / (25 * h)
    M = 20000
    integ = 0.0
    for i in range(M):
        u = 1 + (kap - 1) * (i + 0.5) / M
        integ += bump(u, 1, kap) ** 2 / u
    integ *= (kap - 1) / M
    for x in [10 ** 6, 10 ** 7, 10 ** 8]:
        lo, hi = x + 1, int(kap * x)
        tot = 0.0
        cnt = 0
        for n in range(lo, hi + 1):
            if big[n] and big[n + h]:
                w = bump(n / x, 1, kap)
                tot += math.log(n) * math.log(n + h) * w * w / n
                cnt += 1
        rhs = S_exact(h) * integ
        out("  h=%d x=%.0e  pairs in window=%6d  LHS=%.6e  S(h)*int=%.6e  ratio=%.4f"
            % (h, x, cnt, tot, rhs, tot / rhs))

# ---------------- C5 ----------------
out("\nC5: size bookkeeping (Lee Thm 1.2, pp. 1-2, 11-12; GWX Section 4, p. 20-22)")
th_star = (39 - math.sqrt(177)) / 32
out("  theta* = (39 - sqrt 177)/32 = %.6f" % th_star)
for th in [0.5, 0.75, 0.8]:
    D = 7 / 16 - th + th / (3 - th)
    out("  theta=%.3f  Delta(theta)=%.6f  RH error exponent theta-7/8 = %.4f" % (th, D, th - 7 / 8))
eta = 1 / 16
for U in [1e6, 1e8, 1e12]:
    out("  U=%.0e: diagonal ~ U, swapped (HL) term ~ U^{1-2eta} = U * %.3f;  square-root error U^{1/2} = U * %.1e"
        % (U, U ** (-2 * eta), U ** -0.5))
out("  => the ratios error must be o(U^{1-2 eta}): precision below the arithmetic (swapped) term.")
out("  GWX App. A: with eta = 4/log X the swapped term is a FIXED fraction (e^{-8} ~ %.2e at U = X) of U: o(U) at shifts ~1/log U is needed." % math.exp(-8))
