"""S104 (Heuristic / exploratory, float): INDEPENDENT Program 1 evaluation of Lichtman 2021 (6.24) (Wu refinement
included) at given parameters, by text substitution of the parameter line in the audited S91 Program 1 files
(code/twinupper/lichtman_Gn.py, lichtman_Gn_part.py, lichtman_In.py, lichtman_delta.py) into a fresh directory.
I_16..I_19 are the true m = 1 values (lichtman_delta.delta); I_20, I_21 are asserted empty (as in the S101 driver).
Program 2 (code/explore/twin_upper_retune2021.py) shares none of the G / I3 code with this.
Usage: python3 p1_2021_point_s104.py '<json with rho,rhop,t1,t2,t3,eps>' <outdir>   (~15 min on 4 cores)
Optional: add the level-11/21 repair of code/explore/f8_repair2021_s104.py when t2 > 1/5."""
import sys, os, json, math, subprocess, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
TU = os.path.abspath(os.path.join(HERE, "..", "twinupper"))
p = json.loads(sys.argv[1]); out = os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True)
OLD6 = "rho, rhop, t1, t2, t3, eps = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589, 0.002"
OLD5 = "rho, rhop, t1, t2, t3 = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589"
NEW6 = "rho, rhop, t1, t2, t3, eps = %r, %r, %r, %r, %r, %r" % tuple(p[k] for k in ("rho", "rhop", "t1", "t2", "t3", "eps"))
NEW5 = "rho, rhop, t1, t2, t3 = %r, %r, %r, %r, %r" % tuple(p[k] for k in ("rho", "rhop", "t1", "t2", "t3"))
for f in ("lichtman_Gn.py", "lichtman_Gn_part.py", "lichtman_In.py", "lichtman_delta.py"):
    s = open(os.path.join(TU, f)).read()
    n = s.count(OLD6) + s.count(OLD5)
    assert n == (0 if f == "lichtman_Gn_part.py" else 1), (f, n)
    open(os.path.join(out, f), "w").write(s.replace(OLD6, NEW6).replace(OLD5, NEW5))
env = dict(os.environ, PYTHONPATH=out + os.pathsep + TU, OMP_NUM_THREADS="1")
if os.path.exists(os.path.join(out, "parts.jsonl")):
    os.remove(os.path.join(out, "parts.jsonl"))
groups = [["R(1/5)", "R(rho')", "R(tau1)", "Gbig(rho)", "Gbig(tau2)"], ["R0", "Gbig(tau3)", "GbigWu(rho)"],
          ["R5", "J5", "G6"], ["R7", "R8", "J8"]]
procs = [subprocess.Popen([sys.executable, "lichtman_Gn_part.py", *g], cwd=out, env=env,
                          stdout=open(os.path.join(out, "parts%d.out" % i), "w"), stderr=subprocess.STDOUT)
         for i, g in enumerate(groups)]
code_I = ("import json, lichtman_In as I; r = {n: I.I3(*b) for n, b in I.D3.items()}; "
          "print(json.dumps(r))")
rI = subprocess.run([sys.executable, "-c", code_I], cwd=out, env=env, capture_output=True, text=True)
code_D = "import json, lichtman_delta as D; print(json.dumps({n: D.delta(n) for n in D.D}))"
rD = subprocess.run([sys.executable, "-c", code_D], cwd=out, env=env, capture_output=True, text=True)
for pr in procs:
    pr.wait()
I3 = {int(k): v for k, v in json.loads(rI.stdout.strip().splitlines()[-1]).items()}
DL = {int(k): v for k, v in json.loads(rD.stdout.strip().splitlines()[-1]).items()}
P = {d["name"]: d["value"] for d in map(json.loads, open(os.path.join(out, "parts.jsonl")))}
rho, rhop, t1, t2, t3 = (p[k] for k in ("rho", "rhop", "t1", "t2", "t3"))
assert t2 + 4 * t3 > 1 and 6 * t3 > 1
A = math.log(0.2 / rhop); A7 = math.log(t1 / rhop); a = math.log(0.2 / t1)
G1_5 = 5 + P["R(1/5)"]; G0 = -A / rhop + P["R0"]
G = {1: 4 * (1 / rhop + P["R(rho')"]) + 1 / t1 + P["R(tau1)"],
     2: G0 + P["Gbig(rho)"], 3: G0 + P["Gbig(tau2)"], 4: G0 + P["Gbig(tau3)"],
     5: A * A / (2 * rhop) + P["J5"] + P["R5"], 6: P["G6"],
     7: A7 / rhop - 1 / rhop + 1 / t1 + P["R7"], 8: a * (1 / rhop - 1 / t1) + P["J8"] + P["R8"]}
G2Wu = G0 + P["GbigWu(rho)"]
c = 5 * math.exp(0.5772156649015329)
SG = sum(G.values()); SI = sum(I3.values()) + sum(DL.values())
C622 = (SG + G1_5 * SI) / c; C624 = (SG - G[2] + G2Wu + G1_5 * SI) / c
res = dict(params=p, G=G, G2Wu=G2Wu, G15=G1_5, I3=I3, delta=DL, SI=SI, C622=C622, C624=C624)
sys.path.insert(0, HERE)
import f8_repair2021_s104 as FR
res["repair"] = float(FR.R(t2, rhop)); res["C624_repaired"] = C624 + res["repair"]
json.dump(res, open(os.path.join(out, "result.json"), "w"), indent=1)
print(json.dumps({k: res[k] for k in ("C622", "C624", "repair", "C624_repaired", "SI", "G15")}))
