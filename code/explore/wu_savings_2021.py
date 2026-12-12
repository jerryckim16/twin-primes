"""S102: Wu savings (G2 - G2^Wu)/(5e^gamma) of Lichtman 2021 (6.24) at given (rho, rho'), using the audited
lichtman_Gn.G_big / G_big_Wu (Program 1, S91).  Depends only on rho, rho' (G0 cancels).  Float.
Usage: python3 code/explore/wu_savings_2021.py rho rhop"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "twinupper"))
import lichtman_Gn as L
L.rho, L.rhop = float(sys.argv[1]), float(sys.argv[2])
a, b = L.G_big(L.rho), L.G_big_Wu(L.rho, L.H)
print(f"rho={L.rho} rhop={L.rhop} G(rho)={a:.10f} G^Wu(rho)={b:.10f} savings={(a-b)/(5*math.exp(0.5772156649015329)):.8f}")
