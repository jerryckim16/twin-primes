"""Run one component of lichtman_Gn.py (for parallel runs); prints 'name value seconds'."""
import sys, time, json, numpy as np
import lichtman_Gn as L
eps, rhop, t1, t2, t3, rho = L.eps, L.rhop, L.t1, L.t2, L.t3, L.rho
Fs, th1, q2, R = L.Fs, L.th1, L.q2, L.R_triple
JOBS = {
    "R(1/5)": lambda: R(eps, 0.2, eps, lambda t: t, lambda t, u: u),
    "R(rho')": lambda: R(eps, rhop, eps, lambda t: t, lambda t, u: u),
    "R(tau1)": lambda: R(eps, t1, eps, lambda t: t, lambda t, u: u),
    "R0": lambda: R(rhop, 0.2, eps, lambda t: rhop, lambda t, u: u),
    "R5": lambda: R(rhop, 0.2, rhop, lambda t: t, lambda t, u: rhop),
    "R7": lambda: R(rhop, t1, rhop, lambda t: t, lambda t, u: u),
    "R8": lambda: R(t1, 0.2, rhop, lambda t: t1, lambda t, u: u),
    "Gbig(rho)": lambda: L.G_big(rho),
    "Gbig(tau2)": lambda: L.G_big(t2),
    "Gbig(tau3)": lambda: L.G_big(t3),
    "GbigWu(rho)": lambda: L.G_big_Wu(rho, L.H),
    "J5": lambda: q2(lambda t, u: Fs((th1(t) - t - u) / rhop) / (t * u), 0.2, t2, rhop, lambda t: t) / rhop,
    "G6": lambda: q2(lambda t, u: Fs((th1(t) - t - u) / rhop) / (t * u), t2, t3, rhop, lambda t: t1) / rhop,
    "J8": lambda: q2(lambda t, u: Fs((th1(t) - t - u) / u) / (t * u * u), 0.2, t2, rhop, lambda t: t1),
}
for name in sys.argv[1:]:
    T = time.time(); v = JOBS[name]()
    print(name, repr(v), round(time.time() - T, 1), flush=True)
    with open("parts.jsonl", "a") as fh:
        fh.write(json.dumps({"name": name, "value": v}) + "\n")
