"""EXPLORATION cross-check (Session 101; Heuristic / exploratory, float64, NOT a certificate).
Recomputes C(params) of twin_upper_retune.py with DIFFERENT engines:
  G's: Program 1 (code/twinupper/lichtman2023_Gn.py via pascadi2025_Gn.py overrides: theta = 0, 'derived' w-term;
       set TH=7/32 by RETUNE_TH=7/32 for Lichtman 2023), exact reductions G(c) = 1/c + R(c) etc.;
  I9..I15: the S91 helper's independent engine (code/twinupper/indep/indep_In.py, plane-split Nested Gauss);
  I16..I19 (m = 1 counts delta_n): plain Monte Carlo over the 3-dim (t,u,v) region with w = 1 - t - u - v.
Usage (from code/twinupper): python3 ../explore/twin_upper_retune_p1.py '<params json>' [nMC]
"""
import sys, os, json, math, time
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
TU = os.path.join(HERE, "..", "twinupper")
os.chdir(TU); sys.path[:0] = [TU]
import numpy as np

BASE = dict(rho=0.275, t3=0.24589, t2=0.211, mu=0.210, t1=0.163, rhop=0.12313, eps=0.002)
p = {**BASE, **json.loads(sys.argv[1])}
NMC = int(sys.argv[2]) if len(sys.argv) > 2 else 4_000_000
TH = eval(os.environ.get("RETUNE_TH", "0"))
NAMES = ["R(mu)", "R(rho')", "R(tau1)", "R0", "R5", "R7", "R8", "Gbig(rho)", "Gbig(tau2)", "Gbig(tau3)",
         "H2Wu", "J5", "G6", "J8"]


def setup():
    import lichtman2023_Gn as P
    if TH == 0:
        import pascadi2025_Gn  # noqa: F401  (installs theta = 0 and the derived w-term into P)
    P.TH = TH
    for k in ("rho", "t3", "t2", "mu", "t1", "rhop", "eps"):
        setattr(P, k, p[k])
    return P


def job(name):
    P = setup()
    t = time.time(); v = P.JOBS[name]()
    return name, v, round(time.time() - t, 1)


def I_indep():
    sys.path.insert(0, os.path.join(TU, "indep"))
    os.chdir(os.path.join(TU, "indep"))
    import indep_In as Q
    rho, rhop, t1, t2, t3 = p["rho"], p["rhop"], p["t1"], p["t2"], p["t3"]
    Q.D3 = {9: [(t1, t3), ('0', t3), ('1', t3)], 10: [(t1, t2), ('0', t2), (t2, rho)],
            11: [(t1, t2), (t2, t3), ('1', t3)], 12: [(rhop, t1), ('0', t1), (t3, rho)],
            13: [(rhop, t1), (t1, t2), (t2, rho)], 14: [(rhop, t1), (t2, rho), ('1', rho)],
            15: [(t1, t2), (t2, t3), (t3, rho)]}
    out = {n: Q.I3(n, 10)[0] for n in Q.D3}
    os.chdir(TU)
    return out


def delta_mc(N, seed=11):
    """delta_n = int dt du dv / (t u v w), w = 1-t-u-v, over (t,u,v,w) in D_n (t<u<v<w), by Monte Carlo."""
    rho, t1, t2, t3 = p["rho"], p["t1"], p["t2"], p["t3"]
    rng = np.random.default_rng(seed)
    boxes = {16: [(t2, t3)] * 4, 17: [(t2, t3)] * 3 + [(t3, rho)], 18: [(t2, t3)] * 2 + [(t3, rho)] * 2,
             19: [(t1, t2)] + [(t3, rho)] * 3}
    out = {}
    for n, B in boxes.items():
        lo = np.array([b[0] for b in B[:3]]); hi = np.array([b[1] for b in B[:3]])
        X = rng.uniform(lo, hi, size=(N, 3)); t, u, v = X.T
        w = 1 - t - u - v
        ok = (t < u) & (u < v) & (v < w) & (w > B[3][0]) & (w < B[3][1])
        val = np.where(ok, 1 / (t * u * v * np.where(ok, w, 1)), 0.0) * np.prod(hi - lo)
        out[n] = (val.mean(), val.std() / math.sqrt(N))
    return out


if __name__ == "__main__":
    T0 = time.time()
    with Pool(4) as pool:
        Ires = pool.apply_async(I_indep)
        R = {n: v for n, v, s in pool.imap_unordered(job, NAMES)}
        I3 = Ires.get()
    D = delta_mc(NMC)
    rho, t3, t2, mu, t1, rhop = (p[k] for k in ("rho", "t3", "t2", "mu", "t1", "rhop"))
    A = math.log(mu / rhop); A7 = math.log(t1 / rhop); a = math.log(mu / t1)
    Gmu = 1 / mu + R["R(mu)"]; G0 = -A / rhop + R["R0"]
    G = {1: 4 * (1 / rhop + R["R(rho')"]) + 1 / t1 + R["R(tau1)"],
         2: G0 + R["Gbig(rho)"], 3: G0 + R["Gbig(tau2)"], 4: G0 + R["Gbig(tau3)"],
         5: A * A / (2 * rhop) + R["J5"] + R["R5"], 6: R["G6"],
         7: A7 / rhop - 1 / rhop + 1 / t1 + R["R7"], 8: a * (1 / rhop - 1 / t1) + R["J8"] + R["R8"]}
    SI = sum(I3.values()) + sum(d[0] for d in D.values())
    SIse = math.sqrt(sum(d[1] ** 2 for d in D.values()))
    c = 5 * math.exp(0.5772156649015329)
    C = (sum(G.values()) - R["H2Wu"] + Gmu * SI) / c
    print(json.dumps(dict(params=p, TH=TH, C=C, C_mc_se=Gmu * SIse / c, sumG=sum(G.values()), H2Wu=R["H2Wu"],
                          Gmu=Gmu, SI=SI, G=G, I3=I3, delta=D, secs=round(time.time() - T0))), flush=True)
