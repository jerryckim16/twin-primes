"""Session 105 (research run, 13 Dec 2026): interval assembly of Lichtman's REFEREED 2021 bound (arXiv:2109.02851v2 =
ANT 19(1) 2025, (6.24): Prop. 6.3 with the Wu refinement of Lemma 6.4) at the S104 REPAIRED re-tuned point
(rho, rho', tau1, tau2, tau3, eps) = (0.27095, 0.12513, 0.16488, 0.2032, 0.24139, 0.002), PLUS the S104 F8 repair cost
(Maynard I level 11/21 on the non-well-factorable part of G5's 2-d term; certify_repair_s105.py):
    C = (G1 + ... + G8 - H2Wu + G(1/5) (I9 + ... + I15 + delta16..19)) / (5 e^gamma) + R(tau2).
Copy of assemble_retune_s103.py (S103, audited) with: the S105 certifier outputs (runs/s105/cert/, made by the *_s105.py
copies of make_s105.py), mu := 1/5, H2Wu over t in [1/4, rho] (2021 Lemma 6.4), the repair term, the 2021 parameter
constraints re-checked in exact rationals, and the W allowance recomputed at the new rho', tau1.
The analytic inputs (Lichtman's Props., Maynard I and II, Wu's H-table) are NOT verified by us; this is arithmetic only."""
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
CERT = os.path.join(RUNS, "s105", "cert")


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

import certify_2D_s105 as D2
chk(D2.checks(), "2D reduction hypotheses")
D = {}
for name, g, lo, hi in (("J5", D2.g_J5, D2.mu, D2.t2), ("G6", D2.g_G6J8, D2.t2, D2.t3), ("J8", D2.g_G6J8, D2.mu, D2.t2)):
    D2.SLIVER.clear()
    pts = [(x, None) for x in D2.split_points(lo, hi)]
    D[name] = D2.integrate(g, pts) + arb(0, float(D2.sliver_bound(g).upper()))
D2.SLIVER.clear()
pts = D2.H_pieces(D2.WU_LO, D2.rho)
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

from fractions import Fraction as Fq
q = {k: Fq(v) for k, v in dict(rho="0.27095", rhop="0.12513", t1="0.16488", t2="0.2032", t3="0.24139", eps="0.002").items()}
rho_, rhop_, t1_, t2_, t3_, eps_ = (q[k] for k in ("rho", "rhop", "t1", "t2", "t3", "eps"))
# 2021 constraints (code/explore/twin_upper_retune2021.py check(), exact here)
chk(0 < eps_ and Fq(1, 10) <= rhop_ <= t1_ < Fq(1, 5) <= t2_ < t3_ <= rho_ <= Fq(2, 7), "parameter order")
chk(t3_ + 2 * t1_ < (2 - t3_) / 3 and 2 * t3_ < (2 - t3_) / 3, "G6 well-factorability (S101 audit F7)")
chk(max(3 * t3_, 2 * t2_ + rho_, t2_ + 2 * t3_, 2 * t1_ + rho_, t1_ + t2_ + rho_, t1_ + 2 * rho_, t2_ + t3_ + rho_) < 1, "3-dim: no m = 1")
for lows in ([t2_] * 4, [t2_] * 3 + [t3_], [t2_] * 2 + [t3_] * 2, [t1_] + [t3_] * 3):
    lw = sorted(lows); chk(1 - sum(lw) < lw[2], "m = 1 forcing")
chk(5 * t2_ >= 1, "m = 1 four-prime shortcut needs 5 tau2 >= 1 (S103 audit finding 6)")
chk(t2_ + 4 * t3_ > 1 and 6 * t3_ > 1, "I20, I21 empty")
chk(rho_ + 2 * rhop_ < (2 - rho_) / 3, "Wu Lemma 6.4 condition rho + 2 rho' < th(rho)")
# W allowance (S103 audit finding 5 measure): sum over l in {rho' (x4), tau1} of (1/eps)(1 + L + L^2/2), L = log(l/eps), times delta
dlt = arb("2.7569e-12")
meas = sum((m * (1 + (arb(l) / arb("0.002")).log() + (arb(l) / arb("0.002")).log() ** 2 / 2) / arb("0.002")
            for m, l in ((4, "0.12513"), (1, "0.16488"))), arb(0))
