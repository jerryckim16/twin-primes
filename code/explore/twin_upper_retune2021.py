"""EXPLORATION (Session 101; Heuristic / exploratory, float64, NOT a certificate).
Parameter re-tune of Lichtman's REFEREED twin upper bound, arXiv:2109.02851v2 = Algebra Number Theory 19(1) 2025,
Proposition 6.3 / (6.22) WITHOUT the Wu refinement (so no imported H-table):
    C = (G1 + ... + G8 + G(1/5) * (I9 + ... + I21)) / (5 e^gamma),
valid (as stated in Sec. 6.2 and Lemma 6.2) for 0.1 <= rho' <= tau1 < 0.2 <= tau2 < tau3 <= rho <= 0.3; the proof of
(6.15) uses c in [1/5, 2/7], so we also require rho <= 2/7. Printed parameters (6.21) give 3.30042 (paper).
Engines: the S91 helper's independent Program 2 (code/twinupper/indep/indep_G.py, indep_In.py), unchanged, with the
module parameters overridden; I16..I19 replaced by the true m = 1 counts delta_n (pilot section 3; same closed form as
code/twinupper/lichtman_delta.py), with the m = 1 forcing condition asserted.
Usage (any cwd): python3 twin_upper_retune2021.py point '<json>' | pts '<json list>' | search '<json>' step keys minstep
"""
import sys, os, json, math, time, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
IND = os.path.join(HERE, "..", "twinupper", "indep")
TU = os.path.join(HERE, "..", "twinupper")
os.chdir(IND); sys.path[:0] = [IND, TU]
import numpy as np
import indep_G as G21
import indep_In as I21
import lichtman_delta as LD

BASE = dict(rho=0.27195, rhop=0.12313, t1=0.16288, t2=0.20867, t3=0.24589, eps=0.002)
M = int(os.environ.get("RETUNE_M", "7"))


def D3(p):
    rho, rhop, t1, t2, t3 = p["rho"], p["rhop"], p["t1"], p["t2"], p["t3"]
    return {9: [(t1, t3), ('0', t3), ('1', t3)], 10: [(t1, t2), ('0', t2), (t2, rho)],
            11: [(t1, t2), (t2, t3), ('1', t3)], 12: [(rhop, t1), ('0', t1), (t3, rho)],
            13: [(rhop, t1), (t1, t2), (t2, rho)], 14: [(rhop, t1), (t2, rho), ('1', rho)],
            15: [(t1, t2), (t2, t3), (t3, rho)]}


def D4(p):
    rho, t1, t2, t3 = p["rho"], p["t1"], p["t2"], p["t3"]
    return {16: [(t2, t3)] * 4, 17: [(t2, t3)] * 3 + [(t3, rho)], 18: [(t2, t3)] * 2 + [(t3, rho)] * 2,
            19: [(t1, t2)] + [(t3, rho)] * 3}


def check(p):
    rho, rhop, t1, t2, t3, eps = (p[k] for k in ("rho", "rhop", "t1", "t2", "t3", "eps"))
    assert 0 < eps and 0.1 <= rhop <= t1 < 0.2 <= t2 < t3 <= rho <= 2 / 7, p
    # well-factorability of p1 p2 in G6 at 2021 level (2 - t)/3 (S101 audit F7)
    assert t3 + 2 * t1 < (2 - t3) / 3 and 2 * t3 < (2 - t3) / 3, "G6 well-factorability"
    # 3-dim switched sets: largest t+u+v < 1 (no m = 1 products of three primes)
    assert max(3 * t3, 2 * t2 + rho, t2 + 2 * t3, 2 * t1 + rho, t1 + t2 + rho, t1 + 2 * rho, t2 + t3 + rho) < 1
    for n, box in D4(p).items():
        lows = sorted(b[0] for b in box)
        assert 1 - sum(lows) < lows[2], ("m=1 forcing", n)
    assert t2 + 4 * t3 > 1 and 6 * t3 > 1, "I20, I21 empty"


def C_of(p, m=M):
    p = {**BASE, **p}
    check(p)
    t0 = time.time()
    for k in ("rho", "rhop", "t1", "t2", "t3", "eps"):
        setattr(G21, k, p[k]); setattr(I21, k, p[k])
    I21.D3 = D3(p)
    with contextlib.redirect_stdout(io.StringIO()):
        out, G = G21.main(m)
    I = {n: I21.I3(n, 10)[0] for n in range(9, 16)}
    LD.D = D4(p)
    for n in LD.D:
        I[n] = LD.delta(n)
    SG, SI = sum(G.values()), sum(I.values())
    C = (SG + out["G(1/5)"] * SI) / (5 * math.exp(0.5772156649015329))
    return dict(params=p, m=m, C=C, sumG=SG, G15=out["G(1/5)"], SI=SI, G={str(k): v for k, v in G.items()},
                I={str(k): v for k, v in I.items()}, secs=round(time.time() - t0, 1))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "point":
        print(json.dumps(C_of(json.loads(sys.argv[2]))), flush=True)
    elif mode in ("pts", "search"):
        from multiprocessing import Pool
        pool = Pool(4)
        if mode == "pts":
            ok = []
            for q in json.loads(sys.argv[2]):
                try:
                    check({**BASE, **q}); ok.append(q)
                except AssertionError as e:
                    print("skip", json.dumps(q), str(e)[:150], flush=True)
            for r in pool.imap(C_of, ok):
                print(json.dumps(r), flush=True)
        else:
            x = {**BASE, **json.loads(sys.argv[2])}
            step, keys, smin = float(sys.argv[3]), sys.argv[4].split(","), float(sys.argv[5])
            best = C_of(x); it = 0
            print(json.dumps({"iter": 0, "step": step, **best}), flush=True)
            while step >= smin:
                it += 1; cand = []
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
