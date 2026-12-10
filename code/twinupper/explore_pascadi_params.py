"""EXPLORATION (Session 97; Heuristic / exploratory, float64, NOT a certificate, NOT a result).
How sensitive is the theta = 0 twin constant of Pascadi arXiv:2505.00653v2 (Lichtman arXiv:2309.08522v1 Sec. 7 sieve)
to the parameters (7.12)?  Pascadi: "we have omitted various parameter optimizations".

C(p) = (G1+..+G8 - H2Wu + G(mu) * (I9+..+I15 + true four-prime terms)) / (5 e^gamma), with
  G's from Program 2 (indep_pascadi; variant 'derived'; m = 7 Gauss-Legendre, |m10-m7| ~ 5e-13 at (7.12)),
  I9..I15 from the audited engine lichtman_In.I3, four-prime terms from lichtman_delta (m = 1 terms, valid when the
  omega-argument is < 1 on D16..D19 and Gamma_20, Gamma_21 are empty; both checked per point).
Constraints of Prop. 7.1: 0 < eps <= 0.1 <= rho' <= tau1 < mu <= tau2 < tau3 <= rho <= 0.3, mu <= mu_0 = 1/4.
Usage: python3 explore_pascadi_params.py base | grad <h> | point rho t3 t2 mu t1 rhop     (appends to runs/s97/explore.jsonl)
"""
import sys, os, json, time, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "indep_pascadi"))
import numpy as np
import level, tri, run2d, assemble as A2
import lichtman_In as LI
import lichtman_delta as LD

BASE = dict(rho=0.275, t3=0.24589, t2=0.211, mu=0.210, t1=0.163, rhop=0.12313)
EPS = 0.002
C5 = 5 * math.exp(0.5772156649015329)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../runs/s97/explore.jsonl")
L = level.Level("derived")


def feasible(p):
    return (0.1 <= p["rhop"] <= p["t1"] < p["mu"] <= p["t2"] < p["t3"] <= p["rho"] <= 0.3 and p["mu"] <= 0.25)


def Gs(p, m=7):
    rho, t3, t2, mu, t1, rhop = (p[k] for k in ("rho", "t3", "t2", "mu", "t1", "rhop"))
    E, Tt, Uu, b = tri.bvec(EPS), tri.bvec(0, 1), tri.bvec(0, 0, 1), tri.bvec
    dom = {"TA": (EPS, rhop, E, Tt, E, Uu), "TB": (rhop, t1, E, Tt, E, Uu), "TC": (t1, mu, E, Tt, E, Uu),
           "T0": (rhop, mu, E, b(rhop), E, Uu), "T5": (rhop, mu, b(rhop), Tt, E, b(rhop)),
           "T7": (rhop, t1, b(rhop), Tt, E, Uu), "T8": (t1, mu, b(rhop), b(t1), E, Uu)}
    T = {n: tri.Tri(L, *d, m=m).integrate() for n, d in dom.items()}
    for mod in (run2d, A2):
        mod.rho, mod.t3, mod.mu, mod.rhop, mod.t2, mod.t1, mod.eps = rho, t3, mu, rhop, t2, t1, EPS
    D = run2d.parts(m + 3)
    return A2.assemble(T, D)


def Is(p):
    rho, t3, t2, t1, rhop = p["rho"], p["t3"], p["t2"], p["t1"], p["rhop"]
    D3 = [(t1, t3, t1, t3, t1, t3), (t1, t2, t1, t2, t2, rho), (t1, t2, t2, t3, t2, t3),
          (rhop, t1, rhop, t1, t3, rho), (rhop, t1, t1, t2, t2, rho), (rhop, t1, t2, rho, t2, rho),
          (t1, t2, t2, t3, t3, rho)]
    s3 = sum(LI.I3(*d) for d in D3)
    # four-prime m = 1 terms: need omega-argument (1-t-u-v-w)/v < 1 on D16..D19 (max at the lower corner, v smallest)
    D4 = {16: [(t2, t3)] * 4, 17: [(t2, t3)] * 3 + [(t3, rho)], 18: [(t2, t3)] * 2 + [(t3, rho)] * 2,
          19: [(t1, t2)] + [(t3, rho)] * 3}
    for n, d in D4.items():
        lows = [a for a, _ in d]
        # ordered t<u<v<w: smallest admissible v is max(lows[2], lows[1], lows[0]); numerator max at all lower ends
        v = max(lows[:3]); num = 1 - lows[0] - max(lows[0], lows[1]) - v - max(v, lows[3])
        assert num / v < 1, ("omega-argument >= 1 somewhere on D%d" % n)
    assert t2 + 4 * t3 > 1 and 6 * t3 > 1, "Gamma_20/21 not empty"
    LD.rho, LD.rhop, LD.t1, LD.t2, LD.t3 = rho, rhop, t1, t2, t3
    LD.D = D4
    s4 = sum(LD.delta(n) for n in D4)
    return s3, s4


def C(p):
    assert feasible(p), p
    t0 = time.time()
    o = Gs(p)
    s3, s4 = Is(p)
    c = (o["sumG"] - o["H2Wu"] + o["G(mu)"] * (s3 + s4)) / C5
    rec = dict(p=p, C=c, sumG=o["sumG"], H2Wu=o["H2Wu"], Gmu=o["G(mu)"], I9_15=s3, I16_19=s4,
               secs=round(time.time() - t0, 1))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print(json.dumps(rec), flush=True)
    return c


if __name__ == "__main__":
    if sys.argv[1] == "base":
        C(BASE)
    elif sys.argv[1] == "grad":
        h = float(sys.argv[2]); keys = sys.argv[3:] or list(BASE)
        for k in keys:
            for s in (+1, -1):
                p = dict(BASE); p[k] = round(p[k] + s * h, 10)
                if feasible(p):
                    C(p)
                else:
                    print("infeasible", k, s, flush=True)
    elif sys.argv[1] == "point":
        C(dict(zip(("rho", "t3", "t2", "mu", "t1", "rhop"), map(float, sys.argv[2:8]))))
