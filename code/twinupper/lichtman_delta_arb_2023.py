"""Interval (arb) enclosures of the true four-prime (m = 1) terms delta_16..delta_19 for the parameters of
Lichtman's 2023 preprint (arXiv:2309.08522v1, Section 7.2, (7.12): rho = 0.275, tau_1 = 0.163, tau_2 = 0.211,
tau_3 = 0.24589; regions D_16..D_21 as in its (7.1), same shapes as in arXiv:2109.02851v2). Reuses the enclosure
engine of lichtman_delta_arb.py with the region table swapped. Printed there (table after (7.12)):
I_16..I_21 = 0.0000988, 0.000282, 0.000287, 0.000231, <= 3.80e-6, <= 1.02e-8; the constant (7.13) is 3.22899.
Run: python3 lichtman_delta_arb_2023.py [tol] [maxboxes]   (defaults 2e-8, 3e6; ~2 min)."""
import sys
from flint import arb
import lichtman_delta_arb as E

rho, t1, t2, t3 = arb("0.275"), arb("0.163"), arb("0.211"), arb("0.24589")
E.D = {16: ((t2, t3), (t2, t3), (t2, t3), (t2, t3), True, True),
       17: ((t2, t3), (t2, t3), (t2, t3), (t3, rho), True, False),
       18: ((t2, t3), (t2, t3), (t3, rho), (t3, rho), True, True),
       19: ((t1, t2), (t3, rho), (t3, rho), (t3, rho), False, True)}

if __name__ == "__main__":
    tol = float(sys.argv[1]) if len(sys.argv) > 1 else 2e-8
    printed = {16: "0.0000988", 17: "0.000282", 18: "0.000287", 19: "0.000231"}
    tot = arb(0)
    for n in (16, 17, 18, 19):
        e, cnt = E.delta_enclosure(n, tol, int(sys.argv[2]) if len(sys.argv) > 2 else 3000000)
        tot += e
        print(f"delta_{n} in [{float(e.lower()):.9e}, {float(e.upper()):.9e}]  boxes={cnt}  printed I_{n}={printed[n]}")
        sys.stdout.flush()
    print(f"sum delta_16..19 in [{float(tot.lower()):.9e}, {float(tot.upper()):.9e}]")
    m20, m21, m16 = t2 + 4 * t3, 6 * t3, 4 * t3
    print("Gamma_20 empty (tau2+4tau3 > 1):", m20 > 1, "; Gamma_21 empty (6tau3 > 1):", m21 > 1,
          "; Gamma_16: 4tau3 < 1 (delta_16 = 0):", m16 < 1)
    printed_sum = arb("0.0000988") + arb("0.000282") + arb("0.000287") + arb("0.000231")
    print("printed I_16..I_19 sum =", printed_sum, "; plus printed I_20, I_21 bounds:", printed_sum + arb("3.80e-6") + arb("1.02e-8"))
    excess = arb(tot.lower()) - (printed_sum + arb("3.80e-6") + arb("1.02e-8"))
    print("certified lower bound for (true sum I_16..21) - (printed sum incl. I_20, I_21 bounds):", excess.lower())
    print("true sum exceeds printed sum:", excess.lower() > 0)
