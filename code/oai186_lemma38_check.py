#!/usr/bin/env python3
"""Rung 186: checks for [8] Lemma 3.8 (bounded profiles and exact faces, printed p. 20) and for the parts of
Lemmas 3.2-3.3, Props 3.5, 3.7, 3.10, 3.11 that it feeds.  [8] = OpenAI, "Improved short gaps between primes",
30 Aug 2026, short_gaps.pdf, SHA-256 456f05e0...0b930.  Report: notes/oai186-lemma38-check.md.

Written from the PDF (pdftotext -layout; pp. 14-20 and 23 also rendered as images).  Exact arithmetic
(fractions.Fraction) wherever the statement is a finite identity; mpmath / float quadrature only for the
one-dimensional integrals of [C], [D], [H] (tolerances stated per check).  [E] is an ILLUSTRATIVE arithmetic sum
at finite R: it prints numbers and makes only one weak monotonicity check; it proves nothing.
Sections:
  [A] normalisations (3.1), (3.9)/(3.12) ratio rho*, Prop 3.10's (x/W) B_R^{-d}/B_x = P_x
  [B] Lemmas 3.2-3.3 on an exact toy model: inversion (3.4), hereditary supports, face identity
      lambda^(k)_d(y)|_{d_i=1} = lambda^(k-1)(y^(i)), (3.8) A^0_{i,y}(n) = B_{y^(i),i}(n), and the exact-face
      pairing expansion (two erased roots coprime to the retained root but not to each other)
  [C] the measure (3.15): mass e^gamma zeta, Laplace identity (3.16), piece masses, (3.24) on totals
  [D] (3.21) input: int_0^S rho_D(t/zeta) dt <= S at the paper's S and zeta; marginal continuity toy
  [E] illustrative finite-R harmonic sums for a discontinuous one-coordinate profile (no pass/fail claim
      except that the error shrinks from R = 10^2 to R = 10^4)
  [F] Prop 3.5 local moments E_{p,i} U, E U^2, E U_j U_l (exact) and the O_k(p^-2) error
  [G] Prop 3.10 kernel K_p(S,T), D_p(S,T): exact identification and the two stated sums
  [H] Prop 3.11: (3.30) radii, (3.32) bounds, (3.33) pair density, L_21 bound, (3.35) exact bin sum < 17/50,
      comparison with the exact bin constant and the integral (3.34)
  [I] [14] (1.5) cap masks: caps nonincreasing along the radial index (so the domains are divisor-closed),
      H0 c H1 c Hf, randomised deletion test; and 68225 h < xi0/rho
  [N] negative controls (must fail)
usage: python3.13 -I code/oai186_lemma38_check.py > code/oai186_lemma38_check.out
Audit (Session 68): (3.16) piece comparison moved to mpmath; [I] randomised deletion redrawn so caps bind."""
import sys, time, random, math
from fractions import Fraction as F
from itertools import product
import mpmath as mp

T0_ = time.time()
NCHECK, FAILS = [0], []


def check(name, cond, detail=""):
    NCHECK[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (f"   [{detail}]" if detail else ""))
    if not cond:
        FAILS.append(name)


NNEG = [0]


def neg(name, cond_that_must_be_false, detail=""):
    NNEG[0] += 1
    check("NEG " + name + " -> fails as required", not cond_that_must_be_false, detail)


random.seed(20261130)
mp.mp.dps = 30

# ---------------------------------------------------------------- [A]
print("[A] normalisations (3.1), Prop 3.4/3.5 ratio, Prop 3.10")
for trial in range(20):
    W = F(random.randint(2, 10**6)); phiW = F(random.randint(1, int(W)))
    logx = F(random.randint(10, 10**5), random.randint(1, 50)); x = F(random.randint(10**3, 10**9))
    rs = F(random.randint(1, 999), 1000); k = random.randint(2, 50)
    Bx = phiW / W * logx; BR = rs * Bx
    Cx = x / W * Bx**-k; CCx = x / W * BR**-k; Px = x / (phiW * logx) * BR**-(k - 1)
    ok = (CCx == rs**-k * Cx) and (Px == rs**-(k - 1) * Cx) and (Px == rs * CCx)
    ok2 = (x / W * BR**-(k - 1) / Bx == Px)  # Prop 3.10 last line, d = k-1
    if not (ok and ok2):
        break
check("(3.1): calC_x = rho*^-k C_x, P_x = rho*^-(k-1) C_x = rho* calC_x (20 random exact samples)", ok)
check("Prop 3.10: (x/W) B_R^-d / B_x = P_x with d = k-1 (20 samples)", ok2)
check("outer/inner normalisation: calC_x / P_x = 1/rho* exactly (so M_x(A^2) = I/rho* in units of P_x)",
      CCx / Px == 1 / rs)

