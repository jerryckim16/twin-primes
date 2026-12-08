"""Assemble G_1..G_8, G_2^Wu and the constants (6.22), (6.24) from parts.jsonl (Program 1), with the printed
I_16..I_21 (notebook convention) and with the true m = 1 values (lichtman_delta.py)."""
import json, math
P = {d["name"]: d["value"] for d in map(json.loads, open("parts.jsonl"))}
rho, rhop, t1, t2, t3, eps = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589, 0.002
A = math.log(0.2 / rhop); A7 = math.log(t1 / rhop); a = math.log(0.2 / t1)
G1_5 = 5 + P["R(1/5)"]; G0 = -A / rhop + P["R0"]
G = {1: 4 * (1 / rhop + P["R(rho')"]) + 1 / t1 + P["R(tau1)"],
     2: G0 + P["Gbig(rho)"], 3: G0 + P["Gbig(tau2)"], 4: G0 + P["Gbig(tau3)"],
     5: A * A / (2 * rhop) + P["J5"] + P["R5"], 6: P["G6"],
     7: A7 / rhop - 1 / rhop + 1 / t1 + P["R7"], 8: a * (1 / rhop - 1 / t1) + P["J8"] + P["R8"]}
G2Wu = G0 + P["GbigWu(rho)"]
PR = {1: 39.00163, 2: -5.591009, 3: -3.986553, 4: -5.060499, 5: 1.864133, 6: 0.741181, 7: 0.453663, 8: 0.923736}
for n in G: print(f"G{n} {G[n]:.8f}  printed {PR[n]}  diff {G[n]-PR[n]:+.1e}")
print(f"G(1/5) {G1_5:.8f} printed <= 5.99237;  G2Wu {G2Wu:.8f} printed <= -5.598667;  sum G {sum(G.values()):.7f}")
I3 = {9: 0.0332156954, 10: 0.0228327048, 11: 0.0092563762, 12: 0.0150100922, 13: 0.0547244376, 14: 0.0260206951, 15: 0.0124635926}
nb = {16: 0.0001314, 17: 0.000314696, 18: 0.000269, 19: 0.000164, 20: 2.7e-6, 21: 5.5e-9}
true = {16: 0.0, 17: 6.3565816681e-06, 18: 4.6885095192e-04, 19: 1.0772641419e-04, 20: 0.0, 21: 0.0}
c = 5 * math.exp(0.5772156649015329)
SG = sum(G.values())
for lab, I4 in (("printed I16-21", nb), ("true m=1 I16-21", true)):
    SI = sum(I3.values()) + sum(I4.values())
    print(f"{lab}: sumI {SI:.7f}  (6.22) {(SG + G1_5*SI)/c:.6f}  (6.24) {(SG - G[2] + G2Wu + G1_5*SI)/c:.6f}")
