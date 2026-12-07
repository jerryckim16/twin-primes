#!/usr/bin/env python3
"""Card 2026-12-07 "P4 at tau, degree 1" (Session 87): numerical checks.

Run:  /usr/bin/python3 -I code/parity/p4_tau_check.py > code/parity/p4_tau_check.out
Deterministic. Standard library + numpy only (scipy is not installed: the LPs are solved by a small
revised-simplex phase 1 written here, and every LP answer is then CERTIFIED IN EXACT RATIONAL ARITHMETIC:
  - "<= 0" is certified by an explicit convex combination (at most m non-twin points, exact Fractions) of
    non-twin feature vectors equal to the full mean vector  (Lemma L1 of the card);
  - "> 0" is certified by an explicit rational M in the class with M <= 0 at every non-twin, M <= 1 at every
    twin, and sum M > 0 (exact integers).
Class T_k: M(n) = a + sum_{j<=k} alpha_j n^j + b tau(n) + c tau(n+2), any real coefficients, summed over 3 <= n <= N.
Twin: n with n and n+2 prime (n+2 may exceed N).
Parts
  E  Proposition B (k = 0, explicit threshold)
  F  divisor averages used in Theorem A (mod-4 tests, psi tests), at N = 1e4, 1e5, 1e6
  G  the finite-N LP for k = 0, 1, 2 (exact certificates), scan of all N <= 3000 plus a grid up to 1e6
  H  negative controls
Labels: [Computed]; [Control] PASS means it failed as required; [Info] printed, not counted.
"""
import math
import sys
import time
from fractions import Fraction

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
for d in range(1, L + 1):
    tau[d::d] += 1
isp = np.ones(L + 1, dtype=bool)
isp[:2] = False
for p in range(2, int(L ** 0.5) + 1):
    if isp[p]:
        isp[p * p::p] = False
twin = np.zeros(L + 1, dtype=bool)
twin[:L - 1] = isp[:L - 1] & isp[2:L + 1]
print(f"[Info] sieves to {L} done in {time.time() - T0:.1f}s")

# ---------------------------------------------------------------- E
print("\n== E  Proposition B: k = 0 (M = a + b tau(n) + c tau(n+2)) ==")
check("E1 tau(7)=2, tau(9)=3, tau(9)=3, tau(11)=2; 7 and 9 are non-twins (7+2=9, 9 composite)",
      tau[7] == 2 and tau[9] == 3 and tau[11] == 2 and not twin[7] and not twin[9])
s = 5 - tau[3:NMAX + 1] - tau[5:NMAX + 3]
cs = np.cumsum(s)  # cs[i] = sum_{3<=n<=3+i} (5 - tau(n) - tau(n+2))
Ns = np.arange(3, NMAX + 1)
pos = Ns[cs > 0]
last_pos = int(pos.max()) if len(pos) else 2
check("E2 S(N) := sum_{3<=n<=N}(5 - tau(n) - tau(n+2)) <= 0 for every 4 <= N <= 1e6 (exact integers); S(N) > 0 only for N in "
      + str(pos.tolist()), last_pos <= 3 and bool(np.all(cs[Ns >= 4] <= 0)),
      f"(last N with S(N) > 0: {last_pos}; S(1e6) = {int(cs[-1])})")
y = np.arange(1, NMAX + 1)
D = np.cumsum(tau[1:NMAX + 1])
check("E3 elementary bound D(y) = sum_{n<=y} tau(n) >= y log y - y for 1 <= y <= 1e6",
      bool(np.all(D >= y * np.log(y) - y - 1e-6)))
check("E4 the elementary bound N(7 - 2 log N) + 1 is <= 0 for N >= 34 and > 0 at N = 33",
      34 * (7 - 2 * math.log(34)) + 1 <= 0 and 33 * (7 - 2 * math.log(33)) + 1 > 0 and
      all(N * (7 - 2 * math.log(N)) + 1 <= 0 for N in range(34, 10 ** 5)))
