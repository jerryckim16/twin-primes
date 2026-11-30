#!/usr/bin/env python3
"""Rung 186: exact checks for the finite-band realisation of OpenAI's main paper [8]
("Improved short gaps between primes", 30 Aug 2026, short_gaps.pdf, SHA-256 456f05e0...0b930):
Section 4.2.4 (p. 26-27), Lemma 4.4, the algebra of Theorem 4.5 / (4.27)-(4.29) (pp. 27-28), Section 4.4 and
Proposition 4.6 (pp. 29-30).  Report: notes/oai186-finite-band.md.

Written from the PDF (pdftotext -layout; pp. 27-28 also rendered to check (4.22), (4.25)).  Exact arithmetic only
(fractions.Fraction).  Row data (activations xi_l, levels omega_l) come from our own builder
code/oai186_lemma11_check.py:build() (imported by file path; its main() is not run here).
Sections:
  [A] parameters (4.1)-(4.3), (3.26), (3.30): orderings, radii, 2 rho* S < 1, ambient cap, 68225 h < xi0/rho
  [B] band set-up of 4.2.4: xi_min > 0, activations inside (0, zeta), breakpoints 2L/3 of (4.10)
  [C] (4.19): rho* < rho, rho* xi_l < delta_l, rho* B_l^+ < 1/2 + 2 omega_l with explicit eps_l > 0
  [D] (4.20): explicit collision bound for N equal bands on [xi_min, zeta] (log(b/a) <= b/a - 1)
  [E] (4.33): log 40 < 369/100, S < 130/123, (130/123)(40/39)(369/100) = 4
  [F] (4.28): lambda, a_h, b_h, d_0 and every sign claim; alpha coefficient of (4.40)
  [G] (4.22) identity, (4.27) identity, eta-supremum in Thm 4.5's proof, (4.29) lower form, on exact samples
  [H] Lemma 4.4: band predicates imply the primewise predicates (randomised exact tests), divisor-closure,
      agreement off collisions
  [I] (4.32), (4.37), (4.38): exhaustive over the 12 membership patterns
  [J] Prop 4.6 inequality (4.40) on an exact toy finite model (3 coordinates)
  [N] negative controls (must fail)
usage: /usr/bin/python3 -I code/oai186_finite_band_check.py > code/oai186_finite_band_check.out"""
import sys, time, random, importlib.util, os
from fractions import Fraction as F
from itertools import product
from math import factorial

T0_ = time.time()
NCHECK, FAILS = [0], []


def check(name, cond, detail=""):
    NCHECK[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (f"   [{detail}]" if detail else ""))
    if not cond:
        FAILS.append(name)


def neg(name, cond_that_must_be_false, detail=""):
    """A negative control: the stated property must FAIL; the control passes iff it does."""
    check("NEG " + name + " -> fails as required", not cond_that_must_be_false, detail)


def dec(x, n=12):
    return f"{float(x):.{n}g}"


here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("l11", os.path.join(here, "oai186_lemma11_check.py"))
l11 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(l11)
P = l11.build()

# ---------------- [A] parameters ----------------
print("[A] parameters (4.1)-(4.3), (3.26), (3.30)")
k = 40
S, rs = F(2742997, 2624989), F(2624989, 10**7)
T0, T1, rho = F(2499106033, 2624989000), F(2510000, 2624989), F(262499, 10**6)
h = S / 98304
xi0, xis = F(19037, 100000), F(9519, 50000)
zeta = xi0 / rs                      # [8] 4.1: nu = nu_zeta with zeta := xi0/rho*
rc, Kex = F(11, 40), F(17, 50)
check("builder agrees with (4.1): S, T1, rho*, rho, T0", P['S'] == S and P['T1'] == T1 and P['rho_star'] == rs
      and P['rho'] == rho and P['T0'] == T0)
check("0 < T0 < T1 < S", 0 < T0 < T1 < S)
check("(4.2) rho* S = 2742997/10^7 < 11/40, rho* T0 = 0.2499106033, rho* T1 = 251/1000 < 11/40",
      rs * S == F(2742997, 10**7) < rc and rs * T0 == F(2499106033, 10**10) and rs * T1 == F(251, 1000) < rc)
