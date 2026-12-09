"""Float64 recomputation of I_9..I_15 of Lichtman arXiv:2309.08522v1 (7.1) with parameters (7.12), reusing the
audited 3-variable engine of lichtman_In.py (same domain shapes as 2021; only the parameters change). Not a certificate.
Notebook PrimeAPTwinTheta.nb outputs (read as text) are printed for comparison."""
import lichtman_In as L
L.rho, L.rhop, L.t1, L.t2, L.t3 = 0.275, 0.12313, 0.163, 0.211, 0.24589
rho, rhop, t1, t2, t3 = L.rho, L.rhop, L.t1, L.t2, L.t3
D3 = {9: (t1, t3, t1, t3, t1, t3), 10: (t1, t2, t1, t2, t2, rho), 11: (t1, t2, t2, t3, t2, t3),
      12: (rhop, t1, rhop, t1, t3, rho), 13: (rhop, t1, t1, t2, t2, rho), 14: (rhop, t1, t2, rho, t2, rho),
      15: (t1, t2, t2, t3, t3, rho)}
NB = {9: 0.03302946361237290, 10: 0.02478468883695257, 11: 0.00846702943501183, 12: 0.01675350300679948,
      13: 0.05668271226232162, 14: 0.02644591610152882, 15: 0.01360882928201226}
if __name__ == "__main__":
    s = 0.0
    for n, d in D3.items():
        v = L.I3(*d); s += v
        print(n, f"{v:.12f}", "notebook", NB[n], f"diff {v-NB[n]:+.2e}", flush=True)
    print("sum I9..I15", f"{s:.12f}", "notebook", f"{sum(NB.values()):.12f}")
