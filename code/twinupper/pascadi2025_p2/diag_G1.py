"""Diagnostic (Session 97): which reading of the level function (6.4) at theta = 0 reproduces Pascadi's printed
G1 = 38.8989?  G1 = 4 G(rho') + G(tau1) = 4/rho' + 1/tau1 - 5 TA - TB.  Variants: printed, derived, none, drop0..drop7
(printed (6.4) with term k removed). Writes diag_G1.out. Float, m = 7."""
import json
from level import Level
from tri import Tri
from run3d import DOMAINS, rhop, t1
out = open("diag_G1.out", "w")
for var in ["derived", "printed", "none"] + [f"drop{k}" for k in range(8)]:
    L = Level(var)
    TA = Tri(L, *DOMAINS["TA"], m=7).integrate(); TB = Tri(L, *DOMAINS["TB"], m=7).integrate()
    G1 = 4 / rhop + 1 / t1 - 5 * TA - TB
    s = f"{var:8s} G1 = {G1:.7f}  diff from Pascadi 38.8989: {G1 - 38.8989:+.2e}"
    print(s, flush=True); out.write(s + "\n")
