#!/usr/bin/env python3
"""Card 2026-12-08 "decoupling inequality (D)" (Session 88): numerical checks.

Run:  OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 /usr/bin/python3 -I code/parity/decoupling_D_check.py \
          > code/parity/decoupling_D_check.out
Deterministic. Standard library + numpy only (scipy absent; LPs use the small phase-1 simplex of
code/parity/p4_tau_check.py, copied here, and every LP answer that is counted is CERTIFIED IN EXACT RATIONALS).

Class V_1 = U_1 + span{tau(n), tau(n+2)}: U_1 = multilinear polynomials in n, sigma(n), phi(n), sigma(n+2), phi(n+2)
(32 monomials incl. 1), plus tau(n), tau(n+2): 34 features. Sums over I = {3..N}; twins: n, n+2 prime (n+2 may
exceed N); non-twins = I minus twins.  t = n/N, f1 = sigma(n)/n, f2 = phi(n)/n, f3 = sigma(n+2)/(n+2),
f4 = phi(n+2)/(n+2).  Test functions of the card: h_q = 1_{q|n} - 1/q, h'_q = 1_{q|n+2} - 1/q (q prime).
Parts
  A  Lemma Q (the h_q test does not see W = P_5[t] (x) multilinear(f1..f4) beyond O(1/q^2))
  B  Lemma T (the h_q test sees tau(n) at size (log N)/q, and tau(n+2) only at size (log N)/q^2)
  C  L1 hull certificates for V_1 (exact): small-N scan and N = 1e4, 1e5, 1e6
  D  direct probe of (D) on structured M at N = 1e6 (Info + checks)
  E  controls
Labels: PASS/FAIL lines; [Control] PASS means the false claim failed as required; [Info] lines are not counted.
"""
import math
import sys
import time
from fractions import Fraction
from itertools import product

import numpy as np

T0 = time.time()
NP = NF = 0


def check(name, cond, info=""):
    global NP, NF
    if cond:
        NP += 1
        print(f"PASS  {name}  {info}")
    else:
        NF += 1
        print(f"FAIL  {name}  {info}")
    sys.stdout.flush()


def control(name, cond_expected_false, info=""):
    check("[Control] " + name + " (must fail)", not cond_expected_false, info)


NMAX = 1_000_000
L = NMAX + 3
tau = np.zeros(L + 1, dtype=np.int64)
sig = np.zeros(L + 1, dtype=np.int64)
for d in range(1, L + 1):
    tau[d::d] += 1
    sig[d::d] += d
phi = np.arange(L + 1, dtype=np.int64)
isp = np.ones(L + 1, dtype=bool)
isp[:2] = False
for p in range(2, L + 1):
    if isp[p]:
        if p * p <= L:
            isp[p * p::p] = False
        phi[p::p] -= phi[p::p] // p
twin = np.zeros(L + 1, dtype=bool)
twin[:L - 1] = isp[:L - 1] & isp[2:L + 1]
print(f"[Info] sieves (tau, sigma, phi, primes) to {L} done in {time.time() - T0:.1f}s")
check("S0 sieve sanity: sigma(12)=28, phi(12)=4, tau(12)=6, sigma(p)=p+1 and phi(p)=p-1 for all primes <= 1e6",
      sig[12] == 28 and phi[12] == 4 and tau[12] == 6 and
      bool(np.all(sig[isp] == np.nonzero(isp)[0] + 1)) and bool(np.all(phi[isp] == np.nonzero(isp)[0] - 1)))


def data(N):
    n = np.arange(3, N + 1)
    nt = ~twin[n]
    t = n / N
    f = [sig[n] / n, phi[n] / n, sig[n + 2] / (n + 2), phi[n + 2] / (n + 2)]
    return n, nt, t, f


def W_monomials(t, f, tmax=5):
    """basis of W = P_tmax[t] (x) multilinear(f1..f4): yields (label, values)."""
    for a in range(tmax + 1):
        for S in product((0, 1), repeat=4):
            v = t ** a
            for i in range(4):
                if S[i]:
                    v = v * f[i]
            yield (a, S), v


# ------------------------------------------------------------------ A
print("\n== A  Lemma Q: h_q is blind to W up to O(1/q^2) ==")


def local_factor(p, emax=60):
    """F_p = sum_{e1,e2>=0} p^{-e1-e2-max(e1,e2)} (local factor of S = sum_{d1,d2} 1/(d1 d2 [d1,d2]))."""
    s = 0.0
    for e1 in range(emax):
        for e2 in range(emax):
            s += float(p) ** (-(e1 + e2 + max(e1, e2)))
    return s


