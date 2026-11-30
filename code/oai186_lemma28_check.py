#!/usr/bin/python3
"""Independent exact check of Lemma 2.8 ("Mass of the minorant") of
OpenAI, "Numerical certificate for prime gaps at most 186",
code/third_party/openai186/short_gaps_numerics.pdf, printed pp. 22-23, (2.36),
with the exceptional sums b1, b2 of the main paper [8] "Improved short gaps
between primes", printed pp. 11-12, (2.19)-(2.23), Prop. 2.21.

Claim (2.36):  0 <= kappa_true <= 146365385252734375/15379362287924882625792 < 1/50000,
via  kappa_j = t^4 * int_{P_j} dz / prod_i alpha_i(z),  alpha_i = 1/5 + t z_i,
     t = 481/100000, xi = 9519/50000, prod alpha >= xi^4 (1 - 4 xi),
     vol(P1) = 125/864, vol(P2) = 3125/576.

Written from the two PDFs only; the authors' script was NOT opened before this
program and its output were final.  All decisions use exact rationals
(fractions.Fraction) or exact integer lattice-point counts (numpy int64, values
far below 2^63).  Run:  /usr/bin/python3 -I code/oai186_lemma28_check.py

Sections
  A  constants of [8, (2.19)] and the substitution alpha = 1/5 + t z: every
     defining inequality of b1 (2.20) and b2 (2.21) is mapped exactly to z
     coordinates and compared with the stated P1, P2; the dropped upper bounds.
  B  independent vertex enumeration (all 4-subsets of constraints), for the
     constraint systems derived from (2.20)/(2.21) and for P1/P2 as printed;
     comparison with the printed vertex tables (order included).
  C  volume, two independent exact methods: (i) recursive pulling
     triangulation from every vertex as apex; (ii) Ehrhart polynomial from
     exact lattice-point counts of dilates k*D*P, k = 0..5.
  D  the printed triangulations: simplex volumes |det|/4!, facet-coning
     structure, pairwise interior-disjointness, sum.
  E  product lower bound xi^4(1-4xi) (vertices of {alpha >= xi, sum = 1}; all
     vertices of P1, P2), and the final rational (2.36) and "< 1/50000".
  F  (extra, Computed) rigorous two-sided enclosure of the actual integrals
     kappa_1, kappa_2 by longest-edge bisection.
  N  negative controls that must fail.
"""
import itertools
import math
import resource
import sys
import time
from fractions import Fraction as Fr

import numpy as np

T0 = time.time()
NCHECK = 0
NFAIL = 0


def check(cond, msg):
    global NCHECK, NFAIL
    NCHECK += 1
    if not cond:
        NFAIL += 1
        print("FAIL:", msg)
    return cond


