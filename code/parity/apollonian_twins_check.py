#!/usr/bin/env python3
"""Route card N (2026-12-04): Apollonian "twin primes" (tangent circles of prime curvature),
the affine sieve, and where the transfer to Z twins (p, p+2) fails.

Run:  /usr/bin/python3 -I code/parity/apollonian_twins_check.py > code/parity/apollonian_twins_check.out
Deterministic (no randomness is used; no seed needed). Runtime about 45-60 s.
[audit 2026-12-04] Two tautological controls demoted to info lines; Part C test circles now need >= 20 tangent
circles <= XC; Part E adds Omega-parity checks on the sieve TARGETS q+a and p+2 (see card, Audit section).

Labels used in the output:
  [Computed]   exact integer computation in this script
  [Heuristic]  comparison with a conjectured constant (Fuchs-Sanden arXiv:1001.1406, Conj. 1.2/1.3, p. 3-4;
               Sarnak, "Integral Apollonian Packings", MAA lecture 2009, p. 20-21); loose bands only
  [Control]    negative control: the asserted condition is EXPECTED to fail; PASS means it failed as expected

Parts
  A  Generate integral Apollonian packings by Descartes reflections up to curvature X; check Descartes' relation on
     every quadruple; parity (two odd, two even) on every quadruple.
  B  Prime and kissing-prime counts; compare with Fuchs-Sanden constants L(2,chi4) = 0.9159.. and
     c*L(2,chi4)^2 = 1.381.. (normalised by N_P, the number of circles), and Sarnak's beta = 0.460 (normalised by
     the number of tangent pairs, about 3 N_P).
  C  Sarnak's fixed-circle parametrisation (letter to Lagarias 2007, (20)-(22), p. 7-8; FFHHRSSS arXiv:2410.00177
     Prop. 2.3.1, p. 10): the multiset of curvatures of circles tangent to C_a equals the multiset of values
     f_a(x,y) - a, (x,y) coprime modulo +-, f_a = (b+a)x^2 + (a+b+d-c)xy + (d+a)y^2, disc(f_a) = -4a^2.
     Control: the misprinted B_0 = (a+d-c)/2 of the letter's (21) (p. 7) breaks it.
  D  Orbit mod p (Fuchs Thm 1.4 as quoted in Fuchs-Sanden p. 4; Lemma 2.1 (2.2)-(2.4), p. 6; Lemma 2.8, p. 14):
     |O_p| = |cone mod p minus 0|, beta(p), g(p); spectral gap of the 4-regular Schreier graph for p = 5..13.
     These are the Type I (congruence) inputs of the affine sieve.
  E  Where the pair condition lives: for a fixed prime circle p, partners q = f_p(x,y) - p; the difference q - p is
     unconstrained; tangent pairs with |q-p| = 2 are finite per circle; Liouville parity of the values
     f_p(x,y) - p is balanced (the representability condition is parity-blind). Z analogue: primes p with p+2 a sum
     of two squares (Iwaniec-type, half-dimensional sieve) vs p+2 prime.
"""
import math
import sys
import time

import numpy as np

T0 = time.time()
NPASS = 0
NFAIL = 0


def check(name, cond, info=""):
    global NPASS, NFAIL
    if cond:
        NPASS += 1
        print(f"PASS  {name}  {info}")
    else:
        NFAIL += 1
        print(f"FAIL  {name}  {info}")
    sys.stdout.flush()


def control(name, cond_expected_false, info=""):
    """Negative control: the condition must be False. PASS means the control failed as it should."""
    check("[Control] " + name + " (must fail)", not cond_expected_false, info)


# ----------------------------------------------------------------------------------------------------------------
# Utilities
# ----------------------------------------------------------------------------------------------------------------
def descartes(q):
    q = np.asarray(q, dtype=np.int64)
    return 2 * (q * q).sum(axis=-1) - q.sum(axis=-1) ** 2


