#!/usr/bin/env python3
"""Numerical checks for LWW Section 6 (Prop. 6.1, Theorem 2), route card
notes/parity-attempts/2026-11-30-lww-s6-thm2.md.
Run: /usr/bin/python3 -I code/parity/lww_s6_thm2_check.py      (stdlib only)

(A) A_h := prod_{l prime, l | h false} (1 - 1/(l(l-1))) for h = 2 (and h = 1, 6), truncated at l <= PMAX with an
    explicit tail bound; also A_2 = 2 * A_1 (the l = 2 factor is 1/2).
(B) Empirical sum_{p<=X} mu^2(p+h) / pi(X) and sum_{p<=X} mu^2(p+h) log p / X vs A_h, X up to 1e7, h in {2, 1, 6, -2}.
(C) Exact identity #{p<=X : mu(p+2)=k} = (1/2) sum mu^2(p+2) + (k/2) sum mu(p+2), k = +-1, X <= 2e6,
    and the pointwise identity 1_{mu(m)=k} = (mu^2(m) + k mu(m))/2 for m <= 2e6.
(D) (6.6) ingredient 1/phi(d^2) <= tau(d)/d^2 (exact, d <= 2e5) and the tail sum_{d>y} |mu(d)|/phi(d^2) vs log y / y.
(E) (6.3) ingredient: #{p<=X : d^2 | p+2 for some d > y} <= sum_{d>y} (X+2)/d^2  (illustration).
(F) Proportion of mu(p+2) = +1 among p with mu^2(p+2) = 1 (Theorem 2's "density 1/2"; illustration only,
    this is Theorem 1's content and is not proved by any finite computation).
Negative controls (must FAIL to match the data): (N1) Artin-type product including l = 2 (= A_1);
(N2) 6/pi^2 (squarefree density of integers); (N3) prod_{l>2}(1 - 1/l^2) (local density 1/l^2 instead of
1/phi(l^2)); (N4) A_2 used for h = 1; (N5) the wrong identity (mu^2 - k mu)/2.
"""
import math, time
t0 = time.time()
XMAX = 10 ** 7
N = XMAX + 10
# prime sieve to N
sv = bytearray([1]) * (N + 1); sv[0] = sv[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sv[i]: sv[i * i::i] = bytearray(len(range(i * i, N + 1, i)))
primes_small = [i for i in range(2, int(N ** 0.5) + 2) if sv[i]]
# squarefree indicator sf[n] for 0 <= n <= N
sf = bytearray([1]) * (N + 1); sf[0] = 0
for l in primes_small:
    q = l * l
    if q > N: break
    sf[q::q] = bytearray(len(range(q, N + 1, q)))
fails = 0; ctrl_ok = 0; ctrl_total = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def control(name, failed_as_expected):
    global ctrl_ok, ctrl_total
    ctrl_total += 1
    if failed_as_expected: ctrl_ok += 1
    print(("CONTROL OK (fails as expected) " if failed_as_expected else "CONTROL UNEXPECTED (did not fail) ") + name)

# (A) constants
PMAX = XMAX
plist = [i for i in range(2, PMAX + 1) if sv[i]]
def A(h):
    s = 0.0
    for l in plist:
        if h % l: s += math.log1p(-1.0 / (l * (l - 1)))
    return math.exp(s)
A2, A1, A6 = A(2), A(1), A(6)
# tail: sum_{l>PMAX} -log(1-1/(l(l-1))) <= sum_{n>PMAX} 2/n^2 <= 2/PMAX
tail = 2.0 / PMAX
print("(A) A_2 = %.9f (truncated at l <= %d; true value in [A_2*exp(-%.1e), A_2])" % (A2, PMAX, tail))
print("    A_1 = %.9f   A_6 = %.9f   2*A_1 = %.9f" % (A1, A6, 2 * A1))
check("A_2 = 2 A_1 (l=2 factor is 1 - 1/2)", abs(A2 - 2 * A1) < 1e-12)
check("A_6 = A_2 / (1 - 1/6)", abs(A6 - A2 / (1 - 1 / 6)) < 1e-12)
check("A_2 in (0,1)", 0 < A2 < 1)
c_artin = A1
c_6pi2 = 6 / math.pi ** 2
c_N3 = (6 / math.pi ** 2) / (1 - 0.25)
print("    controls: A_1 = %.6f, 6/pi^2 = %.6f, prod_{l>2}(1-1/l^2) = %.6f" % (c_artin, c_6pi2, c_N3))

# (B) empirical ratios
print("(B) empirical ratios")
checkpoints = [10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7]
for h in (2, 1, 6, -2):
    Ah = A(h)
    cnt = 0; wsum = 0.0; pi = 0; idx = 0; res = {}
    for p in plist:
        while idx < len(checkpoints) and p > checkpoints[idx]:
            res[checkpoints[idx]] = (pi, cnt, wsum); idx += 1
        if idx == len(checkpoints): break
        pi += 1
        m = p + h
        if m >= 1 and sf[m]:
            cnt += 1; wsum += math.log(p)
    while idx < len(checkpoints):
        res[checkpoints[idx]] = (pi, cnt, wsum); idx += 1
    for X in checkpoints:
        pi, cnt, wsum = res[X]
        print("    h=%3d X=%9d pi=%7d  count/pi=%.6f  (sum log p)/X=%.6f  A_h=%.6f" % (h, X, pi, cnt / pi, wsum / X, Ah))
    pi, cnt, wsum = res[XMAX]
    check("h=%d: |count/pi - A_h| < 2e-3 at X=1e7" % h, abs(cnt / pi - Ah) < 2e-3)
    check("h=%d: |(sum log p)/X - A_h| < 2e-3 at X=1e7" % h, abs(wsum / XMAX - Ah) < 2e-3)
    if h == 2:
        r2 = cnt / pi
        control("N1: A_1 (product incl. l=2) for h=2", abs(r2 - c_artin) > 0.05)
        control("N2: 6/pi^2 for h=2", abs(r2 - c_6pi2) > 0.05)
        control("N3: prod_{l>2}(1-1/l^2) for h=2", abs(r2 - c_N3) > 0.05)
    if h == 1:
        control("N4: A_2 used for h=1", abs(cnt / pi - A2) > 0.05)

# (C) exact identity with mu, X <= 2e6
XC = 2 * 10 ** 6
NC = XC + 2
mu = [1] * (NC + 1); mu[0] = 0
for l in plist:
    if l > NC: break
    for k in range(l, NC + 1, l): mu[k] = -mu[k]
    q = l * l
    for k in range(q, NC + 1, q): mu[k] = 0
ok = all((1 if mu[m] == k else 0) * 2 == mu[m] ** 2 + k * mu[m] for m in range(1, NC + 1) for k in (1, -1))
check("pointwise 2*1_{mu(m)=k} = mu^2(m) + k mu(m), m <= %d, k = +-1" % NC, ok)
bad = any((1 if mu[m] == k else 0) * 2 != mu[m] ** 2 - k * mu[m] for m in range(1, 100) for k in (1, -1))
control("N5: (mu^2 - k mu)/2", bad)
check("mu^2 from mu agrees with squarefree sieve up to %d" % NC, all((mu[m] != 0) == bool(sf[m]) for m in range(1, NC + 1)))
print("(C)/(F) sign counts")
for X in (10 ** 4, 10 ** 5, 10 ** 6, XC):
    S2 = S1 = cp = cm = pi = 0
    for p in plist:
        if p > X: break
        pi += 1; v = mu[p + 2]
        S2 += v * v; S1 += v
        if v == 1: cp += 1
        elif v == -1: cm += 1
    ok = (2 * cp == S2 + S1) and (2 * cm == S2 - S1)
    check("X=%d: #{mu(p+2)=+1}=%d = (S2+S1)/2, #{=-1}=%d = (S2-S1)/2 (S2=%d, S1=%d)" % (X, cp, cm, S2, S1), ok)
    print("    X=%8d  S1/pi=%+.5f  #{+1}/pi=%.5f  #{-1}/pi=%.5f  A_2/2=%.5f  share(+1 | sqfree)=%.5f"
          % (X, S1 / pi, cp / pi, cm / pi, A2 / 2, cp / S2))

# (D) 1/phi(d^2) <= tau(d)/d^2, and tail
DM = 2 * 10 ** 5
phi = list(range(DM + 1)); tau = [0] * (DM + 1)
for l in plist:
    if l > DM: break
    for k in range(l, DM + 1, l): phi[k] -= phi[k] // l
for d in range(1, DM + 1):
    for k in range(d, DM + 1, d): tau[k] += 1
# phi(d^2) = d*phi(d); check d^2 <= tau(d) * d * phi(d), i.e. d <= tau(d) phi(d)
check("1/phi(d^2) <= tau(d)/d^2 for all d <= %d" % DM, all(d <= tau[d] * phi[d] for d in range(1, DM + 1)))
sq = [1] * (DM + 1)
for l in plist:
    if l * l > DM: break
    for k in range(l * l, DM + 1, l * l): sq[k] = 0
for y in (10, 100, 1000, 10000):
    t = sum(sq[d] / (d * phi[d]) for d in range(y + 1, DM + 1))
    print("(D) y=%6d  sum_{y<d<=%d} |mu(d)|/phi(d^2) = %.3e   log(y)/y = %.3e   ratio=%.3f" % (y, DM, t, math.log(y) / y, t / (math.log(y) / y)))
check("tail sum <= log(y)/y at y = 1e2, 1e3, 1e4 (constant 1 suffices here)",
      all(sum(sq[d] / (d * phi[d]) for d in range(y + 1, DM + 1)) <= math.log(y) / y for y in (100, 1000, 10000)))

# (E) large-d tail count (6.3), X = 1e7
X = XMAX
from array import array
root = array('I', [1]) * (X + 3)   # root[m] = largest r with r^2 | m
for l in primes_small:
    q = l * l
    while q <= X + 2:
        for k in range(q, X + 3, q): root[k] *= l
        q *= l * l
rs = [root[p + 2] for p in plist if p <= X]
for y in (10, 30, 100, 300):
    c = sum(1 for r in rs if r > y)
    bound = sum((X + 2) / (d * d) for d in range(y + 1, math.isqrt(X + 2) + 1))
    print("(E) y=%4d  #{p<=1e7: some d>y has d^2|p+2} = %7d   trivial bound sum_{d>y}(X+2)/d^2 = %.0f" % (y, c, bound))
    check("(E) count <= trivial bound at y=%d" % y, c <= bound)

print("controls: %d/%d failed as expected" % (ctrl_ok, ctrl_total))
print("unexpected outcomes: %d" % (fails + ctrl_total - ctrl_ok))
print("runtime %.1f s" % (time.time() - t0))
