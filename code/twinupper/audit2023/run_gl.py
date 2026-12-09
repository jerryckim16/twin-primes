"""Audit driver: R(mu) or R0 by composite GL in (t,u). Usage: python3 run_gl.py Rmu|R0 nt nu"""
import sys, time, math
import R_audit as R
name, nt, nu = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
T = time.time()
if name == "Rmu":
    v = R.R_gl(0.025, R.mu, lambda t: max(R.eps, (1 - t) / 34), lambda t: t, lambda t, u: u, nt, nu)
    print(f"Rmu nt={nt} nu={nu}: R(mu) = {v:.12f}  G(mu) = 1/mu + R = {1 / R.mu + v:.12f}  ({time.time() - T:.0f}s)")
else:
    v = R.R_gl(R.rhop, R.mu, lambda t: max(R.eps, (1 - t) / 34), lambda t: R.rhop, lambda t, u: u, nt, nu)
    print(f"R0 nt={nt} nu={nu}: R0 = {v:.12f}  G0 = -log(mu/rho')/rho' + R0 = {-math.log(R.mu / R.rhop) / R.rhop + v:.12f}  ({time.time() - T:.0f}s)")
