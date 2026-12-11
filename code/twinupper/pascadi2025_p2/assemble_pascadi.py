"""Assemble Pascadi's G_1..G_8, G(mu), H2Wu (theta = 0) from out_3d.jsonl / out_2d.json (Program 2), per variant and
quadrature order m; compare with Pascadi arXiv:2505.00653v2 p. 32. Float pilot, not a certificate."""
import json
from assemble import assemble, load3
PASC = {"G1": 38.8989, "G2": -5.88606, "G3": -4.13106, "G4": -5.20164, "G5": 1.84027, "G6": 0.628688,
        "G7": 0.420003, "G8": 0.913626}
R = load3(); D2 = json.load(open("out_2d.json")); D = D2[max(D2, key=int)]
names = ["TA", "TB", "TC", "T0", "T5", "T7", "T8"]
res = {}
for var in ("derived", "printed"):
    for m in sorted({k[1] for k in R if k[0] == var}):
        if all((var, m, n) in R for n in names):
            o = assemble({n: R[(var, m, n)] for n in names}, D); res[f"{var}_m{m}"] = o
            print(f"--- variant {var}, m = {m}")
            for k in [f"G{i}" for i in range(1, 9)]:
                print(f"  {k:3s} {o[k]:+.9f}   Pascadi {PASC[k]:+.6f}   diff {o[k]-PASC[k]:+.2e}")
            print(f"  sumG {o['sumG']:.9f} (Pascadi table sum {sum(PASC.values()):.6f}); G(mu) {o['G(mu)']:.9f}; H2Wu {o['H2Wu']:.10f}")
json.dump(res, open("results_pascadi.json", "w"), indent=1)
