# Audit: Session 103 interval certificate at the S102 gap-free point

This is a fresh-context adversarial audit, done on 13 Dec 2026.

- **Point.** (ρ, τ₃, τ₂, µ, τ₁, ρ′, ε) = (0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113, 0.002).
- **Claim under audit.** runs/s103/cert/assemble_retune_s103.out gives C ∈ [3.19364791, 3.19366288].

## Verdict

**Holds.** No repair is needed. There are two low-severity recommendations (findings 5 and 6) and some cosmetic slips.

The scope is the same as the S99 and S101 audits:

- The analytic inputs are not verified: Pascadi Thm 5.4 (θ = 0), Lichtman Prop. 7.1 and (7.10), and Wu's H-table.
- The well-factorability question from S102 (F8 window) is out of scope. I only re-checked the "gap-free" range
  condition (finding 7).

## What I ran

All of these are cheap. None of the multi-hour jobs was re-run.

- A `diff` of each `*_s103.py` against its `*_s101.py`.
- A full read of certify_R_pascadi_s103.py, certify_I_s103.py, certify_2D_pascadi_s103.py,
  certify_Gbig_pascadi_s103.py, lichtman_delta_arb_s103.py, lichtman_delta_arb.py and assemble_retune_s103.py.
- A re-run of the assembler. It reproduces assemble_retune_s103.out **byte for byte**.
- An independent float evaluation of I₉ (scipy, with closed-form Om on [1, 3]). The script is in the scratchpad and
  is not kept.

## Findings

1. **(holds) The diffs contain only the intended substitutions.**
   - Each certifier differs from its S101 copy in exactly one line: the parameter tuple, which uses `Fr` or `arb` of
     decimal strings.
   - The assembler differs only in four places: the docstring, `CERT`, the `_s103` 2D import, the closed-form
     `rhop, t1, mu`, and the `point_cert.json` path.
   - No parameter is hard-coded anywhere else:
     - **certify_R.** The level-function lines THL/WL, the gates and the events are parameter-free. The parameters
       enter only through the region polygons V0, through ε, and through VUP = ρ′ for R5.
       - The R regions involve only ε, ρ′, τ₁ and µ. **τ₂ does not enter any R-term.**
     - **certify_2D and certify_Gbig.** The only built-in breakpoint is the kink of th at t = 1/4. It lies in the
       G6 range (0.2, 0.2559) and the H2Wu range, and it is split off there. The H pieces printed are 0.1999, 0.21322,
       0.25 and 0.273.
     - **certify_I.** It uses only the region table D3, whose shapes need ρ′ < τ₁ < τ₂ < τ₃ < ρ (0.13113 < 0.172 <
       0.2 < 0.2559 < 0.273 holds).
       - The KMAX = 5 premise is that Xa ≤ 4.13. I recomputed it: the maximum is now ≈ 3.68 (I₁₂).
       - The ω table reaches SMAX = 7.
   - The orderings the formulas need all hold at the new point:
     - ρ′ < τ₁, for G7 and R7;
     - τ₁ < µ, for G8 and R8;
     - µ < τ₂, for J5, J8 and Gbar(τ₂);
     - τ₂ < τ₃ < ρ.

   None is merely assumed: the assembler's `chk(D2.checks())` re-certifies 0 < s ≤ 3 on J5, G6 and J8, and
   c/ε − 1 > 3 on H2Wu, at this point.