check("counting: 2 rho* S < 1 (Prop 3.4 / Lemma 3.8)", 2 * rs * S < 1, dec(2 * rs * S))
check("(3.26) xi0 < xi*, and rho* zeta = xi0 < 1 (Prop 3.5 needs rho* zeta < xi*)", xi0 < xis and rs * zeta == xi0)
check("4.1: every retained fragment cap <= 68225 h < xi0/rho < xi0/rho* = zeta", 68225 * h < xi0 / rho < zeta,
      f"68225h = {dec(68225 * h)}, xi0/rho = {dec(xi0 / rho)}")

# ---------------- [B] band set-up ----------------
print("[B] 4.2.4 band set-up")
ret = [R for nu in 'on' for R in P['retained'][nu]]
xis_all = [R['xi'] for R in ret]
ximin = min(xis_all)
check("xi_min := min activation > 0 over the retained rows of both ladders", ximin > 0,
      f"{len(ret)} rows, xi_min = {dec(ximin)}")
check("all activations lie in (0, zeta): the partition of [xi_min, zeta] retains each of them",
      all(0 < x < zeta for x in xis_all), f"max xi = {dec(max(xis_all))}, zeta = {dec(zeta)}")
check("inner-square activation xi_s = delta_s/rho in (0, zeta)", 0 < F(21319, 800000) / rho < zeta)
o3 = [R for R in ret if R['r'] == 3]
bps = sorted({F(2, 3) * F(23, 40) * R['C'] for R in o3})
check("(4.10) plateau breakpoints 2L/3 (L = 23C/40) of the order-three rows are finite in number and positive",
      len(bps) >= 1 and all(b > 0 for b in bps), f"{len(bps)} breakpoints, {sum(1 for b in bps if ximin <= b <= zeta)} in band range")
check("order-three rows: C > 0, hence L = 23C/40 < C, and A >= C (so the phi_D cap at A is vacuous on the plateau)",
      all(R['C'] > 0 and R['A'] >= R['C'] for R in o3))

# ---------------- [C] (4.19) ----------------
print("[C] (4.19) level and density retreat at fixed band resolution")
check("(4.19) rho* < rho", rs < rho, f"rho*/rho = {rs / rho}")
check("rho* xi_l < delta_l on every retained row (R^xi_l = x^(rho* xi_l))", all(rs * R['xi'] < R['d'] for R in ret))
eps = [F(1, 2) + 2 * R['w'] - rs * R['Bp'] for R in ret]
check("rho* B_l^+ < 1/2 + 2 omega_l with eps_l = (1/2+2omega_l)(1 - rho*/rho) > 0 on every retained row",
      all(e > 0 and e == (F(1, 2) + 2 * R['w']) * (1 - rs / rho) for e, R in zip(eps, ret)), f"min eps_l = {dec(min(eps))}")

# ---------------- [D] (4.20) ----------------
print("[D] (4.20) collision bound")


def collision_bound(N):
    """(k/2) sum_v log(b_v/a_v)^2 for N equal bands of width w on [xi_min, zeta]: log(b/a) <= w/a, and
    sum_{j>=0} 1/(c+j)^2 <= 1/c^2 + 1/c with c = xi_min/w (integral comparison). Exact and cheap."""
    c = ximin * N / (zeta - ximin)
    return F(k, 2) * (1 / c ** 2 + 1 / c)


def collision_exact(N):
    """(k/2) sum_v (w/a_v)^2 summed exactly (used only for small N, as a cross-check of the cheap bound)."""
    w = (zeta - ximin) / N
    return F(k, 2) * sum((w / (ximin + j * w)) ** 2 for j in range(N))


check("cheap bound dominates the exact sum (N = 1, 10, 100)", all(collision_exact(N) <= collision_bound(N) for N in (1, 10, 100)))
check("(4.20) bound decreases with N and -> 0 like 1/N (N = 1e4, 1e7, 1e10)",
      collision_bound(10**4) > collision_bound(10**7) > collision_bound(10**10) and collision_bound(10**10) < F(1, 10**4),
      f"N=1e4: {dec(collision_bound(10**4))}, N=1e7: {dec(collision_bound(10**7))}, N=1e10: {dec(collision_bound(10**10))}")
# weighted nu^k-mass: factor (e^gamma zeta)^k ||F||_inf^2 with e^gamma < 17811/10000 (e^gamma = 1.78107...)
G = (F(17811, 10000) * zeta) ** k
check("weighted collision mass (e^gamma zeta)^k x bound < 1/100 at N = 10^13 equal bands (per unit ||F||_inf^2)",
      G * collision_bound(10**13) < F(1, 100), f"(e^gamma zeta)^k < {dec(G)}, product {dec(G * collision_bound(10**13))}")

