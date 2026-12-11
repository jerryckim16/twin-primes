"""Session 99 (research run, 11 Dec 2026): fully interval evaluation, by Lichtman's method (7.13), of Pascadi's
theta = 0 constant (arXiv:2505.00653v2, Cor. 1.4: stated 3.203, printed 3.20254), every input an arb enclosure:
  C = (G1 + ... + G8 - H2Wu + G(mu) * (I9 + ... + I15 + I16..21)) / (5 e^gamma),
  G1 = 4 (1/rho' + R(rho')) + 1/tau1 + R(tau1),  G0 = -log(mu/rho')/rho' + R0,  G_{2,3,4} = G0 + G(rho, tau2, tau3),
  G5 = A^2/(2 rho') + J5 + R5,  G6,  G7 = log(tau1/rho')/rho' - 1/rho' + 1/tau1 + R7,
  G8 = log(mu/tau1)(1/rho' - 1/tau1) + J8 + R8,  G(mu) = 1/mu + R(mu),  A = log(mu/rho')
(the reductions of lichtman2023_Gn.py, as in assemble_full_2023.py). Sources:
  R(rho'), R(tau1), R0: runs/s98/certify_pascadi_*.out (certify_R_pascadi.py 2000 1e-4; S98, audited);
  R(mu), R5, R7, R8: runs/s99/certify_pascadi_*.out (same program and parameters; S99);
  G(rho), G(tau2), G(tau3): runs/s98/certify_Gbig_pascadi.out (certify_Gbig_pascadi.py 4000 20000; S98);
  J5, G6, J8, H2Wu: certify_2D_pascadi.py (recomputed here; S99);
  I9..I15 and I16..I21: theta-free (Lichtman p. 29); the S96 certified enclosures (runs/s96/certify_I_N4000_b1e-6.out)
      and the S92 four-prime range (lichtman_delta_arb_2023.out), as in assemble_full_2023.py.
Allowances (S98 audit repair 4): each G obtained through the reduction G[l] = 1/l + R(l) (F = f = 1 at the 1/eps
arguments, all >= 87) is widened by 1e-7 (G1, G0, G5, G7, G8, G(mu)); each G(c) by 1e-9 (as in S98)."""
import re, os
from flint import arb, ctx
ctx.prec = 128
HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "..", "..", "runs")
def chk(cond, what):
    """S99 audit repair: certification checks raise (python -O cannot disable them)."""
    if not cond:
        raise SystemExit(f"check failed: {what}")


RES = re.compile(r"# RESULT \S+ strip 0/1: mid \[(\S+) \+/- \S+\] rad \[(\S+) \+/- (\S+)\]")


def R(sess, name):
    m = RES.search(open(os.path.join(RUNS, sess, f"certify_pascadi_{name}.out")).read())
    chk(m, (sess, name))
    mid, rad, rr = m.groups()
    chk(float(re.search(r"mid \[\S+ \+/- (\S+)\]", m.group(0)).group(1)) <= 1e-38, "midpoint radius")
    return arb(mid) + arb(0, arb(rad) + arb(rr) + arb("1e-38"))


Rv = {n: R("s98", n) for n in ("Rrhop", "Rtau1", "R0")}
Rv.update({n: R("s99", n) for n in ("R5", "R7", "R8")})
# R(mu): the whole-region run and/or the strip partition of S94 (t-strips 0/2, 2/4, 6/8, 14/16, 15/16 cover the
# region exactly once); if both are available they must overlap (consistency check) and the intersection is used.
RS = re.compile(r"# RESULT \S+ strip (\S+): mid \[(\S+) \+/- \S+\] rad (?:\[(\S+) \+/- (\S+)\]|(\S+))")


def Rstrip(K, k):
    fn = os.path.join(RUNS, "s99", f"certify_pascadi_Rmu_K{K}_k{k}.out")
    m = RS.search(open(fn).read()) if os.path.exists(fn) else None
    if not m:
        return None
    chk(m.group(1) == f"{k}/{K}", fn)
    chk(float(re.search(r"mid \[\S+ \+/- (\S+)\]", m.group(0)).group(1)) <= 1e-38, "midpoint radius")
    rad, rr = (m.group(3), m.group(4)) if m.group(3) else (m.group(5), "0")   # exact radius printed without brackets
    return arb(m.group(2)) + arb(0, arb(rad) + arb(rr) + arb("1e-38"))


strips = [Rstrip(K, k) for K, k in ((2, 0), (4, 2), (8, 6), (16, 14), (16, 15))]
Rmu_strips = sum(strips, arb(0)) if all(x is not None for x in strips) else None
try:
    Rmu_whole = R("s99", "Rmu")
except SystemExit:
    Rmu_whole = None
if Rmu_whole is not None and Rmu_strips is not None:
    chk(Rmu_whole.overlaps(Rmu_strips), "R(mu) whole vs strips")
    lo = max(Rmu_whole.lower(), Rmu_strips.lower()); hi = min(Rmu_whole.upper(), Rmu_strips.upper())
    Rv["Rmu"] = arb(lo).union(arb(hi))
    print(f"R(mu): whole {Rmu_whole.str(10, radius=True)}, strips {Rmu_strips.str(10, radius=True)}: consistent")
else:
    Rv["Rmu"] = Rmu_whole if Rmu_whole is not None else Rmu_strips
    print(f"R(mu) from {'the whole-region run' if Rmu_whole is not None else 'the strip partition'}")
chk(Rv["Rmu"] is not None, "R(mu) available")

