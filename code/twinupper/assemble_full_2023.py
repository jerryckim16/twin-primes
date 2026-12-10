"""Session 96: fully interval evaluation of the constant (7.13) of Lichtman arXiv:2309.08522v1 by its own method
(theta = 7/32, alpha = 0, parameters (7.12)), with every input an arb enclosure:
  C = (G1 + ... + G8 - H2Wu + G(mu) * (I9 + ... + I15 + I16..21)) / (5 e^gamma)     (as in lichtman2023_assemble.py,
      which reproduces the notebook's 3.2289991 from the notebook inputs),
  G1 = 4 (1/rho' + R(rho')) + 1/tau1 + R(tau1),  G0 = -log(mu/rho')/rho' + R0,  G_{2,3,4} = G0 + G(rho, tau2, tau3),
  G5 = A^2/(2 rho') + J5 + R5,  G6,  G7 = log(tau1/rho')/rho' - 1/rho' + 1/tau1 + R7,
  G8 = log(mu/tau1)(1/rho' - 1/tau1) + J8 + R8,  G(mu) = 1/mu + R(mu),  A = log(mu/rho').
Sources of the enclosures:
  R0, R(mu): runs/s94/certify_*.out strips (Session 94, after its computation audit);
  R(rho'), R(tau1), R5, R7, R8: runs/s95/certify_*_K1_k0.out (Session 95, audited);
  G(rho), G(tau2), G(tau3): certify_Gbig_2023.I_enclosure (recomputed here, N = 4000, M = 20000; Session 94);
  J5, G6, J8, H2Wu: certify_2D_2023.py (recomputed here; Session 96);
  I9..I15: runs/s96/certify_I_*.out '# RESULT' lines (certify_I_2023.py, Session 96);
  I16..I21 (true values; the m = 1 four-prime terms, delta_16..19; Gamma_20, Gamma_21 empty): the certified range
      printed in lichtman_delta_arb_2023.out (Session 92, audited engine).
"""
import re, sys, glob
from flint import arb, ctx
ctx.prec = 128

RES = re.compile(r"# RESULT (\S+) strip (\S+): mid \[(\S+) \+/- \S+\] rad \[(\S+) \+/- (\S+)\]")


def strip_enc(fn, expect):
    m = RES.search(open(fn).read())
    assert m and m.group(2) == expect, (fn, m.group(2) if m else None)
    return arb(m.group(3)) + arb(0, float(arb(m.group(4)).upper()) * 1.000001 + float(m.group(5)))


R = {}
for w in ("R0", "Rmu"):
    R[w] = sum((strip_enc(f"../../runs/s94/certify_{w}_{s}.out", e) for s, e in
                zip(["K2_k0", "K4_k2", "K8_k6", "K16_k14", "K16_k15"], ["0/2", "2/4", "6/8", "14/16", "15/16"])), arb(0))
for w in ("Rrhop", "Rtau1", "R5", "R7", "R8"):
    R[w] = strip_enc(f"../../runs/s95/certify_{w}_K1_k0.out", "0/1")

import certify_2D_2023 as D2
D = {}
for name, g, lo, hi in (("J5", D2.g_J5, D2.mu, D2.t2), ("G6", D2.g_G6J8, D2.t2, D2.t3), ("J8", D2.g_G6J8, D2.mu, D2.t2)):
    D2.SLIVER.clear()
    pts = [(x, None) for x in D2.split_points(lo, hi)]
    D[name] = D2.integrate(g, pts) + arb(0, float(D2.sliver_bound(g).upper()))
D2.SLIVER.clear()
pts = D2.H_pieces(D2.mu, D2.rho)
D["H2Wu"] = D2.integrate(D2.g_H, pts) + arb(0, float(D2.sliver_bound(D2.g_H).upper()))
assert D2.checks()

from sieve_arb import SieveArb
import certify_Gbig_2023 as GB
S = SieveArb(N=4000, SMAX=24)
GBIG = {}
for name, c in (("rho", GB.rho), ("tau2", GB.t2), ("tau3", GB.t3)):
    GBIG[name] = -(c / GB.mu).log() / GB.rhop + GB.I_enclosure(S, c, 20000)