# ---------------- [E] (4.33) ----------------
print("[E] (4.33) C_op = 4")
ser = lambda y: sum(y ** j / factorial(j) for j in range(12))
check("sum_{j<=11} (369/100)^j / j! > 40, hence log 40 < 369/100", ser(F(369, 100)) > 40, dec(ser(F(369, 100))))
check("S < 130/123", S < F(130, 123))
check("(130/123)(40/39)(369/100) = 4 exactly, so k S log k/(k-1) < 4", F(130, 123) * F(40, 39) * F(369, 100) == 4)

# ---------------- [F] (4.28) ----------------
print("[F] (4.28) multipliers")
kdef = F(1, 50000); m0 = 1 - kdef; lam = F(1, 125)


def mult(lam):
    ah = m0 ** 2 - m0 * lam
    bh = (1 - m0 / lam) * kdef * Kex
    return ah, bh, 1 - ah - bh


ah, bh, d0 = mult(lam)
check("0 < lambda < m0", 0 < lam < m0)
check("d0 > 0, 0 < a_h + b_h < 1, -1/1000 < b_h < 0, a_h > 0 (needed for D >= 0)",
      d0 > 0 and 0 < ah + bh < 1 and F(-1, 1000) < bh < 0 and ah > 0,
      f"a_h = {dec(ah)}, b_h = {dec(bh)}, d0 = {dec(d0)}")
check("d0 + a_h = 1 - b_h (4.37)", d0 + ah == 1 - bh)
check("rho* < 1/3 and 1 - rho*|b_h| C_op > 0 (alpha coefficient in (4.40))", rs < F(1, 3) and 1 - rs * abs(bh) * 4 > 0,
      str(1 - 4 * abs(bh) * rs))
check("1 - 4 rho*|b_h| matches the value recorded in notes/oai186-restoration-threshold.md (via companion)",
      1 - 4 * rs * abs(bh) == F(2497786653900013, 2500000000000000), f"b_h = {bh}")

# ---------------- [G] algebra ----------------
print("[G] algebraic identities (exact samples)")
rng = random.Random(186)
rq = lambda lo=-5, hi=5, d=7: F(rng.randint(lo * d, hi * d), d)
ok = True
for _ in range(300):                     # (4.22), bracketed form as printed (p. 27, rendered)
    P_, b_, A_, B0, C_, eta = abs(rq()), abs(rq()), rq(), rq(), rq(), abs(rq()) + F(1, 3)
    D_ = A_ - B0; rho_ = P_ - b_
    lhs = P_ * A_ ** 2 - (P_ * (2 * A_ * B0 - B0 ** 2) + 2 * rho_ * D_ * C_ - P_ * C_ ** 2 - eta * b_ * D_ ** 2 - b_ * C_ ** 2 / eta)
    ok &= lhs == P_ * (D_ - C_) ** 2 + b_ / eta * (eta * D_ + C_) ** 2
check("(4.22) PA^2 - [P(2AB0-B0^2) + 2 rho DC - PC^2 - eta b D^2 - b C^2/eta] = P(D-C)^2 + (b/eta)(eta D + C)^2", ok)
ok = True
for _ in range(300):                     # (4.27) as a polynomial identity in p = sqrt u, q = sqrt v
    p, q = abs(rq()), abs(rq())
    diff = (m0 * p - q) ** 2 - (m0 ** 2 - m0 * lam) * p ** 2 - (1 - m0 / lam) * q ** 2
    ok &= diff == m0 * (lam * p * p - 2 * p * q + q * q / lam)
    if q * q >= m0 ** 2 * p * p:
        ok &= (m0 ** 2 - m0 * lam) * p ** 2 + (1 - m0 / lam) * q ** 2 <= 0
check("(4.27): difference = m0 (sqrt(lam u) - sqrt(v/lam))^2 and RHS <= 0 when v >= m0^2 u", ok)
ok = True
for _ in range(200):                     # eta-supremum: sup_eta a eta/(eta+kap) - c eta = (sqrt a - sqrt(kap c))_+^2
    sa, sk, kap = abs(rq(0, 3)) + F(1, 9), abs(rq(0, 3)) + F(1, 11), F(rng.randint(1, 50), 1000)
    a, c = sa * sa, sk * sk / kap
    f = lambda e: a * e / (e + kap) - c * e
    target = max(F(0), sa - sk) ** 2
    if sa > sk:
        es = sa * kap / sk - kap
        ok &= es > 0 and f(es) == target
    ok &= all(f(F(j, 37) * (1 + kap)) <= target for j in range(1, 200))
