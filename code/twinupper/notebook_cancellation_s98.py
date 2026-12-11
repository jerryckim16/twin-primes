"""Session 98: size of the cancelling terms in the notebook PrimeAPTwinTheta.nb (Lichtman arXiv:2309.08522v1 anc,
adapted by Pascadi arXiv:2505.00653v2) versus the observed notebook discrepancies. The notebook computes
  G[l] = F(thetaEps/eps)/eps - (1/eps) int_eps^l f(.) dt/t + (1/eps) intint F(.) du dt/(t u) - intintint f(.) dv du dt/(t u v^2)
(eps = 0.002) with NIntegrate at WorkingPrecision 15 and the default PrecisionGoal (the Wolfram documentation, ref/NIntegrate, read
11 Dec 2026, says only that for low-dimensional integrals it is 'related to WorkingPrecision'); since all
F, f arguments with 1/eps are >= 87 (F = f = 1 to 1e-14), the four terms are 1/eps, L/eps, L^2/(2 eps), and
L^2/(2 eps) - L/eps + 1/eps - 1/l - R(l) with L = log(l/eps): they cancel exactly to 1/l + R(l), the reduction used by
our programs (checked symbolically below). Elementary; heuristic error budget only (the notebook was NOT run)."""
import math, sympy as sp
rho, t3, t2, mu, t1, rhop, eps = 0.275, 0.24589, 0.211, 0.210, 0.163, 0.12313, 0.002
# symbolic check of the cancellation (f = F = 1 on the 1/eps terms):
e, l, t, u, v = sp.symbols('e l t u v', positive=True)
T2 = sp.integrate(1 / t, (t, e, l)) / e
T3 = sp.integrate(sp.integrate(1 / (t * u), (u, e, t)), (t, e, l)) / e
T4 = sp.integrate(sp.integrate(sp.integrate(1 / (t * u * v**2), (v, e, u)), (u, e, t)), (t, e, l))
print("1/e - T2 + T3 - T4 (with f=1 in T4) =", sp.simplify(1 / e - T2 + T3 - T4), "(expected 1/l)")
def M(lv):  # largest term L^2/(2 eps)
    L = math.log(lv / eps); return L * L / (2 * eps)
A = math.log(mu / rhop); A7 = math.log(t1 / rhop)
rows = [  # name, largest cancelling term, notebook-minus-ours (2023: vs certified), Pascadi-minus-ours (theta=0, float)
    ("G1 = 4G[rho']+G[tau1]", 4 * M(rhop) + M(t1), 38.92153879 - 38.9214510, 38.8989 - 38.8995204),
    ("G0 (2023) / G2 (Pascadi)", A * math.log(rhop / eps) / eps, -4.074661793 - (-4.07483067), -5.88606 - (-5.886227834)),
    ("G7", A7 * A7 / (2 * eps), 0.42879912 - 0.42879881, 0.420003 - 0.420002591),
]
print(f"{'term':24s} {'size':>9s} {'2023 diff':>10s} {'rel':>8s} {'Pascadi diff':>12s} {'rel':>8s}")
for n, m, d23, dp in rows:
    print(f"{n:24s} {m:9.1f} {d23:+10.2e} {abs(d23)/m:8.1e} {dp:+12.2e} {abs(dp)/m:8.1e}")
print("size = largest single cancelling term (not the sum of all terms); 'rel' = |diff| / size. Pascadi's column for")
print("G0 uses his G2 = G0 + Gbig(rho) against our float G2 (Gbig not certified at theta = 0). Heuristic only.")
print("note: Pascadi's G7 is printed to 6 digits, so its diff is rounding-limited (|diff| <= 5e-7)")
