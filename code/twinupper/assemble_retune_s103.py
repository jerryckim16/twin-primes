"""S103 (copy of the S101 exploration script): interval assembly of Lichtman's (7.10) at Pascadi's theta = 0 for the RE-TUNED parameters
(rho, tau3, tau2, mu, tau1, rho', eps) = (0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113, 0.002): the S102 GAP-FREE point
(notes/twin-upper-f8-s102.md Sec. 5; Session 103 copy of assemble_retune_s101.py, text substitution).
Same logic as assemble_full_pascadi.py (S99, audited), reading the S103 runs in runs/s103/cert/ produced by the
text-substituted certifier copies *_s103.py. The analytic inputs (Pascadi Thm 5.4, Lichtman Prop. 7.1, Wu's H-table) are
NOT verified; Prop. 7.1 at these parameters is checked only against its stated hypotheses (S101 audit)."""
import re, os, json

from flint import arb, ctx
ctx.prec = 128
HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "..", "..", "runs")
def chk(cond, what):
    """S99 audit repair: certification checks raise (python -O cannot disable them)."""
    if not cond:
        raise SystemExit(f"check failed: {what}")


RS = re.compile(r"# RESULT (\S+) strip (\S+): mid \[(\S+) \+/- (\S+)\] rad (?:\[(\S+) \+/- (\S+)\]|(\S+))")
CERT = os.path.join(RUNS, "s103", "cert")


def Rpart(fn, name):
    m = RS.search(open(os.path.join(CERT, fn)).read())
    chk(m and m.group(1) == name, fn)
    chk(float(m.group(4)) <= 1e-38, "midpoint radius " + fn)
    rad, rr = (m.group(5), m.group(6)) if m.group(5) else (m.group(7), "0")
    return arb(m.group(3)) + arb(0, arb(rad) + arb(rr) + arb("1e-38")), m.group(2)


Rv = {}
for n in ("Rrhop", "Rtau1", "R0", "R7", "R8"):
    v, st = Rpart(n + ".out", n); chk(st == "0/1", n); Rv[n] = v
Rv["Rmu"] = arb(0)
for k in range(3):   # t-strips [0, 3/4] of the R(mu) range in quarters; the last quarter as sixteenths 12..15
    v, st = Rpart(f"Rmu_K4_k{k}.out", "Rmu"); chk(st == f"{k}/4", st); Rv["Rmu"] += v
for k in range(12, 16):
    v, st = Rpart(f"Rmu_K16_k{k}.out", "Rmu"); chk(st == f"{k}/16", st); Rv["Rmu"] += v
Rv["R5"] = arb(0)
for k in range(2):
    v, st = Rpart(f"R5_K2_k{k}.out", "R5"); chk(st == f"{k}/2", st); Rv["R5"] += v

import certify_2D_pascadi_s103 as D2
chk(D2.checks(), "2D reduction hypotheses")
D = {}
for name, g, lo, hi in (("J5", D2.g_J5, D2.mu, D2.t2), ("G6", D2.g_G6J8, D2.t2, D2.t3), ("J8", D2.g_G6J8, D2.mu, D2.t2)):
    D2.SLIVER.clear()
    pts = [(x, None) for x in D2.split_points(lo, hi)]
    D[name] = D2.integrate(g, pts) + arb(0, float(D2.sliver_bound(g).upper()))
D2.SLIVER.clear()
pts = D2.H_pieces(D2.mu, D2.rho)
D["H2Wu"] = D2.integrate(D2.g_H, pts) + arb(0, float(D2.sliver_bound(D2.g_H).upper()))

gb = open(os.path.join(CERT, "Gbig.out")).read()
GBIG = {}
for c in ("rho", "tau2", "tau3"):
    m = re.search(r"G\(" + c + r"\) in \[(\S+) \+/- (\S+)\]", gb)
    chk(m, "Gbig " + c)
    GBIG[c] = arb(m.group(1)) + arb(0, arb(m.group(2)) + arb("1e-9"))

