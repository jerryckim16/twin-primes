"""Session 95: combine the interval enclosures of R(rho'), R(tau1), R5, R7, R8 (certify_R_2023.py, whole regions,
budget 1e-4, runs/s95/certify_<name>_K1_k0.out, or the two t-strips K2_k0 + K2_k1) into G1 and G7 (fully interval) and G5, G8 minus their float
2D parts J5, J8 (lichtman2023_Gn.py docstring):
  G1 = 4 (1/rho' + R(rho')) + 1/tau1 + R(tau1);  G7 = log(tau1/rho')/rho' - 1/rho' + 1/tau1 + R7;
  G5 = A^2/(2 rho') + J5 + R5;  G8 = a (1/rho' - 1/tau1) + J8 + R8   (J5, J8 float, from parts2023.jsonl)."""
import re, json
from flint import arb, ctx
ctx.prec = 128
P = {d["name"]: d["value"] for d in map(json.loads, open("parts2023.jsonl"))}
def _one(fn, strip):
    try:
        txt = open(fn).read()
    except FileNotFoundError:
        return None
    m = re.search(r"# RESULT \S+ strip (\S+): mid \[(\S+) \+/- \S+\] rad \[(\S+) \+/- (\S+)\]", txt)
    if not m:
        return None
    assert m.group(1) == strip, (fn, m.group(1))
    return arb(m.group(2)) + arb(0, float(arb(m.group(3)).upper()) * 1.000001 + float(m.group(4)))


def enc(name):
    """whole-region run if finished, else the sum of the two t-strips (K = 2) if both finished."""
    x = _one(f"../../runs/s95/certify_{name}_K1_k0.out", "0/1")
    if x is not None:
        return x
    a, b = (_one(f"../../runs/s95/certify_{name}_K2_k{k}.out", f"{k}/2") for k in (0, 1))
    return None if a is None or b is None else a + b


rhop, t1, mu = arb("0.12313"), arb("0.163"), arb("0.210")
E = {n: enc(n) for n in ("Rrhop", "Rtau1", "R5", "R7", "R8")}
FL = {"Rrhop": "R(rho')", "Rtau1": "R(tau1)", "R5": "R5", "R7": "R7", "R8": "R8"}
for n, x in E.items():
    if x is None:
        print(f"{n}: missing"); continue
    fl = P[FL[n]]
    print(f"{n}: {x.str(12, radius=True)}  float P1 {fl!r}  contained: {x.overlaps(arb(fl, 1e-12))}")
NB = {1: 38.92153879289572, 5: 1.8768184980381026, 7: 0.4287991197462908, 8: 0.9286824274380787}
if E["Rrhop"] is not None and E["Rtau1"] is not None:
    G1 = 4 * (1 / rhop + E["Rrhop"]) + 1 / t1 + E["Rtau1"]
    print(f"G1 = {G1.str(12, radius=True)}  [{float(G1.lower()):.9f}, {float(G1.upper()):.9f}]  notebook {NB[1]}  "
          f"notebook excluded: {not G1.overlaps(arb(NB[1]))}  printed 38.9215 inside: {G1.overlaps(arb('38.9215'))}")
if E["R7"] is not None:
    G7 = (t1 / rhop).log() / rhop - 1 / rhop + 1 / t1 + E["R7"]
    print(f"G7 = {G7.str(12, radius=True)}  [{float(G7.lower()):.9f}, {float(G7.upper()):.9f}]  notebook {NB[7]}")
A = (mu / rhop).log(); a = (mu / t1).log()
if E["R5"] is not None:
    G5 = A * A / (2 * rhop) + arb(repr(P["J5"])) + E["R5"]
    print(f"G5 (J5 float) = {G5.str(12, radius=True)}  notebook {NB[5]}")
if E["R8"] is not None:
    G8 = a * (1 / rhop - 1 / t1) + arb(repr(P["J8"])) + E["R8"]
    print(f"G8 (J8 float) = {G8.str(12, radius=True)}  notebook {NB[8]}")
