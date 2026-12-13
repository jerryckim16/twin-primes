"""EXPLORATION (Session 104; Heuristic / exploratory, float64, NOT a certificate).
Joint gap-free re-tune of Lichtman's refereed 2021 twin upper bound (arXiv:2109.02851v2, (6.22)/(6.24)) with the Wu
refinement INSIDE the objective (S102 added it only afterwards, at the end of a search without it):
    C_Wu(p) = C_noWu(p) - (G(rho) - G^Wu(rho)) / (5 e^gamma),
C_noWu from code/explore/twin_upper_retune2021.py (Program 2 engines, checks asserted), the Wu savings from
code/explore/wu_savings_2021.py's formula (audited Program 1 G_big / G_big_Wu, S91; depends on rho, rho' only).
tau2 is fixed at 1/5 (gap-free, notes/twin-upper-f8-s102.md section 5) unless the start point overrides it.
With RETUNE_REPAIR=1 (S104), tau2 may exceed 1/5 and the level-11/21 repair cost of the non-well-factorable region is added.
Usage (any cwd): python3 twin_upper_retune2021_wu.py search '<json start>' step keys minstep
                 python3 twin_upper_retune2021_wu.py point '<json>'
"""
import sys, os, json, math, io, contextlib, warnings
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
warnings.filterwarnings("ignore")
import twin_upper_retune2021 as R  # chdirs to code/twinupper/indep
sys.path.insert(0, os.path.join(HERE, "..", "twinupper"))
import lichtman_Gn as L

EG5 = 5 * math.exp(0.5772156649015329)
_wu = {}


def wu(rho, rhop):
    key = (round(rho, 9), round(rhop, 9))
    if key not in _wu:
        L.rho, L.rhop = rho, rhop
        with contextlib.redirect_stdout(io.StringIO()):
            a, b = L.G_big(rho), L.G_big_Wu(rho, L.H)
        _wu[key] = (a - b) / EG5
    return _wu[key]


REPAIR = os.environ.get("RETUNE_REPAIR", "0") == "1"


def obj(p):
    r = R.C_of(p)
    s = wu(r["params"]["rho"], r["params"]["rhop"])
    r["wu_savings"] = s
    r["C_noWu"] = r["C"]
    r["C"] = r["C"] - s
    if REPAIR:
        # S104: tau2 > 1/5 allowed; the non-well-factorable part of G5's 2-d term is repaired at level 11/21
        # (Maynard I, Thm 1.1), cost from code/explore/f8_repair2021_s104.py (full region t + 2u >= theta(t))
        import f8_repair2021_s104 as FR
        rep = float(FR.R(r["params"]["t2"], r["params"]["rhop"]))
        r["repair"] = rep
        r["C"] = r["C"] + rep
    return r


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "point":
        print(json.dumps(obj(json.loads(sys.argv[2]))), flush=True)
        sys.exit()
    from multiprocessing import Pool
    pool = Pool(4)
    x = {**R.BASE, "t2": 0.2, **json.loads(sys.argv[2])}
    step, keys, smin = float(sys.argv[3]), sys.argv[4].split(","), float(sys.argv[5])
    best = obj(x); it = 0
    print(json.dumps({"iter": 0, "step": step, **best}), flush=True)
    while step >= smin:
        it += 1; cand = []
        for k in keys:
            for sgn in (1, -1):
                q = {**x, k: round(x[k] + sgn * step, 7)}
                try:
                    R.check({**R.BASE, **q}); cand.append(q)
                except AssertionError:
                    pass
        res = list(pool.imap(obj, cand))
        imp = sorted([r for r in res if r["C"] < best["C"] - 1e-8], key=lambda r: r["C"])
        if imp:
            comb = dict(x)
            for r in imp:
                for k in keys:
                    if r["params"][k] != x[k] and comb[k] == x[k]:
                        comb[k] = r["params"][k]
            try:
                R.check({**R.BASE, **comb}); rc = obj(comb)
            except AssertionError:
                rc = None
            new = imp[0] if rc is None or rc["C"] >= imp[0]["C"] else rc
            best, x = new, dict(new["params"])
        else:
            step /= 2
        print(json.dumps({"iter": it, "step": step, **best}), flush=True)
