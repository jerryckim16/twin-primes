#!/usr/bin/env python3
"""Checks for LWW (arXiv:2610.20242v2), Prop. 2.2 and (2.6)-(2.11), pp. 5-6.
Companion to notes/parity-attempts/2026-11-29-lww-prop22.md.
Run: /usr/bin/python3 -I code/parity/lww_prop22_check.py     (stdlib only; ~10 s)

(A) the identity mu(n) R_Z(n) = sum_{a | n, P^+(a) <= Z} mu(n/a), exact for n <= 2e5, Z in {2, 3, 5, 7, 30}
    (R_Z(n) = 1 iff n has no prime factor <= Z).  NEG: mu(a) mu(n/a) in place of mu(n/a).
(B) (2.8) regrouping, exact, at t = 0 with real characters (mod 5, mod 8, trivial) on 40 random intervals
    I subset [D, 2D]: sum_{n in I} mu R_Z chi = sum_{a <= 2D, Z-smooth} chi(a) sum_{k in I/a} mu(k) chi(k).
    (The a^{it} k^{it} factorisation is n^{it} = a^{it} k^{it}; not tested.)  NEG: a restricted to a <= D.
(C) (2.9) Rankin bound, illustration: the part a <= 10^12 of sum_{a > D^{1/2}, P^+(a) <= Z} 1/a lies below
    D^{-eta/2} prod_{p<=Z} (1 - p^{-1+eta})^{-1}, eta = 1/log Z, for Z <= 13 (Rankin is a theorem; this only guards
    against a misreading of the printed bound). The ratio prod / log Z is printed.
(D) the parameter step (2.6) -> (2.7): with X = H^R, alpha_0 = 1/R, R > max(1, 2(C+1)/delta): X^{alpha_0} = H,
    X >= x^{R delta/2} > x^{C+1}; exact rational arithmetic on a grid of (delta, C).  NEG: R = 2(C+1)/delta - 1/2 fails.
(E) the partial-summation step (2.11) / "(2.6) -> (2.7) does not differentiate n^{it}": Abel summation inequality
    |sum_{n in I} a_n w(n)| <= (|w|_inf + Var_I w) max_{J subset I} |sum_{n in J} a_n| checked on random data.
"""
import math, random, time, itertools
from fractions import Fraction as Fr
T0 = time.time(); RES = []
def check(name, ok, neg=False):
    RES.append((name, ok, neg)); print(f"[{'PASS' if ok else 'FAIL'}] {'NEG ' if neg else ''}{name}")

N = 200_000
mu = [1] * (N + 1); spf = list(range(N + 1))
for i in range(2, int(N ** .5) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 1, i):
            if spf[j] == j: spf[j] = i
def factor(n):
    f = {}
    while n > 1:
        p = spf[n]; f[p] = f.get(p, 0) + 1; n //= p
    return f
for n in range(2, N + 1):
    f = factor(n); mu[n] = 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)
mu[0] = 0
def Pplus(n): return max(factor(n)) if n > 1 else 1
def Pminus(n): return min(factor(n)) if n > 1 else 10 ** 9

