"""Assemble Pascadi's G_1..G_8, G(mu), H2Wu (theta = 0; arXiv:2505.00653v2, proof of Cor. 1.4, p. 32) from
parts_pascadi2025.jsonl (Program 1, pascadi2025_Gn.py) and compare with Program 2 (pascadi2025_p2/results_pascadi.json)
and with Pascadi's printed table. Constant (7.13) of Lichtman arXiv:2309.08522v1:
  C = (G1 + ... + G8 - H2Wu + G(mu) * (I9 + ... + I21)) / (5 e^gamma).
The I_n = I_n(rho, rho', tau1, tau2, tau3) of (7.1) do not involve theta (Lichtman p. 29), so Pascadi's I's are
Lichtman's: we use (a) the notebook I's (as Pascadi's notebook presumably did) and (b) the interval-certified
I9..I15 (Session 96) and true four-prime terms I16..I21 (Session 92) as printed in assemble_full_2023.out.
Float G's: NOT a certificate."""
import json, math, re
P = {}
for d in map(json.loads, open("parts_pascadi2025.jsonl")):
    assert d["TH"] == 0.0 and d["variant"] == "derived"
    P[d["name"]] = d["value"]
rho, t3, t2, mu, t1, rhop, eps = 0.275, 0.24589, 0.211, 0.210, 0.163, 0.12313, 0.002
A = math.log(mu / rhop); A7 = math.log(t1 / rhop); a = math.log(mu / t1)
Gmu = 1 / mu + P["R(mu)"]; G0 = -A / rhop + P["R0"]
G = {1: 4 * (1 / rhop + P["R(rho')"]) + 1 / t1 + P["R(tau1)"],
     2: G0 + P["Gbig(rho)"], 3: G0 + P["Gbig(tau2)"], 4: G0 + P["Gbig(tau3)"],
     5: A * A / (2 * rhop) + P["J5"] + P["R5"], 6: P["G6"],
     7: A7 / rhop - 1 / rhop + 1 / t1 + P["R7"], 8: a * (1 / rhop - 1 / t1) + P["J8"] + P["R8"]}
PASC = {1: 38.8989, 2: -5.88606, 3: -4.13106, 4: -5.20164, 5: 1.84027, 6: 0.628688, 7: 0.420003, 8: 0.913626}
P2 = json.load(open("pascadi2025_p2/results_pascadi.json"))["derived_m10"]
for n in G:
    print(f"G{n} P1 {G[n]:+.9f}  P2 {P2[f'G{n}']:+.9f} (P1-P2 {G[n]-P2[f'G{n}']:+.1e})  Pascadi {PASC[n]:+.6f}  "
          f"P1-Pascadi {G[n]-PASC[n]:+.2e}")
SG = sum(G.values()); H = P["H2Wu"]
print(f"G0 {G0:.9f} (P2 {P2['G0']:.9f});  G(mu) {Gmu:.9f} (P2 {P2['G(mu)']:.9f});  H2Wu {H:.10f} (P2 {P2['H2Wu']:.10f})")
print(f"sum G1..G8 {SG:.8f}  (Pascadi's table {sum(PASC.values()):.6f})")
c = 5 * math.exp(0.5772156649015329)
I_nb = [0.03302946361237290, 0.02478468883695257, 0.00846702943501183, 0.01675350300679948, 0.05668271226232162,
        0.02644591610152882, 0.01360882928201226, 0.00009883205176123, 0.00028248190833078, 0.00028723757374168,
        0.00023178530401682, 3.80087e-6, 1.0232e-8]
SInb = sum(I_nb)
C = lambda SG_, SI: (SG_ - H + Gmu * SI) / c
out = open("assemble_full_2023.out").read()
i15 = [float(x) for x in re.search(r"sum I9\.\.I15 in \[(\S+), (\S+)\]", out).groups()]
i16 = [float(x) for x in re.search(r"I16\.\.I21 \(true\) in \[(\S+), (\S+)\]", out).groups()]
print(f"Pascadi's printed G's + our G(mu), H2Wu + notebook I's: C = {C(sum(PASC.values()), SInb):.7f}  (Pascadi: 3.20254)")
print(f"our G's + notebook I's:                               C = {C(SG, SInb):.7f}")
lo, hi = C(SG, i15[0] + i16[0]), C(SG, i15[1] + i16[1])
print(f"our G's + certified I9..I15 + true I16..I21:            C in [{lo:.7f}, {hi:.7f}]  (float G's)")
print(f"Pascadi's Cor. 1.4 (3.203) holds by the method: {hi < 3.203} (margin {3.203 - hi:.1e});  "
      f"3.20254 reproduced: {hi <= 3.20254}")
