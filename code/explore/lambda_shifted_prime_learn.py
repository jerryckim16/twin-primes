#!/usr/bin/env python3
"""Exploration (3 Dec 2026): can a learned classifier predict lambda(p+2) from local data of p?

Run: /usr/bin/python3 -I code/explore/lambda_shifted_prime_learn.py > code/explore/lambda_shifted_prime_learn.out
Needs numpy.  ~1-2 min.  Heuristic / exploratory.
Features of a prime p: one-hot residues p mod q for the primes q <= 47 (the information a sieve sees), plus
one-hot p mod 8, p mod 9, p mod 25.  Target y = lambda(p+2) in {-1, +1}.  L2-regularised logistic regression,
trained on p < X/2, tested on X/2 < p < X; compared with the majority-class baseline and with the same model on
controls: (C1) target = lambda(p+2) with its labels randomly permuted within the training set (pure overfitting
level); (C2) a POSITIVE control the model should learn: target = sign built from residues, y' = +1 iff p+2 is
divisible by 3 or 5 (a local function of p).
"""
import math, time, functools
print = functools.partial(print, flush=True)
import numpy as np

t0 = time.time()
X = 10 ** 7
N = X + 3
spf = np.zeros(N + 1, dtype=np.int32)
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == 0:
        blk = spf[p * p::p]
        blk[blk == 0] = p
        spf[p * p::p] = blk
isprime = spf == 0
isprime[:2] = False
Omega = np.zeros(N + 1, dtype=np.int8)
for p in np.nonzero(isprime)[0].tolist():
    pk = p
    while pk <= N:
        Omega[pk::pk] += 1
        pk *= p
lam = np.where(Omega % 2 == 0, 1, -1)
P = np.nonzero(isprime[5:X + 1])[0] + 5
y = lam[P + 2].astype(np.float64)
mods = [q for q in range(3, 48) if isprime[q]] + [8, 9, 25]
cols = []
names = []
for q in mods:
    r = P % q
    for a in range(q):
        if math.gcd(a, q) == 1 or True:
            c = (r == a)
            if c.any() and not c.all():
                cols.append(c.astype(np.float32))
                names.append(f"{q}:{a}")
F = np.stack(cols, axis=1)
F = np.hstack([np.ones((len(P), 1), dtype=np.float32), F])
print(f"# {len(P)} primes in [5, {X}], {F.shape[1]} features; setup {time.time() - t0:.1f}s")
train = P < X // 2
test = ~train


def fit(F, t, lam2=1e-3, iters=200, lr=2.0):
    w = np.zeros(F.shape[1], dtype=np.float32)
    tt = ((t + 1) / 2).astype(np.float32)
    for _ in range(iters):
        z = F @ w
        z = np.clip(z, -30, 30)
        pr = 1 / (1 + np.exp(-z))
        g = F.T @ (pr - tt) / len(t) + lam2 * w
        w -= (lr * g).astype(np.float32)
    return w


def evaluate(name, t):
    w = fit(F[train], t[train])
    pred = np.sign(F[test] @ w)
    pred[pred == 0] = 1
    acc = float(np.mean(pred == t[test]))
    base = max(float(np.mean(t[test] == 1)), float(np.mean(t[test] == -1)))
    n = int(test.sum())
    se = math.sqrt(base * (1 - base) / n)
    print(f"{name}: test accuracy {acc:.5f}, majority baseline {base:.5f}, gain {(acc - base):+.5f} = {(acc - base) / se:+.2f} s.e. (n={n})")
    return acc, base, se, w


print(f"mean lambda(p+2): train {y[train].mean():+.5f}, test {y[test].mean():+.5f}")
acc, base, se, w = evaluate("TARGET lambda(p+2)", y)
top = np.argsort(-np.abs(w[1:]))[:8]
print("   largest weights:", ", ".join(f"{names[i]}={w[1 + i]:+.4f}" for i in top))
rng = np.random.default_rng(7)
yp = y.copy()
yp[train] = rng.permutation(y[train])
evaluate("C1 permuted training labels", yp)
ypos = np.where(((P + 2) % 3 == 0) | ((P + 2) % 5 == 0), 1.0, -1.0)
a2, b2, s2, _ = evaluate("C2 positive control (3 | p+2 or 5 | p+2)", ypos)
# conditional means of lambda(p+2) by p mod q for small q (with s.e.)
print("conditional means of lambda(p+2) on test+train by residue of p:")
for q in (3, 5, 7, 8):
    row = []
    for a in range(q):
        sel = (P % q) == a
        if sel.sum() > 1000:
            m = y[sel].mean()
            row.append(f"{a}:{m:+.4f}({m / (1 / math.sqrt(sel.sum())):+.1f}se)")
    print(f"  mod {q}: " + "  ".join(row))
print(f"# done {time.time() - t0:.1f}s")