# (A)
okA = True; negA = False
for Z in (2, 3, 5, 7, 30):
    smooth = [a for a in range(1, N + 1) if Pplus(a) <= Z]
    rhs = [0] * (N + 1); bad = [0] * (N + 1)
    for a in smooth:
        for m in range(1, N // a + 1):
            rhs[a * m] += mu[m]; bad[a * m] += mu[a] * mu[m]
    for n in range(1, N + 1):
        lhs = mu[n] * (1 if Pminus(n) > Z else 0)
        okA &= (lhs == rhs[n]); negA |= (lhs != bad[n])
check("(A) mu R_Z = 1_{Z-smooth} * mu, exact, n <= 2e5, Z in {2,3,5,7,30}", okA)
check("(A) NEG mu(a)mu(n/a) breaks it", negA, neg=True)

# (B)
def chi5(n): return [0, 1, -1, -1, 1][n % 5]          # Legendre symbol mod 5
def chi8(n): return {1: 1, 3: -1, 5: -1, 7: 1}.get(n % 8, 0)
rnd = random.Random(1); okB = True; negB = False
for _ in range(40):
    D = rnd.randint(2000, 50000); lo = rnd.randint(D, 2 * D - 10); hi = rnd.randint(lo + 1, 2 * D)
    Z = rnd.choice([3, 5, 7, 11]); chi = rnd.choice([chi5, chi8, lambda n: 1])
    lhs = sum(mu[n] * chi(n) for n in range(lo, hi + 1) if Pminus(n) > Z)
    def regroup(amax):
        tot = 0
        for a in range(1, amax + 1):
            if Pplus(a) <= Z and chi(a) != 0:
                tot += chi(a) * sum(mu[k] * chi(k) for k in range(-(-lo // a), hi // a + 1))
        return tot
    okB &= (lhs == regroup(2 * D)); negB |= (lhs != regroup(D))
check("(B) (2.8) regrouping exact (t = 0, real characters mod 5, 8, trivial; 40 random I)", okB)
check("(B) NEG a <= D only (misses a in (D, 2D]) differs somewhere", negB, neg=True)

# (C)
def primes(n): return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** .5) + 1))]
okC = True
for Z in (5, 7, 11, 13):
    P = primes(Z); eta = 1 / math.log(Z); cut = 10 ** 12
    sm = [1]
    for p in P:
        new = []
        for a in sm:
            b = a
            while b <= cut: new.append(b); b *= p
        sm = new
    for D in (10 ** 4, 10 ** 6, 10 ** 8):
        enum = sum(1 / a for a in sm if a > D ** 0.5)
        prod = math.prod(1 / (1 - p ** (-1 + eta)) for p in P)
        bound = D ** (-eta / 2) * prod
        okC &= enum <= bound
        print(f"    Z={Z} D=1e{round(math.log10(D))}: enumerated {enum:.4f} <= Rankin {bound:.4f};"
              f" prod/log Z = {prod / math.log(Z):.3f}")
check("(C) (2.9) Rankin bound dominates the enumerated sum (Z <= 13, a <= 1e12)", okC)

# (D)
okD = True; negD = False
for delta in [Fr(1, k) for k in (5, 6, 10, 20)]:
    for C in [Fr(k, 2) for k in range(1, 9)]:
        R = math.floor(max(1, 2 * (C + 1) / delta)) + 1        # an integer R > max(1, 2(C+1)/delta)
        okD &= (R * delta / 2 > C + 1)                       # X = H^R >= x^{R delta/2} > x^{C+1}
        Rb = 2 * (C + 1) / delta - Fr(1, 2)
        negD |= not (Rb * delta / 2 > C + 1)
check("(D) R > 2(C+1)/delta gives X = H^R > x^{C+1} for H >= x^{delta/2} (exact grid)", okD)
check("(D) NEG R below 2(C+1)/delta fails", negD, neg=True)

# (E)
okE = True
for _ in range(300):
    n = rnd.randint(2, 40)
    a = [complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(n)]
    w = [rnd.uniform(0, 2) for _ in range(n)]
    lhs = abs(sum(x * y for x, y in zip(a, w)))
    var = sum(abs(w[i + 1] - w[i]) for i in range(n - 1))
    mx = max(abs(sum(a[i:j])) for i in range(n) for j in range(i + 1, n + 1))
    okE &= lhs <= (max(map(abs, w)) + var) * mx + 1e-12
check("(E) Abel summation: |sum a_n w_n| <= (|w|_inf + Var w) max_J |sum_J a_n| (300 random cases)", okE)

npos = sum(1 for r in RES if not r[2]); nneg = len(RES) - npos
bad = [r[0] for r in RES if not r[1]]
print(f"\nSUMMARY: {npos} positive checks, {nneg} negative controls, {len(bad)} unexpected outcomes; {time.time() - T0:.1f} s")
for b in bad: print("  UNEXPECTED:", b)
