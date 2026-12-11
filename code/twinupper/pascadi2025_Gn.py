"""Program 1 for Pascadi, arXiv:2505.00653v2, proof of Cor. 1.4 (p. 32): Lichtman's arXiv:2309.08522v1 Sec. 7.1-7.2
computation with theta = 0 instead of 7/32 and the second w-term of (6.4) read as w(t2,t1,t3) (Pascadi's typo fix)
instead of the printed w(t1,t3,t2). Reuses lichtman2023_Gn.py (Session 93) by overriding TH and the level function.
Float64 pilot, NOT a certificate. Usage: python3 pascadi2025_Gn.py <names>  (names as in lichtman2023_Gn.JOBS);
appends to parts_pascadi2025.jsonl. VARIANT=printed in the environment keeps the printed w(t1,t3,t2) (diagnostic)."""
import os, sys, json, time
import lichtman2023_Gn as P

P.TH = 0.0
VARIANT = os.environ.get("VARIANT", "derived")
assert VARIANT in ("derived", "printed")


def theta3(t, u, v):
    def w(a, b, c):
        m = min(min(p + q * c for p, q in P.wlin()), 1 - 2 * b)
        return m if m >= (1 + a) / 2 else 0.0
    psi = lambda x, y: x if x >= y else 0.0
    w2 = w(u, t, v) if VARIANT == "derived" else w(t, v, u)
    return max(P.th1(t), P.th1(u), P.th1(t + u), P.th1(t + u + v), w(t, u, v), w2,
               psi(P.th1(t + v), t + 2 * u + v), psi(P.th1(u + v), 2 * t + u + v))


def theta_segments(t, u, lo, hi):
    S = []
    for c in (P.th1(t), P.th1(u), P.th1(t + u)):
        S.append((c, 0.0, lo, hi))
    S += P.comp_th(t + u, lo, hi)
    S += P.psi_segments(P.comp_th(t, lo, hi), t + 2 * u, 1.0)
    S += P.psi_segments(P.comp_th(u, lo, hi), 2 * t + u, 1.0)
    S += P.psi_segments(P.min_segments(P.wlin() + [(1 - 2 * u, 0.0)], lo, hi), (1 + t) / 2, 0.0)   # w(t,u,v)
    if VARIANT == "derived":   # w(u,t,v) = psi(min(lin(v), 1-2t), (1+u)/2)
        S += P.psi_segments(P.min_segments(P.wlin() + [(1 - 2 * t, 0.0)], lo, hi), (1 + u) / 2, 0.0)
    else:                      # w(t,v,u) = psi(min(lin(u), 1-2v), (1+t)/2)
        S += P.psi_segments(P.min_segments([(min(p + q * u for p, q in P.wlin()), 0.0), (1.0, -2.0)], lo, hi),
                            (1 + t) / 2, 0.0)
    return S


P.theta3 = theta3
P.theta_segments = theta_segments


def check_segments(n=4000, seed=7):
    """segment representation vs the direct formula theta3 at random points (t>=u>=v)."""
    import numpy as np
    rng = np.random.default_rng(seed); worst = 0.0
    for _ in range(n):
        t, u, v = sorted(rng.random(3) * 0.275, reverse=True)
        S = theta_segments(t, u, 0.0, u)
        val = max(al + be * v for al, be, a, b in S if a <= v <= b)
        worst = max(worst, abs(val - theta3(t, u, v)))
    return worst


if __name__ == "__main__":
    if sys.argv[1] == "check":
        print("max |segments - direct| =", check_segments()); sys.exit()
    out = "parts_pascadi2025.jsonl"
    for name in sys.argv[1:]:
        T = time.time(); v = P.JOBS[name]()
        print(name, repr(v), round(time.time() - T, 1), flush=True)
        with open(out, "a") as fh:
            fh.write(json.dumps({"name": name, "value": v, "TH": P.TH, "variant": VARIANT}) + "\n")
