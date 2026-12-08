#!/usr/bin/env python3
"""Card 2026-12-08 "decoupling (D+) with tau(n)tau(n+2)" (Session 90): numerical checks.

Run:  OMP_NUM_THREADS=3 python3 -I code/parity/decoupling_Dplus_check.py > code/parity/decoupling_Dplus_check.out
Deterministic. numpy + scipy (HiGHS LP, part D only). Memory about 2-3 GB (tau to 1e7; the 1e6 LP).

Notation as in notes/parity-attempts/2026-12-08-decoupling-D.md. X(n) = tau(n) tau(n+2).
h_q = 1_{q|n} - 1/q, h'_q = 1_{q|n+2} - 1/q.  Averages E_I over 1 <= n <= N (the card's I = {3..N} and the
removal of twins change these averages by O(rho log^2 N) = o(log N); irrelevant for the illustrations).
Parts
  L  exact local factors: E_p[(v(n)+1)(v(n+2)+1) w] by enumeration mod p^K against the closed forms of Lemma TT
  A  Lemma TT: E[X w] = H(w) L^2 + O_w(L), L = log N, for w in {1, 1_{q|n}, h_q, h_q h'_q'}, N = 1e5, 1e6, 1e7
  B  Lemma T2 (product test): E[tau w] = -(q-1)/(q^2 q'^2) L + O(1), E[tau(n+2) w] = -(q'-1)/(q^2 q'^2) L + O(1)
  C  Lemma QQ': max over the 96 W_1 monomials of |E[m h_q h'_q']| is O(1/(q^2 q'^2))
  D  probe of (D+): L1 minimisation of E|Z| subject to E_T Z = 1 over V_1+ (35 features), N = 1e4, 3e4
     (HiGHS interior point; larger N is too slow for a full LP with one variable per n)
  E  controls (must fail)
Labels: PASS/FAIL lines; [Control] PASS means the false claim failed as required; [Info] lines are not counted.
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


C0 = 9 / math.pi ** 2          # Ingham: sum_{n<=N} tau(n)tau(n+2) ~ (6/pi^2) sigma_{-1}(2) N log^2 N

# ---------------- L: local factors ----------------
def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def local_mean(p, K, cond):
    """average over n mod p^K of (v(n)+1)(v(n+2)+1)*cond(n) (v capped at K: truncation error <= K^2 p^-K)."""
    m = p ** K
    s = 0
    for n in range(m):
        a = vp(n, p) if n else K
        b = vp(n + 2, p) if (n + 2) % m else K
        s += (min(a, K) + 1) * (min(b, K) + 1) * cond(n)
    return Fraction(s, m)


for p, K in [(5, 7), (7, 6), (11, 5), (13, 5)]:
    tot = local_mean(p, K, lambda n: 1)
    divn = local_mean(p, K, lambda n, p=p: 1 if n % p == 0 else 0)
    err = K * K * Fraction(1, p ** K) * 4
    ok = abs(tot - Fraction(p + 1, p - 1)) <= err and abs(divn - Fraction(2 * p - 1, p * (p - 1))) <= err
    check(f"L1 local factors at p={p}: E_p[(v(n)+1)(v(n+2)+1)] = (p+1)/(p-1), with p|n: (2p-1)/(p(p-1))", ok,
          f"(enumeration mod {p}^{K}: {float(tot):.10f}, {float(divn):.10f})")
t2 = local_mean(2, 14, lambda n: 1)
check("L2 local factor at 2: E_2[(v(n)+1)(v(n+2)+1)] = 9/2, so C0 = 9/8 * prod_{p>2}(1-p^-2) = 9/pi^2",
      abs(t2 - Fraction(9, 2)) < Fraction(1, 200), f"(enumeration mod 2^14: {float(t2):.6f})")


def R(q):     # ratio for w = 1_{q|n} (and, by symmetry, 1_{q|n+2})
    return (2 * q - 1) / (q * (q + 1))


def H(w):
    """leading coefficient of E[X w]/L^2 for the weights used here (q != q' odd primes >= 5)."""
    kind = w[0]
    if kind == "one":
        return C0
    if kind == "div":
        return C0 * R(w[1])
    if kind == "h":
        q = w[1]
        return C0 * (R(q) - 1 / q)
    if kind == "hh":
        q, qq = w[1], w[2]
        return C0 * (R(q) - 1 / q) * (R(qq) - 1 / qq)
    raise ValueError


# ---------------- sieves ----------------
NMAX = 10_000_000
LL = NMAX + 3
tau = np.zeros(LL + 1, dtype=np.int32)
for d in range(1, LL + 1):
    tau[d::d] += 1
isp = np.ones(LL + 1, dtype=bool)
isp[:2] = False
for p in range(2, int(LL ** 0.5) + 1):
    if isp[p]:
        isp[p * p::p] = False
print(f"[Info] tau and primes to {LL} in {time.time() - T0:.1f}s")
check("S0 sieve sanity: tau(12)=6, tau(2^10)=11, pi(10^7)=664579",
      tau[12] == 6 and tau[1024] == 11 and int(isp[:NMAX + 1].sum()) == 664579)


def weight(w, n):
    kind = w[0]
    if kind == "one":
        return np.ones(len(n))
    if kind == "div":
        return (n % w[1] == 0).astype(float)
    if kind == "h":
        return (n % w[1] == 0) - 1 / w[1]
    if kind == "hh":
        return ((n % w[1] == 0) - 1 / w[1]) * (((n + 2) % w[2] == 0) - 1 / w[2])


WS = [("one",), ("div", 5), ("h", 5), ("h", 11), ("hh", 5, 7), ("hh", 7, 5), ("hh", 11, 13)]
NS = [10 ** 5, 10 ** 6, 10 ** 7]
print("\n== A: Lemma TT, E[tau(n)tau(n+2) w] against H(w) L^2 ==")
resA = {}
for w in WS:
    rows = []
    for N in NS:
        n = np.arange(1, N + 1)
        X = tau[n].astype(np.float64) * tau[n + 2]
        Lg = math.log(N)
        val = float(np.mean(X * weight(w, n)))
        rows.append((N, val, H(w) * Lg * Lg, (val - H(w) * Lg * Lg) / Lg))
    resA[w] = rows
    print(f"[Info] w={w}: " + "; ".join(f"N={N:.0e}: E={v:.5f}, H L^2={m:.5f}, (E-HL^2)/L={r:+.4f}"
                                        for N, v, m, r in rows))
# criterion fixed before the run: the relative error |E/(H L^2) - 1| decreases from 1e5 to 1e7 and is < 0.3 at 1e7
for w in WS:
    rel = [abs(v / m - 1) for _, v, m, _ in resA[w]]
    check(f"A1 Lemma TT w={w}: relative error decreases with N and < 0.3 at 1e7", rel[0] > rel[2] and rel[2] < 0.3,
          "rel. errors " + ", ".join(f"{x:.4f}" for x in rel))
# the secondary term (E - H L^2)/L should be roughly constant in N (O_w(L) error): spread across N < 1 * max(1, |mean|)
for w in WS:
    sec = [r for _, _, _, r in resA[w]]
    check(f"A2 Lemma TT w={w}: (E - H L^2)/L roughly constant (spread over N <= 0.5 + 0.2|mean|)",
          max(sec) - min(sec) <= 0.5 + 0.2 * abs(np.mean(sec)), "values " + ", ".join(f"{x:+.4f}" for x in sec))

print("\n== B: product test sees tau(n), tau(n+2) only at L/(q q'^2), L/(q^2 q') ==")
for (q, qq) in [(5, 7), (7, 5), (11, 13), (13, 29)]:
    w = ("hh", q, qq)
    out = []
    for N in NS:
        n = np.arange(1, N + 1)
        ww = weight(w, n)
        Lg = math.log(N)
        e1 = float(np.mean(tau[n] * ww))
        e2 = float(np.mean(tau[n + 2] * ww))
        m1 = -(q - 1) / (q * q * qq * qq) * Lg
        m2 = -(qq - 1) / (q * q * qq * qq) * Lg
        out.append((N, e1, m1, e2, m2))
    print(f"[Info] (q,q')=({q},{qq}): " + "; ".join(f"N={N:.0e}: E[tau w]={a:+.6f} (main {b:+.6f}), "
                                                  f"E[tau2 w]={c:+.6f} (main {d:+.6f})" for N, a, b, c, d in out))
    # O(1) remainder: |E - main| <= 2/(q q') at every N (cheap bound fixed in advance; the true O_q(1) is ~ log q/(q q'^2))
    check(f"B1 Lemma T2 (q,q')=({q},{qq}): |E[tau w]-main|, |E[tau2 w]-main| <= 2/(q q') at N=1e5,1e6,1e7",
          all(abs(a - b) <= 2 / (q * qq) and abs(c - d) <= 2 / (q * qq) for _, a, b, c, d in out))
    # and the X-part is much larger: E[X w] / max|E[tau w]| >= L*q'/4 at 1e7 (shows the scale separation)
    n = np.arange(1, NMAX + 1)
    ww = weight(w, n)
    eX = float(np.mean(tau[n].astype(np.float64) * tau[n + 2] * ww))
    check(f"B2 scale separation (q,q')=({q},{qq}) at N=1e7: E[X w] >= (L min(q,q')/4) max(|E[tau w]|, |E[tau2 w]|)",
          eX >= math.log(NMAX) * min(q, qq) / 4 * max(abs(out[-1][1]), abs(out[-1][3])),
          f"(E[X w]={eX:.5f}, |E[tau w]|={abs(out[-1][1]):.5f}, |E[tau2 w]|={abs(out[-1][3]):.5f})")

# ---------------- C: Lemma QQ' at N = 1e6 ----------------
print("\n== C: Lemma QQ' (the product test sees W_1 only at O(1/(q^2 q'^2))) ==")
N6 = 10 ** 6
L6 = N6 + 3
sig = np.zeros(L6 + 1, dtype=np.int64)
for d in range(1, L6 + 1):
    sig[d::d] += d
phi = np.arange(L6 + 1, dtype=np.int64)
for p in range(2, L6 + 1):
    if isp[p]:
        phi[p::p] -= phi[p::p] // p
n = np.arange(3, N6 + 1)
t = n / N6
f = [sig[n] / n, phi[n] / n, sig[n + 2] / (n + 2), phi[n + 2] / (n + 2)]
mons = []
for a in range(6):
    for mask in range(16):
        v = t ** a
        for i in range(4):
            if mask >> i & 1:
                v = v * f[i]
        mons.append(v)
check("C0 W_1 has 96 monomials", len(mons) == 96)
S = 2.5 * 1.2020569031595942  # S = zeta(2)^2 zeta(3)/zeta(4) = (5/2) zeta(3)
for (q, qq) in [(5, 7), (7, 11), (11, 13), (13, 29), (29, 53)]:
    ww = ((n % q == 0) - 1 / q) * (((n + 2) % qq == 0) - 1 / qq)
    mx = max(abs(float(np.mean(m * ww))) for m in mons)
    # proof bound: 4 * sum over tuples with q | DE and q' | DE of 2/(DE) <= 8 S^2 (1-F_q^-2)(1-F_q'^-2)-type
    # crude closed form used here: B = 8 * S^2 * (16/q^2) * (16/q'^2)
    B = 8 * S * S * (16 / q ** 2) * (16 / qq ** 2)
    print(f"[Info] (q,q')=({q},{qq}): max |E[m w]| = {mx:.3e}, q^2 q'^2 max = {mx * q * q * qq * qq:.3f}, bound {B:.3e}")
    check(f"C1 Lemma QQ' (q,q')=({q},{qq}): max over 96 monomials |E[m h_q h'_q']| <= B + 0.002",
          mx <= B + 0.002, f"({mx:.3e} vs {B:.3e})")

# ---------------- D: L1 probe of (D+) ----------------
print("\n== D: L1 minimisation of E|Z| / (2 rho |E_T Z|) over V_1+ ==")
try:
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix, hstack, identity, vstack
    have_scipy = True
except Exception as exc:  # pragma: no cover
    have_scipy = False
    print(f"[Info] scipy unavailable ({exc}); part D skipped")


def l1_ratio(N, with_X=True, with_tau=True):
    nn = np.arange(3, N + 1)
    tw = isp[nn] & isp[nn + 2]
    tt = nn / N
    ff = [sig[nn] / nn, phi[nn] / nn, sig[nn + 2] / (nn + 2), phi[nn + 2] / (nn + 2)]
    cols = []
    for a in range(2):
        for mask in range(16):
            v = tt ** a
            for i in range(4):
                if mask >> i & 1:
                    v = v * ff[i]
            cols.append(v)
    if with_tau:
        cols += [tau[nn].astype(float), tau[nn + 2].astype(float)]
    if with_X:
        cols.append(tau[nn].astype(float) * tau[nn + 2])
    F = np.array(cols).T
    Fn = F[~tw]
    Ft = F[tw]
    mu = Fn.mean(axis=0)
    sd = Fn.std(axis=0)
    sd[sd == 0] = 1
    G = (Fn - mu) / sd            # Z on non-twins, in scaled coefficients (constant feature drops out)
    Gt = (Ft - mu) / sd
    keep = Fn.std(axis=0) > 0
    G, Gt = G[:, keep], Gt[:, keep]
    m, k = G.shape
    rho = tw.sum() / len(nn)
    # variables: beta (k, free), s (m, >= 0); minimise mean(s) s.t. s >= +-G beta, mean_T(Gt beta) = 1
    Gs = csr_matrix(G)
    I = identity(m, format="csr")
    A_ub = vstack([hstack([Gs, -I]), hstack([-Gs, -I])]).tocsr()
    b_ub = np.zeros(2 * m)
    A_eq = csr_matrix(np.concatenate([Gt.mean(axis=0), np.zeros(m)])[None, :])
    c = np.concatenate([np.zeros(k), np.ones(m) / m])
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0],
                  bounds=[(None, None)] * k + [(0, None)] * m, method="highs-ipm")
    if res.status != 0:
        return None, rho
    return res.fun / (2 * rho), rho


