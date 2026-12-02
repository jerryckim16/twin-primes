"""Exploration (Session 73, 2 Dec 2026): integer-valued Beurling generalized primes and twin correlations.
Question: is the twin count determined (or even constrained) by PNT-level counting information? Build integer-valued
Beurling systems P (subsets of {2,3,...}) whose prime counts pi_P(x) track li(x) to O(1) (greedy, Diamond-Montgomery-
Vorhauer-flavoured "rounding", Heuristic: no literature claim made), compute the generalized-integer counting function
N_P(x) (products of elements of P, with multiplicity) and the twin count #{p <= x : p, p+2 in P}.
Systems: Z (true primes, sanity check N(x) = floor(x)), G_all (greedy on all n >= 2), G_4Z (greedy on multiples of 4:
NO twins), G_notwin (greedy on all n, skipping n if n-2 was taken: NO twins, no congruence restriction), G_pairs (greedy taking pairs n, n+2: twins ~ pi/2), R_all (Cramer random, P(n in P) = 1/log n).
Run: python3.13 -I beurling_twins.py [X]   (numpy)
"""
import sys, math, time
import numpy as np

X = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**7
t0 = time.time()
n = np.arange(X + 3, dtype=np.float64)
inc = np.zeros(X + 3); inc[3:] = 1.0 / np.log(n[3:] - 0.5)   # T(n) ~ integral_2^n dt/log t
T = np.cumsum(inc)

def true_primes():
    s = np.ones(X + 3, dtype=bool); s[:2] = False
    for p in range(2, int(X ** 0.5) + 2):
        if s[p]: s[p * p::p] = False
    s[X + 1:] = False
    return np.nonzero(s)[0]

def greedy(allowed_step=1, residue=0, pairs=False, notwin=False):
    out = []; c = 0; Tl = T.tolist(); m = 2; last = -10
    while m <= X:
        if notwin and m - last == 2:
            m += 1; continue
        if allowed_step > 1 and m % allowed_step != residue:
            m += 1; continue
        if pairs:
            if m + 2 <= X and c + 2 <= Tl[m] + 1.0:
                out.append(m); out.append(m + 2); c += 2; m += 3; continue
        elif c + 1 <= Tl[m] + 0.5:
            out.append(m); c += 1; last = m
        m += 1
    return np.array(out, dtype=np.int64)

def cramer(seed=1):
    rng = np.random.default_rng(seed)
    pr = np.zeros(X + 1); pr[3:] = 1.0 / np.log(np.arange(3, X + 1))
    sel = rng.random(X + 1) < pr; sel[2] = True; sel[:2] = False
    return np.nonzero(sel)[0]

def gen_integers(P):
    a = np.zeros(X + 1, dtype=np.int64); a[1] = 1
    for p in P.tolist():
        if p > X: break
        q = X // p
        if p * p > X:
            a[p:p * q + 1:p] += a[1:q + 1]       # m <= X/p < p: a[m] already final
        else:
            old = a[:q + 1].copy(); pk = p
            while pk <= X:
                qk = X // pk
                a[pk:pk * qk + 1:pk] += old[1:qk + 1]
                pk *= p
    return a

systems = [("Z", true_primes()), ("G_all", greedy()), ("G_4Z", greedy(4, 0)), ("G_notwin", greedy(notwin=True)),
           ("G_pairs", greedy(pairs=True)), ("R_all", cramer())]
checks = [10 ** k for k in range(3, 8) if 10 ** k <= X]
if X not in checks: checks.append(X)
print(f"X = {X}; target T(x) = sum_{{3<=k<=x}} 1/log(k-1/2) ~ li(x)")
for name, P in systems:
    P = P[P <= X]
    ind = np.zeros(X + 3, dtype=bool); ind[P] = True
    twin = ind[:X + 1] & ind[2:X + 3]
    twc = np.cumsum(twin)
    pic = np.cumsum(ind[:X + 1])
    a = gen_integers(P); N = np.cumsum(a)
    # fit N(x) ~ A x on x in [X/10, X]
    xs = np.arange(X // 10, X + 1, max(1, X // 2000)); A = float(np.sum(N[xs] * xs) / np.sum(xs * xs.astype(float)))
    xr = np.arange(10 ** 4, X + 1, 97)
    E = N[xr] - A * xr
    print(f"\n[{name}] |P cap [2,X]| = {len(P)}, A_fit = {A:.6f}, max_{{1e4<=x<=X}} |N-Ax|/sqrt(x) = "
          f"{np.max(np.abs(E) / np.sqrt(xr)):.3f}, /x^0.75 = {np.max(np.abs(E) / xr ** 0.75):.4f}")
    big = P[P > X // 100]
    disc = []
    for q in range(3, 31):
        cnt = np.bincount(big % q, minlength=q) / len(big) * q
        disc.append(f"{q}:{np.max(np.abs(cnt - 1)):.3f}")
    print("  residue equidistribution of P in (X/100, X], max_a |q*share(a mod q) - 1| for q = 3..30:")
    print("   " + " ".join(disc))
    for x in checks:
        HL = 1.3203236 * T[x] / math.log(x)   # 2 C_2 x/log^2 x scale (only meaningful for Z)
        print(f"  x={x:>9}  pi_P-T={pic[x] - T[x]:+10.1f}  N/x={N[x] / x:.6f}  (N-Ax)/sqrt x={(N[x] - A * x) / math.sqrt(x):+8.3f}"
              f"  twins={twc[x]:>8}  twins/(T(x)/log x)={twc[x] / (T[x] / math.log(x)):.3f}  [2C2={1.3203:.3f}]")
print(f"\nruntime {time.time() - t0:.1f} s")
