# S105 2021-setting interval certificate: fresh-context adversarial audit

**Verdict: holds.** The arithmetic certificate C in [3.29957545, 3.29957831] < 3.3 holds, with a margin of 4.2e-4.
- Every adapted region and level function matches the 2021 spec.
- I re-ran the assembler myself and got the same output as runs/s105/cert/assemble_2021_s105.out.
- I found no error. Findings 3, 5 and 6 are slips or style points: the float cross-checks and the output hygiene, not
  the enclosure.
- This is computation only. The bound inherits every analytic input unverified (Lichtman 2021, Wu's H-table,
  Maynard I and II, the S104 repair argument), and it is presumed wrong until an outside expert has reviewed it.

Scope: code/twinupper/make_s105.py and the five generated files, certify_repair_s105.py, assemble_2021_s105.py, and
runs/s105/cert/. The spec is the float Program 1 (lichtman_Gn.py, lichtman_Gn_part.py), twin_upper_retune2021.py,
p1_2021_point_s104.py and f8_repair2021_s104.py. This is arithmetic only. Lichtman's propositions, Wu's H-table,
Maynard I and the S104 repair argument are taken as given.

## Findings

1. **Term structure, mu := 1/5: holds.** Every region matches lichtman_Gn_part.JOBS exactly once mu = 1/5:
   - R0, R(1/5), R(rho'), R(tau1), R5 (v < rho' through VUP), R7 and R8;
   - Gbig(c) for c in {rho, tau2, tau3}, with t in [1/5, c] and u in [eps, rho'];
   - J5, G6 and J8;
   - I9..I15 (the D3 tuples are identical to lichtman_In.D3 and match retune2021.D3);
   - delta16..19 (they match lichtman_delta.D and retune2021.D4).

   The closed forms in the assembler match the spec: G1 = 4(1/rho' + R(rho')) + 1/tau1 + R(tau1), G0 = -A/rho' + R0
   with A = log(5 rho'), G2..G4 = G0 + Gbig, G5 = A^2/(2 rho') + J5 + R5, G6, G7 with A7 = log(tau1/rho'), G8 with
   a = log(1/(5 tau1)), and G(1/5) = 5 + R(1/5). C = (sum G - H2Wu + G(1/5) sum I)/(5e^gamma) + R matches
   p1_2021_point_s104's C624 + repair.

2. **Level functions: hold.** THL = {(1+s)/2, (2-s)/3} gives th1 = min, since the two lines cross at s = 1/5. The seven
   components reproduce lichtman_Gn.theta3: 20000 random points in eps < v < u < t < 1/5 give max deviation 1.1e-16
   (code/explore/audit_s105/theta_cmp.py). certify() is generic in the component list. It needs only "active line is
   the min of its component, and every other component has a line <= it". With thr = None the gate branches are
   dead code. TH, WL and the gates are not referenced anywhere else. The only leftover constants are in docstrings and
   comments, and in certify_I's "P1 sum 0.17977..." print, which is not reached for subset runs (**style**). In
   Gbig and 2D, the kink at 1/5 sits exactly at the lower endpoint. The ball comparison drops it, and line_on/piece
   select (2-t)/3, which is correct.

3. **Wu term: holds.** G_big - G_big_Wu = int_{1/4}^{rho} int_eps^{rho'} (E/s) H(s) du dt/(t u^2), and the
   certifier computes exactly that.
   - On [1/4, rho], A(t) = c/rho' - 1 <= 1.664 < 2 and c/eps - 1 >= 151.7 > 3, so the whole H-table is crossed. The
     integral is therefore E (sum h_k log(b_k/a_k)) int dt/(t c(t)) in closed form.
   - Mine (mpmath) is 0.00730763544626762. Cert: 0.00730763544626762249 +/- 2.8e-21.
   - Program 1's GbigWu(rho) is off by 1.8e-8 (quad on step functions). This is harmless, but **slip**: the S104
     float C624 carries a ~4e-9 error from it.

4. **Repair certifier: holds.** The reduction int du/(u(c-u)) = (1/c) log(u/(c-u)) is right.
   - Region: u in [(1-2t)/3, t] (that is, t + 2u >= (2-t)/3), t in [1/5, tau2]. Here lo > rho' is certified (lo >=
     0.1979), so max(lo, rho') = lo.
   - 0 < s <= 3 is certified for both levels. s is monotone in u, so checking the extremes suffices.
   - L - t - u >= 0.1174 > 0 on the region, so the cost is decreasing in L. L = 11/21 - 1e-9 therefore gives an upper
     bound valid for every admissible level >= 11/21 - 1e-9.
   - Own dblquad of the raw integrand: 2.664907628764e-4 at L = 11/21 - 1e-9. Cert: 2.66490762876426e-4. At
     L = 11/21 exactly: 2.664907571485e-4, which equals S104.

5. **Assembler: holds, with gaps of style severity only.**
   - All 2021 constraints of retune2021.check() are re-checked in exact rationals. So are 5 tau2 >= 1 and the Wu
     condition rho + 2rho' < th(rho) (0.5212 < 0.5764).
   - The R(1/5) strips K4 k0..2 and K16 k12..15 tile [eps, 1/5] exactly: 3/4 = 12/16, and both use the same ta, tb.
     R5 K2 k0, k1 tile [rho', 1/5]. Strip labels are checked. The partial sums so far add up to 0.99233, against
     P1's 0.9923273.
   - W allowance. delta = 2.7568606e-12 (printed by the R runs) <= 2.7569e-12. The G1 measure is 3.495e4, giving
     9.64e-8 <= 1e-7. The other W's (G(1/5): ~8.1e3 delta; G0, G5, G7, G8: smaller) are not recomputed but are far
     below 1e-7 (**style**).
   - Corner allowance 1e-12 versus an estimate of ~(area 1.3e-8 / (t u eps)) x 2 delta ~ 1e-15: ample.
   - Parsing. A partial output has no "# RESULT" line, so the run aborts. Stale output cannot come from another
     parameter set in this new directory. The outputs carry no parameter fingerprint, though, and duplicate I
     RESULT lines would silently overwrite each other (**style**). The delta sum is printed with round-to-nearest
     at 9 digits (error ~1e-13), which is covered by the +1e-12 pad.
   - acb.integral with the inexact endpoint arb(1)/5 propagates the endpoint radius (tested).

6. **Float references inside the certifiers: slip.** Gbig.out reports "contained: False" for G(rho) and G(tau3).
   - My own Gbig, computed with my own Chebyshev F/f tables and the 1-d reduction (spot.py), gives:

     | term | mine | P1 | cert |
     |---|---|---|---|
     | Gbig(rho) | -1.8137911023507 | -1.81379110241 | [-1.81379110240, -1.81379110160] |
     | Gbig(tau3) | -1.2224957003862 | -1.22249570047 | [-1.22249570045, -1.22249570035] |
     | Gbig(tau2) (direct 2-d) | -0.1107290811720 | — | contained |

   - **The certificate is right and P1 is off by ~6e-11.** P1 and P2 differ by 7.5e-10 on G2, which is consistent
     with this.
   - The R strip runs always print "contained: False", because they compare each strip against the full float.
   - These flags are cosmetic, and the assembler does not use them, but anyone reading the logs should know this.

7. **J5, G6, J8: hold.** My scipy dblquad of F(s) = E/s with 0 < s <= 3 asserted pointwise gives 0.114543159948308,
   0.750973139530633 and 0.061591724443873. All agree with the certificate to 1e-15.

## Assembly

I ran `python3 assemble_2021_s105.py` after all jobs had finished. There were no tracebacks in any .out file, and
the output is identical to the main session's assemble_2021_s105.out. Every parameter check passed, and the W
measure is 3.4953e4, giving 9.64e-8.

| quantity | certified enclosure | float reference |
|---|---|---|
| C (6.24) + repair | [3.29957545, 3.29957831] | P1 and P2 both 3.29957687 |
| C0 (no repair) | [3.29930896, 3.29931182] | — |
| R | 2.664907629e-4 +/- 2.4e-14 | — |
| G1..G5, G7, G8 | each contains the P2 float | P2 |
| G6 | width 3e-19 | P2 off by 1e-17, so "contained: False" (cosmetic) |
| G(1/5) | [5.9923226, 5.9923323] | — |
| sum I + delta | [0.16125945, 0.16126207] | 0.16126076 |

- **The interval width (~2.9e-6) is dominated by delta18, delta19**, at 3e6 boxes: delta sum in [1.9062e-4, 1.9322e-4].
  R(1/5) and G1 come next. The margin is 145 times the width.
- R0, R7, R8, R(rho') and R(tau1) each contain P1 individually.
- The I9..I15 enclosures each contain both P1 and P2.
- The strip sums R(1/5) = 0.99233 and R5 = 0.566352 (0.1259118 + 0.440440) agree with P1 within their radii.
- delta.out still prints the 2023 'printed I_n' values and a 'true sum exceeds printed sum: False' line (**style**:
  leftover 2023 comparison text, not used by the assembler).

## Not checked

- The analytic inputs: Lichtman's Props. 6.x, Lemma 6.4 (that Wu applies only for t >= 1/4 is taken from the spec),
  Maynard I level 11/21, the corner repair and the 3-d non-well-factorable corners.
- The R, I and delta engines' internals beyond what changed. They are the audited S94–S103 code with the same
  generic machinery. I did not independently recompute any triple integral (R*, I9..I15) or delta.
- That sieve_arb's delta and the invariance lemma are adequate at N = 2000.