txt = "".join(open(os.path.join(CERT, f)).read() for f in ("I_9_15.out", "I_10_11.out", "I_12_13.out", "I_14.out"))
I = {}
for m in re.finditer(r"# RESULT I(\d+): mid \[(\S+) \+/- (\S+)\] rad \[(\S+) \+/- (\S+)\]", txt):
    I[int(m.group(1))] = arb(m.group(2)) + arb(0, float(m.group(3)) + float(arb(m.group(4)).upper()) * 1.000001 + float(m.group(5)))
chk(sorted(I) == list(range(9, 16)), sorted(I))
m = re.search(r"sum delta_16\.\.19 in \[(\S+), (\S+)\]", open(os.path.join(CERT, "delta.out")).read())
chk(m, "delta")
DELTA = arb(m.group(1)).union(arb(m.group(2))) + arb(0, 1e-12)
chk("Gamma_20 empty (tau2+4tau3 > 1): True ; Gamma_21 empty (6tau3 > 1): True" in open(os.path.join(CERT, "delta.out")).read(), "I20, I21 empty")

from fractions import Fraction
chk(5 * Fraction("0.2") >= 1, "m = 1 four-prime shortcut needs 5 tau2 >= 1 (S103 audit finding 6)")
W = arb(0, arb("1e-7"))   # S103 audit finding 5: valid here with a 2% margin (9.80e-8); recompute if rho' moves
rhop, t1, mu = arb("0.13113"), arb("0.172"), arb("0.1999")
A = (mu / rhop).log(); a = (mu / t1).log()
G0 = -A / rhop + Rv["R0"] + W
Gmu = 1 / mu + Rv["Rmu"] + W
G = {1: 4 * (1 / rhop + Rv["Rrhop"]) + 1 / t1 + Rv["Rtau1"] + W,
     2: G0 + GBIG["rho"], 3: G0 + GBIG["tau2"], 4: G0 + GBIG["tau3"],
     5: A * A / (2 * rhop) + D["J5"] + Rv["R5"] + W, 6: D["G6"],
     7: (t1 / rhop).log() / rhop - 1 / rhop + 1 / t1 + Rv["R7"] + W,
     8: a * (1 / rhop - 1 / t1) + D["J8"] + Rv["R8"] + W}
FL = json.load(open(os.path.join(RUNS, "s103", "point_cert.json")))
for n in G:
    f = FL["G"][f"G{n}"]
    print(f"G{n} in [{float(G[n].lower()):.9f}, {float(G[n].upper()):.9f}]  float (Program 2) {f:.9f}  contained: {G[n].contains(arb(repr(f)))}")
print(f"G(mu) in [{float(Gmu.lower()):.9f}, {float(Gmu.upper()):.9f}]  float {FL['Gmu']:.9f}")
print(f"H2Wu in {D['H2Wu'].str(12, radius=True)}  float {FL['H2Wu']:.12f}")
SG = sum(G.values(), arb(0)); SI = sum(I.values(), arb(0)) + DELTA
print(f"sum I9..I21 in [{float(SI.lower()):.10f}, {float(SI.upper()):.10f}]  float {FL['SI']:.10f}")
c5 = 5 * arb.const_euler().exp()
C = (SG - D["H2Wu"] + Gmu * SI) / c5
print("S102 gap-free parameters (rho, tau3, tau2, mu, tau1, rho', eps) = (0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113, 0.002)")
print(f"theta = 0 constant (Lichtman (7.10) with Pascadi's theta = 0), all inputs interval: C in [{float(C.lower()):.8f}, {float(C.upper()):.8f}]  float {FL['C']:.8f}")
print(f"C < 3.203 certified: {C < arb('3.203')};  C < 3.2 certified: {C < arb('3.2')};  upper endpoint rounded up: {float(C.upper()) + 5e-9:.8f}")