check("Thm 4.5 proof: sup_{eta>0} m^2 J eta/(eta+kappa) - eta K E = (m sqrt J - sqrt(kappa K E))_+^2 "
      "(attained at eta* = m sqrt(J kappa/(K E)) - kappa; grid never exceeds it)", ok)
ok = True
for _ in range(300):                     # (4.29) lower form <= summand of (4.25)
    J0, p, q = abs(rq()), abs(rq()), abs(rq())
    Jp, E0 = p * p, q * q / (kdef * Kex)
    lower = J0 + ah * Jp + bh * E0
    ok &= lower <= J0 + max(F(0), m0 * p - q) ** 2
    ok &= lower == d0 * J0 + ah * (J0 + Jp) + bh * (J0 + E0)
check("(4.29): J0 + a_h J+ + b_h E0 = d0 J0 + a_h J1 + b_h Jfull <= J0 + (m0 sqrt J+ - sqrt(kdef Kex E0))_+^2", ok)

# ---------------- [H] Lemma 4.4 ----------------
print("[H] Lemma 4.4 (fixed-band sources), randomised exact tests")


def H_orig(us, xi, phi):
    """(4.5) with inclusive tail: max over witnesses u_p > xi of s(D_{>=p}) + phi(u_p); empty max 0."""
    w = [u for u in us if u > xi]
    return max([sum(v for v in us if v >= u) + phi(u) for u in w], default=F(0))


def M_orig(us, xi):
    return max([u for u in us if u > xi], default=F(0))


def blocks(us, xi, bands, seed_rule="proper"):
    """bands: sorted breakpoints b_0 < ... < b_N (half-open (b_{v-1}, b_v]); xi must be a breakpoint (proper).
    Returns the nonzero block logarithms above xi (primes <= xi or <= b_0 form the seed)."""
    z = []
    for lo, hi in zip(bands, bands[1:]):
        if seed_rule == "proper" and hi <= xi:
            continue
        if seed_rule == "straddle" and lo < xi:          # NEG: band not refined at xi, sent to the seed
            continue
        s = sum(u for u in us if lo < u <= hi)
        if s:
            z.append(s)
    return sorted(z)


def H_band(us, xi, bands, phi, phi_at=None, seed_rule="proper"):
    z = blocks(us, xi, bands, seed_rule)
    best = F(0)
    for j, zj in enumerate(z):
        arg = zj if phi_at is None else phi_at(us, xi, bands, zj)
        best = max(best, sum(z[j:]) + phi(arg))
    return best


L_ = F(1, 10)
phis = {"phi=u (H_2)": lambda u: u, "phi=3u/2 (H_5/2)": lambda u: F(3, 2) * u, "phi=2u (H_3)": lambda u: 2 * u,
        "phi_D=min(3u/2,L)": lambda u: min(F(3, 2) * u, L_), "phi_E=3u-phi_D": lambda u: 3 * u - min(F(3, 2) * u, L_)}
cases = []
for _ in range(1500):
    xi = F(rng.randint(2, 8), 100)
    nb = rng.randint(2, 9)
    inner = sorted({F(rng.randint(1, 59), 100) for _ in range(nb)} | {xi})
    bands = sorted(set([F(1, 100)] + inner + [F(60, 100)]))
    us = sorted({F(rng.randint(1, 600), 1000) for _ in range(rng.randint(0, 8))})
    cases.append((us, xi, bands))
for name, phi in phis.items():
    imp = all(H_orig(us, xi, phi) <= H_band(us, xi, bands, phi) for us, xi, bands in cases)
    check(f"Lemma 4.4 [{name}]: H_orig(D) <= H_band(D), so the band predicate implies the primewise one", imp)
check("Lemma 4.4: activated maximum M_xi(D) <= largest block (opposite-root caps phi_E(M) <= C transfer)",
      all(M_orig(us, xi) <= max(blocks(us, xi, bands), default=F(0)) for us, xi, bands in cases))
check("radial total unchanged: seed + blocks = s_D", all(
    sum(u for u in us if u <= xi or u <= bands[0]) + sum(blocks(us, xi, bands)) == sum(us) for us, xi, bands in cases))
