"""Audit (S94 interval audit): instrument certify_R_2023.integrate.
 (1) record every certified structure whose breakpoint list does not run from eps to u (Z[0] != eps or Z[-1] != u);
     for such polygons, compute max over vertices of |Z[-1] - u| (the uncovered / over-covered v-range);
 (2) for a sample of certified polygons compare g(centroid) from the exact-v formula with the float Program 1
     inner_v(eps, u, t, u)/(t u) (lichtman2023_Gn.py).
usage: python3 audit_R_coverage.py WHICH N BUDGET [K k]"""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import certify_R_2023 as C
import lichtman2023_Gn as P1
import numpy as np, sieve_functions as SF
P1.f_fast = lambda s: SF.f(np.atleast_1d(np.asarray(s, dtype=float)))  # accurate Chebyshev f, not the Hermite table
from fractions import Fraction as Fr

bad = []
samples = []
orig_certify = C.certify
rng = random.Random(1)


def certify(Z, ACT, V):
    kinds = orig_certify(Z, ACT, V)
    if Z[0] != C.A(C.eps) or Z[-1] != C.U_:
        gaps = [C.aval(C.asub(C.U_, Z[-1]), t, u) for t, u in V]
        bad.append((float(min(gaps)), float(max(gaps)), Z[-1], V))
    if rng.random() < 0.01:
        samples.append((Z, ACT, kinds, V))
    return kinds


C.certify = certify

which, N, budget = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
K = int(sys.argv[4]) if len(sys.argv) > 4 else 1
k = int(sys.argv[5]) if len(sys.argv) > 5 else 0
S = C.SieveArb(N=N, SMAX=24)
PF = C.PhiFun(S)
V0 = {"R0": [(C.rhop, C.eps), (C.mu, C.eps), (C.mu, C.rhop), (C.rhop, C.rhop)],
      "Rmu": [(C.eps, C.eps), (C.mu, C.eps), (C.mu, C.mu)],
      "Rrhop": [(C.eps, C.eps), (C.rhop, C.eps), (C.rhop, C.rhop)]}[which]
if K > 1:
    ts = [p[0] for p in V0]; ta, tb = min(ts), max(ts)
    a_, b_ = ta + (tb - ta) * Fr(k, K), ta + (tb - ta) * Fr(k + 1, K)
    if k > 0: V0 = C.cut(V0, C.A(-a_, 1, 0))[1]
    if k < K - 1: V0 = C.cut(V0, C.A(-b_, 1, 0))[0]
tot, st, tiny = C.integrate(V0, PF, Fr(budget))
print(which, K, k, "total", tot.str(12, radius=True), st)
print("structures with Z not spanning [eps,u]:", len(bad))
for lo, hi, z, V in bad[:10]:
    print("   u - Z[-1] over vertices in [%.3e, %.3e]" % (lo, hi), "Z[-1] =", z)
md = 0.0
for Z, ACT, kinds, V in samples[:300]:
    area, (ct, cu), _, _ = C.poly_moments(V)
    g = C.g_jet(Z, ACT, kinds, C.farb(ct), C.farb(cu), PF).v
    t, u = float(ct), float(cu)
    gf = P1.inner_v(float(C.eps), u, t, u) / (t * u)
    d = abs(float(g.mid()) - gf)
    md = max(md, d / max(1.0, abs(gf)))
    if not g.contains(C.arb(repr(gf))):
        nout = globals().get("nout", 0) + 1; globals()["nout"] = nout
        if nout <= 3: print("   float g not in arb ball:", g.str(15, radius=True), gf)
print("sampled", min(300, len(samples)), "centroids: max rel |g_arb - g_float| =", md, " not contained:", globals().get("nout", 0))