# ---------------------------------------------------------------- [B]
print("[B] Lemmas 3.2-3.3 on an exact toy model (k = 3, primes {5,7,11,13}, W = 6)")
PR = [5, 7, 11, 13]
kk = 3
BRt = F(7, 3)  # arbitrary positive rational standing for B_R


def phi_sqfree(n):
    r = 1
    for p in PR:
        if n % p == 0:
            r *= p - 1
    return r


def mu(n):
    return (-1) ** sum(1 for p in PR if n % p == 0)


# all coprime tuples r in R_k: assign each prime to one coordinate or none
def tuples(kdim):
    out = []
    for assign in product(range(kdim + 1), repeat=len(PR)):
        r = [1] * kdim
        for p, a in zip(PR, assign):
            if a < kdim:
                r[a] *= p
        out.append(tuple(r))
    return out


TK = tuples(kk)
TK1 = tuples(kk - 1)


def divides_all(d, r):
    return all(rj % dj == 0 for dj, rj in zip(d, r))


def lam(y, kdim, T):
    """(3.2): lambda_d = B_R^-m prod mu(d_j) d_j sum_{r: d_j|r_j} y_r / prod phi(r_j)"""
    out = {}
    for d in T:
        s = F(0)
        for r in T:
            if divides_all(d, r) and y.get(r, 0):
                s += F(y[r], math.prod(phi_sqfree(rj) for rj in r))
        pre = BRt ** -kdim * math.prod(mu(dj) * dj for dj in d)
        out[d] = pre * s
    return out


def hereditary_closure(gen):
    S = set()
    for r in gen:
        for d in TK:
            if divides_all(d, r):
                S.add(d)
    return S


ok_inv = ok_sup = ok_face = ok_A = ok_pair = True
for trial in range(6):
    gens = random.sample(TK, 4)
    Ssupp = hereditary_closure(gens)
    y = {r: random.randint(-9, 9) for r in Ssupp}
    L = lam(y, kk, TK)
    # (3.4) inversion
    for r in TK:
        s = F(0)
        for d in TK:
            if divides_all(r, d):
                s += L[d] / math.prod(d)
        yr = BRt**kk * math.prod(mu(rj) * phi_sqfree(rj) for rj in r) * s
        if yr != y.get(r, 0):
            ok_inv = False
    # support heredity
    if any(L[d] != 0 and d not in Ssupp for d in TK):
        ok_sup = False
    for i in range(kk):
        # (3.7): y^(i)_{r_i^} = B_R^-1 sum_a y_{..a..}/phi(a), zero extension enforces coprimality
        yi = {}
        for rh in TK1:
            s = F(0)
            for r in TK:
                if tuple(r[j] for j in range(kk) if j != i) == rh and y.get(r, 0):
                    s += F(y[r], phi_sqfree(r[i]))
            yi[rh] = s / BRt
        Li = lam(yi, kk - 1, TK1)
        for d in TK:
            if d[i] == 1 and Li[tuple(d[j] for j in range(kk) if j != i)] != L[d]:
                ok_face = False
        # (3.8) on actual integers n, toy tuple h = (0, 2, 6)
        hh = (0, 2, 6)
        for n in random.sample(range(1, 5 * 7 * 11 * 13 * 3), 60):
            A0 = sum(L[d] for d in TK if d[i] == 1 and all((n + hh[j]) % d[j] == 0 for j in range(kk)))
            Bv = sum(Li[e] for e in TK1 if all((n + [hh[j] for j in range(kk) if j != i][t]) % e[t] == 0
                                                for t in range(kk - 1)))
            if A0 != Bv:
                ok_A = False
            if all((n + hh[i]) % p for p in PR):  # n + h_i has no prime factor in the toy cap
                Afull = sum(L[d] for d in TK if all((n + hh[j]) % d[j] == 0 for j in range(kk)))
                if Afull != Bv:
                    ok_A = False
        # exact-face square: ||y^(i)||^2 = B_R^-(k+1) sum over (r_i^, a, a') with a, a' each coprime to
        # r_i^ but NOT required coprime to each other
        lhs = sum(yi[rh] ** 2 / math.prod(phi_sqfree(t) for t in rh) for rh in TK1) / BRt ** (kk - 1)
        rhs = F(0)
        for r in TK:
            for r2 in TK:
                rh = tuple(r[j] for j in range(kk) if j != i)
                if rh != tuple(r2[j] for j in range(kk) if j != i):
                    continue
                if y.get(r, 0) and y.get(r2, 0):
                    rhs += F(y[r] * y[r2], math.prod(phi_sqfree(t) for t in rh) * phi_sqfree(r[i]) * phi_sqfree(r2[i]))
        rhs /= BRt ** (kk + 1)
        if lhs != rhs:
            ok_pair = False