chk(meas * dlt < arb("1e-7"), "W allowance")
print(f"# W allowance measure {float(meas.upper()):.4e} x delta = {float((meas * dlt).upper()):.3e} <= 1e-7")
W = arb(0, arb("1e-7"))
rhop, t1, mu = arb("0.12513"), arb("0.16488"), arb(1) / 5
A = (mu / rhop).log(); a = (mu / t1).log()
G0 = -A / rhop + Rv["R0"] + W
Gmu = 1 / mu + Rv["Rmu"] + W
G = {1: 4 * (1 / rhop + Rv["Rrhop"]) + 1 / t1 + Rv["Rtau1"] + W,
     2: G0 + GBIG["rho"], 3: G0 + GBIG["tau2"], 4: G0 + GBIG["tau3"],
     5: A * A / (2 * rhop) + D["J5"] + Rv["R5"] + W, 6: D["G6"],
     7: (t1 / rhop).log() / rhop - 1 / rhop + 1 / t1 + Rv["R7"] + W,
     8: a * (1 / rhop - 1 / t1) + D["J8"] + Rv["R8"] + W}
P1 = json.load(open(os.path.join(RUNS, "s104", "p1_final", "result.json")))
P2 = json.loads(open(os.path.join(RUNS, "s104", "search2021_repair.jsonl")).read().strip().splitlines()[-1])
FL = {"G": {f"G{n}": P2["G"][str(n)] for n in range(1, 9)}, "Gmu": P1["G15"], "H2Wu": P1["G"]["2"] - P1["G2Wu"],
      "SI": P2["SI"], "C": P2["C"]}
for n in G:
    f = FL["G"][f"G{n}"]
    print(f"G{n} in [{float(G[n].lower()):.9f}, {float(G[n].upper()):.9f}]  float (Program 2) {f:.9f}  contained: {G[n].contains(arb(repr(f)))}")
print(f"G(1/5) in [{float(Gmu.lower()):.9f}, {float(Gmu.upper()):.9f}]  float {FL['Gmu']:.9f}")
print(f"H2Wu in {D['H2Wu'].str(12, radius=True)}  float {FL['H2Wu']:.12f}")
SG = sum(G.values(), arb(0)); SI = sum(I.values(), arb(0)) + DELTA
print(f"sum I9..I21 in [{float(SI.lower()):.10f}, {float(SI.upper()):.10f}]  float {FL['SI']:.10f}")
c5 = 5 * arb.const_euler().exp()
mr = re.search(r"# RESULT repair: R\(0\.2032\) in \[(\S+) \+/- (\S+)\]", open(os.path.join(CERT, "repair.out")).read())
chk(mr, "repair")
REP = arb(mr.group(1)) + arb(0, arb(mr.group(2)) + arb("1e-30"))
CORNER = arb(0, arb("1e-12"))   # S104 audit repair 2: eps-level corner at level 1/2, |F - 1| <= delta there (cost ~1e-16)
C0 = (SG - D["H2Wu"] + Gmu * SI) / c5
C = C0 + REP + CORNER
print(f"(6.24) without repair: C0 in [{float(C0.lower()):.8f}, {float(C0.upper()):.8f}];  repair R in {REP.str(10, radius=True)}")
print("S104 repaired 2021 parameters (rho, rho', tau1, tau2, tau3, eps) = (0.27095, 0.12513, 0.16488, 0.2032, 0.24139, 0.002)")
print(f"Lichtman 2021 (6.24) + F8 repair, all inputs interval: C in [{float(C.lower()):.8f}, {float(C.upper()):.8f}]  float (P2) {FL['C']:.8f}  float (P1) {P1['C624_repaired']:.8f}")
print(f"C < 3.3 certified: {C < arb('3.3')};  margin 3.3 - C >= {float((arb('3.3') - C).lower()):.6e};  upper endpoint rounded up: {float(C.upper()) + 5e-9:.8f}")