def sieve_primes(n):
    isp = np.ones(n + 1, dtype=bool)
    isp[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    return isp


def bigomega_table(n):
    """Omega(m) for 0 <= m <= n (Omega(0) = Omega(1) = 0)."""
    om = np.zeros(n + 1, dtype=np.int16)
    rem = np.arange(n + 1, dtype=np.int64)
    isp = sieve_primes(n)
    for p in np.nonzero(isp)[0]:
        pk = int(p)
        while pk <= n:
            om[pk::pk] += 1
            if pk > n // p:
                break
            pk *= int(p)
    return om


def gen_levels(root, X):
    """Reduced-word tree of Descartes quadruples (Graham et al.; FFHHRSSS Lemma 2.1.2-2.1.3, p. 10).
    Returns a list of (Q, last) arrays: Q quadruples, last = index of the newly created (largest) coordinate.
    Every non-root circle with curvature <= X is the new coordinate of exactly one node."""
    root = np.array(root, dtype=np.int64)
    Q = np.tile(root, (4, 1))
    last = np.arange(4)
    s = Q.sum(1)
    Q[np.arange(4), last] = 2 * s - 3 * Q[np.arange(4), last]
    levels = []
    while len(Q):
        nv = Q[np.arange(len(Q)), last]
        keep = nv <= X
        Q, last = Q[keep], last[keep]
        if not len(Q):
            break
        levels.append((Q, last))
        s = Q.sum(1)
        Qs, Ls = [], []
        for j in range(4):
            m = last != j
            Qj = Q[m].copy()
            Qj[:, j] = 2 * s[m] - 3 * Q[m][:, j]
            Qs.append(Qj)
            Ls.append(np.full(int(m.sum()), j))
        Q, last = np.concatenate(Qs), np.concatenate(Ls)
    return levels


# Euler products used by the conjectured constants (Fuchs-Sanden p. 3-4; Sarnak 2009 p. 21)
def euler_constants(P=10 ** 6):
    isp = sieve_primes(P)
    ps = np.nonzero(isp)[0].astype(np.float64)
    ps = ps[ps > 2]
    p1 = ps[(ps % 4) == 1]
    p3 = ps[(ps % 4) == 3]
    L2 = math.exp(-np.log1p(-p1 ** -2.0).sum() - np.log1p(p3 ** -2.0).sum())
    c = 2.0 * math.exp(np.log1p(-2.0 / (p3 * (p3 - 1) ** 2)).sum())
    return L2, c


print("Route card N: Apollonian twin primes, affine sieve, transfer to (p, p+2)")
print("=" * 100)

# ----------------------------------------------------------------------------------------------------------------
# Part A + B: packings, Descartes, parity, prime and kissing-prime counts
# ----------------------------------------------------------------------------------------------------------------
print("\nPart A/B. Packings generated by Descartes reflections")
L2, cFS = euler_constants()
print(f"  [Computed] L(2,chi4) = {L2:.6f} (Fuchs-Sanden p. 3: 0.9159..);  c = {cFS:.6f} (FS p. 4: 1.646..);"
      f"  c*L^2 = {cFS * L2 ** 2:.6f};  c*L^2/3 = {cFS * L2 ** 2 / 3:.6f} (Sarnak 2009 p. 21: beta = 0.460..)")
check("[Computed] L(2,chi4) matches 0.9159 (4 d.p.)", abs(L2 - 0.91597) < 5e-5, f"{L2:.6f}")
# The Euler product 2*prod_{p=3(4)}(1 - 2/(p(p-1)^2)) converges to 1.64934 (cross-checked with mpmath to 2e6),
# not to the printed 1.646 (FS p. 4). Sarnak's beta = 0.460 (2009, p. 21) equals 1.646*L^2/3 = 0.4603, i.e. the
# same printed constant per tangent pair; the product gives 0.4613. Both printed values are 0.2% low (a slip).
check("[Computed] FS constant c agrees with printed 1.646 to 0.5% (product = 1.6493; printed value 0.2% low)",
      abs(cFS / 1.646 - 1) < 5e-3, f"{cFS:.5f}, rel. diff {cFS / 1.646 - 1:+.4%}")
control("FS constant c agrees with printed 1.646 to 0.1%", abs(cFS / 1.646 - 1) < 1e-3, f"{cFS:.5f}")
check("[Computed] Sarnak beta = c*L^2/3 agrees with printed 0.460 to 0.5% (beta per tangent pair, FS per circle)",
      abs(cFS * L2 ** 2 / 3 / 0.460 - 1) < 5e-3, f"{cFS * L2 ** 2 / 3:.5f}")

XMAX = 10 ** 6
isp = sieve_primes(XMAX)
lg = np.zeros(XMAX + 1)
lg[isp] = np.log(np.nonzero(isp)[0])

results = {}
for name, root, X in [("Bugeye", (-1, 2, 2, 3), 10 ** 6), ("Coins", (-11, 21, 24, 28), 10 ** 6)]:
    t1 = time.time()
    levels = gen_levels(root, X)
    # Descartes on every quadruple, parity on every quadruple
    bad_desc = sum(int(np.count_nonzero(descartes(Q))) for Q, _ in levels) + int(descartes(root) != 0)
    bad_par = sum(int(np.count_nonzero((Q % 2).sum(1) != 2)) for Q, _ in levels)
    nquad = sum(len(Q) for Q, _ in levels)
    check(f"[Computed] {name}: Descartes F(v)=0 on all {nquad + 1} quadruples", bad_desc == 0)
    check(f"[Computed] {name}: every quadruple has exactly two odd curvatures (Sarnak letter p. 8)", bad_par == 0)
    # monotonicity of the tree (new coordinate is the largest)
    mono = all(bool((Q[np.arange(len(Q)), last] >= Q.max(1)).all()) for Q, last in levels)
    check(f"[Computed] {name}: new curvature is the maximum of its quadruple (pruning valid)", mono)
    # counts at several x
    xs = [X // 16, X // 4, X]
    newv = np.concatenate([Q[np.arange(len(Q)), last] for Q, last in levels])
    rootpos = np.array([r for r in root if r > 0])
    rows = []
    for x in xs:
        Nx = 4 + int(np.count_nonzero(newv <= x))
        psi = float(lg[rootpos[rootpos <= x]].sum() + lg[newv[newv <= x]].sum())
        psi2 = 0.0
        npairs_prime = 0
        # root pairs
        for i in range(4):
            for j in range(i + 1, 4):
                a, b = root[i], root[j]
                if a > 0 and b > 0 and a <= x and b <= x and isp[a] and isp[b]:
                    psi2 += lg[a] * lg[b]
                    npairs_prime += 1
        for Q, last in levels:
            nv = Q[np.arange(len(Q)), last]
            sel = nv <= x
            Qs, ls, nvs = Q[sel], last[sel], nv[sel]
            for j in range(4):
                m = ls != j
                partner = np.maximum(Qs[m][:, j], 0)
                w = lg[nvs[m]] * lg[partner]
                psi2 += float(w.sum())
                npairs_prime += int(np.count_nonzero(w))
        rows.append((x, Nx, psi / Nx, psi2 / Nx, npairs_prime))
    print(f"  {name} root {root}: generated up to X = {X} in {time.time() - t1:.1f} s")
    print("     x        N_P(x)      psi/N_P   psi2/N_P   #kissing-prime pairs")
    for x, Nx, r1, r2, kp in rows:
        print(f"  {x:>9d} {Nx:>12d}   {r1:.4f}    {r2:.4f}    {kp}")
    # growth exponent
    (x1, N1, *_), (x3, N3, *_) = rows[0], rows[2]
    delta = math.log(N3 / N1) / math.log(x3 / x1)
    print(f"  [Computed] local growth exponent log(N(X)/N(X/16))/log 16 = {delta:.4f} "
          f"(FFHHRSSS p. 18: delta ~ 1.3056; Sarnak letter p. 2: 1.30..)")
    check(f"[Computed] {name}: growth exponent within 0.03 of 1.3056", abs(delta - 1.3056) < 0.03, f"{delta:.4f}")
    results[name] = rows
    r1, r2 = rows[-1][2], rows[-1][3]
    check(f"[Heuristic] {name}: psi_P/N_P within 0.03 of L(2,chi4) (FS Conj. 1.2)", abs(r1 - L2) < 0.03, f"{r1:.4f}")
    check(f"[Heuristic] {name}: psi2_P/N_P within 15% of c*L^2 = 1.381 (FS Conj. 1.3)",
          abs(r2 / (cFS * L2 ** 2) - 1) < 0.15, f"{r2:.4f}")
    control(f"{name}: psi2_P/N_P within 15% of Sarnak's beta = 0.460 read per circle",
            abs(r2 / 0.460 - 1) < 0.15, f"{r2:.4f} vs 0.460 (beta is per tangent pair)")
    del levels, newv

# ----------------------------------------------------------------------------------------------------------------
# Part C: fixed-circle parametrisation, with explicit circle identities
# ----------------------------------------------------------------------------------------------------------------
print("\nPart C. Circles tangent to a fixed circle C_a: curvatures = f_a(x,y) - a, (x,y) coprime mod +-")


def gen_with_ids(root, X):
    """Pure Python tree with circle ids. Returns curv[id], neighbours[id] (list of ids), and one quadruple per id."""
    curv = list(root)
    nbr = {i: set(j for j in range(4) if j != i) for i in range(4)}
    quad_of = {i: (tuple(root), (0, 1, 2, 3)) for i in range(4)}
    stack = []
    for i in range(4):
        stack.append((tuple(root), (0, 1, 2, 3), i))
    while stack:
        q, ids, i = stack.pop()
        s = sum(q)
        new = 2 * (s - q[i]) - q[i]
        if new > X:
            continue
        nid = len(curv)
        curv.append(new)
        q2 = list(q)
        q2[i] = new
        ids2 = list(ids)
        ids2[i] = nid
        nbr[nid] = set()
        for j in range(4):
            if j != i:
                nbr[nid].add(ids2[j])
                nbr[ids2[j]].add(nid)
        quad_of[nid] = (tuple(q2), tuple(ids2))
        for j in range(4):
            if j != i:
                stack.append((tuple(q2), tuple(ids2), j))
    return curv, nbr, quad_of


def form_values(A, Bxy, C, shift, X):
    """Multiset of A x^2 + Bxy y + C y^2 - shift <= X over coprime (x,y) modulo +-."""
    disc = Bxy * Bxy - 4 * A * C
    assert disc < 0 and A > 0
    lam = (A + C - math.sqrt((A - C) ** 2 + Bxy ** 2)) / 2  # smallest eigenvalue of the Gram matrix
    R = int(math.sqrt((X + shift) / lam)) + 2
    vals = []
    for x in range(-R, R + 1):
        for y in range(0, R + 1):
            if y == 0 and x <= 0:
                continue  # representatives mod +-: y > 0, or y = 0 and x > 0
            if math.gcd(x, y) != 1:
                continue
            v = A * x * x + Bxy * x * y + C * y * y - shift
            if v <= X:
                vals.append(v)
    return sorted(vals)


XC = 30000
for name, root in [("Bugeye", (-1, 2, 2, 3)), ("Coins", (-11, 21, 24, 28))]:
    curv, nbr, quad_of = gen_with_ids(root, XC)
    # tangent pair count = 3 N_P - 6 (cf. Kontorovich-Oh (2.4), p. 12; FS (2.13), p. 13), counted as SETS of
    # neighbour ids (a pair produced twice by the tree would be counted once here and break the identity)
    npairs = sum(len(v) for v in nbr.values()) // 2
    check(f"[Computed] {name}: #unordered tangent pairs (neighbour sets, curvatures <= {XC}) = 3 N_P - 6",
          npairs == 3 * len(curv) - 6, f"{npairs} vs 3*{len(curv)}-6")
    # [audit] the former control "npairs == 3 N_P + 3" was implied by the line above (3N-6 != 3N+3), so it tested
    # nothing; kept as an info line only.
    print(f"  [Info] {name}: KO (2.4) reads N2 = 3*#{{gamma}} + 3 with #{{gamma}} = N_P - 3 (KO Lemma 2.5(2): 3N_P - 6)")
    # choose test circles: the four root circles and the first three prime circles of curvature > 20
    tests = [0, 1, 2, 3]
    for cid in range(4, len(curv)):
        # [audit] require >= 20 tangent circles <= XC; otherwise (e.g. Coins a = 28789) the test sees only the
        # 3 circles of the birth quadruple and is near-vacuous
        if curv[cid] > 20 and isp[curv[cid]] and len(tests) < 7 and \
                sum(1 for j in nbr[cid] if curv[j] <= XC) >= 20:
            tests.append(cid)
    for cid in tests:
        q, ids = quad_of[cid]
        k = ids.index(cid)
        a = q[k]
        others = [q[j] for j in range(4) if j != k]
        b, c, d = others
        A0, C0 = b + a, d + a
        Bxy = a + b + d - c  # = 2 B_0 with B_0 = (a+b+d-c)/2, from the letter's (15)
        ok_disc = (Bxy * Bxy - 4 * A0 * C0 == -4 * a * a)
        tang = sorted(curv[j] for j in nbr[cid] if curv[j] <= XC)
        vals = form_values(A0, Bxy, C0, a, XC)
        same = (tang == vals)
        check(f"[Computed] {name}: circle a={a} (quad {q}): disc f_a = -4a^2 and tangent multiset == f_a values"
              f" ({len(tang)} circles <= {XC})", ok_disc and same)
        if cid == tests[-1]:
            # controls: the letter's printed (21) B_0 = (a+d-c)/2 (p. 7), and counting (x,y) without +- identification
            Bp = a + d - c
            if A0 > 0 and Bp * Bp - 4 * A0 * C0 < 0:
                vals_p = form_values(A0, Bp, C0, a, XC)
            else:
                vals_p = []
            control(f"{name} a={a}: misprinted B_0=(a+d-c)/2 of Sarnak (21) gives the tangent multiset",
                    vals_p == tang and Bp * Bp - 4 * A0 * C0 == -4 * a * a,
                    f"disc with misprint = {Bp * Bp - 4 * A0 * C0}, -4a^2 = {-4 * a * a}")
            control(f"{name} a={a}: (x,y) without +- identification gives the tangent multiset",
                    sorted(vals + vals) == tang)

# ----------------------------------------------------------------------------------------------------------------
# Part D: orbit mod p, local densities, spectral gap (Type I inputs of the affine sieve)
# ----------------------------------------------------------------------------------------------------------------
print("\nPart D. Orbit of the Apollonian group mod p (p = 5, 7, 11, 13), Bugeye root")
S = []
for i in range(4):
    M = np.eye(4, dtype=np.int64)
    M[i, :] = 2
    M[i, i] = -1
    S.append(M)


def orbit_mod_p(root, p):
    start = tuple(int(v) % p for v in root)
    idx = {start: 0}
    order = [start]
    edges = []
    k = 0
    while k < len(order):
        v = order[k]
        for M in S:
            w = tuple(int(t) % p for t in M.dot(np.array(v, dtype=np.int64)))
            if w not in idx:
                idx[w] = len(order)
                order.append(w)
            edges.append((k, idx[w]))
        k += 1
    return order, edges


gaps = []
for p in [5, 7, 11, 13]:
    order, edges = orbit_mod_p((-1, 2, 2, 3), p)
    n = len(order)
    cone = p ** 3 + p ** 2 - p - 1 if p % 4 == 1 else p ** 3 - p ** 2 + p - 1
    check(f"[Computed] p={p}: |O_p| = {n} equals FS (2.3) cone count {cone}", n == cone)
    arr = np.array(order)
    beta_obs = np.mean(arr[:, 3] == 0)
    beta_th = 1 / (p + 1) if p % 4 == 1 else (p + 1) / (p * p + 1)
    g_obs = np.mean((arr[:, 2] == 0) & (arr[:, 3] == 0))
    g_th = 1 / (p + 1) ** 2 if p % 4 == 1 else 1 / (p * p + 1)
    check(f"[Computed] p={p}: beta(p) = {beta_obs:.6f} equals FS (2.2) {beta_th:.6f}", abs(beta_obs - beta_th) < 1e-12)
    check(f"[Computed] p={p}: g(p) = {g_obs:.6f} equals FS Lemma 2.8 {g_th:.6f}", abs(g_obs - g_th) < 1e-12)
    if p % 4 == 3:
        control(f"p={p}: pair density g(p) equals beta(p)^2 (independence of tangent coordinates)",
                abs(g_obs - beta_obs ** 2) < 1e-12, f"g={g_obs:.6f}, beta^2={beta_obs ** 2:.6f}")
    Adj = np.zeros((n, n))
    for u, w in edges:
        Adj[u, w] += 1
    sym = np.allclose(Adj, Adj.T)
    ev = np.sort(np.linalg.eigvalsh((Adj + Adj.T) / 2))[::-1]
    gap = 4 - ev[1]
    gaps.append(gap)
    print(f"  p={p}: Schreier graph on O_p: 4-regular, symmetric={sym}, top eigenvalues {ev[0]:.4f}, {ev[1]:.4f}; "
          f"gap 4-lambda_2 = {gap:.4f}; smallest eigenvalue {ev[-1]:.4f}")
    check(f"[Computed] p={p}: Schreier graph symmetric (generators are involutions), connected (gap > 0)",
          sym and gap > 1e-9)
print(f"  [Computed] gaps {['%.3f' % g for g in gaps]}: a finite list; it illustrates, it does not prove, the uniform gap"
      f" of Bourgain-Gamburd-Sarnak (quoted: Sarnak letter p. 4-5, (7'); Sarnak 2009 p. 23).")

# ----------------------------------------------------------------------------------------------------------------
# Part E: where the pair condition lives
# ----------------------------------------------------------------------------------------------------------------
print("\nPart E. The pair condition in Sarnak's construction, and the Z analogue")
XE = 10 ** 6
om = bigomega_table(XE)
# a prime circle in Bugeye: take the quadruple of the first prime circle > 20 found in part C (Bugeye)
curv, nbr, quad_of = gen_with_ids((-1, 2, 2, 3), 2000)
cid = next(i for i in range(4, len(curv)) if curv[i] > 20 and isp[curv[i]])
q, ids = quad_of[cid]
k = ids.index(cid)
a = q[k]
b, c, d = [q[j] for j in range(4) if j != k]
A0, Bxy, C0 = b + a, a + b + d - c, d + a
vals = np.array(form_values(A0, Bxy, C0, a, XE), dtype=np.int64)
vals = vals[vals >= 2]
nd = len(np.unique(vals))
primes_q = np.unique(vals[isp[vals]])
order_est = XE / math.log(XE) ** 1.5
print(f"  Fixed prime circle a = {a} (Bugeye, quadruple {q}); f_a = {A0}x^2 + {Bxy}xy + {C0}y^2, disc = "
      f"{Bxy * Bxy - 4 * A0 * C0}")
print(f"  [Computed] tangent circles with curvature <= {XE}: {len(vals)} (with multiplicity), {nd} distinct values;"
      f" distinct prime partners q: {len(primes_q)};  X/(log X)^(3/2) = {order_est:.0f};"
      f"  ratio = {len(primes_q) / order_est:.3f}")
dens = len(primes_q) * math.log(XE) / nd
print(f"  [Computed] (#prime partners) * log X / (#distinct tangent values) = {dens:.3f}  (the implied constant in"
      f" Iwaniec's >> X/(log X)^(3/2) depends on the form; here #values ~ X/a, so the ratio to X/(log X)^(3/2) is small)")
check("[Computed] the fixed circle a = 83 has >= 100 distinct prime partners below 10^6", len(primes_q) >= 100,
      f"{len(primes_q)}")
diffs = primes_q - a
print(f"  [Computed] q - a over prime partners: min {diffs.min()}, max {diffs.max()}, #distinct {len(np.unique(diffs))}"
      f"  (the shift q - p is not fixed)")
n_two = int(np.count_nonzero(np.abs(vals - a) == 2))
print(f"  [Computed] tangent circles with |curvature - a| = 2: {n_two} (finite: f_a(x,y) = 2a +- 2 has finitely many"
      f" solutions, f_a positive definite)")
check("[Computed] at most finitely many (here <= 12) tangent partners at distance 2 from the fixed circle",
      n_two <= 12, f"{n_two}")
lam_vals = np.where(om[vals] % 2 == 0, 1, -1)
frac_odd = float(np.mean(lam_vals == -1))
print(f"  [Computed] Liouville parity of tangent curvatures f_a(x,y) - a <= {XE}: fraction with Omega odd ="
      f" {frac_odd:.4f}")
check("[Computed] tangent-family curvatures are parity-balanced (|frac Omega odd - 1/2| < 0.05)",
      abs(frac_odd - 0.5) < 0.05, f"{frac_odd:.4f}")
# Z analogue: p+2 a sum of two squares vs p+2 prime
ps = np.nonzero(isp[: XE - 1])[0]
ps = ps[ps > 2]
n_ss = 0
m = ps + 2


def is_sum_two_squares_table(n):
    """r(n) > 0 table: n has no prime factor 3 mod 4 to an odd power."""
    ok = np.ones(n + 1, dtype=bool)
    pr = np.nonzero(sieve_primes(n))[0]
    r = int(math.isqrt(n))
    for p in pr[((pr % 4) == 3) & (pr > r)]:
        ok[int(p)::int(p)] = False  # p^2 > n: exponent of p is 0 or 1
    for p in pr[((pr % 4) == 3) & (pr <= r)]:
        p = int(p)
        # exponent parity of p in each multiple
        e = np.zeros(n + 1, dtype=np.int8)
        pk = p
        while pk <= n:
            e[pk::pk] += 1
            if pk > n // p:
                break
            pk *= p
        ok &= (e % 2 == 0)
    return ok


ss = is_sum_two_squares_table(XE + 2)
n_ss = int(np.count_nonzero(ss[m]))
n_tw = int(np.count_nonzero(isp[np.minimum(m, XE)] & (m <= XE)))
print(f"  [Computed] Z analogue, p <= {XE}: #{{p : p+2 = x^2+y^2}} = {n_ss}  vs  #{{p : p+2 prime}} = {n_tw};"
      f"  X/(log X)^(3/2) = {order_est:.0f}, X/(log X)^2 = {XE / math.log(XE) ** 2:.0f}")
check("[Computed] p+2 sum of two squares is more frequent than p+2 prime at 10^6 (half- vs one-dimensional)",
      n_ss > n_tw)
# [audit] the former control "prime curvatures are parity-balanced" is tautological (Omega(q) = 1 for every prime q);
# demoted to an info line. The sieve TARGET is m = q + a = f_a(x,y) (resp. p + 2 = x^2 + y^2 over Z), so the
# parity-blindness claim is tested on those values instead.
print("  [Info] Omega(q) = 1 for every prime partner q (tautological; no longer counted as a control)")
m_targets = primes_q + a
fo_t = float(np.mean(om[m_targets] % 2 == 1))
print(f"  [Computed] sieve targets m = q + a = f_a(x,y) for the {len(primes_q)} prime partners q: fraction Omega(m) odd ="
      f" {fo_t:.4f}")
check("[Computed] sieve targets q + a (q prime partner): both Omega-parities occur, each in >= 30%",
      0.3 <= fo_t <= 0.7, f"{fo_t:.4f}")
pz = ps[ss[m]]
fo_z = float(np.mean(om[np.minimum(pz + 2, XE)] % 2 == 1)) if pz.max() + 2 <= XE else float('nan')
share_pr = float(np.mean(isp[pz + 2])) if pz.max() + 2 <= XE else float('nan')
print(f"  [Computed] Z analogue targets p + 2 = x^2 + y^2 ({len(pz)} values): fraction Omega odd = {fo_z:.4f};"
      f" share of primes among them = {share_pr:.4f} (heuristically -> 0 like (log X)^(-1/2), so the 0.5 limit is slow)")
check("[Computed] Z targets p + 2 = x^2 + y^2: both Omega-parities occur, each in >= 30%", 0.3 <= fo_z <= 0.7,
      f"{fo_z:.4f}")

print("\n" + "=" * 100)
print(f"SUMMARY: {NPASS} PASS, {NFAIL} FAIL, runtime {time.time() - T0:.1f} s")