primes_small = [p for p in range(2, 200000) if isp[p]]
S_full = 1.0
for p in primes_small:
    S_full *= local_factor(p, 40 if p < 50 else 3)
print(f"[Info] S = sum_(d1,d2) 1/(d1 d2 [d1,d2]) ~ {S_full:.4f} (Euler product over p < 2e5)")


def BQ(q):
    """the card's bound for |lim E[m h_q]|: 2 S^2 (1 - F_q^{-2})."""
    Fq = local_factor(q)
    return 2 * S_full ** 2 * (1 - Fq ** -2)


N = NMAX
n, nt, t, f = data(N)
rho = 1 - nt.mean()
lg = math.log(N)
QS = (5, 7, 11, 13, 29, 53, 101, 211)
monos = list(W_monomials(t, f))
for q in QS:
    for mirror in (False, True):
        h = ((n + (2 if mirror else 0)) % q == 0).astype(float) - 1.0 / q
        hN = h[nt]
        worst, wlab = 0.0, None
        for lab, v in monos:
            val = abs(np.mean(v[nt] * hN))
            if val > worst:
                worst, wlab = val, lab
        bq = BQ(q)
        nm = "h'_q" if mirror else "h_q"
        check(f"A1 q={q} {nm}: max over the 96 W-monomials m of |E_nt[m {nm}]| <= 2 S^2 (1 - F_q^-2) (card's Lemma Q bound) "
              f"+ 0.002 (finite-N slack)", worst <= bq + 0.002,
              f"(max {worst:.2e} at (t-power, S)={wlab}; bound {bq:.2e}; q^2*max = {q*q*worst:.3f})")
print(f"A time {time.time()-T0:.1f}s")

# ------------------------------------------------------------------ B
print("\n== B  Lemma T: h_q sees tau(n) at (log N)/q ==")
for N in (10 ** 4, 10 ** 5, 10 ** 6):
    n = np.arange(3, N + 1)
    nt = ~twin[n]
    rho = 1 - nt.mean()
    lg = math.log(N)
    t1 = tau[n][nt].astype(float)
    t2 = tau[n + 2][nt].astype(float)
    t1c, t2c = t1 - t1.mean(), t2 - t2.mean()
    okA = okB = True
    rows = []
    for q in (5, 7, 11, 13, 29, 53, 101):
        h = ((n % q == 0).astype(float) - 1.0 / q)[nt]
        hm = (((n + 2) % q == 0).astype(float) - 1.0 / q)[nt]
        main = lg / q * (1 - 1 / q)
        e_own = np.mean(t1c * h) - main
        e_own_m = np.mean(t2c * hm) - main
        e_cross = np.mean(t2c * h) + lg / q ** 2
        e_cross_m = np.mean(t1c * hm) + lg / q ** 2
        tol = (2 * math.log(q) + 5) / q + 2 * rho * lg
        okA &= abs(e_own) <= tol and abs(e_own_m) <= tol
        okB &= abs(e_cross) <= 2 and abs(e_cross_m) <= 2
        rows.append(f"q={q}: own {np.mean(t1c*h):.3f} (main {main:.3f}), cross {np.mean(t2c*h):+.4f}")
    check(f"B1 N={N:.0e}: E_nt[(tau(n)-mean) h_q] = (log N/q)(1-1/q) + err, |err| <= (2 log q + 5)/q + 2 rho log N; "
          "same for tau(n+2) with h'_q (q = 5..101)", okA)
    check(f"B2 N={N:.0e}: cross terms E_nt[(tau(n+2)-mean) h_q] = -(log N)/q^2 + O(1), |O(1)| <= 2 (and mirrored)", okB)
    print("[Info] " + "; ".join(rows[:4]))
print(f"B time {time.time()-T0:.1f}s")


# ------------------------------------------------------------------ C
def phase1(Af, bf, maxit=3000):
    """min 1.s  s.t. Af mu + s = bf, mu, s >= 0 (bf > 0). Returns (basis, x_B, y, obj)."""
    m, ncol = Af.shape
    basis = list(range(ncol, ncol + m))
    Bm = np.eye(m)
    cB = np.ones(m)
    for it in range(maxit):
        Binv = np.linalg.inv(Bm)
        xB = Binv @ bf
        yv = cB @ Binv
        red = -(yv @ Af)
        j = int(np.argmin(red))
        if red[j] > -1e-11:
            return basis, xB, yv, float(cB @ xB)
        dcol = Binv @ Af[:, j]
        ratios = np.where(dcol > 1e-12, xB / np.where(dcol > 1e-12, dcol, 1), np.inf)
        r = int(np.argmin(ratios))
        if not np.isfinite(ratios[r]):
            return basis, xB, yv, float(cB @ xB)
        basis[r] = j
        Bm[:, r] = Af[:, j]
        cB[r] = 0.0
    return basis, xB, yv, float(cB @ xB)