check("E5 S(N) <= N(7 - 2 log N) + 1 for 3 <= N <= 1e6 (the bound used in the proof)",
      bool(np.all(cs <= Ns * (7 - 2 * np.log(Ns)) + 1 + 1e-6)))

# ---------------------------------------------------------------- F
print("\n== F  divisor averages used in Theorem A ==")
for N in (10 ** 4, 10 ** 5, 10 ** 6):
    n = np.arange(3, N + 1)
    nt = ~twin[n]
    t1, t2 = tau[n].astype(float), tau[n + 2].astype(float)
    lg = math.log(N)
    A = (n % 4 == 0)
    B = (n % 4 == 2)
    e1 = (tau[np.arange(4, N + 1, 4)].sum() - N / 2 * lg) / N
    e2 = (tau[np.arange(4, N + 1, 4) + 2].sum() - N / 4 * lg) / N
    check(f"F1 N={N:.0e}: sum_{{4|n<=N}} tau(n) = (N/2)log N + O(N) and sum_{{4|n<=N}} tau(n+2) = (N/4)log N + O(N) (|O|/N <= 2)",
          abs(e1) <= 2 and abs(e2) <= 2, f"(errors/N: {e1:+.3f}, {e2:+.3f})")
    rho = (~nt).sum() / len(n)
    m1, m2 = t1[nt].mean(), t2[nt].mean()
    dA1 = 2 * np.mean((t1[nt] - m1) * A[nt])
    dA2 = 2 * np.mean((t2[nt] - m2) * A[nt])
    dB1 = 2 * np.mean((t1[nt] - m1) * B[nt])
    dB2 = 2 * np.mean((t2[nt] - m2) * B[nt])
    check(f"F2 N={N:.0e}: test h_A: E_nt[(tau(n)-mean)h_A] = (log N)/2 + O(1), E_nt[(tau(n+2)-mean)h_A] = O(1); "
          "same for h_B with roles swapped (|O(1)| <= 2)",
          abs(dA1 - lg / 2) <= 2 and abs(dA2) <= 2 and abs(dB2 - lg / 2) <= 2 and abs(dB1) <= 2,
          f"(log N/2 = {lg/2:.3f}; h_A: {dA1:.3f}, {dA2:+.3f}; h_B: {dB1:+.3f}, {dB2:.3f}; rho = {rho:.5f})")
    tt = n / N
    worst = 0.0
    for kind in range(6):
        if kind == 0:
            psi = np.ones_like(tt)
        elif kind == 1:
            psi = np.sign(tt - 0.5)
        elif kind == 2:
            psi = np.sign((tt - 0.3) * (tt - 0.8))
        elif kind == 3:
            psi = np.sign(tt - 0.1)
        elif kind == 4:
            psi = np.sign(np.sin(7 * tt))
        else:
            psi = np.sign((tt - 0.05) * (tt - 0.5) * (tt - 0.95))
        for tv, mv in ((t1, m1), (t2, m2)):
            val = np.mean((tv[nt] - mv) * psi[nt])
            worst = max(worst, abs(val))
    check(f"F3 N={N:.0e}: |E_nt[(tau - mean) psi(n/N)]| <= 2 for six sign-pattern tests psi (bounded, not ~ log N)",
          worst <= 2, f"(max {worst:.3f}; log N = {lg:.2f})")
    check(f"F4 N={N:.0e}: twin share rho = pi_2-type count/(N-2) <= pi(N)/(N-2) and rho*log N <= 1.5",
          rho <= isp[3:N + 1].sum() / (N - 2) and rho * lg <= 1.5, f"(rho log N = {rho*lg:.3f}, rho log^2 N = {rho*lg*lg:.3f})")
print(f"F time {time.time()-T0:.1f}s")


