"""Sum the strip enclosures written by certify_R_2023.py (runs/s94/certify_*.out, '# RESULT' lines) and form
G0 = -log(mu/rho')/rho' + R0 and G(mu) = 1/mu + R(mu) (Session 94; strips re-run after the audit fixes). Strips (fractions of the t-range):
R0: [0,1/2] (2:0), [1/2,3/4] (4:2), [3/4,7/8] (8:6), [7/8,15/16] (16:14), [15/16,1] (16:15); R(mu) likewise."""
import re, glob
from flint import arb, ctx
ctx.prec = 128
SUF = ["K2_k0", "K4_k2", "K8_k6", "K16_k14", "K16_k15"]   # re-run after the S94 computation-audit fixes
FILES = {w: [f"{w}_{x}" for x in SUF] for w in ("R0", "Rmu")}
EXPECT = ["0/2", "2/4", "6/8", "14/16", "15/16"]
out = {}
for w, names in FILES.items():
    tot = arb(0); ok = True
    for nm, ex in zip(names, EXPECT):
        try:
            txt = open(f"../../runs/s94/certify_{nm}.out").read()
        except FileNotFoundError:
            ok = False; continue
        m = re.search(r"# RESULT \S+ strip (\S+): mid \[(\S+) \+/- \S+\] rad \[(\S+) \+/- (\S+)\]", txt)
        if not m:
            ok = False; continue
        assert m.group(1) == ex, (nm, m.group(1))
        tot += arb(m.group(2)) + arb(0, float(arb(m.group(3)).upper()) * 1.000001 + float(m.group(4)))
    out[w] = (tot, ok)
rho_p, mu = arb("0.12313"), arb("0.210")
R0, ok0 = out["R0"]; Rm, okm = out["Rmu"]
print(f"R0  complete={ok0}: {R0.str(12, radius=True)}  (float P1 0.26096742817298474)")
G0 = -(mu / rho_p).log() / rho_p + R0
print(f"G0  = {G0.str(12, radius=True)}  (P1 -4.074830695, notebook -4.074661793)")
print(f"Rmu complete={okm}: {Rm.str(12, radius=True)}  (float P1 1.138752494639231)")
Gm = 1 / mu + Rm
print(f"G(mu) = {Gm.str(12, radius=True)}  (P1 5.900657257, notebook 5.900436529, printed <= 5.90044)")
print("G(mu) > 5.90044 certified:", okm and Gm > arb("5.90044"))
print("G0 < notebook - 1e-4 certified:", ok0 and G0 < arb("-4.074661793") - arb("1e-4"))
for nm, x, fl in (("R0", R0, 0.26096742817298474), ("G0", G0, -4.074830695), ("R(mu)", Rm, 1.138752494639231), ("G(mu)", Gm, 5.900657257)):
    print(f"{nm}: mid {float(x.mid()):.9f} rad {float(x.rad()):.2e}  lower {float(x.lower()):.9f} upper {float(x.upper()):.9f}  contains float P1/P2 {fl}: {x.overlaps(arb(fl, 1e-9))}")
