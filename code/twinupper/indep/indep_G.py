"""Independent computation of G(c), G_0, G_1..G_8 of Lichtman arXiv:2109.02851v2 (6.2)-(6.6),
and the final constant (6.22).
Method: wherever f or F equals 1 identically (to double precision: argument > 25;
here every 1/eps-weighted term has argument >= 99.8), the integral is done in closed
form; what remains are integrals of (f-1) or (F-1) (or F itself in the 2-d terms),
done by nested Gauss-Legendre with exact breakpoints at every kink
(engine.NestedActive).  Run:  python3 indep_G.py [m]   (m = GL points per piece)."""
import sys, time
import numpy as np
from sievefun import F, f
from engine import Nested, NestedActive
import indep_In

rho, rhop, t1, t2, t3, eps = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589, 0.002
EG = np.exp(np.euler_gamma)
TOL = 1e-10

# ---- theta(t,u,v) as max_i min(two affines) ; affines as [c0, ct, cu, cv]
combos = [(1, 0, 0), (0, 1, 0), (1, 1, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
A0 = np.array([0.6, 0, 0, -0.2])                      # (3-v)/5
PAIRS = [(np.r_[0.5, 0.5 * np.array(a)], np.r_[2 / 3, -np.array(a) / 3]) for a in combos]
AFF = [A0] + [p for pr in PAIRS for p in pr]

def ev(c, P):
    return c[0] + P[:, :3] @ c[1:4]

def theta3(P):
    th = ev(A0, P)
    for a, b in PAIRS:
        th = np.maximum(th, np.minimum(ev(a, P), ev(b, P)))
    return th

def is_top(c):
    return lambda P: np.abs(ev(c, P) - theta3(P)) < TOL

def triple_planes():
    planes, acts = [], []
    for i in range(len(AFF)):
        for j in range(i + 1, len(AFF)):
            planes.append(AFF[i] - AFF[j])
            ai, aj = is_top(AFF[i]), is_top(AFF[j])
            acts.append(lambda P, ai=ai, aj=aj: ai(P) & aj(P))
    for c in AFF:
        for k in (2, 4, 6):            # f is C^0 at 2, C^2 at 4, smoother beyond
            planes.append(c - np.array([0, 1, 1, 1 + k]))
            acts.append(is_top(c))
    return planes, acts

def integrand_T(P):
    t, u, v = P[:, 0], P[:, 1], P[:, 2]
    s = (theta3(P) - t - u - v) / v
    return (f(s) - 1.0) / (t * u * v * v)

def K(c): v = np.zeros(4); v[0] = c; return v
def X(j): v = np.zeros(4); v[1 + j] = 1; return v

def T(bounds, m):
    lo = [b[0] for b in bounds]; hi = [b[1] for b in bounds]
    pl, ac = triple_planes()
    N = NestedActive(3, lo, hi, pl, ac, integrand_T, m=m)
    return N.integrate(), N.counts

# ---- 2-d integrals with theta(t) = (2-t)/3 (t > 1/5)
def K2(c): v = np.zeros(3); v[0] = c; return v
def X2(j): v = np.zeros(3); v[1 + j] = 1; return v
def two_d(lo, hi, integrand, planes, m):
    N = Nested(2, lo, hi, planes, integrand, m=m)
    return N.integrate()

def Fkinks_u():   # s = (theta(t)-t-u)/u = k  <=>  2/3 - 4t/3 - (1+k)u = 0
    return [np.array([2 / 3, -4 / 3, -(1 + k)]) for k in (3, 5, 7)]
def Fkinks_rp():  # s = (theta(t)-t-u)/rho' = k
    return [np.array([2 / 3 - k * rhop, -4 / 3, -1.0]) for k in (3, 5, 7)]

def main(m):
    out = {}
    t0 = time.time()
    # G(c), c <= 1/5
    for name, c in [("G(rho')", rhop), ("G(tau1)", t1), ("G(1/5)", 0.2)]:
        Tc, cnt = T([(K(eps), K(c)), (K(eps), X(0)), (K(eps), X(1))], m)
        out[name] = 1 / c - Tc
        print(f"  {name}: 1/c={1/c:.10f}  T={Tc:.12f}  planes/level {cnt}  [{time.time()-t0:.0f}s]", flush=True)
    # G0
    T0, cnt = T([(K(rhop), K(0.2)), (K(eps), K(rhop)), (K(eps), X(1))], m)
    L1 = np.log(1 / (5 * rhop))
    out["G0"] = -L1 / rhop - T0
    print(f"  G0: main={-L1/rhop:.10f} T={T0:.12f} {cnt} [{time.time()-t0:.0f}s]", flush=True)
    # Gbar(c), c > 1/5
    def Cc(c):
        g = lambda P: (F(((2 - P[:, 0]) / 3 - P[:, 0] - P[:, 1]) / P[:, 1]) - 1) / (P[:, 0] * P[:, 1] ** 2)
        return two_d([K2(0.2), K2(eps)], [K2(c), K2(rhop)], g, Fkinks_u(), m)
    for name, c in [("Gbar(rho)", rho), ("Gbar(tau2)", t2), ("Gbar(tau3)", t3)]:
        out[name] = -np.log(5 * c) / rhop + Cc(c)
    # G5
    M5 = two_d([K2(0.2), K2(rhop)], [K2(t2), X2(0)],
               lambda P: F(((2 - P[:, 0]) / 3 - P[:, 0] - P[:, 1]) / rhop) / (P[:, 0] * P[:, 1]),
               Fkinks_rp(), m) / rhop
    T5, cnt = T([(K(rhop), K(0.2)), (K(rhop), X(0)), (K(eps), K(rhop))], m)
    out["G5"] = L1 ** 2 / 2 / rhop + M5 - T5
    print(f"  G5: main={L1**2/2/rhop:.10f} M5={M5:.12f} T5={T5:.12f} {cnt} [{time.time()-t0:.0f}s]", flush=True)
    # G6
    out["G6"] = two_d([K2(t2), K2(rhop)], [K2(t3), K2(t1)],
                      lambda P: F(((2 - P[:, 0]) / 3 - P[:, 0] - P[:, 1]) / rhop) / (P[:, 0] * P[:, 1]),
                      Fkinks_rp(), m) / rhop
    # G7
    T7, cnt = T([(K(rhop), K(t1)), (K(rhop), X(0)), (K(eps), X(1))], m)
    out["G7"] = np.log(t1 / rhop) / rhop - (1 / rhop - 1 / t1) - T7
    print(f"  G7: T7={T7:.12f} {cnt} [{time.time()-t0:.0f}s]", flush=True)
    # G8
    M8 = two_d([K2(0.2), K2(rhop)], [K2(t2), K2(t1)],
               lambda P: F(((2 - P[:, 0]) / 3 - P[:, 0] - P[:, 1]) / P[:, 1]) / (P[:, 0] * P[:, 1] ** 2),
               Fkinks_u(), m)
    T8, cnt = T([(K(t1), K(0.2)), (K(rhop), K(t1)), (K(eps), X(1))], m)
    out["G8"] = np.log(1 / (5 * t1)) * (1 / rhop - 1 / t1) + M8 - T8
    print(f"  G8: M8={M8:.12f} T8={T8:.12f} {cnt} [{time.time()-t0:.0f}s]", flush=True)
    G = {}
    G[1] = 4 * out["G(rho')"] + out["G(tau1)"]
    G[2] = out["G0"] + out["Gbar(rho)"]
    G[3] = out["G0"] + out["Gbar(tau2)"]
    G[4] = out["G0"] + out["Gbar(tau3)"]
    for n in (5, 6, 7, 8):
        G[n] = out[f"G{n}"]
    return out, G

if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    out, G = main(m)
    I = {n: indep_In.I3(n, 10)[0] for n in range(9, 16)}
    for k, v in out.items():
        print(f"{k:12s} = {v:.12f}")
    for n in range(1, 9):
        print(f"G_{n} = {G[n]:.12f}")
    SG = sum(G.values()); SI = sum(I.values())
    G15 = out["G(1/5)"]
    print(f"sum G_n = {SG:.12f}\nsum I_n (9..15, omega-true, I16..21=0) = {SI:.12f}")
    print(f"final (omega-true I's)          = {(SG + G15*SI)/(5*EG):.12f}")
    paperI = SI + 0.0001314 + 0.000315 + 0.000269 + 0.000164 + 2.70e-6 + 5.5e-9
    print(f"final (paper's sum I=0.174404)   = {(SG + G15*0.174404)/(5*EG):.12f}")
    J = 6.356581821564828e-06 + 0.00046885096221419475 + 0.00010772670883479832
    print(f"final (I16..19 -> m=1 counts J)  = {(SG + G15*(SI+J))/(5*EG):.12f}")
