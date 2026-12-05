#!/usr/bin/env python3
"""Route card P (2026-12-05): algebraic characterisations of primality by full-level divisor functions
(sigma, phi, tau) and minorants for the twin indicator T(n) = 1_P(n) 1_P(n+2).

Run:  /usr/bin/python3 -I code/parity/divisor_characterisation_check.py > code/parity/divisor_characterisation_check.out
Deterministic. Standard library + numpy only. Runtime: see TOTAL line.

Notation (as in the card): Dsig(n) = sigma(n) - n - 1, Dphi(n) = n - 1 - phi(n), G(n) = Dsig(n) + Dsig(n+2).
Parts
  A  elementary characterisations (P1), with negative controls (one is the false variant n-1-phi(n) >= sqrt n)
  B  sum sigma(n)sigma(n+2) = (5/6) sigma_{-3}(2) x^3 + O(x^2 log^2 x) (P5) and the size of the twin part
  C  normalised detectors with bounded coefficients are not minorants (P3 mechanism: rough comparators)
  D  the cluster/Lagrange mechanism of P4: unisolvence of the fibred node set, cluster counts, explicit
     valid minorants in the class U_k all have negative sum
Labels: [Computed] exact integer or float computation; [Control] negative control, PASS means it failed as required;
[Info] printed, not counted.
"""
import math
import sys
import time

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


N = 1_000_010
sig = np.zeros(N + 1, dtype=np.int64)
tau = np.zeros(N + 1, dtype=np.int64)
for d in range(1, N + 1):
    sig[d::d] += d
    tau[d::d] += 1
isp = np.ones(N + 1, dtype=bool)
isp[:2] = False
for p in range(2, int(N ** 0.5) + 1):
    if isp[p]:
        isp[p * p::p] = False
primes = np.nonzero(isp)[0]
phi = np.arange(N + 1, dtype=np.int64)
for p in primes:
    phi[p::p] -= phi[p::p] // p
print(f"[Info] sieves to N = {N} done in {time.time() - T0:.1f}s")

n = np.arange(N + 1, dtype=np.int64)
X = 1_000_000
ns = np.arange(3, X + 1)
comp = (~isp) & (n >= 4)
psq = np.zeros(N + 1, dtype=bool)
for p in primes[primes * primes <= N]:
    psq[p * p] = True
Dsig = sig - n - 1
Dphi = n - 1 - phi
rt = np.sqrt(n.astype(float))

print("\n== A  elementary characterisations (P1) ==")
r = np.arange(2, N + 1)
check("A1 sigma(n) >= n+1 for 2 <= n <= N, equality iff n prime", bool(np.all(Dsig[r] >= 0)) and bool(np.array_equal(Dsig[r] == 0, isp[r])))
c = np.nonzero(comp)[0]
check("A2 composite n <= N: sigma(n)-n-1 >= sqrt(n), equality exactly at prime squares",
      bool(np.all(Dsig[c] >= rt[c] - 1e-9)) and bool(np.array_equal(np.abs(Dsig[c] - rt[c]) < 1e-9, psq[c])),
      f"(#composites {len(c)}, #equality cases {int(np.sum(np.abs(Dsig[c]-rt[c])<1e-9))})")
check("A3 phi(n) <= n-1 for 2 <= n <= N, equality iff prime", bool(np.all(Dphi[r] >= 0)) and bool(np.array_equal(Dphi[r] == 0, isp[r])))
check("A4 composite n <= N: n-1-phi(n) >= sqrt(n) - 1, equality exactly at prime squares",
      bool(np.all(Dphi[c] >= rt[c] - 1 - 1e-9)) and bool(np.array_equal(np.abs(Dphi[c] - rt[c] + 1) < 1e-9, psq[c])))
bad = c[Dphi[c] < rt[c] - 1e-9]
control("A5 the variant 'n-1-phi(n) >= sqrt(n) for all composite n' (as phrased in the brief)", len(bad) == 0,
        f"counterexamples: {len(bad)}, first {bad[:5].tolist()} (all prime squares: {bool(np.all(psq[bad]))})")
