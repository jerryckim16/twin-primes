"""EXPLORATION (Session 106, 14 Dec 2026 UTC; Heuristic / exploratory, float64, NOT a certificate).

Follow-up 0a(ii) of S104: at Pascadi's theta = 0 (Lichtman's (7.10) method), is a point with mu and/or tau2 slightly
above 1/5, paying the F8 window repair at level 11/21 (Maynard I, arXiv:2006.06572 Thm 1.1, absolute values) on the
corner K = {t + 4u > 1}, better than the certified gap-free point (C in [3.19364791, 3.19366288], S103)?
Engines reused unchanged: C from code/explore/twin_upper_retune.py (Program 2, audited S101-S103) and the repair cost
from code/explore/f8_corner_cost_level.py (S104; dC = (SI * dG(mu) + dG5) / (5 e^gamma)).
Usage: OMP_NUM_THREADS=1 python3 code/explore/f8_repair_theta0_s106.py grid|point '<json>'   (output runs/s106/)
"""
import sys, os, json, math
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.abspath(os.path.join(ROOT, "runs", "s106"))
mode = sys.argv[1]
arg = sys.argv[2] if len(sys.argv) > 2 else "{}"
sys.argv = [sys.argv[0], str(11 / 21)]          # repair level for f8_corner_cost_level
sys.path.insert(0, HERE)
import f8_corner_cost_level as FC                 # LNEW = 11/21
import twin_upper_retune as RT                    # chdirs to code/twinupper/pascadi2025_p2
EG5 = 5 * math.exp(0.5772156649015329)
GAPFREE = dict(rho=0.273, t3=0.2559, t2=0.2, mu=0.1999, t1=0.172, rhop=0.13113, eps=0.002)
NGRID = (40, 40, 240)


def evaluate(q):
    p = {**GAPFREE, **q}
    try:
        r = RT.C_of(p)
    except AssertionError as e:
        return dict(params=p, error=str(e)[:200])
    c = FC.cost("pascadi2025_p2", r["params"], *NGRID)
    rep = (r["SI"] * c["dGmu"] + c["dG5"]) / EG5
    return dict(params=r["params"], C0=r["C"], repair=rep, C=r["C"] + rep, SI=r["SI"], cost=c, secs=r["secs"])


if __name__ == "__main__":
    if mode == "point":
        pts = [json.loads(arg)]
    elif mode == "grid":
        pts = []
        for t2 in (0.2, 0.201, 0.202, 0.203, 0.204):
            for mu in (0.1999, 0.2005, 0.201, 0.202, 0.203):
                if mu <= t2:
                    pts.append(dict(t2=t2, mu=mu))
    else:
        pts = json.loads(arg)
    with Pool(4) as pool, open(os.path.join(OUT, "theta0_repair_%s.jsonl" % mode), "a") as fo:
        for r in pool.imap(evaluate, pts):
            fo.write(json.dumps(r) + "\n"); fo.flush()
            print(json.dumps({k: r.get(k) for k in ("params", "C0", "repair", "C", "error")}), flush=True)
