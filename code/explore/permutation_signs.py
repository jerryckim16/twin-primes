"""Exploration (Session 70, 1 Dec 2026): signs of natural permutations of Z/n and (Z/n)^* as parity detectors.
Zolotarev / Frobenius-Lerch: sign of x -> a x on Z/n is the Jacobi symbol (a|n) for odd n (Literature-type fact,
re-checked here numerically). Question: does ANY of a small family of natural permutations have a sign that tracks
lambda(n) or mu(n) beyond local (residue-class) information?  Standard library only; run /usr/bin/python3 -I.
"""
import sys, math
from collections import defaultdict

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000

def perm_sign(perm):
    # perm: dict or list mapping i->perm[i] on a finite set (list of keys)
    seen = set(); sign = 1
    for s in perm:
        if s in seen: continue
        L = 0; x = s
        while x not in seen:
            seen.add(x); x = perm[x]; L += 1
        if L % 2 == 0: sign = -sign
    return sign

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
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

fails = 0; checks = 0
def check(cond, msg):
    global fails, checks
    checks += 1
    if not cond:
        fails += 1; print("FAIL", msg)

# Family of permutations, returning sign or None if not a permutation
def fam(n):
    out = {}
    units = [x for x in range(n) if math.gcd(x, n) == 1]
    for a in (2, 3, 5, -1):
        if math.gcd(a, n) == 1:
            out[f"mul{a}"] = perm_sign({x: (a * x) % n for x in range(n)})
    out["inv"] = perm_sign({x: pow(x, -1, n) for x in units})
    phi = len(units)
    for k in (3, 5, 7):
        if math.gcd(k, phi) == 1:
            out[f"pow{k}"] = perm_sign({x: pow(x, k, n) for x in units})
    # affine x -> x + 1 restricted? (n-cycle) sign = (-1)^(n-1): trivial for odd n
    return out

stats = defaultdict(lambda: [0, 0, 0])   # name -> [count, sum sign*lambda, sum sign*mu]
stats2 = defaultdict(lambda: [0, 0])     # same, restricted to omega(n) >= 2
for n in range(3, N, 2):
    f = factor(n)
    lam = (-1) ** sum(f.values())
    mu = 0 if any(e > 1 for e in f.values()) else lam
    s = fam(n)
    # Zolotarev-Lerch control: sign(mul a) == Jacobi(a|n)
    for a in (2, 3, 5):
        if f"mul{a}" in s:
            check(s[f"mul{a}"] == jacobi(a, n), f"Zolotarev n={n} a={a}")
    if "mul-1" in s:
        check(s["mul-1"] == jacobi(-1 % n, n), f"Zolotarev n={n} a=-1")
    omega = len(f)
    for name, v in s.items():
        st = stats[name]; st[0] += 1; st[1] += v * lam; st[2] += v * mu
        if omega >= 2:
            st2 = stats2[name]; st2[0] += 1; st2[1] += v * lam
            # unit-group permutations: product rule + even factor orders => sign +1 when omega >= 2
            if name == "inv" or name.startswith("pow"):
                check(v == 1, f"unit-group sign constant n={n} {name}")

print(f"N = {N}, odd n in [3, N)")
for name in sorted(stats):
    c, sl, sm = stats[name]; c2, sl2 = stats2[name]
    print(f"{name:6s} count {c:6d}  mean(sign*lambda) {sl/c:+.4f}  mean(sign*mu) {sm/c:+.4f}  "
          f"| omega>=2: count {c2:6d} mean(sign*lambda) {sl2/c2:+.4f}")

# Product rule: sign(s x t on A x B) = sign(s)^|B| sign(t)^|A|  (checked on small random examples)
import random
random.seed(1)
for _ in range(200):
    a, b = random.randint(1, 7), random.randint(1, 7)
    s = list(range(a)); random.shuffle(s); t = list(range(b)); random.shuffle(t)
    st = {(i, j): (s[i], t[j]) for i in range(a) for j in range(b)}
    check(perm_sign(st) == perm_sign(s) ** b * perm_sign(t) ** a, "product rule")
# Inversion on (Z/p)^*: sign = (-1)^((p-3)/2) for odd prime p >= 3
for p in range(3, 2000):
    if all(p % q for q in range(2, int(p ** 0.5) + 1)):
        check(perm_sign({x: pow(x, -1, p) for x in range(1, p)}) == (-1) ** ((p - 3) // 2), f"inv sign p={p}")
# Negative control: the claim sign(inv) = mu(n) must FAIL somewhere
bad = sum(1 for n in range(3, 400, 2) if fam(n)["inv"] != ((-1) ** len(factor(n)) if all(e == 1 for e in factor(n).values()) else 0))
check(bad > 0, "negative control: inv sign = mu should fail")
print(f"checks {checks}, failures {fails}")