check("(3.4) inversion recovers y exactly (6 random hereditary supports)", ok_inv)
check("Lemma 3.2: hereditary support of y => lambda(y) supported in it", ok_sup)
check("Lemma 3.3 proof: lambda^(k)_d(y) with d_i = 1 equals lambda^(k-1)_{d_i^}(y^(i)) (all i)", ok_face)
check("(3.8): A^0_{i,y}(n) = B_{y^(i),i}(n), and A_y(n) = B_{y^(i),i}(n) when n+h_i has no capped prime", ok_A)
check("exact-face square expands with two erased roots coprime to the retained root, not to each other", ok_pair)

# ---------------------------------------------------------------- [C]
print("[C] the measure (3.15)-(3.16), (3.24)")
M = 4000  # grid points per unit; Simpson panels never straddle an integer (M even)
V = 30
hgrid = 1.0 / M
NG = V * M
rho_g = [0.0] * (NG + 1)
for n in range(0, 2 * M + 1):
    u = n * hgrid
    rho_g[n] = 1.0 if n <= M else 1.0 - math.log(u)
# rho(u) = rho(u-h) - int_{u-h}^{u} rho(t-1)/t dt; the integrand f_m = rho(u_m - 1)/u_m is known on earlier grid
# points, so a 4-point (cubic) rule is explicit.  At the start u = 2 (kink of f) use a one-sided stencil.
f = lambda m: rho_g[m - M] / (m * hgrid)
for n in range(2 * M, NG):
    if n == 2 * M:
        q = (9 * f(n) + 19 * f(n + 1) - 5 * f(n + 2) + f(n + 3)) / 24
    else:
        q = (-f(n - 1) + 13 * f(n) + 13 * f(n + 1) - f(n + 2)) / 24
    rho_g[n + 1] = rho_g[n] - hgrid * q


def rho_D(u):
    if u <= 1:
        return 1.0
    if u >= V:
        return 0.0
    n = int(u * M)
    w = u * M - n
    return rho_g[n] * (1 - w) + rho_g[n + 1] * w


def simpson_grid(g, a_idx, b_idx):
    s = g(a_idx) + g(b_idx)
    for m in range(a_idx + 1, b_idx):
        s += (4 if (m - a_idx) % 2 else 2) * g(m)
    return s * hgrid / 3


eg = math.exp(float(mp.euler))
I_rho = simpson_grid(lambda m: rho_g[m], 0, NG)
check("int_0^inf rho_D = e^gamma (so nu has mass e^gamma u0 * zeta/u0 = e^gamma zeta)",
      abs(I_rho - eg) < 1e-9, f"{I_rho:.13f} vs {eg:.13f}")
check("rho_D(2) = 1 - log 2 and rho_D(3) closed form", abs(rho_g[2 * M] - (1 - math.log(2))) < 1e-14 and
      abs(rho_g[3 * M] - float(1 - mp.log(3) + mp.quad(lambda t: mp.log(t - 1) / t, [2, 3]))) < 1e-10,
      f"rho(3) = {rho_g[3 * M]:.12f}")
xi0, rs = F(19037, 100000), F(2624989, 10**7)
zeta = xi0 / rs
zf = float(zeta)
u0 = 0.2
lap_ok = True
worst = 0
for s in [0.25, 1.0, 3.0, 7.0]:
    lhs = zf * simpson_grid(lambda m: math.exp(-s * zf * m * hgrid) * rho_g[m], 0, NG)
    # audit (Session 68): the piece factorisation is compared in 30-digit mpmath; the earlier float comparison
    # with tolerance 1e-20 passed only by float-rounding luck (it fails for an immaterial change of rho*)
    rhs_mp = mp.mpf(eg) * mp.mpf(zf) * mp.exp(mp.quad(lambda u: (mp.exp(-s * u) - 1) / u, [0, zf]))
    piece_mp = mp.mpf(eg) * u0 * mp.exp(mp.quad(lambda u: (mp.exp(-s * u) - 1) / u, [0, u0])) * \
        mp.exp(mp.quad(lambda u: mp.exp(-s * u) / u, [u0, zf]))
    rhs, piece = float(rhs_mp), float(piece_mp)
    worst = max(worst, abs(lhs - rhs))
    lap_ok = lap_ok and abs(lhs - rhs) < 1e-9 and abs(piece_mp - rhs_mp) < mp.mpf(10) ** -20
check("(3.16): Laplace transform of rho_D(t/zeta)dt = e^g zeta exp(int_0^zeta (e^-su - 1)du/u) = "
      "small-cofactor x fragment factor (zeta = xi0/rho*, u0 = 0.2, s in {1/4,1,3,7})", lap_ok, f"max err {worst:.2e}")
