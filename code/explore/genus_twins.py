"""Exploration (Session 64, 29 Nov 2026): genus theory / Redei 4-ranks on D = n^2 - 1.
Checks (1) for squarefree D = n^2-1 the parity lambda(D) is fixed by omega(D), i.e. by the
genus count 2^(omega-1) (so genus theory only repackages omega; no new information);
(2) for twin primes p, p+2 the Legendre symbols (p|p+2), (p+2|p) depend only on p mod 8
(so the Redei 4-rank data on twin discriminants are a congruence condition, not a detector).
Run: /usr/bin/python3 -I code/explore/genus_twins.py"""
import sys
from math import isqrt

N = 2_000_000
spf = list(range(N + 3))
for i in range(2, isqrt(N + 2) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 3, i):
            if spf[j] == j:
                spf[j] = i
def fac(m):
    f = {}
    while m > 1:
        p = spf[m]; f[p] = f.get(p, 0) + 1; m //= p
    return f
def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0
# (1) lambda(D) vs omega(D) for squarefree D = (n-1)(n+1), n even (so gcd = 1)
bad = 0; cnt = 0
for n in range(4, N, 2):
    f = fac(n - 1); f.update(fac(n + 1))
    if all(e == 1 for e in f.values()):
        cnt += 1
        lam = (-1) ** sum(f.values()); om = len(f)
        if lam != (-1) ** om: bad += 1
print("check1 squarefree D=n^2-1 (n even, n<%d): %d cases, lambda != (-1)^omega in %d" % (N, cnt, bad))
# (2) twin primes: Legendre symbols by p mod 8
tab = {}
for p in range(5, N - 2, 2):
    if spf[p] == p and spf[p + 2] == p + 2:
        key = p % 8
        val = (jacobi(p, p + 2), jacobi(p + 2, p))
        tab.setdefault(key, set()).add(val)
print("check2 twin primes p<%d: p mod 8 -> {((p|p+2),(p+2|p))}:" % N, {k: sorted(v) for k, v in sorted(tab.items())})
ok = all(len(v) == 1 for v in tab.values())
# negative control: for p, p+4 pairs ("cousins") the same dependence on p mod 8 should NOT hold for (p|p+4)? (it does via mod 16?) -> just report
tab2 = {}
for p in range(5, N - 6, 2):
    if spf[p] == p and spf[p + 6] == p + 6:
        tab2.setdefault(p % 8, set()).add((jacobi(p, p + 6), jacobi(p + 6, p)))
print("control (p, p+6) by p mod 8:", {k: sorted(v) for k, v in sorted(tab2.items())})
print("SUMMARY check1_failures=%d check2_single_valued=%s" % (bad, ok))
