"""Session 97 EXPLORATION check (Heuristic / exploratory): Program 1's G's at the line-search point X (parameters in
runs/s97/pointX.txt; theta = 0, w 'derived'), compared with the probe value (Program 2 G's) in runs/s97/explore.jsonl.
I's: Program 1 engine (probe) and Program 2 engine (runs/s97/indepI_X.log); four-prime m = 1 terms from the probe."""
import json, math
X = list(map(float, open("../../runs/s97/pointX.txt").read().split()))
rho, t3, t2, mu, t1, rhop = X
P = {}
for fn in ("partsX_c.jsonl", "partsX_d.jsonl"):
    for d in map(json.loads, open(fn)):
        assert d["TH"] == 0.0 and d["W"] == "derived" and d["params"] == X
        P[d["name"]] = d["value"]
A = math.log(mu / rhop); A7 = math.log(t1 / rhop); a = math.log(mu / t1)
G0 = -A / rhop + P["R0"]
G = {1: 4 * (1 / rhop + P["R(rho')"]) + 1 / t1 + P["R(tau1)"], 2: G0 + P["Gbig(rho)"], 3: G0 + P["Gbig(tau2)"],
     4: G0 + P["Gbig(tau3)"], 5: A * A / (2 * rhop) + P["J5"] + P["R5"], 6: P["G6"],
     7: A7 / rhop - 1 / rhop + 1 / t1 + P["R7"], 8: a * (1 / rhop - 1 / t1) + P["J8"] + P["R8"]}
Gmu = 1 / mu + P["R(mu)"]; SG = sum(G.values())
probe = [r for r in map(json.loads, open("../../runs/s97/explore.jsonl"))
         if [r["p"][k] for k in ("rho", "t3", "t2", "mu", "t1", "rhop")] == X][-1]
I2 = float([l for l in open("../../runs/s97/indepI_X.log") if l.startswith("sum I_9")][0].split("=")[1])
c5 = 5 * math.exp(0.5772156649015329)
print("X =", X)
print(f"sum G: P1 {SG:.10f}  P2(probe) {probe['sumG']:.10f}  diff {SG-probe['sumG']:+.1e}")
print(f"G(mu): P1 {Gmu:.10f}  P2(probe) {probe['Gmu']:.10f}  diff {Gmu-probe['Gmu']:+.1e}")
print(f"H2Wu: P1 {P['H2Wu']:.12f}  P2(probe) {probe['H2Wu']:.12f}")
print(f"I9..I15: engine1 {probe['I9_15']:.10f}  engine2 {I2:.10f}  diff {I2-probe['I9_15']:+.1e};  I16..19 (m=1) {probe['I16_19']:.8f}")
for lab, SI in (("P1 G's, engine1 I's", probe['I9_15']), ("P1 G's, engine2 I's", I2)):
    print(f"C ({lab}) = {(SG - P['H2Wu'] + Gmu * (SI + probe['I16_19'])) / c5:.7f}   probe {probe['C']:.7f}")
