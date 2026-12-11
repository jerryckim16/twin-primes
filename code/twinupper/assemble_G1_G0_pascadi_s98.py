"""Session 98: interval enclosures of G1 and G0 at theta = 0 (Pascadi arXiv:2505.00653v2, proof of Cor. 1.4) from the
outputs of certify_R_pascadi.py (runs/s98/certify_pascadi_<name>.out; RESULT lines, mid and rad in arb).
  G1 = 4 (1/rho' + R(rho')) + 1/tau1 + R(tau1),   G0 = -log(mu/rho')/rho' + R0,   G_n = G0 + Gbig(c_n) (n = 2,3,4; the
G(c) = G_big(c) from runs/s98/certify_Gbig_pascadi.out, certify_Gbig_pascadi.py 4000 20000)."""
import re, json, os
from flint import arb, ctx
ctx.prec = 128
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "runs", "s98")
def R(name):
    p = os.path.join(D, f"certify_pascadi_{name}.out")
    if not os.path.exists(p): return None
    m = re.search(r"# RESULT \S+ strip 0/1: mid \[(\S+) \+/- \S+\] rad \[(\S+) \+/- (\S+)\]", open(p).read())
    if not m: return None
    mid, rad, rr = m.groups()
    return arb(mid) + arb(0, arb(rad) + arb(rr) + arb("1e-38"))
rhop, t1, mu = arb("0.12313"), arb("0.163"), arb("0.210")
PASC = {"G1": 38.8989, "G2": -5.88606, "G3": -4.13106, "G4": -5.20164}
Rr, Rt, R0 = R("Rrhop"), R("Rtau1"), R("R0")
G1 = 4 * (1 / rhop + Rr) + 1 / t1 + Rt
G1 += arb(0, arb('1e-7'))   # S98 audit: F = f = 1 for arguments >= 87 in the reduction G[l] = 1/l + R(l); error <= 1e-7
print(f"R(rho') in {Rr.str(10, radius=True)};  R(tau1) in {Rt.str(10, radius=True)}")
print(f"G1 in [{float(G1.lower()):.9f}, {float(G1.upper()):.9f}]  Pascadi 38.8989 inside: {G1.contains(arb('38.8989'))}; "
      f"Pascadi's 38.8989 +/- 5e-5 (rounding) disjoint: {not G1.overlaps(arb('38.8989') + arb(0, arb('5e-5')))}; "
      f"gap >= {float(G1.lower()) - 38.89895:.2e}")
if R0 is not None:
    G0 = -(mu / rhop).log() / rhop + R0 + arb(0, arb('1e-7'))   # same F = f = 1 allowance as G1
    print(f"R0 in {R0.str(10, radius=True)};  G0 in [{float(G0.lower()):.9f}, {float(G0.upper()):.9f}]")
    gb = open(os.path.join(D, "certify_Gbig_pascadi.out")).read()   # certify_Gbig_pascadi.py 4000 20000
    for n, c in ((2, "rho"), (3, "tau2"), (4, "tau3")):
        m = re.search(r"G\(" + c + r"\) in \[(\S+) \+/- (\S+)\]", gb)
        Gc = arb(m.group(1)) + arb(0, arb(m.group(2)) + arb("1e-9"))   # F = 1 allowance on the 1/eps term (audit: <= 4e-10)
        Gn = G0 + Gc
        pv = arb(repr(PASC[f"G{n}"])) + arb(0, arb("5e-6"))   # printed to 6 significant digits
        print(f"G{n} = G0 + G({c}) in [{float(Gn.lower()):.8f}, {float(Gn.upper()):.8f}]  Pascadi {PASC[f'G{n}']} (+/- 5e-6) "
              f"excluded: {not Gn.overlaps(pv)}  gap >= {float((pv - Gn).lower()):.2e}")