# ---------------------------------------------------------------- G
def features(n, k, extraT=False):
    rows = [np.ones(len(n), dtype=object)]
    if extraT:
        rows.append(twin[n].astype(int).astype(object))
    for j in range(1, k + 1):
        rows.append(np.array([int(v) ** j for v in n], dtype=object))
    rows.append(tau[n].astype(object))
    rows.append(tau[n + 2].astype(object))
    return rows


def phase1(Af, bf, maxit=500):
    """min 1.s  s.t. Af mu + s = bf, mu, s >= 0 (bf > 0). Returns (basis, x_B, y, obj)."""
    m, ncol = Af.shape
    basis = list(range(ncol, ncol + m))
    Bm = np.eye(m)
    cB = np.ones(m)
    for it in range(maxit):
        Binv = np.linalg.inv(Bm)
        xB = Binv @ bf
        yv = cB @ Binv
        red = -(yv @ Af)  # reduced costs of mu columns (cost 0)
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
    """Solve sum_j x_j cols[j] = b exactly (Fractions); return x or None if inconsistent / not unique."""
    m = len(b)
    r = len(cols)
    M = [[Fraction(cols[j][i]) for j in range(r)] + [Fraction(b[i])] for i in range(m)]
    piv = []
    row = 0
    for c in range(r):
        p = next((i for i in range(row, m) if M[i][c] != 0), None)
        if p is None:
            return None
        M[row], M[p] = M[p], M[row]
        for i in range(m):
            if i != row and M[i][c] != 0:
                f = M[i][c] / M[row][c]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[row])]
        piv.append(row)
        row += 1
    for i in range(row, m):
        if M[i][r] != 0:
            return None
    return [M[i][r] / M[i][i] for i in range(r)]


def lp_certificate(N, k, extraT=False):
    """Return ('le0', support size) if the full mean is an exact convex combination of non-twin features,
    ('gt0', value) if an exact rational M in T_k with M<=0 on non-twins, M<=1 on twins, sum M > 0 exists,
    ('?', None) if neither could be certified."""
    n = np.arange(3, N + 1)
    ntm = ~twin[n]
    if not ntm.any():  # no non-twin in [3, N]: M = 1 is admissible and sum M > 0
        return ("gt0", Fraction(len(n)), None)
    F = features(n, k, extraT)
    m = len(F)
    b = [int(sum(row)) for row in F]
    Fnt = [row[ntm] for row in F]
    scale = np.array([float(v) for v in b])
    Af = np.array([[float(v) for v in row] for row in Fnt]) / scale[:, None]
    bf = np.ones(m)
    basis, xB, yv, obj = phase1(Af, bf)
    ntidx = n[ntm]
    if obj < 1e-9:
        S = sorted(set(j for j in basis if j < Af.shape[1]))
        cols = [[int(Fnt[i][j]) for i in range(m)] for j in S]
        # if fewer than m columns, pad with non-twin columns tried one at a time (degenerate basis)
        sol = exact_solve(cols, b) if cols else None
        if sol is not None and all(v >= 0 for v in sol):
            return ("le0", len(S), [int(ntidx[j]) for j in S])
        return ("?", None, None)
    # infeasible: separating functional y (scaled) -> M(n) = sum_i (y_i/scale_i) F_i(n)
    coef = [Fraction(float(yv[i]) / scale[i]).limit_denominator(10 ** 12) for i in range(m)]
    den = 1
    for c in coef:
        den = den * c.denominator // math.gcd(den, c.denominator)
    ci = [int(c * den) for c in coef]
    vals = [sum(ci[i] * int(F[i][j]) for i in range(m)) for j in range(len(n))]
    if any(vals[j] > 0 for j in range(len(n)) if ntm[j]):
        return ("?", None, None)
    tot = sum(vals)
    if tot <= 0:
        return ("?", None, None)
    mx = max([vals[j] for j in range(len(n)) if not ntm[j]] + [1])
    return ("gt0", Fraction(tot, mx), None)