def exact_solve(cols, b):
    m = len(b)
    r = len(cols)
    M = [[Fraction(cols[j][i]) for j in range(r)] + [Fraction(b[i])] for i in range(m)]
    row = 0
    for c in range(r):
        p = next((i for i in range(row, m) if M[i][c] != 0), None)
        if p is None:
            return None
        M[row], M[p] = M[p], M[row]
        for i in range(m):
            if i != row and M[i][c] != 0:
                fct = M[i][c] / M[row][c]
                M[i] = [a - fct * bb for a, bb in zip(M[i], M[row])]
        row += 1
    for i in range(row, m):
        if M[i][r] != 0:
            return None
    return [M[i][r] / M[i][i] for i in range(r)]


def exact_features(v, extraT=False):
    """34 exact integer features of V_1 at n = v (32 multilinear monomials in n, s, p, s2, p2; tau, tau2)."""
    v = int(v)
    vals = [1]
    for x in (v, int(sig[v]), int(phi[v]), int(sig[v + 2]), int(phi[v + 2])):
        vals = vals + [y * x for y in vals]
    vals += [int(tau[v]), int(tau[v + 2])]
    if extraT:
        vals.append(int(twin[v]))
    return vals


def float_features(n, N, extraT=False):
    """same 34 features, each rescaled by a positive constant (hull membership is invariant)."""
    vars_ = [n / N, sig[n] / N, phi[n] / N, sig[n + 2] / N, phi[n + 2] / N]
    vals = [np.ones(len(n))]
    for x in vars_:
        vals = vals + [y * x for y in vals]
    lgN = max(math.log(N), 1.0)
    vals += [tau[n] / lgN, tau[n + 2] / lgN]
    if extraT:
        vals.append(twin[n].astype(float))
    return np.array(vals)


def exact_sums(N, extraT=False):
    m = 35 if extraT else 34
    tot = [0] * m
    for v in range(3, N + 1):
        fv = exact_features(v, extraT)
        for i in range(m):
            tot[i] += fv[i]
    return tot


def hull_certificate(N, extraT=False, need_exact_sum=True):
    """('le0', support) if sum_I F = sum_j w_j F(n_j) exactly with w_j >= 0 rational, n_j non-twins
    (=> by L1 every M in the class with M <= 0 on non-twins has sum_I M <= 0); ('gt0', value) if the LP
    has positive value with an exactly verified separating M; ('?', None) otherwise."""
    n = np.arange(3, N + 1)
    ntm = ~twin[n]
    F = float_features(n, N, extraT)
    m = F.shape[0]
    bfull = F.sum(axis=1)
    Af = F[:, ntm] / bfull[:, None]  # rows scaled so that the target is the all-ones vector
    basis, xB, yv, obj = phase1(Af, np.ones(m))
    ntidx = n[ntm]
    if obj < 1e-9:
        S = sorted(set(j for j in basis if j < Af.shape[1]))
        if not need_exact_sum:
            return ("le0~", len(S), [int(ntidx[j]) for j in S])
        b = exact_sums(N, extraT)
        cols = [exact_features(ntidx[j], extraT) for j in S]
        sol = exact_solve(cols, b)
        if sol is not None and all(w >= 0 for w in sol):
            return ("le0", len(S), [int(ntidx[j]) for j in S], sol)
        return ("?", None, None)
    return ("gt0~", obj, None)  # positive LP value (float only; not counted as a certificate)


print("\n== C  L1 hull certificates for V_1 (34 features; exact rational verification) ==")
# small-N scan: report the positive-value N (LP not certified <= 0) on a grid; only exact 'le0' counts as <= 0
scan = list(range(40, 401, 1)) + list(range(410, 3001, 10))
le0, pos, unk = [], [], []
for N in scan:
    r = hull_certificate(N)
    {"le0": le0, "gt0~": pos}.get(r[0], unk).append(N)
other = pos + unk
check(f"C1 scan N in [40,400] (all) and [410,3000] (step 10): every scanned N >= 100 is certified exactly '<= 0'",
      all(N < 100 for N in other), f"(certified: {len(le0)}/{len(scan)}; float LP value > 0 (not certified): "
      f"{pos}; neither: {unk})")