Lz = math.log(zf / u0)
mass_pieces = sum(eg * u0 * Lz**m / math.factorial(m) for m in range(60))
check("piece masses e^g u0 (log(zeta/u0))^m / m! sum to e^g zeta", abs(mass_pieces - eg * zf) < 1e-13)
# (3.24) on totals: nu_zeta restricted to {max <= z} has total transform e^g z exp(int_0^z ...)
z = 0.4
ok324 = True
for s in [0.5, 2.0]:
    lhs = float(eg * zeta * mp.exp(mp.quad(lambda u: (mp.exp(-s * u) - 1) / u, [0, z])) * (z / zeta))
    rhs = z * simpson_grid(lambda m: math.exp(-s * z * m * hgrid) * rho_g[m], 0, NG)
    ok324 = ok324 and abs(lhs - rhs) < 1e-9
check("(3.24): nu_zeta{max X <= z} has total-size law rho_D(t/z)dt (no extra z/zeta factor), z = 0.4", ok324)

# ---------------------------------------------------------------- [D]
print("[D] (3.21) input and marginal continuity")
S = F(2742997, 2624989)
b = S / zeta
mass_S = zf * (1 + 2 * (float(b) - 1) - float(b) * math.log(float(b)))  # 1 < b < 2
mass_S_grid = zf * float(mp.quad(lambda v: rho_D(float(v)), [0, 1, float(b)]))
check("int_0^S rho_D(t/zeta) dt <= S at S = 2742997/2624989, zeta = xi0/rho* (Cauchy-Schwarz constant in (3.21))",
      mass_S <= float(S) and abs(mass_S - mass_S_grid) < 1e-6,
      f"{mass_S:.10f} <= {float(S):.10f}; S/zeta = {float(b):.6f}")
print(f"   info: e^gamma zeta = {eg * zf:.10f} (sup bound factor for the exact marginal, Prop 3.7 proof)")
# marginal of F(t1,t2) = 1{t1 + t2 <= c} under nu (totals): F_1(t2) = int_0^{c-t2} rho_D(t/zeta)dt is continuous
c = 0.9
Fm = lambda t2: float(mp.quad(lambda t: rho_D(float(t) / zf), [0, zf, c - t2])) if c - t2 > zf else \
    float(mp.quad(lambda t: rho_D(float(t) / zf), [0, c - t2]))
jump = max(abs(Fm(t + 1e-7) - Fm(t - 1e-7)) for t in (0.05, 0.3))
check("marginal of an indicator with a null (hyperplane) discontinuity is continuous (toy, jump at 1e-7 scale)",
      jump < 1e-6, f"jump {jump:.2e}")

# ---------------------------------------------------------------- [E]
print("[E] ILLUSTRATIVE finite-R harmonic sums (one coordinate, W = 6), discontinuous test 1{log_R r <= c}")
NMAX = 10**6
spf = list(range(NMAX + 1))
for p in range(2, int(NMAX**0.5) + 1):
    if spf[p] == p:
        for m in range(p * p, NMAX + 1, p):
            if spf[m] == m:
                spf[m] = p
sq, phi_, Pp = [False] * (NMAX + 1), [0] * (NMAX + 1), [1] * (NMAX + 1)
sq[1], phi_[1] = True, 1
for n in range(2, NMAX + 1):
    p = spf[n]; m = n // p
    sq[n] = sq[m] and (m % p != 0)
    if sq[n]:
        phi_[n] = phi_[m] * (p - 1)
        Pp[n] = max(Pp[m], p)