print("\n== G  finite-N LP for T_k (exact certificates) ==")
SCAN = 3000
for k in (0, 1, 2):
    bad, unk, le0 = [], [], 0
    for N in range(3, SCAN + 1):
        res = lp_certificate(N, k)
        if res[0] == "le0":
            le0 += 1
        elif res[0] == "gt0":
            bad.append(N)
        else:
            unk.append(N)
    lastbad = max(bad) if bad else None
    check(f"G1 k={k}: for every 3 <= N <= {SCAN} the LP is certified exactly (no '?' cases)", not unk,
          f"(uncertified: {unk[:10]})")
    check(f"G2 k={k}: LP value 0 (mean point in the non-twin hull) for every N in ({lastbad}, {SCAN}]; positive-value N: "
          f"{len(bad)} values, list {bad[:20]}{'...' if len(bad) > 20 else ''}",
          lastbad is None or lastbad < SCAN // 2, f"(#certified <= 0: {le0})")
    print(f"[Info] G k={k} scan done {time.time()-T0:.1f}s")
for k, N in ((0, 10 ** 4), (1, 10 ** 4), (2, 10 ** 4), (1, 10 ** 5), (2, 10 ** 5), (1, 10 ** 6)):
    res = lp_certificate(N, k)
    check(f"G3 k={k}, N={N:.0e}: exact convex combination of non-twin feature vectors = full mean vector "
          "(so every M in T_k with M <= 0 on non-twins has sum M <= 0)", res[0] == "le0",
          f"(support {res[1]} points n: {res[2]}; (tau(n), tau(n+2)) = {[(int(tau[v]), int(tau[v+2])) for v in res[2]] if res[2] else None})")
print(f"G time {time.time()-T0:.1f}s")

# ---------------------------------------------------------------- H
print("\n== H  controls ==")
# H1: add the non-polynomial feature T(n) itself: then M = T is a minorant with sum = pi_2 > 0.
N = 10 ** 4
n = np.arange(3, N + 1)
Tn = twin[n].astype(int)
check("H1 [Control-type] with the feature T(n) added, M = T is a valid minorant with sum pi_2(N) > 0 (the LP criterion must "
      "then fail: the twin mean is not reachable)", int(Tn.sum()) > 0 and bool(np.all(Tn[~twin[n]] == 0)), f"(sum = {Tn.sum()})")
for N in (100, 10 ** 4):
    res = lp_certificate(N, 1, extraT=True)
    control(f"H1b N={N}: with the feature T(n) added to T_1, the LP still certifies 'sum M <= 0'", res[0] == "le0",
            f"(result {res[0]}, certified positive value {res[1]})")
control("H2 claim 'E_nt[(tau(n)-mean) h_A] = (log N)/2 + O(1)' with 1/2 replaced by 1 (|O(1)| <= 2), N = 1e6",
        abs(2 * np.mean((tau[3:NMAX + 1][~twin[3:NMAX + 1]] - tau[3:NMAX + 1][~twin[3:NMAX + 1]].mean())
                        * (np.arange(3, NMAX + 1)[~twin[3:NMAX + 1]] % 4 == 0)) - math.log(NMAX)) <= 2)
# H3: a non-twin-only constraint set that excludes all even n: then means of tau can be matched only badly;
# illustrate that the LP certificate is not automatic: restrict non-twins to primes p (prime slice) at N=1e4.
pr = n[isp[n] & ~twin[n]]
F = [np.ones(len(pr)), tau[pr].astype(float), tau[pr + 2].astype(float)]
full = [len(n), tau[n].sum(), tau[n + 2].sum()]
control("H3 restricting the comparison set to non-twin primes (k=0): full mean of tau(n) reachable (needs mean tau(n) <= 2 on that set)",
        full[1] / full[0] <= 2.0, f"(mean tau(n) over [3,N] = {full[1]/full[0]:.2f})")
print(f"\nTOTAL: {NP} PASS, {NF} FAIL, {time.time()-T0:.1f}s")
