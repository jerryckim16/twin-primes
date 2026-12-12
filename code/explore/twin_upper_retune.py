"""EXPLORATION (Session 101, 12 Dec 2026; Heuristic / exploratory, float64, NOT a certificate).

Question: are the parameters (rho, rho', tau1, tau2, tau3, mu) of Lichtman's twin-prime upper-bound method
(arXiv:2309.08522v1, Prop. 7.1, (7.10)) at Pascadi's theta = 0 (arXiv:2505.00653v2, Cor. 1.4) locally optimal?
Both authors say they did not fully optimise. Prop. 7.1 is stated for every
    0 < eps <= 0.1 <= rho' <= tau1 < mu <= tau2 < tau3 <= rho <= 0.3,  mu <= mu_alpha (= 1/4 at theta = 0).
C(params) = (G1 + ... + G8 - H2Wu + G(mu) * (I9 + ... + I21)) / (5 e^gamma).

Engines reused unchanged (both audited in Sessions 91-99): the G's from Program 2 (code/twinupper/pascadi2025_p2,
variant 'derived', theta = 0), I9..I15 from code/twinupper/lichtman_In.I3, and the true four-prime terms
I16..I19 as the m = 1 counts delta_n (code/twinupper/lichtman_delta.py; pilot section 3). Validity of that
replacement is ASSERTED for each parameter point (m = 1 forced, 3-prime sums < 1, I20 = I21 = 0).
NOT checked here: whether Prop. 7.1's proof (via [Lichtman 2021, Prop. 6.3]) needs further hidden conditions;
the Wu H_{4/7} table needs level >= 4/7 on its range (asserted: vt(rho) >= 4/7).

Usage (from code/twinupper/pascadi2025_p2):  python3 -I ../../explore/twin_upper_retune.py base|grad|point <json>
"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__))
P2 = os.path.join(HERE, "..", "twinupper", os.environ.get("RETUNE_P2", "pascadi2025_p2"))  # or indep2023 (theta = 7/32)
TU = os.path.join(HERE, "..", "twinupper")
os.chdir(P2)
sys.path[:0] = [P2, TU]
import numpy as np
import level, run2d, assemble as asm
from tri import Tri, bvec
import lichtman_In as LI
import lichtman_delta as LD

BASE = dict(rho=0.275, t3=0.24589, t2=0.211, mu=0.210, t1=0.163, rhop=0.12313, eps=0.002)
M3 = int(os.environ.get("RETUNE_M", "7"))
LI.EPSABS = 1e-11


def check(p):
    rho, t3, t2, mu, t1, rhop, eps = (p[k] for k in ("rho", "t3", "t2", "mu", "t1", "rhop", "eps"))
    assert 0 < eps <= 0.1 <= rhop <= t1 < mu <= t2 < t3 <= rho <= 0.3, p
    assert mu <= level.MU0 + 1e-15, "mu <= mu_0 = (1-theta)/(4-3theta)"
    assert float(level.vt1(np.array(rho))) >= 4 / 7, "Wu H_{4/7} needs level >= 4/7 at t = rho"
    # well-factorability (Lichtman 2023 (6.11): D1...D_{m-1} D_m^2 < D) of b = p1 p2 in G6, binding at (tau3, tau1);
    # S101 audit F7 (added after the first searches; those searched points all satisfy it, checked in the notes)
    v3 = float(level.vt1(np.array(t3)))
    assert t3 + 2 * t1 < v3 and 2 * t3 < v3, "G6 well-factorability"
    # 3-dim switched sets: max t+u+v < 1 (no m = 1 products)
    for d in LI_D3(p).values():
        assert d[1] + d[3] + d[5] < 1, ("3-dim sum", d)
    # 4-dim: cofactor forced to be 1:  1 - (sum of mins) < min of 3rd variable  ->  m = 1
    for n, box in LD_D(p).items():
        lows = [b[0] for b in box]
        assert 1 - sum(lows) < sorted(lows)[2] if n != 19 else 1 - sum(lows) < t3, ("m=1 forcing", n)
    assert t2 + 4 * t3 > 1 and 6 * t3 > 1, "I20, I21 empty"


def LI_D3(p):
    rho, t3, t2, t1, rhop = p["rho"], p["t3"], p["t2"], p["t1"], p["rhop"]
    return {9: (t1, t3, t1, t3, t1, t3), 10: (t1, t2, t1, t2, t2, rho), 11: (t1, t2, t2, t3, t2, t3),
            12: (rhop, t1, rhop, t1, t3, rho), 13: (rhop, t1, t1, t2, t2, rho), 14: (rhop, t1, t2, rho, t2, rho),
            15: (t1, t2, t2, t3, t3, rho)}


def LD_D(p):
    rho, t3, t2, t1 = p["rho"], p["t3"], p["t2"], p["t1"]
    return {16: [(t2, t3)] * 4, 17: [(t2, t3)] * 3 + [(t3, rho)], 18: [(t2, t3)] * 2 + [(t3, rho)] * 2,
            19: [(t1, t2)] + [(t3, rho)] * 3}


def C_of(p, m=M3):
    p = {**BASE, **p}
    check(p)
    t0 = time.time()
    for mod in (run2d, asm):
        for k in ("rho", "t3", "t2", "mu", "t1", "rhop", "eps"):
            setattr(mod, k, p[k])
    rho, t3, t2, mu, t1, rhop, eps = (p[k] for k in ("rho", "t3", "t2", "mu", "t1", "rhop", "eps"))
    D2 = run2d.parts(m + 3)
    L = level.Level("derived")
    E, Tt, Uu = bvec(eps), bvec(0, 1), bvec(0, 0, 1)
    DOM = {"TA": (eps, rhop, E, Tt, E, Uu), "TB": (rhop, t1, E, Tt, E, Uu), "TC": (t1, mu, E, Tt, E, Uu),
           "T0": (rhop, mu, E, bvec(rhop), E, Uu), "T5": (rhop, mu, bvec(rhop), Tt, E, bvec(rhop)),
           "T7": (rhop, t1, bvec(rhop), Tt, E, Uu), "T8": (t1, mu, bvec(rhop), bvec(t1), E, Uu)}
    T = {n: Tri(L, *d, m=m).integrate() for n, d in DOM.items()}
    G = asm.assemble(T, D2)
    LI.rho, LI.rhop, LI.t1, LI.t2, LI.t3 = rho, rhop, t1, t2, t3
    I3 = {n: LI.I3(*d) for n, d in LI_D3(p).items()}
    LD.D = LD_D(p)
    I4 = {n: LD.delta(n) for n in LD.D}
    SI = sum(I3.values()) + sum(I4.values())
    C = (G["sumG"] - G["H2Wu"] + G["G(mu)"] * SI) / (5 * math.exp(0.5772156649015329))
    return dict(params=p, m=m, C=C, sumG=G["sumG"], H2Wu=G["H2Wu"], Gmu=G["G(mu)"], SI=SI,
                G={k: G[k] for k in ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8")},
                I={**I3, **I4}, secs=round(time.time() - t0, 1))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "point":
        r = C_of(json.loads(sys.argv[2]))
        print(json.dumps(r), flush=True)
    elif mode == "grad":
        from multiprocessing import Pool
        h = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-3
        base = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
        b = {**BASE, **base}
        pts = [dict(base)]
        for k in ("rho", "t3", "t2", "mu", "t1", "rhop", "eps"):
            hk = h if k != "eps" else 5e-4
            pts += [{**base, k: b[k] + hk}, {**base, k: b[k] - hk}]
        ok = []
        for q in pts:
            try:
                check({**BASE, **q}); ok.append(q)
            except AssertionError as e:
                print("skip", q, e, flush=True)
        with Pool(4) as pool:
            for r in pool.imap(C_of, ok):
                print(json.dumps(r), flush=True)
    elif mode == "pts":
        from multiprocessing import Pool
        ok = []
        for q in json.loads(sys.argv[2]):
            try:
                check({**BASE, **q}); ok.append(q)
            except AssertionError as e:
                print("skip", json.dumps(q), str(e)[:200], flush=True)
        with Pool(4) as pool:
            for r in pool.imap(C_of, ok):
                print(json.dumps(r), flush=True)
    elif mode == "search":
        # pattern search: python3 twin_upper_retune.py search <start json> <step> <free keys comma> <min step>
        from multiprocessing import Pool
        x = {**BASE, **json.loads(sys.argv[2])}
        step, keys, smin = float(sys.argv[3]), sys.argv[4].split(","), float(sys.argv[5])
        pool = Pool(4)
        best = C_of(x)
        print(json.dumps({"iter": 0, "step": step, **best}), flush=True)
        it = 0
        while step >= smin:
            it += 1
            cand = []
            for k in keys:
                for sgn in (1, -1):
                    q = {**x, k: round(x[k] + sgn * step, 7)}
                    try:
                        check(q); cand.append(q)
                    except AssertionError:
                        pass
            res = list(pool.imap(C_of, cand))
            imp = sorted([r for r in res if r["C"] < best["C"] - 1e-8], key=lambda r: r["C"])
            if imp:
                # combine the improving directions (one per key) and try the combination too
                comb = dict(x)
                for r in imp:
                    for k in keys:
                        if r["params"][k] != x[k] and comb[k] == x[k]:
                            comb[k] = r["params"][k]
                try:
                    check(comb); rc = C_of(comb)
                except AssertionError:
                    rc = None
                new = imp[0] if rc is None or rc["C"] >= imp[0]["C"] else rc
                best, x = new, dict(new["params"])
            else:
                step /= 2
            print(json.dumps({"iter": it, "step": step, **best}), flush=True)