control("A6 the variant 'sigma(n)-n-1 >= 2 sqrt(n) for all composite n'", bool(np.all(Dsig[c] >= 2 * rt[c])), "")
check("A7 tau(n) = 2 iff n prime (2 <= n <= N)", bool(np.array_equal(tau[r] == 2, isp[r])))
G = np.zeros(N + 1, dtype=np.int64)
G[:N - 1] = Dsig[:N - 1] + Dsig[2:N + 1]
twin = np.zeros(N + 1, dtype=bool)
twin[:N - 1] = isp[:N - 1] & isp[2:N + 1]
check("A8 for 3 <= n <= 10^6: G(n) = Dsig(n)+Dsig(n+2) = 0 iff (n, n+2) twin; else G(n) >= sqrt(n)",
      bool(np.array_equal(G[ns] == 0, twin[ns])) and bool(np.all(G[ns][~twin[ns]] >= rt[ns][~twin[ns]] - 1e-9)),
      f"(twins n <= 10^6: {int(twin[ns].sum())})")
print(f"A time {time.time()-T0:.1f}s")

print("\n== B  the sigma-sigma correlation and the size of the twin part (P5) ==")
cst = 5.0 / 6.0 * (1 + 1 / 8)  # (5/6) sigma_{-3}(2) = 15/16
for x in (10 ** 4, 10 ** 5, 10 ** 6):
    m = np.arange(1, x + 1)
    S = int(np.sum(sig[m] * sig[m + 2]))  # exact int64 (< 9e18 checked below)
    Sf = float(np.sum(sig[m].astype(float) * sig[m + 2].astype(float)))
    err = S - cst * x ** 3
    scale = x ** 2 * math.log(x) ** 2
    tw = m[twin[m]]
    Tw = float(np.sum(sig[tw].astype(float) * sig[tw + 2]))
    swap = float(np.sum((tw + 1) * np.sqrt(tw.astype(float) + 2)))  # [audit] (p+1)sqrt(p+2): n+2 made composite, n prime
    check(f"B1 x={x:.0e}: |sum sigma(n)sigma(n+2) - (15/16)x^3| <= x^2 log^2 x", abs(err) <= scale and abs(S - Sf) < 1e-9 * Sf,
          f"err/(x^2 log^2 x) = {err/scale:+.4f}; err/x^2 = {err/x**2:+.3f}")
    print(f"[Info] B2 x={x:.0e}: twin part/total = {Tw/S:.5f}; twin part/(x^2 log^2 x) = {Tw/scale:.2f}; "
          f"minimal change if every twin pair were replaced by a non-twin at the same n, sum (p+1)sqrt(p+2) [audit], /(x^2 log^2 x) = {swap/scale:.4f}")
    if x == 10 ** 6:
        check("B2 x=1e6: twin part of the sum exceeds the elementary error scale x^2 log^2 x by a factor > 5", Tw > 5 * scale, f"factor {Tw/scale:.1f}")
        check("B2' x=1e6: the minimal swap change sum (p+1)sqrt(p+2) (<< x^{5/2}/log^2 x; order x^{5/2}/log^2 x only under HL) is still BELOW x^2 log^2 x at this height (it overtakes only near x^{1/2} ~ log^4 x)",
              swap < scale, f"ratio {swap/scale:.4f}")
    control(f"B3 x={x:.0e}: same error bound with main constant 1 in place of 15/16", abs(S - x ** 3) <= scale, f"(S-x^3)/(x^2 log^2 x) = {(S-x**3)/scale:+.2f}")
    mm = m.astype(float)
    Sn = float(np.sum((sig[m] / mm) * (sig[m + 2] / (mm + 2))))
    errn = Sn - 2.5 * (1 + 1 / 8) * x
    check(f"B4 x={x:.0e}: normalised sum sigma(n)sigma(n+2)/(n(n+2)) = (45/16)x + O(log^2 x) (|err| <= log^2 x)",
          abs(errn) <= math.log(x) ** 2, f"err = {errn:+.3f}, log^2 x = {math.log(x)**2:.1f}")
print(f"B time {time.time()-T0:.1f}s")

print("\n== C  bounded-coefficient normalised detectors are not minorants (P3 mechanism) ==")
for K in (10, 30, 100, 300):
    MK = 1.0 - K * G[ns] / ns.astype(float)
    viol = ns[(MK > twin[ns].astype(float) + 1e-12)]
    first = int(viol[0]) if len(viol) else -1
    fac = lambda m: [int(p) for p in primes[:2000] if m % p == 0]
    check(f"C1 K={K}: [illustration, not in P3's class; audit] M_K(n) = 1 - K G(n)/n violates M_K <= T at some non-twin n <= 10^6", len(viol) > 0,
          f"#violations {len(viol)}; first n = {first}: primes dividing n: {fac(first)}, n+2: {fac(first + 2)}; K^2 = {K**2} [audit: was (2K)^2]")
