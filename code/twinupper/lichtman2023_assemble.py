"""Assemble G_1..G_8, H2Wu and the constant (7.13) of Lichtman arXiv:2309.08522v1 from parts2023.jsonl (Program 1),
with (a) the notebook's I_9..I_21 and (b) our I_9..I_15 (lichtman2023_In.py) + the true m = 1 four-prime terms
(Session 92, arb-enclosed; float midpoints of the S91 audit used here). Float pilot, not a certificate."""
import json, math, sys
P = {d["name"]: d["value"] for d in map(json.loads, open("parts2023.jsonl"))}
rho, t3, t2, mu, t1, rhop, eps = 0.275, 0.24589, 0.211, 0.210, 0.163, 0.12313, 0.002
A = math.log(mu / rhop); A7 = math.log(t1 / rhop); a = math.log(mu / t1)
Gmu = 1 / mu + P["R(mu)"]; G0 = -A / rhop + P["R0"]
G = {1: 4 * (1 / rhop + P["R(rho')"]) + 1 / t1 + P["R(tau1)"],
     2: G0 + P["Gbig(rho)"], 3: G0 + P["Gbig(tau2)"], 4: G0 + P["Gbig(tau3)"],
     5: A * A / (2 * rhop) + P["J5"] + P["R5"], 6: P["G6"],
     7: A7 / rhop - 1 / rhop + 1 / t1 + P["R7"], 8: a * (1 / rhop - 1 / t1) + P["J8"] + P["R8"]}
NBG = {1: 38.92153879289572, 2: -5.8046504093144335, 3: -4.108577704657806, 4: -5.170660107424169,
       5: 1.8768184980381026, 6: 0.6366961367656676, 7: 0.4287991197462908, 8: 0.9286824274380787}
PRT = {1: 38.9215, 2: -5.80465, 3: -4.10858, 4: -5.17066, 5: 1.87682, 6: 0.636696, 7: 0.428799, 8: 0.928682}
for n in G:
    print(f"G{n} {G[n]:.9f}  notebook {NBG[n]:.9f}  diff {G[n]-NBG[n]:+.2e}  printed {PRT[n]}")
print(f"G0 {G0:.9f} notebook -4.074661793  diff {G0+4.074661793388145:+.2e}")
print(f"G(mu) {Gmu:.9f} notebook 5.900436529 diff {Gmu-5.900436529267608:+.2e} (printed <= 5.90044)")
print(f"H2Wu {P['H2Wu']:.10f} notebook 0.0193098474 (printed >= 0.019309)")
SG = sum(G.values()); print(f"sum G {SG:.8f} notebook 27.70864675 diff {SG-27.70864675348745:+.2e} (printed <= 27.7086)")
c = 5 * math.exp(0.5772156649015329)
I_nb = {9: 0.03302946361237290, 10: 0.02478468883695257, 11: 0.00846702943501183, 12: 0.01675350300679948,
        13: 0.05668271226232162, 14: 0.02644591610152882, 15: 0.01360882928201226, 16: 0.00009883205176123,
        17: 0.00028248190833078, 18: 0.00028723757374168, 19: 0.00023178530401682, 20: 3.80087e-6, 21: 1.0232e-8}
true4 = {16: 0.0, 17: 1.45372e-5, 18: 7.34166e-4, 19: 3.34320e-4, 20: 0.0, 21: 0.0}
I3 = {}
try:
    for line in open("run23_In.log"):
        p = line.split()
        if p and p[0].isdigit() and 9 <= int(p[0]) <= 15:
            I3[int(p[0])] = float(p[1])
except FileNotFoundError:
    pass
def const(SG_, H, Gm, SI):
    return (SG_ - H + Gm * SI) / c
SInb = sum(I_nb.values())
print(f"notebook inputs only: {const(27.70864675348745, 0.01930984737743188, 5.900436529267608, SInb):.7f} (nb 3.2289991)")
print(f"our G's, notebook I's: {const(SG, P['H2Wu'], Gmu, SInb):.7f}")
if len(I3) == 7:
    SI = sum(I3.values()) + sum(true4.values())
    print(f"sum I9..I15 ours {sum(I3.values()):.10f} nb {sum(I_nb[n] for n in range(9,16)):.10f}")
    print(f"our G's + our I9..I15 + true m=1 terms: {const(SG, P['H2Wu'], Gmu, SI):.7f}")