ratios = {}
if have_scipy:
    for N in [10 ** 4, 3 * 10 ** 4]:
        t1 = time.time()
        r1, rho = l1_ratio(N, with_X=True)
        r0, _ = l1_ratio(N, with_X=False)
        ratios[N] = (r0, r1)
        print(f"[Info] N={N:.0e}: rho={rho:.5f}; min E|Z|/(2 rho |E_T Z|): V_1 (34 feat.) {r0:.4f}, "
              f"V_1+ (35 feat., + tau tau2) {r1:.4f}  ({time.time() - t1:.0f}s)")
    check("D1 L1 probe: min ratio for V_1+ > 1 at N = 1e4, 3e4 (illustration; asymptotics invisible here)",
          all(ratios[N][1] is not None and ratios[N][1] > 1 for N in ratios))
    check("D2 L1 probe: min ratio for V_1+ increases from N = 1e4 to 3e4", ratios[10 ** 4][1] < ratios[3 * 10 ** 4][1])
    check("D3 L1 probe: adding tau tau2 cannot raise the minimum (sanity: V_1+ ratio <= V_1 ratio + 1e-6)",
          all(ratios[N][1] <= ratios[N][0] + 1e-6 for N in ratios))

# ---------------- E: controls ----------------
print("\n== E: controls ==")
n = np.arange(1, NMAX + 1)
X = tau[n].astype(np.float64) * tau[n + 2]
Lg = math.log(NMAX)
ww = weight(("hh", 5, 7), n)
control("E1 'the product test sees X only at L^2/(q^2 q'^2)' (|E[X w]| <= 2 C0 L^2/(q^2 q'^2), q,q'=5,7)",
        abs(float(np.mean(X * ww))) <= 2 * C0 * Lg * Lg / (25 * 49), f"(E[X w]={float(np.mean(X * ww)):.4f})")
control("E2 'C0 = 6/pi^2' (the twin-shift constant sigma_{-1}(2) = 3/2 omitted): |E[X]/L^2 - 6/pi^2| < 0.05 at 1e7",
        abs(float(np.mean(X)) / Lg ** 2 - 6 / math.pi ** 2) < 0.05,
        f"(E[X]/L^2={float(np.mean(X)) / Lg ** 2:.4f}, 9/pi^2={C0:.4f})")
print(f"\n{NP} PASS, {NF} FAIL  ({time.time() - T0:.0f}s)")