# comparator: composite n with n, n+2 both free of primes <= D; normalised vector close to (1,1,1,1)
D = 97
P = [int(p) for p in primes[primes <= D]]
mask = np.ones(X + 1, dtype=bool)
for p in P:
    mask[np.arange(X + 1) % p == 0] = False
    mask[(np.arange(X + 1) + 2) % p == 0] = False
cand = np.nonzero(mask & ~twin[:X + 1] & (np.arange(X + 1) > D))[0]
nb = int(cand[0])
dev = max(sig[nb] / nb - 1, 1 - phi[nb] / nb, sig[nb + 2] / (nb + 2) - 1, 1 - phi[nb + 2] / (nb + 2))
check(f"C2 comparator exists: non-twin n with n, n+2 free of primes <= {D}; the FIRST such n has normalised vector within 3/D of (1,1,1,1) [audit]",
      dev <= 3 / D, f"n = {nb} = {[int(p) for p in primes[:400] if nb % p == 0]}..., n+2 factors {[int(p) for p in primes[:400] if (nb+2) % p == 0]}; max deviation {dev:.4f}; #such n <= 10^6: {len(cand)}")
control("C3 'normalised vectors of non-twins stay >= 3/D away from (1,1,1,1)' (it would rescue bounded-coefficient detectors)",
        dev >= 3 / D, f"deviation at n={nb}: {dev:.4f}")
print(f"C time {time.time()-T0:.1f}s")

print("\n== D  P4 mechanism: fibred node set, clusters, valid minorants ==")


def s_over(a):  # sigma(a)/a for small a
    return sum(d for d in range(1, a + 1) if a % d == 0) / a


def phi_over(a):
    return sum(1 for d in range(1, a + 1) if math.gcd(a, d) == 1) / a


def centers(k, ql, rs):
    js = list(range(2, k + 3))
    is_ = list(range(1, k + 2))
    left = [(s_over(2 ** j * q) - 1, 1 - phi_over(2 ** j * q), j, q) for j in js for q in ql]
    right = [(s_over(2 * 3 ** i * r_) - 1, 1 - phi_over(2 * 3 ** i * r_), i, r_) for i in is_ for r_ in rs]
    return left, right


from fractions import Fraction as Fr


def s_over_ex(a):
    return Fr(sum(d for d in range(1, a + 1) if a % d == 0), a)


def phi_over_ex(a):
    return Fr(sum(1 for d in range(1, a + 1) if math.gcd(a, d) == 1), a)


def centers_ex(k, ql, rs):
    left = [(s_over_ex(2 ** j * q) - 1, 1 - phi_over_ex(2 ** j * q)) for j in range(2, k + 3) for q in ql]
    right = [(s_over_ex(2 * 3 ** i * r_) - 1, 1 - phi_over_ex(2 * 3 ** i * r_)) for i in range(1, k + 2) for r_ in rs]
    return left, right


def exact_rank_and_lagrange(k, left, right):
    """Exact rational rank of the tensor Vandermonde (degree <= k in each of the 4 variables u1,v1,u2,v2) and,
    when it is square and invertible, sum |l_i(0)| for the Lagrange functions at u = 0 (the twin point up to O(1/n))."""
    mons = [(a, b, cc, dd) for a in range(k + 1) for b in range(k + 1) for cc in range(k + 1) for dd in range(k + 1)]
    pts = [(P_[0], P_[1], R_[0], R_[1]) for P_ in left for R_ in right]
    m, ncol = len(mons), len(pts)
    A = [[p[0] ** a * p[1] ** b * p[2] ** cc * p[3] ** dd for p in pts] + [Fr(1 if (a, b, cc, dd) == (0, 0, 0, 0) else 0)]
         for (a, b, cc, dd) in mons]  # V^T l = e_0
    row = 0
    for col in range(ncol):
        piv = next((r_ for r_ in range(row, m) if A[r_][col] != 0), None)
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        pv = A[row][col]
        A[row] = [v / pv for v in A[row]]
        for r_ in range(m):
            if r_ != row and A[r_][col] != 0:
                fct = A[r_][col]
                A[r_] = [v - fct * w for v, w in zip(A[r_], A[row])]
        row += 1
    lam = float(sum(abs(A[i][-1]) for i in range(row))) if row == m == ncol else float("nan")
    return row, m, lam