def say(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- A: constants
say("== A. constants and the substitution alpha = 1/5 + t z ==")
a_s = Fr(40481, 100000)
b_s = Fr(59519, 100000)
c_s = Fr(33856, 100000)
xi_s = Fr(19038, 100000)
u_s = Fr(23848, 100000)
check(b_s == 1 - a_s, "b* = 1 - a*")
check(xi_s == 1 - 2 * a_s, "xi* = 1 - 2a*")
check(u_s == 1 - 4 * xi_s, "u* = 1 - 4xi*")
t = Fr(481, 100000)
xi = Fr(9519, 50000)
check(xi == xi_s, "Lemma 2.8 xi equals xi* of [8,(2.19)]")
check(t == (Fr(1, 5) - xi) / 2, "t = (1/5 - xi)/2, so alpha >= xi <=> z >= -2")
say("  a*=%s b*=%s xi*=%s u*=%s t=%s" % (a_s, b_s, xi_s, u_s, t))


def to_z(coef, rhs):
    """sum coef[i] alpha_i >= rhs  ->  sum coef[i] z_i >= rhs' (exact)."""
    s = sum(coef.values())
    return dict(coef), (rhs - Fr(s, 5)) / t


# Inequalities as ({index: coeff}, rhs) meaning sum coeff*alpha >= rhs (strict
# inequalities closed: boundaries have measure zero).
B1_ALPHA = [  # (2.20), indices 1..4, m5 = p5 prime (Prop. 2.21), alpha5 >= alpha4 from psi(m5, p4)
    ({4: 1}, xi_s, "xi* <= alpha4"),
    ({3: 1, 4: -1}, Fr(0), "alpha4 < alpha3"),
    ({2: 1, 3: -1}, Fr(0), "alpha3 < alpha2"),
    ({1: 1, 2: -1}, Fr(0), "alpha2 < alpha1"),
    ({1: -1}, -a_s, "alpha1 < a*"),
    ({1: -1, 2: -1}, -a_s, "alpha1+alpha2 < a*"),
    ({2: 1, 3: 1, 4: 1}, b_s, "alpha2+alpha3+alpha4 > b*"),
    ({5: 1, 4: -1}, Fr(0), "psi(m5,p4): alpha5 >= alpha4"),
]
B2_ALPHA = []  # (2.21), indices 2..6
for i in range(2, 7):
    B2_ALPHA.append(({i: 1}, xi_s, "xi* <= alpha%d" % i))
    B2_ALPHA.append(({i: -1}, -u_s, "alpha%d <= u*" % i))
B2_ALPHA += [
    ({2: 1, 3: -1}, Fr(0), "alpha2 > alpha3"),
    ({4: 1, 3: -1}, Fr(0), "alpha4 > alpha3"),
    ({2: -1, 4: -1}, -a_s, "alpha2+alpha4 < a*"),
    ({2: 1, 3: 1, 5: 1}, b_s, "alpha2+alpha3+alpha5 > b*"),
    ({6: 1, 5: -1}, Fr(0), "alpha6 >= alpha5"),
]

# P1, P2 exactly as printed on p. 22 (z-form, sum coeff*z >= rhs)
P1_PRINTED = [({i: 1}, Fr(-2)) for i in range(1, 6)] + [
    ({1: 1, 2: -1}, Fr(0)), ({2: 1, 3: -1}, Fr(0)), ({3: 1, 4: -1}, Fr(0)),
    ({5: 1, 4: -1}, Fr(0)), ({1: -1, 2: -1}, Fr(-1)), ({2: 1, 3: 1, 4: 1}, Fr(-1))]
P2_PRINTED = [({i: 1}, Fr(-2)) for i in range(2, 7)] + [
    ({2: 1, 3: -1}, Fr(0)), ({4: 1, 3: -1}, Fr(0)), ({6: 1, 5: -1}, Fr(0)),
    ({2: -1, 4: -1}, Fr(-1)), ({2: 1, 3: 1, 5: 1}, Fr(-1))]


def mapped(system):
    out = []
    for coef, rhs, name in system:
        c, r = to_z(coef, rhs)
        out.append((c, r, name))
    return out


B1_Z = mapped(B1_ALPHA)
B2_Z = mapped(B2_ALPHA)
for c, r, name in B1_Z + B2_Z:
    say("  %-32s ->  %s >= %s" % (name, " + ".join("%d*z%d" % (v, k) for k, v in sorted(c.items())), r))


def norm(c):
    return tuple(sorted((k, v) for k, v in c.items() if v))


# every printed constraint is (equal to) a mapped one, or implied (z_i >= -2 for
# the ordered / psi-bounded coordinates: checked in B through equal vertex sets)
for sysz, printed, nm, ub in ((B1_Z, P1_PRINTED, "P1", {norm({1: -1}): -Fr(20481, 481)}),
                              (B2_Z, P2_PRINTED, "P2", {norm({i: -1}): Fr(-8) for i in range(2, 7)})):
    mset = {(norm(c), r) for c, r, _ in sysz}
    pset = {(norm(c), r) for c, r in printed}
    for key in pset - mset:
        check(key[1] == -2 and len(key[0]) == 1, "%s printed constraint %s not from (2.2x) must be an implied z>=-2" % (nm, key))
    extra = mset - pset
    check(extra == {(k, v) for k, v in ub.items()},
          "%s: mapped constraints absent from the printed list are exactly the upper bounds %s (got %s)" % (nm, ub, extra))
    say("  %s: printed-only constraints %d (implied z>=-2), dropped upper bounds %s" %
        (nm, len(pset - mset), sorted((str(dict(k)), str(v)) for k, v in extra)))


# ---------------------------------------------------------------- B: vertices
say("== B. vertex enumeration ==")


def reduce_sys(system, idx):
    """Eliminate the last index via sum z = 0. Returns [(vec4, rhs)]."""
    last = idx[-1]
    free = idx[:-1]
    out = []
    for item in system:
        c, r = item[0], item[1]
        cl = c.get(last, 0)
        out.append((tuple(Fr(c.get(j, 0) - cl) for j in free), Fr(r)))
    return out


def solve(A, b):
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        M[col] = [x / p for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return tuple(M[i][n] for i in range(n))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def vertices(cons):
    vs = set()
    for sub in itertools.combinations(range(len(cons)), 4):
        x = solve([cons[i][0] for i in sub], [cons[i][1] for i in sub])
        if x is None:
            continue
        if all(dot(c, x) >= r for c, r in cons):
            vs.add(x)
    return sorted(vs)


def fmt(v):
    return "(" + ", ".join(str(x) for x in v) + ")"


V1_PRINTED = [(-Fr(1, 3),) * 4, (0, 0, 0, 0), (Fr(1, 2), Fr(1, 2), -Fr(3, 4), -Fr(3, 4)),
              (Fr(1, 2), Fr(1, 2), -Fr(1, 3), -Fr(1, 3)), (Fr(1, 2), Fr(1, 2), Fr(1, 2), -2),
              (Fr(1, 2), Fr(1, 2), Fr(1, 2), -Fr(3, 4)), (Fr(4, 3), -Fr(1, 3), -Fr(1, 3), -Fr(1, 3))]
V2_PRINTED = [(-2, -2, -2, 3), (-Fr(1, 3), -Fr(1, 3), Fr(4, 3), -Fr(1, 3)), (Fr(1, 2), -2, Fr(1, 2), Fr(1, 2)),
              (Fr(1, 2), Fr(1, 2), Fr(1, 2), -2), (Fr(1, 2), Fr(1, 2), Fr(1, 2), -Fr(3, 4)),
              (3, -2, -2, -2), (3, -2, -2, Fr(1, 2))]
V1_PRINTED = [tuple(Fr(x) for x in v) for v in V1_PRINTED]
V2_PRINTED = [tuple(Fr(x) for x in v) for v in V2_PRINTED]

POLY = {}
for nm, sysz, printed, idx, vp in (("P1", B1_Z, P1_PRINTED, [1, 2, 3, 4, 5], V1_PRINTED),
                                   ("P2", B2_Z, P2_PRINTED, [2, 3, 4, 5, 6], V2_PRINTED)):
    full = reduce_sys(sysz, idx)                     # from (2.20)/(2.21), with upper bounds
    nobd = reduce_sys([s for s in sysz if not (len(s[0]) == 1 and list(s[0].values())[0] < 0)], idx)
    prnt = reduce_sys(printed, idx)
    Vf, Vn, Vp = vertices(full), vertices(nobd), vertices(prnt)
    check(Vf == Vn, "%s: upper bounds redundant (same vertex set with/without)" % nm)
    # boundedness without upper bounds: z_j >= -2 for all 5 coordinates and sum 0 => z_j <= 8
    check(Vf == Vp, "%s: printed constraint list gives the same polytope" % nm)
    check(sorted(vp) == Vf, "%s: printed vertex table equals the enumerated vertex set" % nm)
    check(len(set(vp)) == len(vp), "%s: printed vertices distinct" % nm)
    # each printed vertex: feasible and exactly determined by its tight constraints (rank 4)
    for i, v in enumerate(vp):
        tight = [c for c, r in full if dot(c, v) == r]
        rk = np.linalg.matrix_rank(np.array([[float(x) for x in c] for c in tight])) if tight else 0
        check(all(dot(c, v) >= r for c, r in full) and rk == 4, "%s vertex %d %s is a vertex" % (nm, i, fmt(v)))
    # strict upper-bound slack: max z over vertices (incl. eliminated coordinate)
    mx = max(max(max(v), -sum(v)) for v in Vf)
    say("  %s: %d vertices (derived=%d, printed-system=%d, table=%d); max z_i over P = %s" %
        (nm, len(Vf), len(Vf), len(Vp), len(vp), mx))
    POLY[nm] = dict(cons=full, nobd=nobd, V=Vf, Vp=vp, idx=idx)
check(max(max(max(v), -sum(v)) for v in POLY["P1"]["V"]) < Fr(20481, 481), "P1: z1 < 20481/481 strictly")
check(max(max(max(v), -sum(v)) for v in POLY["P2"]["V"]) < 8, "P2: z_i < 8 strictly")


# ---------------------------------------------------------------- C: volume
say("== C. volumes ==")


def rank(vecs):
    M = [list(v) for v in vecs]
    rk, col, ncol = 0, 0, (len(M[0]) if M else 0)
    while rk < len(M) and col < ncol:
        piv = next((r for r in range(rk, len(M)) if M[r][col] != 0), None)
        if piv is None:
            col += 1
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(len(M)):
            if r != rk and M[r][col] != 0:
                f = M[r][col] / M[rk][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
        col += 1
    return rk


def det(M):
    M = [list(r) for r in M]
    n, d = len(M), Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return Fr(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return d


def simplex_vol(pts):
    p0 = pts[0]
    return abs(det([[a - b for a, b in zip(p, p0)] for p in pts[1:]])) / 24


def make_triangulator(V, cons, apex_rule):
    tight = [frozenset(i for i, v in enumerate(V) if dot(c, v) == r) for c, r in cons]

    def dim(S):
        S = sorted(S)
        return rank([[a - b for a, b in zip(V[i], V[S[0]])] for i in S[1:]]) if len(S) > 1 else 0

    def tri(face, d, top_apex=None):
        if d == 0:
            return [tuple(face)]
        apex = top_apex if top_apex is not None else apex_rule(face)
        facets = set()
        for T in tight:
            F = face & T
            if F != face and len(F) >= d and dim(F) == d - 1:
                facets.add(F)
        out = []
        for F in facets:
            if apex in F:
                continue
            for s in tri(F, d - 1):
                out.append((apex,) + s)
        return out
    return tri


VOL = {}
TRI = {}
for nm in ("P1", "P2"):
    V, cons = POLY[nm]["V"], POLY[nm]["cons"]
    allv = frozenset(range(len(V)))
    vols = set()
    for rule_name, rule in (("min", min), ("max", max)):
        tri = make_triangulator(V, cons, rule)
        for apex in range(len(V)):
            simp = tri(allv, 4, apex)
            vol = sum(simplex_vol([V[i] for i in s]) for s in simp)
            vols.add(vol)
            if rule_name == "max" and apex == len(V) - 1:
                TRI[nm] = simp
    check(len(vols) == 1, "%s: pulling-triangulation volume independent of apex (%s)" % (nm, vols))
    VOL[nm] = vols.pop()
    say("  %s: pulling triangulation volume = %s (all %d apices x 2 recursion rules agree)" % (nm, VOL[nm], len(V)))


def ehrhart_count(cons, V, k, D):
    """Exact number of integer points y with c.y >= k*D*r for all (c, r)."""
    if k == 0:
        return 1
    s = k * D
    lo = [math.floor(min(v[j] for v in V) * s) for j in range(4)]
    hi = [math.ceil(max(v[j] for v in V) * s) for j in range(4)]
    ints = []
    for c, r in cons:
        den = math.lcm(*[x.denominator for x in c])
        ci = [int(x * den) for x in c]
        ints.append((ci, math.ceil(r * s * den)))  # ci.y >= ceil(...) as ci.y is an integer
    y2, y3 = np.meshgrid(np.arange(lo[1], hi[1] + 1, dtype=np.int64),
                         np.arange(lo[2], hi[2] + 1, dtype=np.int64), indexing="ij")
    total = 0
    for y1 in range(lo[0], hi[0] + 1):
        L = np.full(y2.shape, lo[3], dtype=np.int64)
        H = np.full(y2.shape, hi[3], dtype=np.int64)
        ok = np.ones(y2.shape, dtype=bool)
        for ci, R in ints:
            rest = ci[0] * y1 + ci[1] * y2 + ci[2] * y3
            need = R - rest  # ci[3]*y4 >= need
            if ci[3] == 0:
                ok &= need <= 0
            elif ci[3] > 0:
                L = np.maximum(L, -((-need) // ci[3]))
            else:
                H = np.minimum(H, floor_div_neg(need, ci[3]))
        cnt = np.where(ok, np.maximum(H - L + 1, 0), 0)
        total += int(cnt.sum())
    return total


def floor_div_neg(need, c):
    """floor(need / c) for c < 0, exact integers: c*y >= need <=> y <= floor(need/c)."""
    return np.floor_divide(-need, -c)


def lagrange_leading_and_eval(xs, ys, x_eval):
    n = len(xs)
    lead = Fr(0)
    val = Fr(0)
    for i in range(n):
        den = Fr(1)
        num_eval = Fr(1)
        for j in range(n):
            if j != i:
                den *= xs[i] - xs[j]
                num_eval *= x_eval - xs[j]
        lead += Fr(ys[i]) / den
        val += Fr(ys[i]) * num_eval / den
    return lead, val


for nm in ("P1", "P2"):
    V, cons = POLY[nm]["V"], POLY[nm]["cons"]
    D = math.lcm(*[x.denominator for v in V for x in v])
    counts = [ehrhart_count(cons, V, k, D) for k in range(0, 6)]
    lead, pred5 = lagrange_leading_and_eval(list(range(5)), counts[:5], 5)
    volE = lead / D ** 4
    check(pred5 == counts[5], "%s: Ehrhart degree-4 fit predicts the k=5 count" % nm)
    check(volE == VOL[nm], "%s: Ehrhart volume equals triangulation volume" % nm)
    say("  %s: D=%d, L(kDP) for k=0..5 = %s; Ehrhart volume = %s" % (nm, D, counts, volE))
check(VOL["P1"] == Fr(125, 864), "vol(P1) = 125/864 as printed")
check(VOL["P2"] == Fr(3125, 576), "vol(P2) = 3125/576 as printed")

# ---------------------------------------------------------------- D: printed triangulations
say("== D. printed triangulations ==")
PRINTED_SIMP = {"P1": [("01356", Fr(125, 5184)), ("02356", Fr(625, 20736)), ("02456", Fr(625, 6912))],
                "P2": [("01256", Fr(625, 288)), ("01346", Fr(625, 576)), ("01356", Fr(625, 288))]}


def separated(S, T, Vp):
    """True if some facet hyperplane of S or T weakly separates the two simplices."""
    for A, B in ((S, T), (T, S)):
        for drop in range(5):
            F = [Vp[i] for k, i in enumerate(A) if k != drop]
            opp = Vp[A[drop]]
            # normal n with n.(F_j - F_0) = 0: solve via cofactors of the 3x4 matrix
            rows = [[a - b for a, b in zip(F[j], F[0])] for j in range(1, 4)]
            n = [(-1) ** col * det([[r[c] for c in range(4) if c != col] for r in rows]) for col in range(4)]
            s_opp = dot(n, [a - b for a, b in zip(opp, F[0])])
            if s_opp == 0:
                continue
            if all(dot(n, [a - b for a, b in zip(Vp[i], F[0])]) * s_opp <= 0 for i in B):
                return True
    return False


for nm in ("P1", "P2"):
    Vp, cons = POLY[nm]["Vp"], POLY[nm]["cons"]
    tot = Fr(0)
    simps = []
    for code, v in PRINTED_SIMP[nm]:
        S = [int(ch) for ch in code]
        vol = simplex_vol([Vp[i] for i in S])
        check(vol == v, "%s simplex %s volume %s (printed %s)" % (nm, code, vol, v))
        check(S[0] == 0, "%s simplex %s contains the zeroth vertex" % (nm, code))
        facet = [c for c, r in cons if all(dot(c, Vp[i]) == r for i in S[1:]) and dot(c, Vp[0]) != r]
        check(len(facet) >= 1, "%s simplex %s: other four vertices lie on a facet missing v0" % (nm, code))
        tot += vol
        simps.append(S)
        say("  %s %s: |det|/24 = %s" % (nm, code, vol))
    for S, T in itertools.combinations(simps, 2):
        check(separated(S, T, Vp), "%s: simplices %s, %s have disjoint interiors" % (nm, S, T))
    check(tot == VOL[nm], "%s: printed simplex volumes sum to the independent volume" % nm)
    say("  %s: sum = %s" % (nm, tot))

# ---------------------------------------------------------------- E: product bound and (2.36)
say("== E. product bound and the rational (2.36) ==")
pmin = xi ** 4 * (1 - 4 * xi)
check(1 - 4 * xi >= xi, "1-4xi >= xi (so (xi,xi,xi,xi,1-4xi) is in the simplex)")
for k in range(5):  # vertices of {alpha_i >= xi, sum = 1}: one coordinate 1-4xi, others xi
    a = [xi] * 5
    a[k] = 1 - 4 * xi
    check(math.prod(a) == pmin and sum(a) == 1, "simplex vertex %d has product xi^4(1-4xi)" % k)
# exchange step of the proof: x, y > xi, x + y = s fixed: (x - e)(y + e) <= x y for e >= 0, x <= y
for x, y in ((Fr(1, 5), Fr(1, 4)), (xi + Fr(1, 1000), u_s)):
    for e in (Fr(0), Fr(1, 10000), x - xi):
        check((x - e) * (y + e) <= x * y, "exchange step x=%s y=%s e=%s" % (x, y, e))


def alphas(nm, v):
    z = list(v) + [-sum(v)]
    return [Fr(1, 5) + t * zi for zi in z]


PMINV = {}
for nm in ("P1", "P2"):
    prods = [math.prod(alphas(nm, v)) for v in POLY[nm]["V"]]
    for v, p in zip(POLY[nm]["V"], prods):
        check(p >= pmin, "%s vertex %s: prod alpha >= xi^4(1-4xi)" % (nm, fmt(v)))
        check(min(alphas(nm, v)) >= xi, "%s vertex %s: all alpha >= xi" % (nm, fmt(v)))
    PMINV[nm] = min(prods)
    say("  %s: min over vertices of prod alpha = %.9e (xi^4(1-4xi) = %.9e)" % (nm, PMINV[nm], pmin))

BOUND_PRINTED = Fr(146365385252734375, 15379362287924882625792)
bound = t ** 4 / pmin * (VOL["P1"] + VOL["P2"])
check(bound == BOUND_PRINTED, "t^4/(xi^4(1-4xi)) (vol P1 + vol P2) = printed rational")
check(BOUND_PRINTED.numerator == 146365385252734375 and BOUND_PRINTED.denominator == 15379362287924882625792,
      "printed rational is in lowest terms")
check(BOUND_PRINTED < Fr(1, 50000), "printed rational < 1/50000")
k1u = t ** 4 / pmin * VOL["P1"]
k2u = t ** 4 / pmin * VOL["P2"]
say("  bound = %s = %.10e ; 1/50000 = 2e-5 ; ratio = %.6f" % (bound, bound, bound * 50000))
say("  parts: P1 %.6e, P2 %.6e" % (k1u, k2u))
tighter = t ** 4 * (VOL["P1"] / PMINV["P1"] + VOL["P2"] / PMINV["P2"])
check(tighter <= bound, "vertex-min product bound is at least as good")
say("  using min over each polytope's vertices (log-concavity): %.10e" % tighter)

# ---------------------------------------------------------------- F: enclosure of the true integrals
say("== F. rigorous enclosure of kappa_1, kappa_2 (longest-edge bisection) ==")
LEVELS = 11


def enclose(nm, levels):
    V = POLY[nm]["V"]
    stack = [([V[i] for i in s], 0) for s in TRI[nm]]
    lo = hi = Fr(0)
    nleaf = 0
    while stack:
        pts, lev = stack.pop()
        if lev < levels:
            best, bi, bj = -1, 0, 1
            for i, j in itertools.combinations(range(5), 2):
                d2 = sum((a - b) ** 2 for a, b in zip(pts[i], pts[j]))
                if d2 > best:
                    best, bi, bj = d2, i, j
            mid = tuple((a + b) / 2 for a, b in zip(pts[bi], pts[bj]))
            p1 = list(pts); p1[bi] = mid
            p2 = list(pts); p2[bj] = mid
            stack.append((p1, lev + 1)); stack.append((p2, lev + 1))
            continue
        vol = simplex_vol(pts)
        al = [alphas(nm, p) for p in pts]
        pmn = min(math.prod(a) for a in al)              # log-concave: min at a vertex
        pmx = math.prod(max(a[i] for a in al) for i in range(5))  # alpha_i linear
        lo += vol / pmx
        hi += vol / pmn
        nleaf += 1
    return t ** 4 * lo, t ** 4 * hi, nleaf


KAP = {}
for nm in ("P1", "P2"):
    lo, hi, nl = enclose(nm, LEVELS)
    check(0 < lo <= hi, "%s enclosure ordered" % nm)
    check(hi <= t ** 4 / pmin * VOL[nm], "%s: true-integral upper bound below the lemma's part" % nm)
    KAP[nm] = (lo, hi)
    say("  kappa_%s in [%.8e, %.8e]  (%d simplices); lemma's part %.8e" % (nm[1], lo, hi, nl, t ** 4 / pmin * VOL[nm]))
klo = KAP["P1"][0] + KAP["P2"][0]
khi = KAP["P1"][1] + KAP["P2"][1]
check(khi < bound, "enclosure of kappa_1 + kappa_2 below the printed bound")
say("  kappa_1 + kappa_2 in [%.8e, %.8e]; printed bound / upper = %.6f" % (klo, khi, bound / khi))

# ---------------------------------------------------------------- N: negative controls
say("== N. negative controls (each must fail) ==")
NCTRL = 0
NCTRL_OK = 0


def control(claim, msg):
    """claim: the truth value of a deliberately wrong statement; it must be False."""
    global NCTRL, NCTRL_OK
    NCTRL += 1
    NCTRL_OK += (not claim)
    say("  control %-62s %s" % (msg, "fails as expected" if not claim else "DID NOT FAIL"))


t2 = Fr(482, 100000)
control(t2 ** 4 / pmin * (VOL["P1"] + VOL["P2"]) == BOUND_PRINTED, "t = 482/100000 reproduces (2.36)")
control(t ** 4 / (xi ** 5) * (VOL["P1"] + VOL["P2"]) == BOUND_PRINTED, "product bound xi^5 reproduces (2.36)")
bad = list(V1_PRINTED); bad[3] = (Fr(1, 2), Fr(1, 2), -Fr(1, 3), -Fr(1, 4))
control(sorted(bad) == POLY["P1"]["V"], "perturbed vertex v3 of P1 is in the vertex set")
control(Fr(126, 5184) + Fr(625, 20736) + Fr(625, 6912) == VOL["P1"], "simplex volume 126/5184 sums to vol(P1)")
nopsi = [s for s in POLY["P1"]["cons"] if s[0] != reduce_sys([({5: 1, 4: -1}, 0)], [1, 2, 3, 4, 5])[0][0]]
Vn = vertices(nopsi)
vn = sum(simplex_vol([Vn[i] for i in s]) for s in make_triangulator(Vn, nopsi, min)(frozenset(range(len(Vn))), 4))
control(vn == VOL["P1"], "dropping psi(m5,p4) (alpha5>=alpha4) leaves vol(P1)")
say("    (vol without alpha5 >= alpha4: %s)" % vn)
control(all(math.prod(alphas("P1", v)) >= Fr(1, 5) ** 5 for v in POLY["P1"]["V"]), "prod alpha >= (1/5)^5 on P1")
c, r = to_z({1: -1, 2: -1}, -Fr(4049, 10000))
control(r == -1, "a* = 0.4049 still maps to z1 + z2 <= 1")
control(BOUND_PRINTED < Fr(1, 200000), "printed bound < 1/200000")
control(simplex_vol([V1_PRINTED[i] for i in (0, 1, 4, 5, 6)]) + Fr(625, 20736) + Fr(625, 6912) == VOL["P1"],
        "swapped simplex 01456 for 01356 keeps the P1 sum")
lo_b, hi_b, _ = enclose("P1", 2)
control(hi_b < KAP["P1"][0] or lo_b > KAP["P1"][1], "coarse (level 2) enclosure disjoint from fine one")
check(NCTRL_OK == NCTRL, "all negative controls fail as expected")

# ---------------------------------------------------------------- summary
rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
say("== SUMMARY ==")
say("checks %d, failures %d, controls %d/%d failed as expected, runtime %.1f s, peak RSS %.0f MB" %
    (NCHECK, NFAIL, NCTRL_OK, NCTRL, time.time() - T0, rss))
sys.exit(1 if NFAIL else 0)
