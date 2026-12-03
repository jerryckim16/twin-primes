#!/usr/bin/env python3
"""Spot checks of two printed statements of Song-Yue arXiv:2612.03693v1 (claimed H_1 <= 176).

(1) Theorem 4.1 / Lemma 4.2 arithmetic: the least of the five ratios (prime numerator / ordinary
    denominator) exceeds 1.000000059356864 (exact rational arithmetic on the printed decimals).
(2) Lemma 6.3 (directed fourth-order Dickman cell integration): run the printed recurrence for
    several m (n = 3m) in high precision and compare L_j <= rho(j/m) <= U_j and the cell-mass
    enclosure (59) with independently computed Dickman values / cell integrals (mpmath quad on the
    closed forms rho = 1 on [0,1], 1 - log u on [1,2], 1 - log u + int_2^u log(t-1)/t dt on [2,3]).
    The paper uses m ~ 1.4e5 - 2.5e5 with dyadic outward rounding; we use small m (the error terms
    scale like m^-5 / m^-4, so small m is the harder test of the inequalities' direction).
Negative control: dropping the 1/(30 m^5) term from L or the eta_j correction must break something
or at least change the enclosure (reported).
usage: /usr/bin/python3 -I code/news/sy176_lemma63_check.py
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 40
ok = True
def report(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# (1)
rows = [("1/2", "0.917433828231241342", "0.917428246400466"),
        ("3/4", "0.917422020404673611", "0.917420127189632"),
        ("7/8", "0.917416990528983941", "0.917416067584216"),
        ("15/16", "0.917414925469108533", "0.917414037781507"),
        ("1", "0.917413077334914134", "0.917413022880153")]
ratios = [Fr(p) / Fr(d) for _, p, d in rows]
m_ = min(ratios)
report("Thm 4.1: min ratio is the last row", m_ == ratios[-1])
report("Thm 4.1: min ratio > 1.000000059356864 (excess %.3e)" % float(m_ - Fr("1.000000059356864")),
       m_ > Fr("1.000000059356864"))
print("   relative margin min ratio - 1 = %.6e" % float(m_ - 1))

# (2)
def rho(u):
    u = mp.mpf(u)
    if u <= 1: return mp.mpf(1)
    if u <= 2: return 1 - mp.log(u)
    if u <= 3: return 1 - mp.log(u) + mp.quad(lambda t: mp.log(t - 1) / t, [2, u])
    raise ValueError

def run(m, drop_err=False, drop_eta=False):
    n = 3 * m
    L = [None] * (n + 1); U = [None] * (n + 1)
    for j in range(0, min(m, n) + 1):
        L[j] = mp.mpf(1); U[j] = mp.mpf(1)
    for j in range(m, n):
        a = mp.mpf(6 * j - 1) / (12 * j * j)
        b = mp.mpf(6 * j + 7) / (12 * (j + 1) ** 2)
        eta = mp.mpf(0) if (j < 2 * m or drop_eta) else (mp.mpf(1) / ((j + 1) * (j + 1 - m)) - mp.mpf(1) / (j * (j - m))) / 12
        C = lambda v: a * v[j - m] + b * v[j + 1 - m] + eta
        err = 0 if drop_err else mp.mpf(1) / (30 * mp.mpf(m) ** 5)
        L[j + 1] = max(mp.mpf(0), L[j] - C(U) - err)
        U[j + 1] = min(mp.mpf(1), U[j], U[j] - C(L))
    return L, U

for m in (1, 2, 3, 7, 20, 50):
    n = 3 * m
    L, U = run(m)
    r = [rho(mp.mpf(j) / m) for j in range(n + 1)]
    enc = all(L[j] <= r[j] <= U[j] for j in range(n + 1))
    width = max(U[j] - L[j] for j in range(n + 1))
    # cell masses (59): a_{m,j} = m * int_{j/m}^{(j+1)/m} rho, for m <= j < n
    cm_ok = True; worst = mp.mpf(0)
    for j in range(m, n):
        brk = [mp.mpf(j) / m, mp.mpf(j + 1) / m]
        am = m * mp.quad(rho, brk)
        lo = max(mp.mpf(0), (L[j] + L[j + 1]) / 2 + L[j + 1 - m] / (12 * (j + 1)) - U[j - m] / (12 * j))
        hi = min(mp.mpf(1), (U[j] + U[j + 1]) / 2 + U[j + 1 - m] / (12 * (j + 1)) - L[j - m] / (12 * j) + mp.mpf(1) / (120 * mp.mpf(m) ** 4))
        if not (lo <= am <= hi): cm_ok = False
        worst = max(worst, (hi - lo) / am if am > 0 else mp.inf)
    report("Lemma 6.3 m=%d: L_j <= rho(j/m) <= U_j for all j <= 3m (max width %s)" % (m, mp.nstr(width, 3)), enc)
    report("Lemma 6.3 m=%d: cell masses inside (59) (max rel width %s)" % (m, mp.nstr(worst, 3)), cm_ok)

# negative controls (informational): without the error term / eta, does the lower bound overshoot?
for m in (2, 7, 20):
    n = 3 * m
    r = [rho(mp.mpf(j) / m) for j in range(n + 1)]
    L, U = run(m, drop_err=True)
    bad = sum(1 for j in range(n + 1) if L[j] > r[j])
    L2, U2 = run(m, drop_eta=True)
    bad2 = sum(1 for j in range(n + 1) if not (L2[j] <= r[j] <= U2[j]))
    print("control m=%d: without 1/(30m^5): %d indices with L_j > rho; without eta: %d indices outside" % (m, bad, bad2))
print("ALL PASS" if ok else "SOME FAIL")