for k in (1, 2):
    ql = [5, 7, 11][:k + 1]
    rs = [13, 17, 19][:k + 1]
    rank, m, lam = exact_rank_and_lagrange(k, *centers_ex(k, ql, rs))
    check(f"D1 k={k}: fibred node set (n = 2^j q m, n+2 = 2*3^i r m') is unisolvent for degree <= k in each of (u1,v1,u2,v2) (exact rationals)",
          rank == m, f"rank {rank}/{m}; Lagrange constant at u = 0: sum|l| = {lam:.3e}")
    rank_d, m_d, _ = exact_rank_and_lagrange(k, *centers_ex(k, [5] * (k + 1), [13] * (k + 1)))
    control(f"D2 k={k}: degenerate node set (one q, one r: phi-coordinates constant) unisolvent", rank_d == m_d, f"rank {rank_d}/{m_d}")

# cluster counts in the block (x/2, x], k = 1, D0 = 23, eta = 0.1
k = 1
Dc = 23
eta = 0.1
primorial = 1
for p in primes[primes <= Dc]:
    primorial *= int(p)
blk = np.arange(X // 2 + 1, X + 1, dtype=np.int64)
left, right = centers(k, [5, 7], [13, 17])  # [audit] same q, r sets as D1
u1 = sig[blk] / blk - 1
v1 = 1 - phi[blk] / blk
u2 = sig[blk + 2] / (blk + 2) - 1
v2 = 1 - phi[blk + 2] / (blk + 2)
counts = []
for (cu1, cv1, j, q) in left:
    a = 2 ** j * q
    okL = (blk % a == 0) & (blk % (2 * a) != 0) & (blk % (a * q) != 0)
    mL = np.where(okL, blk // a, 1)
    okL &= np.gcd(mL, primorial) == 1
    for (cu2, cv2, i, r_) in right:
        b = 2 * 3 ** i * r_
        okR = ((blk + 2) % b == 0) & ((blk + 2) % (4) != 0) & ((blk + 2) % (b * 3) != 0) & ((blk + 2) % (b * r_) != 0)
        mR = np.where(okR, (blk + 2) // b, 1)
        okR &= np.gcd(mR, primorial) == 1
        pat = okL & okR
        near = pat & (np.abs(u1 - cu1) <= eta) & (np.abs(v1 - cv1) <= eta) & (np.abs(u2 - cu2) <= eta) & (np.abs(v2 - cv2) <= eta)
        counts.append((int(pat.sum()), int(near.sum())))
tb = int(twin[blk].sum())
check(f"D3 all {len(counts)} u-patterns (k=1, no t-subdivision; P4 uses (5k+1)(k+1)^4 = 96 clusters) [audit] D={Dc}, eta={eta}) in (x/2, x], x=10^6, are non-empty and >= 25% of each pattern lies within eta of its centre",
      all(nr > 0 and nr >= 0.25 * pt for pt, nr in counts),
      f"pattern sizes {[pt for pt, _ in counts]}; within eta {[nr for _, nr in counts]}; twins in block {tb}")
print("[Info] D3: P4 needs (min cluster size) > (Lagrange constant) x (twins in block); at x = 10^6 with k = 1 this fails by a wide margin,"
      " which is why P4 is asymptotic (X_0(k) large); the proof uses only that clusters have positive density and twins density 0.")

# explicit valid minorants in U_k; check validity M <= T on 3..10^6 and sign of the sum
Gf = G[ns].astype(float)
nf = ns.astype(float)
T = twin[ns].astype(float)
fams = {
    "1 - G/2": 1 - Gf / 2,
    "(1 - G/2)^3": (1 - Gf / 2) ** 3,
    "1 - G^2/4": 1 - Gf ** 2 / 4,
    "1 - G^2/n": 1 - Gf ** 2 / nf,
    "(1 - G/2)(1 + G^2)": (1 - Gf / 2) * (1 + Gf ** 2),
    "5 - tau(n) - tau(n+2) [tau-extended class]": (5 - tau[ns] - tau[ns + 2]).astype(float),
}
for name, M in fams.items():
    valid = bool(np.all(M <= T + 1e-9))
    pos = float(np.sum(M[M > 0]))
    neg = float(-np.sum(M[M < 0]))
    check(f"D4 M = {name}: valid minorant on [3, 10^6] and sum M < 0", valid and pos - neg < 0,
          f"positive mass {pos:.4g} (all on twins: {bool(np.all(T[M > 0] == 1))}), negative mass {neg:.4g}")
Mi = T.copy()
control("D5 non-polynomial feature 1_{G(n)=0} (= T): 'sum M <= 0'", float(np.sum(Mi)) <= 0, f"sum = {np.sum(Mi):.0f} = pi_2(10^6)")
print(f"\nTOTAL: {NP} PASS, {NF} FAIL, {time.time()-T0:.1f}s")