dc = True
for us, xi, bands in cases:
    for i in range(len(us)):
        vs = us[:i] + us[i + 1:]
        for phi in phis.values():
            dc &= H_band(vs, xi, bands, phi) <= H_band(us, xi, bands, phi)
        dc &= max(blocks(vs, xi, bands), default=F(0)) <= max(blocks(us, xi, bands), default=F(0))
check("divisor-closure: deleting any prime never increases H_band or the block maximum", dc)
nocoll = [(us, xi, b) for us, xi, b in cases
          if all(sum(1 for u in us if lo < u <= hi) <= 1 for lo, hi in zip(b, b[1:]))]
check("off collisions (<= 1 prime per band above xi) H_band = H_orig and block max = M_xi",
      len(nocoll) > 100 and all(H_band(*c, phi) == H_orig(c[0], c[1], phi) and
                                max(blocks(*c), default=F(0)) == M_orig(c[0], c[1]) for c in nocoll for phi in phis.values()),
      f"{len(nocoll)} collision-free cases")

# ---------------- [I] membership patterns ----------------
print("[I] (4.32), (4.37), (4.38) over all membership patterns")
ok32 = ok37 = ok38 = okB = True
for H0, H1, Lo, Ln in product([0, 1], repeat=4):
    if H0 and not H1:
        continue
    L1 = H1 & Ln; L0 = H0 & Lo & Ln
    ok32 &= d0 * (H0 - L0) + ah * (H1 - L1) >= 0
    ok37 &= (H0 - L0) <= (H0 & (1 - Lo)) + (H1 - L1)
    m = d0 * L0 + ah * L1 + bh
    hh = 1 if H0 else (max(abs(ah + bh), abs(bh)) if H1 else abs(bh))
    ok38 &= abs(m) <= hh
    okB &= m in (1, ah + bh, bh) and bh <= m <= 1
check("(4.32) D-multiplier d0(1_H0 - 1_L0) + a_h(1_H1 - 1_L1) >= 0", ok32)
check("(4.37) 1_{H0\\L0} <= 1_{H0\\Lold} + 1_{H1\\L1} (so beta <= d0 beta_old + (1-b_h) beta_new)", ok37)
check("(4.38) |m_i| <= h_i", ok38)
check("(4.34) B multipliers in {1, a_h+b_h, b_h} subset [b_h, 1]", okB)

# ---------------- [J] toy model of Prop 4.6 ----------------
print("[J] Prop 4.6 (4.40) on exact toy models")


def toy(seed, alpha_coef_sign=1, drop_EO=False):
    g = random.Random(seed)
    kk, vals = 3, range(4)
    wts = {v: F(g.randint(1, 5), 4) for v in vals}
    pts = list(product(vals, repeat=kk))
    HO = {X for X in pts if sum(X) <= 5}
    O = {X for X in HO if g.random() < 0.7}
    Ff = {X: (F(g.randint(-6, 6), 5) if X in HO else F(0)) for X in pts}
    mu = lambda X: wts[X[0]] * wts[X[1]] * wts[X[2]]
    faces = list(product(vals, repeat=kk - 1))
    H0f, H1f, Lof, Lnf = [{Y for Y in faces if g.random() < p} for p in (0.5, 0.0, 0.7, 0.7)]
    H1f |= H0f | {Y for Y in faces if g.random() < 0.3}
    L1f = H1f & Lnf; L0f = H0f & Lof & Lnf
    ins = lambda Y, i, v: Y[:i] + (v,) + Y[i:]
    E = lambda G, i: {Y: sum(G[ins(Y, i, v)] * wts[v] for v in vals) for Y in faces}
    mY = lambda Y: wts[Y[0]] * wts[Y[1]]
    mfun = lambda Y: d0 * (Y in L0f) + ah * (Y in L1f) + bh
    Afun = lambda Y: d0 * (Y in H0f) + ah * (Y in H1f) + bh
    form = lambda G, mf: sum(sum(mf(Y) * V[Y] ** 2 * mY(Y) for Y in faces) for V in (E(G, i) for i in range(kk)))
    PO = {X: (Ff[X] if X in O else F(0)) for X in pts}
    e = {X: Ff[X] - PO[X] for X in pts}
    IH = sum(Ff[X] ** 2 * mu(X) for X in pts); alpha = sum(e[X] ** 2 * mu(X) for X in pts)
    J = form(Ff, Afun); beta = J - form(Ff, mfun)
    cj = F(g.randint(1, 9), 3)
    hfun = lambda Y: 1 if Y in H0f else (max(abs(ah + bh), abs(bh)) if Y in H1f else abs(bh))
    EO = F(0)
    for i in range(kk):
        V = E(Ff, i)
        for X in HO - O:
            Y = X[:i] + X[i + 1:]
            EO += hfun(Y) * (cj * Ff[X] ** 2 + V[Y] ** 2 / cj) * mu(X)
    if drop_EO:
        EO = F(0)
    sumEE = sum(sum(V[Y] ** 2 * mY(Y) for Y in faces) for V in (E(e, i) for i in range(kk)))
    Cop_e = sumEE / alpha if alpha else F(0)
    lhs = rs * form(PO, mfun) - sum(PO[X] ** 2 * mu(X) for X in pts)
    rhs = rs * (J - beta - EO) - IH + alpha_coef_sign * (1 - rs * abs(bh) * Cop_e) * alpha
    return lhs >= rhs, beta >= 0
