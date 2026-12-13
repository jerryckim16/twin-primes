"""S104 (Heuristic / exploratory, float): cost in Lichtman 2021's C of repairing the G5 2-d term (Lemma 6.2, p. 29),
(1/rho') int_{1/5}^{tau2} int_{rho'}^{t} F((theta(t)-t-u)/rho') dt du/(tu), theta(t) = (2-t)/3, on the whole
NON-well-factorable part {t + 2u >= theta(t)} (where 2021 Prop. 5.4's hypothesis p1 p2^2 < D fails), by the level
L = 11/21 - eps of Maynard I (arXiv:2006.06572, Thm 1.1 / Cor. 1.4; absolute values, so any coefficients).
F(s) = 2e^gamma/s for s <= 3 (also s < 1, by monotonicity), so the cost in C = G/(5e^gamma) is
   R(tau2) = (2/5) int int_{region} [1/(L-t-u) - 1/(theta(t)-t-u)] du dt/(t u).
mode K: only the window region K = {t + 4u > 1} (the S102/S104-helper quantity; 1/2 -> 2.5359e-3 at tau2 = 0.20867)."""
import mpmath as mp
mp.mp.dps = 20
L = mp.mpf(11) / 21
def R(tau2, rhop=0.12, Lv=L, mode="full"):
    tau2 = mp.mpf(tau2)
    def f(t):
        lo = (1 - t) / 4 if mode == "K" else (1 - 2 * t) / 3
        lo = max(lo, mp.mpf(rhop))
        if lo >= t: return mp.mpf(0)
        return mp.quad(lambda u: (1 / (Lv - t - u) - 1 / ((2 - t) / 3 - t - u)) / (t * u), [lo, t])
    return mp.mpf(2) / 5 * mp.quad(f, [mp.mpf(1) / 5, tau2]) if tau2 > 0.2 else mp.mpf(0)
if __name__ == "__main__":
    print("K, L=1/2, 0.20867:", mp.nstr(R("0.20867", Lv=mp.mpf(1)/2, mode="K"), 8))
    print("K, L=11/21, 0.20867:", mp.nstr(R("0.20867", mode="K"), 8))
    for t2 in ["0.201", "0.202", "0.203", "0.204", "0.205", "0.206", "0.20867"]:
        print(t2, "full:", mp.nstr(R(t2), 8), " K:", mp.nstr(R(t2, mode="K"), 8))