IFILE = sys.argv[1] if len(sys.argv) > 1 else "../../runs/s96/certify_I_N4000_b1e-6.out"
txt = open(IFILE).read()
I = {}
for m in re.finditer(r"# RESULT I(\d+): mid \[(\S+) \+/- (\S+)\] rad \[(\S+) \+/- (\S+)\]", txt):
    I[int(m.group(1))] = arb(m.group(2)) + arb(0, float(m.group(3)) + float(arb(m.group(4)).upper()) * 1.000001 + float(m.group(5)))
assert sorted(I) == list(range(9, 16)), sorted(I)
m = re.search(r"sum delta_16\.\.19 in \[(\S+), (\S+)\]", open("lichtman_delta_arb_2023.out").read())
d_lo, d_hi = m.group(1), m.group(2)
# the printed decimal endpoints are rounded to 10 significant digits: widen by 1 unit in the last place
DELTA = arb(d_lo).union(arb(d_hi)) + arb(0, 1e-12)

rhop, t1, mu = arb("0.12313"), arb("0.163"), arb("0.210")
A = (mu / rhop).log(); a = (mu / t1).log()
G0 = -A / rhop + R["R0"]
Gmu = 1 / mu + R["Rmu"]
G = {1: 4 * (1 / rhop + R["Rrhop"]) + 1 / t1 + R["Rtau1"],
     2: G0 + GBIG["rho"], 3: G0 + GBIG["tau2"], 4: G0 + GBIG["tau3"],
     5: A * A / (2 * rhop) + D["J5"] + R["R5"], 6: D["G6"],
     7: (t1 / rhop).log() / rhop - 1 / rhop + 1 / t1 + R["R7"],
     8: a * (1 / rhop - 1 / t1) + D["J8"] + R["R8"]}
NBG = {1: 38.92153879289572, 2: -5.8046504093144335, 3: -4.108577704657806, 4: -5.170660107424169,
       5: 1.8768184980381026, 6: 0.6366961367656676, 7: 0.4287991197462908, 8: 0.9286824274380787}
PRT = {1: "38.9215", 2: "-5.80465", 3: "-4.10858", 4: "-5.17066", 5: "1.87682", 6: "0.636696", 7: "0.428799", 8: "0.928682"}
for n in G:
    print(f"G{n} in [{float(G[n].lower()):.9f}, {float(G[n].upper()):.9f}]  notebook {NBG[n]:.9f} "
          f"{'excluded' if not G[n].overlaps(arb(NBG[n])) else 'inside'}  printed {PRT[n]}")
print(f"G(mu) in [{float(Gmu.lower()):.9f}, {float(Gmu.upper()):.9f}]  (printed <= 5.90044)")
print(f"H2Wu in {D['H2Wu'].str(15, radius=True)}  (printed >= 0.019309)")
SG = sum(G.values(), arb(0))
SI15 = sum(I.values(), arb(0))
print(f"sum G1..G8 in [{float(SG.lower()):.8f}, {float(SG.upper()):.8f}]  (printed <= 27.7086)")
print(f"sum I9..I15 in [{float(SI15.lower()):.10f}, {float(SI15.upper()):.10f}]  (notebook 0.1797721425; P1 0.1797725427)")
print(f"I16..I21 (true) in [{float(DELTA.lower()):.10f}, {float(DELTA.upper()):.10f}]")
c5 = 5 * arb.const_euler().exp()
C = (SG - D["H2Wu"] + Gmu * (SI15 + DELTA)) / c5
print(f"(7.13) by the paper's method, all inputs interval: C in [{float(C.lower()):.8f}, {float(C.upper()):.8f}]")
print(f"C > 3.2290 certified: {C > arb('3.2290')};  C > 3.22904 certified: {C > arb('3.22904')}")
print(f"lower endpoint (9 d.p., rounded down): {float(C.lower()) - 5e-10:.9f}")
