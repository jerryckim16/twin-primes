"""Assemble G(rho'), G(tau1), G(mu), G0, Gbar, G1..G8, H2Wu from out_3d.jsonl and
out_2d.json (closed-form parts derived in README.md).  Usage: python3 assemble.py"""
import json
import numpy as np

rho, t3, mu, rhop, t2, t1, eps = 0.275, 0.24589, 0.210, 0.12313, 0.211, 0.163, 0.002
PAPER = {"G1": 38.9215, "G2": -5.80465, "G3": -4.10858, "G4": -5.17066, "G5": 1.87682,
         "G6": 0.636696, "G7": 0.428799, "G8": 0.928682, "sumG": 27.7086, "H2Wu": 0.019309,
         "G(mu)": 5.90044}

def load3():
    R = {}
    for line in open("out_3d.jsonl"):
        r = json.loads(line); R[(r["variant"], r["m"], r["name"])] = r["value"]
    return R

def assemble(T, D):
    o = {}
    TA, TB, TC = T["TA"], T["TB"], T["TC"]
    o["G(rho')"] = 1 / rhop - TA
    o["G(tau1)"] = 1 / t1 - (TA + TB)
    o["G(mu)"] = 1 / mu - (TA + TB + TC)
    L1 = np.log(mu / rhop)
    o["G0"] = -L1 / rhop - T["T0"]
    o["Gbar(rho)"], o["Gbar(tau2)"], o["Gbar(tau3)"] = D["Gbar(rho)"], D["Gbar(tau2)"], D["Gbar(tau3)"]
    o["G1"] = 4 * o["G(rho')"] + o["G(tau1)"]
    o["G2"] = o["G0"] + o["Gbar(rho)"]
    o["G3"] = o["G0"] + o["Gbar(tau2)"]
    o["G4"] = o["G0"] + o["Gbar(tau3)"]
    o["G5"] = L1 ** 2 / (2 * rhop) + D["M5"] - T["T5"]
    o["G6"] = D["G6"]
    o["G7"] = np.log(t1 / rhop) / rhop - (1 / rhop - 1 / t1) - T["T7"]
    o["G8"] = np.log(mu / t1) * (1 / rhop - 1 / t1) + D["M8"] - T["T8"]
    o["sumG"] = sum(o[f"G{n}"] for n in range(1, 9))
    o["H2Wu"] = D["H2Wu"]
    return o

if __name__ == "__main__":
    R = load3()
    D2 = json.load(open("out_2d.json"))
    Dhi, Dlo = D2[max(D2, key=int)], D2[min(D2, key=int)]
    names = ["TA", "TB", "TC", "T0", "T5", "T7", "T8"]
    ms = sorted({m for (v, m, n) in R if v == "printed"})
    have = lambda var, m: all((var, m, n) in R for n in names)
    print("triple integrals (variant printed):")
    for n in names + ["TD"]:
        print(f"  {n}: " + "  ".join(f"m={m}: {R[('printed', m, n)]:+.13f}" for m in ms if ('printed', m, n) in R))
    for m in ms:
        if all(("printed", m, n) in R for n in names + ["TD"]):
            g = lambda n: R[("printed", m, n)]
            print(f"  consistency m={m}: (TB+TC) - (T0+T7+T8+TD) = {g('TB')+g('TC')-(g('T0')+g('T7')+g('T8')+g('TD')):+.2e}")
    full = [m for m in ms if have("printed", m)]
    hi = assemble({n: R[("printed", full[-1], n)] for n in names}, Dhi)
    lo = assemble({n: R[("printed", full[0], n)] for n in names}, Dlo)
    print(f"\n{'quantity':12s} {'value (m=' + str(full[-1]) + ')':>20s} {'|diff m=' + str(full[0]) + '|':>14s} {'paper':>10s}")
    for k, v in hi.items():
        p = PAPER.get(k)
        print(f"{k:12s} {v:20.12f} {abs(v - lo[k]):14.1e} {('' if p is None else f'{p:10.6f}')}")
    out = {"printed": hi}
    for var in ["derived", "none"]:
        mm = [m for m in sorted({m for (v, m, n) in R if v == var}) if have(var, m)]
        if mm:
            o = assemble({n: R[(var, mm[-1], n)] for n in names}, Dhi)
            out[var] = o
            print(f"\nvariant '{var}' (m={mm[-1]}): differences from printed:")
            for k in ["G(rho')", "G(tau1)", "G(mu)", "G0", "G1", "G2", "G3", "G4", "G5", "G7", "G8", "sumG"]:
                print(f"   {k:10s} {o[k]:16.10f}  (delta {o[k] - hi[k]:+.3e})")
    json.dump(out, open("results.json", "w"), indent=1)