import certify_2D_pascadi as D2
chk(D2.checks(), "2D reduction hypotheses")
D = {}
for name, g, lo, hi in (("J5", D2.g_J5, D2.mu, D2.t2), ("G6", D2.g_G6J8, D2.t2, D2.t3), ("J8", D2.g_G6J8, D2.mu, D2.t2)):
    D2.SLIVER.clear()
    pts = [(x, None) for x in D2.split_points(lo, hi)]
    D[name] = D2.integrate(g, pts) + arb(0, float(D2.sliver_bound(g).upper()))
D2.SLIVER.clear()
pts = D2.H_pieces(D2.mu, D2.rho)
D["H2Wu"] = D2.integrate(D2.g_H, pts) + arb(0, float(D2.sliver_bound(D2.g_H).upper()))

gb = open(os.path.join(RUNS, "s98", "certify_Gbig_pascadi.out")).read()
GBIG = {}
for c in ("rho", "tau2", "tau3"):
    m = re.search(r"G\(" + c + r"\) in \[(\S+) \+/- (\S+)\]", gb)
    GBIG[c] = arb(m.group(1)) + arb(0, arb(m.group(2)) + arb("1e-9"))

txt = open(os.path.join(RUNS, "s96", "certify_I_N4000_b1e-6.out")).read()
I = {}
for m in re.finditer(r"# RESULT I(\d+): mid \[(\S+) \+/- (\S+)\] rad \[(\S+) \+/- (\S+)\]", txt):
    I[int(m.group(1))] = arb(m.group(2)) + arb(0, float(m.group(3)) + float(arb(m.group(4)).upper()) * 1.000001 + float(m.group(5)))
chk(sorted(I) == list(range(9, 16)), sorted(I))
m = re.search(r"sum delta_16\.\.19 in \[(\S+), (\S+)\]", open(os.path.join(HERE, "lichtman_delta_arb_2023.out")).read())
DELTA = arb(m.group(1)).union(arb(m.group(2))) + arb(0, 1e-12)

W = arb(0, arb("1e-7"))
rhop, t1, mu = arb("0.12313"), arb("0.163"), arb("0.210")
A = (mu / rhop).log(); a = (mu / t1).log()
G0 = -A / rhop + Rv["R0"] + W
Gmu = 1 / mu + Rv["Rmu"] + W
G = {1: 4 * (1 / rhop + Rv["Rrhop"]) + 1 / t1 + Rv["Rtau1"] + W,
     2: G0 + GBIG["rho"], 3: G0 + GBIG["tau2"], 4: G0 + GBIG["tau3"],
     5: A * A / (2 * rhop) + D["J5"] + Rv["R5"] + W, 6: D["G6"],
     7: (t1 / rhop).log() / rhop - 1 / rhop + 1 / t1 + Rv["R7"] + W,
     8: a * (1 / rhop - 1 / t1) + D["J8"] + Rv["R8"] + W}
# float Program 1 (pascadi2025_assemble.out) and Pascadi's printed table (p. 32)
PASC = {1: "38.8989", 2: "-5.88606", 3: "-4.13106", 4: "-5.20164", 5: "1.84027", 6: "0.628688", 7: "0.420003", 8: "0.913626"}
for n in G:
    p = PASC[n]
    ulp = arb(10) ** (-(len(p.split(".")[1]))) / 2
    pv = arb(p) + arb(0, ulp)
    up = arb(p) - 2 * arb(ulp)                   # 'rounded up' (toward +inf) reading: true value in [printed - 1 unit, printed]
    up = up.union(arb(p))
    print(f"G{n} in [{float(G[n].lower()):.9f}, {float(G[n].upper()):.9f}]  Pascadi {p}: nearest-rounding "
          f"{'EXCLUDED' if not G[n].overlaps(pv) else 'consistent'}; upward-rounding "
          f"{'EXCLUDED' if not G[n].overlaps(up) else 'consistent'}; printed - true "
          f"in [{float((arb(p) - G[n]).lower()):+.2e}, {float((arb(p) - G[n]).upper()):+.2e}]")
print(f"G0 in [{float(G0.lower()):.9f}, {float(G0.upper()):.9f}]")
print(f"G(mu) in [{float(Gmu.lower()):.9f}, {float(Gmu.upper()):.9f}]")
for k in ("J5", "G6", "J8", "H2Wu"):
    print(f"{k} in {D[k].str(15, radius=True)}")
for k in ("Rmu", "R5", "R7", "R8"):
    print(f"{k} in {Rv[k].str(12, radius=True)}")
SG = sum(G.values(), arb(0)); SI15 = sum(I.values(), arb(0))
print(f"sum G1..G8 in [{float(SG.lower()):.8f}, {float(SG.upper()):.8f}]  (Pascadi's table sum {sum(float(v) for v in PASC.values()):.6f})")
c5 = 5 * arb.const_euler().exp()
C = (SG - D["H2Wu"] + Gmu * (SI15 + DELTA)) / c5
print(f"theta = 0 constant by the method, all inputs interval: C in [{float(C.lower()):.8f}, {float(C.upper()):.8f}]")
print(f"C < 3.203 certified (Pascadi's Cor. 1.4 holds by the method): {C < arb('3.203')}")
print(f"C <= 3.20254 (printed value reproduced): {C.upper() <= arb('3.20254')};  C > 3.20254 certified: {C > arb('3.20254')}")
print(f"upper endpoint (8 d.p., rounded up): {float(C.upper()) + 5e-9:.8f}")