2. **(holds) The boundary τ₂ = 1/5 and the narrow J5 range are handled correctly.**
   - **J5, J8 and Gbar(τ₂).** These run over [µ, τ₂], of width 1e-4.
     - There is no kink inside, so each is one smooth piece. J5 = 0.0031954281 ± 1e-22.
     - The ranges are non-empty and non-degenerate, and the reduction checks pass.
     - G(τ₂) uses the c > µ formula, which is valid since c − µ = 1e-4 > 0.
   - **I-terms.** At τ₂ = 1/5 some cut lines pass exactly through a box corner. For example, 1 − v = 4t and
     t + v = 0.4 both pass through (t, v) = (τ₂, τ₂) in I₁₀.
     - `cut()` handles this: a vertex with value 0 goes to both sides, and pieces with fewer than 3 vertices or zero
       area are dropped.
     - The exact one-side check accepts equality (≥ 0 or ≤ 0) and raises otherwise.
     - All seven I's match Program 2 to ≤ 6.5e-12.
   - **δ regions.** `E.D` is rebound before any call. The engine's (u ≥ t, v ≤ w) flags do not depend on the
     parameters (see the S101 audit).
     - Γ₂₀ (τ₂ + 4τ₃ = 1.2236) and Γ₂₁ (6τ₃ = 1.5354) are certified empty.
     - δ₁₆ is non-zero, since 4τ₃ = 1.0236 > 1. That is correct.
   - **The four-prime (m = 1) shortcut** needs that no fifth factor ≥ x^{τ₂} fits.
     - That needs t + u + v + w ≤ 1 − τ₂ with each exponent ≥ τ₂, i.e. 5τ₂ ≤ 1. At 5τ₂ = 1 this is the single point
       where all exponents equal 1/5: a null set for the integral.
     - Discretely it means at most O(1) integers with p_i ∈ [x^{1/5}, (x+2)^{1/5}], which is negligible.
     - For Γ₁₇, Γ₁₈ and Γ₁₉ the cofactor bound is stricter still. For example, Γ₁₉ would need τ₁ + 4τ₃ ≤ 1, but
       τ₁ + 4τ₃ = 1.196.
     - So the shortcut is valid at equality. The certifier chain never checks it, however (finding 6).

3. **(holds) Parsing, strip coverage and the δ enclosure are all sound.**
   - **Results.** Every R, I and δ output file is present and contains exactly one RESULT line per term: I_9_15,
     I_10_11 and I_12_13 have two each.
     - The strip labels are checked: K4 strips 0, 1, 2; K16 strips 12–15; R5 strips 0 and 1 of 2.
     - The strip ends are exact Fractions ε + (µ − ε)k/K, and 3/4 = 12/16, so [ε, µ] is covered exactly once.
     - The printed areas sum to 0.0195822 = (µ − ε)²/2 for R(µ) and to 2.36466e-3 = (µ − ρ′)²/2 for R5.
     - The table headers match jobs.txt: N = 2000; budget 1e-4, or 1e-3 on strips 12–15; N = 4000 and budget 1e-6
       for the I's.
     - All outputs are newer than the `_s103` scripts.
   - **G6 "contained: False".** This is float rounding.
     - The enclosure is 1.01603756475426146 ± 2.6e-18.
     - The double 1.0160375647542612 differs from it by about 2.6e-17, which is below half an ulp (1.1e-16).
     - This is the same artefact as G6 in runs/s101.
   - **δ hitting maxboxes = 3000001.** The returned interval is still a valid enclosure.
     - Each popped box is replaced by its four children before the loop condition is tested, so the heap always
       partitions the outward-rounded start box.
     - Each child enclosure is rigorous, and the integrand is ≥ 0.
     - The lower bound subtracts sup g × (the strip between the outward and inward endpoints).
     - Hitting the cap only leaves the enclosure wider: Σδ has width 2.1e-5. This contributes about 1.4e-5 to the
       width of C (G(µ)/(5e^γ) ≈ 0.65), and it is the dominant part of C's total width of 1.5e-5.
     - The printed `.9e` endpoints round by ≤ 5e-13, which the +1e-12 widening covers.