cE, zE = 1.5, 0.7
limit = zE * simpson_grid(lambda m: rho_g[m], 0, int(cE / zE * M) // 2 * 2) + \
    zE * (cE / zE - (int(cE / zE * M) // 2 * 2) * hgrid) * rho_D(cE / zE)
errs = []
for R in [10**2, 10**3, 10**4]:
    BR = (1 / 3) * math.log(R)
    top = int(R**cE)
    cap = R**zE
    tot = math.fsum(1 / phi_[r] for r in range(1, top + 1) if sq[r] and r % 2 and r % 3 and Pp[r] <= cap)
    errs.append(tot / BR - limit)
    print(f"   R = {R:>6}: (1/B_R) sum = {tot / BR:.6f}; limit int_0^c rho_D(t/z)dt = {limit:.6f}; "
          f"difference {tot / BR - limit:+.4f}  (O(1/log R) expected)")
check("illustrative only: |error| at R = 10^4 smaller than at R = 10^2", abs(errs[2]) < abs(errs[0]),
      "convergence is O(1/log R); this proves nothing")

# ---------------------------------------------------------------- [F]
print("[F] Prop 3.5 local moments (exact)")
okF = True
maxerr = F(0)
for p in [41, 43, 47, 53, 101, 211, 997]:
    a = p - 1
    cls = random.sample(range(p), 40)  # classes -h_1..-h_40 mod p (distinct)
    ci, others = cls[0], cls[1:]
    res = [r for r in range(p) if r != ci]

    def U(j, r):
        return F(1 - (p if r == others[j] else 0), p - 1)

    E1 = sum(U(0, r) for r in res) / (p - 1)
    E2 = sum(U(0, r) ** 2 for r in res) / (p - 1)
    E11 = sum(U(0, r) * U(1, r) for r in res) / (p - 1)
    okF = okF and E1 == -F(1, a**2) and E2 == F(1, a) + F(1, a**2) - F(1, a**3) and E11 == -F(1, a**2) - F(2, a**3)
    d = 39
    err = 2 * d * F(1, a**2) + d * abs(E2 - F(1, a)) + d * (d - 1) * abs(E11)
    maxerr = max(maxerr, err * p**2)
check("E_{p,i} U = -a^-2, E U^2 = a^-1 + a^-2 - a^-3, E U_j U_l = -a^-2 - 2a^-3 (avg over a != -h_i; 7 primes)", okF)
check("sum of absolute moment errors at one prime is O_k(p^-2): p^2 * err bounded (k = 40)",
      maxerr < 4 * 39**2, f"max p^2*err = {float(maxerr):.1f}")

# ---------------------------------------------------------------- [G]
print("[G] Prop 3.10 kernel (exact)")


def states(d):
    st = [frozenset(), frozenset(['i'])]
    for j in range(d):
        st += [frozenset([j]), frozenset(['i', j])]
    return st


okG = okD = True
maxKD = 0.0
for (p, d) in [(11, 3), (13, 5), (101, 5), (101, 39), (211, 5), (1009, 5)]:
    a = p - 1
    cls = random.sample(range(p), d + 1)
    cmap = {'i': cls[0]}
    for j in range(d):
        cmap[j] = cls[j + 1]
    st = states(d)
    sumKD = F(0); sumD = F(0)
    for S_ in st:
        for T_ in st:
            # independent averaging over all residues n mod p of prod_{l in S} U_l prod_{l in T} U_l
            ex = F(0)
            for n in range(p):
                v = F(1)
                for l in list(S_) + list(T_):
                    v *= F(1 - (p if n == cmap[l] else 0), a)
                ex += v
            ex /= p
            K = F(1 - len(S_ | T_) + a * len(S_ & T_), a ** (len(S_) + len(T_)))
            Dv = F(1, a ** len(S_)) if S_ == T_ else F(0)
            if ex != K:
                okG = False
            sumKD += abs(K - Dv); sumD += abs(Dv)
    if sumD != (1 + F(d, a)) * (1 + F(1, a)):
        okD = False
    maxKD = max(maxKD, float(sumKD) * p * p / (d + 1) ** 2)
check("K_p(S,T) = (1 - |S u T| + a_p |S n T|)/a_p^(|S|+|T|) is the exact mean of prod U (all residues)", okG)
check("sum |D_p| = (1 + d/a_p)(1 + 1/a_p)", okD)
check("sum |K_p - D_p| = O_k(p^-2): p^2 sum/(d+1)^2 bounded", maxKD < 10, f"max {maxKD:.3f}")

# ---------------------------------------------------------------- [H]
print("[H] Prop 3.11 numbers")
astar, xis = F(40481, 100000), F(9519, 50000)
rc, Kex = F(11, 40), F(17, 50)
T1 = F(2510000, 2624989)
check("(4.2)/(3.30): rho* S = 2742997/10^7 < 11/40 and rho* T1 = 251/1000 < 11/40; 2 rho* S < 1",
      rs * S == F(2742997, 10**7) and rs * S < rc and rs * T1 == F(251, 1000) and rs * T1 < rc and 2 * rs * S < 1)
check("zeta = xi0/rho*: R^zeta = x^xi0, so the cap (3.27) coincides with the ambient cap of R_m; rho* zeta < xi*",
      rs * zeta == xi0 and xi0 < xis)
hex_ = (astar - 2 * xis) / 1024
sj = [2 * xis + j * hex_ for j in range(1025)]
zj = [(1 - 2 * rc - sj[j]) / 2 - F(1, 10000) for j in range(1, 1025)]
check("(3.32): 4499/200000 <= z_j < 863/25000 < xi0 < xi*", min(zj) == F(4499, 200000) and max(zj) < F(863, 25000)
      and F(863, 25000) < xi0 < xis, f"min {min(zj)}, max {float(max(zj)):.8f}")
check("(3.32): s_j + 2 r_c + 2 z_j = 1 - 1/5000 for all j", all(sj[j] + 2 * rc + 2 * zj[j - 1] == 1 - F(1, 5000)
                                                               for j in range(1, 1025)))
cex = 1 - 2 * rc - F(2, 10000)
check("c_ex - s_j = 2 z_j (so z_j^-1 = 2/(c_ex - s_j) as used in (3.35))",
      all(cex - sj[j] == 2 * zj[j - 1] for j in range(1, 1025)))
# (3.33): int_{xi*}^{s/2} du/(u(s-u)) = (1/s) log((s-xi*)/xi*)
ok33 = True
for s in [F(39, 100), F(4, 10), astar]:
    sf = mp.mpf(s.numerator) / s.denominator
    xf = mp.mpf(xis.numerator) / xis.denominator
    lhs = mp.quad(lambda u: 1 / (u * (sf - u)), [xf, sf / 2])
    ok33 = ok33 and abs(lhs - mp.log((sf - xf) / xf) / sf) < mp.mpf(10) ** -25
check("(3.33): unordered pair density (1/s) log((s - xi*)/xi*) from du dv/(uv), xi* <= u < s/2", ok33)
xf, af = float(xis), float(astar)
tmax = (af - 2 * xf) / xf
check("(3.33) density increasing on [2xi*, a*]: s/(s-xi*) >= a*/(a*-xi*) > log(1 + t_max)",
      af / (af - xf) > math.log(1 + tmax) and tmax < 1, f"t_max = {tmax:.5f}")


def L21(t):
    return sum(F((-1) ** (m + 1)) * t**m / m for m in range(1, 22))


tj = [(sj[j] - 2 * xis) / xis for j in range(1, 1025)]
mp.mp.dps = 150
mpq = lambda q: mp.mpf(q.numerator) / q.denominator
okL = all(mpq(L21(t)) > mp.log1p(mpq(t)) for t in tj[::16] + [tj[-1]])
mp.mp.dps = 30
check("L_21(t) > log(1+t) at every 16th t_j and t_1024 (150-digit mpmath; alternating series, 0 < t < 1)", okL)
tot = 0
for j in range(1, 1025):
    term = F(24) * hex_ * L21(tj[j - 1]) / (5 * sj[j] * (cex - sj[j]))
    v = term * 10**25
    tot += -((-v.numerator) // v.denominator)  # ceil
val335 = F(tot, 10**25)
check("(3.35): (1/10^25) sum ceil(10^25 * 24 h L21(t_j)/(5 s_j (c_ex - s_j))) = "
      "840334010068226419110401/2500000000000000000000000", val335 == F(840334010068226419110401,
                                                                       2500000000000000000000000),
      f"{val335} = {float(val335):.15f}")
check("(3.35) < K_ex = 17/50", val335 < Kex)
# exact bin constant (12/5) sum z_j^-1 mu2((s_{j-1}, s_j]) (mpmath) and the integral (3.34)
dens = lambda s: mp.log((s - mp.mpf(xf)) / mp.mpf(xf)) / s
binc = mp.mpf(0)
for j in range(1, 1025):
    a_, b_ = mp.mpf(float(sj[j - 1])), mp.mpf(float(sj[j]))
    binc += mp.mpf(12) / 5 / mp.mpf(float(zj[j - 1])) * mp.quad(dens, [a_, b_])
integ = mp.mpf(24) / 5 * mp.quad(lambda s: dens(s) / (float(cex) - s), [2 * mp.mpf(xf), mp.mpf(af)])
check("true bin constant <= (3.35) value (right-endpoint bound is an upper bound)", binc <= float(val335),
      f"bin const {float(binc):.12f}, (3.34) integral {float(integ):.12f}, (3.35) {float(val335):.12f}")
check("(3.34) integral <= true bin constant (bins use z at right endpoints, 1/z increasing)", integ <= binc)

# ---------------------------------------------------------------- [I]
print("[I] [14] (1.5) cap masks: divisor-closure")
N14 = 98304
h14 = S / N14
masks = {
    'outer': [(0, 89196, 68225), (89197, 95598, 49152), (95599, 98263, 46580)],
    'base': [(0, 84930, 68225), (84931, 87194, 44781), (87195, 89524, 35265)],
    'enl': [(0, 85161, 68225), (85162, 87249, 44976), (87250, 89914, 35419)],
    'full': [(0, 98263, 68225)],
}


def cap_of(mask, j):
    for lo, hi, c in mask:
        if lo <= j <= hi:
            return c
    return -1  # outside the domain


okmono = all(all(m[t][2] >= m[t + 1][2] and m[t][1] + 1 == m[t + 1][0] for t in range(len(m) - 1))
             and m[0][0] == 0 for m in masks.values())
check("caps nonincreasing in the radial index and j-ranges contiguous from 0 (=> domains divisor-closed)", okmono)
okinc = all(cap_of(masks['base'], j) <= cap_of(masks['enl'], j) <= cap_of(masks['full'], j)
            for j in range(0, 98264, 7)) and all(cap_of(masks['base'], j) <= cap_of(masks['enl'], j) <=
                                                  cap_of(masks['full'], j) for lo, hi, c in sum(masks.values(), [])
                                                  for j in (lo, hi, lo - 1, hi + 1) if 0 <= j <= 98263)
check("H0 c H1 c Hf pointwise in (radial index, cap) (every 7th j and all range endpoints)", okinc)
check("[8] p. 24: 68225 h < xi0/rho (fragment caps below the companion's ambient cap)",
      68225 * h14 < xi0 / F(262499, 10**6), f"margin {float(xi0 / F(262499, 10**6) - 68225 * h14):.3e}")


def member(mask, cfg, d):
    # cfg: list of d coordinates, each a list of fragment sizes in units of h (ints); the seed is fragment 0
    j = sum(sum(c) for c in cfg)  # index sum of coordinate cells (totals are integers in these units)
    cap = cap_of(mask, j)
    mx = max((max(c[1:]) if len(c) > 1 else 0) for c in cfg)
    return cap >= 0 and mx <= cap


okdel = True
# audit (Session 68): the original draw (fragments <= 30000 < every cap, seeds <= 900) never made a cap bind and
# kept only ~5% members; the draw below reaches every shell and lets fragments exceed the smaller caps.
nmem = nbig = nshell = 0
for trial in range(1500):
    for name, d in [('outer', 40), ('base', 39)]:
        cfg = [[random.randint(0, 2400)] + [random.randint(1, 70000) for _ in range(1 if random.random() < 0.03 else 0)]
               for _ in range(d)]
        if not member(masks[name], cfg, d):
            continue
        nmem += 1
        mx = max((max(c[1:]) if len(c) > 1 else 0) for c in cfg)
        nbig += mx > min(c_ for _, _, c_ in masks[name])
        withf = [t for t in range(d) if len(cfg[t]) > 1]
        ci = random.choice(withf) if withf and random.random() < 0.5 else random.randrange(d)
        cfg2 = [list(c) for c in cfg]
        if len(cfg2[ci]) > 1 and random.random() < 0.5:
            cfg2[ci].pop()
        else:
            cfg2[ci][0] = random.randint(0, cfg2[ci][0])
        if cap_of(masks[name], sum(sum(c) for c in cfg2)) != cap_of(masks[name], sum(sum(c) for c in cfg)):
            nshell += 1
        if not member(masks[name], cfg2, d):
            okdel = False
check("randomised: deleting a fragment or shrinking a seed keeps a member inside H_O / H_0", okdel,
      f"{nmem} members, {nbig} with a fragment above the smallest cap, {nshell} deletions changing shell")
check("randomised deletion test is not vacuous (members with binding-size fragments and shell changes occur)",
      nmem >= 100 and nbig >= 5 and nshell >= 5)

# ---------------------------------------------------------------- [N]
print("[N] negative controls")
# N1: non-hereditary support => lambda leaks outside the support (Lemma 3.2 needs heredity)
y = {(35, 1, 1): 1}
L = lam(y, kk, TK)
neg("Lemma 3.2 support claim for the NON-hereditary support {(35,1,1)}",
    all(L[d] == 0 or d in y for d in TK), f"lambda((5,1,1)) = {L[(5, 1, 1)]}")
# N2: (3.7) without the 1/B_R factor breaks the face identity
gens = random.sample(TK, 4); Ssupp = hereditary_closure(gens)
y = {r: random.randint(1, 9) for r in Ssupp}
L = lam(y, kk, TK)
yi_bad = {}
for rh in TK1:
    yi_bad[rh] = sum(F(y[r], phi_sqfree(r[0])) for r in TK if tuple(r[1:]) == rh and r in y)
Lb = lam(yi_bad, kk - 1, TK1)
neg("face identity with (3.7) missing its 1/B_R", all(Lb[d[1:]] == L[d] for d in TK if d[0] == 1))
# N3: exact-face square with the two erased roots forced coprime differs at finite level (o(1) term is real)
gens = random.sample(TK, 5); Ssupp = hereditary_closure(gens)
y = {r: random.randint(1, 9) for r in Ssupp}
i = 0
yi = {}
for rh in TK1:
    yi[rh] = sum(F(y[r], phi_sqfree(r[i])) for r in TK if tuple(r[1:]) == rh and r in y) / BRt
lhs = sum(yi[rh] ** 2 / math.prod(phi_sqfree(t) for t in rh) for rh in TK1) / BRt ** (kk - 1)
rhs_cop = sum(F(y[r] * y[r2], math.prod(phi_sqfree(t) for t in r[1:]) * phi_sqfree(r[0]) * phi_sqfree(r2[0]))
              for r in y for r2 in y if r[1:] == r2[1:] and math.gcd(r[0], r2[0]) == 1) / BRt ** (kk + 1)
neg("exact-face square = sum with erased roots forced coprime (finite level)", lhs == rhs_cop,
    f"{float(lhs):.6f} vs {float(rhs_cop):.6f}")
# N4: dropping 1/m! in (3.15)
neg("mass of (3.15) without the 1/m! equals e^gamma zeta",
    abs(sum(eg * u0 * Lz**m for m in range(200)) - eg * zf) < 1e-6)
# N5: Portmanteau needs the null-discontinuity hypothesis: f = indicator of the (countable) sampled set
#     {log_R r} has nu-integral 0 but its harmonic sum is the full sum at every R (conceptual control)
R = 10**3; BR = (1 / 3) * math.log(R)
full = math.fsum(1 / phi_[r] for r in range(1, int(R**cE) + 1) if sq[r] and r % 2 and r % 3 and Pp[r] <= R**zE)
neg("harmonic limit for 1_{sampled set} (discontinuous everywhere) equals its nu-integral 0",
    abs(full / BR - 0.0) < 0.1, f"harmonic sum {full / BR:.4f}, nu-integral 0")
# N6: averaging over ALL residues (prime not excluded) gives E U = 0, not -a^-2
p = 101; a = p - 1
cls = random.sample(range(p), 2)
neg("Prop 3.5 first moment with average over all residues mod p",
    sum(F(1 - (p if r == cls[1] else 0), a) for r in range(p)) / p == -F(1, a * a))
# N7: K_p with a_p replaced by p
p = 13; a = p - 1; cls = random.sample(range(p), 2)
ex = sum(F(1 - (p if n == cls[0] else 0), a) ** 2 for n in range(p)) / p
neg("K_p({j},{j}) with a_p -> p", ex == F(1 - 1 + p, p ** 2))
# N8: L_20 (even partial sum) as an upper bound for log(1+t)
mp.mp.dps = 150
neg("L_20(t) >= log(1+t) at t = t_max (150-digit mpmath)",
    mpq(sum(F((-1) ** (m + 1)) * tj[-1] ** m / m for m in range(1, 21))) >= mp.log1p(mpq(tj[-1])))
mp.mp.dps = 30
# N9: left-endpoint bin sum as an upper bound for the bin constant
left = mp.mpf(0)
for j in range(1, 1025):
    sL = mp.mpf(float(sj[j - 1]))
    left += mp.mpf(24) / 5 * mp.mpf(float(hex_)) * dens(sL) / (float(cex) - sL)
neg("left-endpoint sum is an upper bound for the bin constant", left >= binc,
    f"left {float(left):.10f} < bin {float(binc):.10f}")
# N10: no retreat 1/10000 in (3.32): s_j + 2 r_c + 2 z_j < 1 fails
neg("(3.32) without the 1/10000 retreat keeps s + 2r_c + 2z < 1",
    all(sj[j] + 2 * rc + (1 - 2 * rc - sj[j]) < 1 for j in range(1, 1025)))
# N11: a cap mask whose cap INCREASES with the radial index is not divisor-closed
bad = [(0, 100, 10), (101, 200, 50)]
cfgA = [[101, 40]]  # total 141 in shell 2 (cap 50), fragment 40 <= 50: member
cfgB = [[60, 40]]   # delete seed mass: total 100 in shell 1 (cap 10): fragment 40 > 10
neg("divisor-closure of a mask with increasing cap", (not member(bad, cfgA, 1)) or member(bad, cfgB, 1))
# N12: marginal continuity fails if nu had an atom (here at t1 = 0.3): F_1(t2) = nu{t1 <= c - t2} jumps at 0.6
atom = lambda t2: (1.0 if 0.3 <= c - t2 else 0.0) + (c - t2)
neg("marginal continuity at t2 = 0.6 for a measure with an atom", abs(atom(0.6 - 1e-9) - atom(0.6 + 1e-9)) < 1e-6)

print()
print(f"{NCHECK[0]} checks, {len(FAILS)} failures; of the checks, {NNEG[0]} are negative controls that fail as "
      f"required" if not FAILS else f"FAILURES: {FAILS}")
print(f"runtime {time.time() - T0_:.1f} s")
sys.exit(1 if FAILS else 0)