res = [toy(s) for s in range(60)]
check("toy models: (4.40) holds with C_op replaced by sum||E_i e||^2/||e||^2, and beta >= 0 (60 seeds)",
      all(a and b for a, b in res))

# ---------------- [N] negative controls ----------------
print("[N] negative controls")
neg("log 40 < 368/100 via the same 12-term series", ser(F(368, 100)) > 40, dec(ser(F(368, 100))))
neg("rho* = rho (no level retreat): eps_l > 0", all((F(1, 2) + 2 * R['w']) * (1 - rho / rho) > 0 for R in ret))
a2, b2, d2 = mult(F(1, 2000))
neg("lambda = 1/2000: -1/1000 < b_h < 0", F(-1, 1000) < b2 < 0, dec(b2))
neg("(4.20) with N = 1 band: collision bound < 1", collision_bound(1) < 1, dec(collision_bound(1)))
neg("Lemma 4.4 with a band straddling the activation (lumped into the seed): H_orig <= H_band",
    all(H_orig(us, xi, phis["phi=u (H_2)"]) <= H_band(us, xi, [F(1, 100), F(60, 100)], phis["phi=u (H_2)"], seed_rule="straddle")
        for us, xi, _ in cases))
minp = lambda us, xi, bands, zj: min(u for u in us if u > xi and any(lo < u <= hi and sum(w for w in us if lo < w <= hi) == zj
                                                                     for lo, hi in zip(bands, bands[1:])))
neg("Lemma 4.4 with phi evaluated at the block's least prime instead of z_j: H_orig <= H_band (phi = 2u)",
    all(H_orig(us, xi, phis["phi=2u (H_3)"]) <= H_band(us, xi, bands, phis["phi=2u (H_3)"], phi_at=minp)
        for us, xi, bands in cases))
dec_phi = lambda u: max(F(0), F(1, 2) - 2 * u)
neg("Lemma 4.4 with a decreasing phi = max(0, 1/2 - 2u): H_orig <= H_band",
    all(H_orig(us, xi, dec_phi) <= H_band(us, xi, bands, dec_phi) for us, xi, bands in cases))
neg("band = primewise predicate also ON collisions (i.e. no approximation loss)",
    all(H_band(us, xi, b, phis["phi=u (H_2)"]) == H_orig(us, xi, phis["phi=u (H_2)"]) for us, xi, b in cases))
J0s = 9 - m0                              # sample: J+ = 1, kdef Kex E0 = 1/4, J0 + m0 J+ = 9
neg("misreading of (4.25) as (sqrt(J0 + m0 J+) - sqrt(kdef Kex E0))_+^2 agrees with the printed summand",
    (3 - F(1, 2)) ** 2 == J0s + (m0 - F(1, 2)) ** 2, f"misread 25/4 vs printed {dec(J0s + (m0 - F(1, 2)) ** 2)}")
neg("toy (4.40) with the outer cross-term bound E_O dropped",
    all(toy(s, drop_EO=True)[0] for s in range(60)))

print(f"\n{NCHECK[0]} checks, {len(FAILS)} failures" + (": " + "; ".join(FAILS) if FAILS else ""))
print(f"runtime {time.time() - T0_:.2f} s")
sys.exit(1 if FAILS else 0)