4. **(holds) The cross-checks agree.**
   - **Program 2** (point_cert.json) lies inside every certified interval except G6 (finding 3):
     - G1–G8, G(µ), H2Wu and ΣI;
     - each I₉..I₁₅ to ≤ 6.5e-12;
     - each δ₁₆..δ₁₉.

     The float value C = 3.19365536 is inside [3.19364791, 3.19366288].
   - **Program 1** (runs/s102/p1_gapfree.json):
     - The G's agree with Program 2 to ≤ 4e-10, and with the enclosures; G6 is off by 1.7e-12, which is float
       quadrature error.
     - The Monte Carlo δ's are all inside the certified δ intervals.
     - C = 3.19365525 is inside the interval.
   - **Program 1's I₉ is outside the certified interval.**
     - The S91 helper (indep_In.py) gives I₉ = 0.030095613885. That is 8.46e-8 above the certified
       0.0300955292587 ± 2.3e-9.
     - My independent scipy evaluation (exact u-integral, Om in closed form via dilog, kink-split adaptive
       quadrature) gives 0.030095529259028, which agrees with the certificate to 3e-13.
     - So the helper engine has an error of about 8e-8 at this point. This is low severity and affects only the
       float cross-check.
     - The "agree to 2e-7" in S102 §5a is mostly this error plus the Monte Carlo noise in the δ's. It does not
       indicate a problem with the certificate.

5. **(low, tight but valid) The W = 1e-7 allowance for G1 now has a 2% margin.**
   - I used the S101 audit's measure. The 1/ε terms of 4G[ρ′] + G[τ₁] total Σ (1/ε)(1 + L + L²/2), with
     L = log(l/ε).
     - This gives 3.555e4 at ρ′ = 0.13113 and τ₁ = 0.172, against 3.493e4 at S101.
     - Times δ = 2.7569e-12, that is 9.80e-8 ≤ 1e-7.
   - This is valid. The true error is far smaller, because the arguments are ≥ 76 (|F − 1| there is far below the
     tail bound δ valid on [22, ∞)).
   - The other allowances have ample room:
     - G(µ): about 8.1e3·δ ≈ 2.2e-8;
     - G0 and G5: about 2.4e-9;
     - Gbar(ρ): log(ρ/µ)/ε ≈ 156, so 4.3e-10 ≤ 1e-9.
   - **Recommendation.** If ρ′ is pushed further, compute W from the parameters rather than using a fixed 1e-7.

6. **(low, robustness) The assembler does not check 5τ₂ ≥ 1.**
   - The validity of the m = 1 reduction rests on 5τ₂ ≥ 1, or, sufficiently, on 5τ₂ = 1 (finding 2). Neither the
     certifiers nor the assembler checks it; the S102 float driver does.
   - It holds exactly here: 5·Fraction("0.2") = 1.
   - **Recommendation.** Add `chk(5*Fraction("0.2") >= 1)` to the assembler (the "0.2" is τ₂). This guards future
     text-substituted copies.

7. **(holds; range-level check only) The point is gap-free.**
   - Every two-prime range has t ≤ 0.2 or t + 4u ≤ 0.2559 + 4·0.172 = 0.944 < 1:
     - R-terms: t < µ;
     - J5 and J8: t < τ₂ = 0.2;
     - G6: u ≤ τ₁;
     - Gbar and H2Wu: u ≤ ρ′.
   - So no two-prime term meets K = {t > 1/5, t + 4u > 1}. This agrees with S102 §5.

8. **(cosmetic) Stale text, as in S101.**
   - The docstring of assemble_retune_s103.py still begins "S101 EXPLORATION".
   - The certifier copies print stale printed-point float references: `fl`, `float_vals`, `P1`, `NB`. That is why
     most per-file "contained/inside: False" lines are meaningless. The assembler compares against
     point_cert.json instead.

## Bottom line

- C ∈ [3.19364791, 3.19366288] is a valid interval evaluation of Lichtman's (7.10) at this point, with Pascadi's
  θ = 0 inputs.
- So C < 3.2 is certified, conditional on the unverified analytic inputs and on the F8 well-factorability question
  being settled as S102 argues.