print(f"[Info] C scan done {time.time()-T0:.1f}s")
for N in (10 ** 4, 10 ** 5, 10 ** 6):
    r = hull_certificate(N)
    sup = r[2] if r[0] == "le0" else None
    check(f"C2 N={N:.0e}: sum over I of all 34 V_1 features = exact nonnegative rational combination of non-twin feature "
          "vectors (so every M in V_1 with M <= 0 on non-twins has sum_I M <= 0 at this N)", r[0] == "le0",
          f"(support {r[1]} non-twins; first ones {sup[:8] if sup else None}; "
          f"(tau(n),tau(n+2)) there {[(int(tau[v]), int(tau[v+2])) for v in sup[:8]] if sup else None}; "
          f"{time.time()-T0:.1f}s)")
print(f"C time {time.time()-T0:.1f}s")

# ------------------------------------------------------------------ D
print("\n== D  direct probe of (D): E_nt|Z| >= 2 rho |E_T Z| at N = 1e6 ==")
N = NMAX
n = np.arange(3, N + 1)
nt = ~twin[n]
tw = twin[n]
rho = tw.mean()
F = float_features(n, N)  # rows: 32 U_1 monomials (rescaled), tau/logN, tau2/logN
rng = np.random.default_rng(20261208)


def ratio(theta):
    Mv = theta @ F
    EM = Mv[nt].mean()
    Z = Mv - EM
    num = np.abs(Z[nt]).mean()
    den = 2 * rho * abs(Z[tw].mean())
    return num / den if den > 0 else np.inf


worst = np.inf
fam = []
for trial in range(400):
    th = rng.standard_normal(34)
    kind = trial % 4
    if kind == 1:
        th[32:] *= 50  # tau-dominated
    elif kind == 2:
        th[:32] *= 1e-3  # tau-dominated, tiny Q
    elif kind == 3:
        th[33] = -th[32]  # b = -c
    worst = min(worst, ratio(th))
check("D1 400 random M in V_1 (four families: generic, tau-heavy, Q-tiny, b = -c): min E|Z| / (2 rho |E_T Z|) >= 1",
      worst >= 1, f"(min ratio {worst:.2f}; rho = {rho:.5f})")
# adversarial: least-squares fit of the twin-mean direction, then local random search minimising the ratio
best = np.inf
th = rng.standard_normal(34)
cur = ratio(th)
step = 1.0
for it in range(1500):
    cand = th + step * rng.standard_normal(34) * (np.abs(th) + 1e-3)
    rc = ratio(cand)
    if rc < cur:
        th, cur = cand, rc
    else:
        step *= 0.997
best = cur
check("D2 random local search (1500 steps) minimising E|Z| / (2 rho |E_T Z|) over V_1 stays >= 1", best >= 1,
      f"(best found {best:.3f}; this is an upper bound for the true minimum, not a proof)")
print(f"D time {time.time()-T0:.1f}s")

# ------------------------------------------------------------------ E
print("\n== E  controls ==")
for N in (100, 1000):
    r = hull_certificate(N, extraT=True)
    control(f"E1 N={N}: with the twin indicator T(n) added as a 35th feature, the hull certificate still exists",
            r[0] == "le0", f"(result {r[0]})")
N = NMAX
n, nt, t, f = data(N)
q = 101
h = ((n % q == 0).astype(float) - 1.0 / q)[nt]
wq = max(abs(np.mean(v[nt] * h)) for lab, v in W_monomials(t, f))
control("E2 Lemma Q with q^-2 replaced by q^-3: max_m |E_nt[m h_q]| <= 1/q^3 over the 96 W-monomials, q = 101, N = 1e6",
        wq <= q ** -3.0, f"(max {wq:.2e}, 1/q^3 = {q**-3.0:.2e}; so the q^-2 scale in Lemma Q is genuine)")
t1 = tau[n][nt].astype(float)
t2 = tau[n + 2][nt].astype(float)
control("E3 'h_q sees tau(n+2) as strongly as tau(n)': |E_nt[(tau(n+2)-mean) h_q]| >= E_nt[(tau(n)-mean) h_q]/2, q = 11, N = 1e6",
        (lambda hh: abs(np.mean((t2 - t2.mean()) * hh)) >= np.mean((t1 - t1.mean()) * hh) / 2)(
            ((n % 11 == 0).astype(float) - 1.0 / 11)[nt]))

print(f"\nSUMMARY: {NP} PASS, {NF} FAIL, {time.time()-T0:.1f}s")
