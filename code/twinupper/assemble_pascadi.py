"""Pascadi arXiv:2505.00653v2, proof of Cor. 1.4 (p. 32): Lichtman's 2023 twin sieve (arXiv:2309.08522v1, Sec. 7,
parameters (7.12)) with theta = 0 instead of 7/32 and the second w-term of (6.4) read as w(t2,t1,t3).
Float pilot (Session 97), NOT a certificate for the G's.

Inputs:
  Program 1: parts_pascadi.jsonl (2-d terms), parts_pascadi_a.jsonl, parts_pascadi_b.jsonl (R-terms), written by
             LICHTMAN_TH=0 LICHTMAN_W=derived python3 lichtman2023_Gn.py <file> <names>
  Program 2: indep_pascadi/out_3d.jsonl (variant 'derived', largest m), indep_pascadi/out_2d.json
  I9..I15 and the true four-prime terms I16..I21: theta-independent ((7.1) has no theta); the Session 96 interval
             enclosures are reused (assemble_full_2023.out), and Lichtman's notebook I's for Pascadi's own inputs.
C = (G1 + ... + G8 - H2Wu + G(mu) * (I9 + ... + I21)) / (5 e^gamma)    ((7.10), (7.13); as in lichtman2023_assemble.py)
"""
import json, math, os, sys
sys.path.insert(0, "indep_pascadi")

rho, t3, t2, mu, t1, rhop, eps = 0.275, 0.24589, 0.211, 0.210, 0.163, 0.12313, 0.002
c5 = 5 * math.exp(0.5772156649015329)
PASCADI = {1: 38.8989, 2: -5.88606, 3: -4.13106, 4: -5.20164, 5: 1.84027, 6: 0.628688, 7: 0.420003, 8: 0.913626}


def prog1():
    P = {}
    for fn in ("parts_pascadi.jsonl", "parts_pascadi_a.jsonl", "parts_pascadi_b.jsonl"):
        if os.path.exists(fn):
            for d in map(json.loads, open(fn)):
                assert d["TH"] == 0.0 and d["W"] == "derived"
                P[d["name"]] = d["value"]
    need = ["R(mu)", "R(rho')", "R(tau1)", "R0", "R5", "R7", "R8", "Gbig(rho)", "Gbig(tau2)", "Gbig(tau3)",
            "H2Wu", "J5", "G6", "J8"]
    if any(n not in P for n in need):
        return None
    A = math.log(mu / rhop); A7 = math.log(t1 / rhop); a = math.log(mu / t1)
    G0 = -A / rhop + P["R0"]
    G = {1: 4 * (1 / rhop + P["R(rho')"]) + 1 / t1 + P["R(tau1)"],
         2: G0 + P["Gbig(rho)"], 3: G0 + P["Gbig(tau2)"], 4: G0 + P["Gbig(tau3)"],
         5: A * A / (2 * rhop) + P["J5"] + P["R5"], 6: P["G6"],
         7: A7 / rhop - 1 / rhop + 1 / t1 + P["R7"], 8: a * (1 / rhop - 1 / t1) + P["J8"] + P["R8"]}
    return G, 1 / mu + P["R(mu)"], P["H2Wu"], G0


def prog2(variant="derived"):
    import assemble as A2
    R = {}
    for r in map(json.loads, open("indep_pascadi/out_3d.jsonl")):
        if r["variant"] == variant:
            R.setdefault(r["name"], {})[r["m"]] = r["value"]
    m = max(min(v) for v in R.values()) if R else None
    T = {n: R[n][max(R[n])] for n in R}
    D2 = json.load(open("indep_pascadi/out_2d.json"))
    D = D2[max(D2, key=int)]
    o = A2.assemble(T, D)
    spread = {n: (max(R[n].values()) - min(R[n].values())) for n in R}
    return {n: o[f"G{n}"] for n in range(1, 9)}, o["G(mu)"], o["H2Wu"], o["G0"], spread


I_nb = {9: 0.03302946361237290, 10: 0.02478468883695257, 11: 0.00846702943501183, 12: 0.01675350300679948,
        13: 0.05668271226232162, 14: 0.02644591610152882, 15: 0.01360882928201226, 16: 0.00009883205176123,
        17: 0.00028248190833078, 18: 0.00028723757374168, 19: 0.00023178530401682, 20: 3.80087e-6, 21: 1.0232e-8}
SI_nb = sum(I_nb.values())
SI15 = (0.1797725314, 0.1797725540)        # Session 96 interval, I9..I15
DELTA = (0.0010747400, 0.0010913442)       # Session 92/96 interval, true I16..I21


def C(SG, H, Gm, SI):
    return (SG - H + Gm * SI) / c5


r2 = prog2()
G2, Gm2, H2, G02, spread = r2
print("Program 2 (indep_pascadi, variant derived): max |m=10 - m=7| over triple integrals = %.1e" % max(spread.values()))
r1 = prog1()
rows = []
for n in range(1, 9):
    s = f"G{n}: P2 {G2[n]:.9f}"
    if r1:
        s += f"  P1 {r1[0][n]:.9f}  |P1-P2| {abs(r1[0][n]-G2[n]):.1e}"
    s += f"  Pascadi {PASCADI[n]}  P2-Pascadi {G2[n]-PASCADI[n]:+.2e}"
    print(s)
SG2 = sum(G2.values())
print(f"G0: P2 {G02:.9f}" + (f"  P1 {r1[3]:.9f}" if r1 else ""))
print(f"G(mu): P2 {Gm2:.9f}" + (f"  P1 {r1[1]:.9f}" if r1 else "") + "  (not printed by Pascadi)")
print(f"H2Wu: P2 {H2:.12f}" + (f"  P1 {r1[2]:.12f}" if r1 else "") + "  (not printed by Pascadi)")
print(f"sum G1..G8: P2 {SG2:.8f}" + (f"  P1 {sum(r1[0].values()):.8f}" if r1 else "") +
      f"  Pascadi table {sum(PASCADI.values()):.6f}")
print()
print(f"C, our G's + notebook I's (Pascadi's inputs): {C(SG2, H2, Gm2, SI_nb):.7f}   (Pascadi: 3.20254, stated 3.203)")
lo = C(SG2, H2, Gm2, SI15[0] + DELTA[0]); hi = C(SG2, H2, Gm2, SI15[1] + DELTA[1])
print(f"C, our G's + S96 interval I9..I15 + true four-prime terms: [{lo:.7f}, {hi:.7f}]  (G's float)")
if r1:
    SG1 = sum(r1[0].values())
    print(f"   same with Program 1's G's: [{C(SG1, r1[2], r1[1], SI15[0]+DELTA[0]):.7f}, "
          f"{C(SG1, r1[2], r1[1], SI15[1]+DELTA[1]):.7f}]")
# what G(mu) would reproduce 3.20254 with the table's G's and the notebook I's?
for target in (3.20254, 3.203):
    Gm_needed = (target * c5 - sum(PASCADI.values()) + H2) / SI_nb
    print(f"G(mu) that gives C = {target} from Pascadi's printed G's, our H2Wu and notebook I's: {Gm_needed:.5f}")
print(f"C from Pascadi's printed G's, our H2Wu and G(mu), notebook I's: {C(sum(PASCADI.values()), H2, Gm2, SI_nb):.7f}")
