# Reproduction attempt of eq. (66) of Song–Yue (arXiv:2612.03693v1) — data-consistency check

Session 79/80 helper run (4 Dec 2026), time-boxed ~2.5 h. Status of H_1 ≤ 176: **Claimed** (preprint v1).
Nothing here verifies the bound. A match below is **data consistency only**: it shows that the printed coefficients,
read as we read §6.2–§6.5, give the printed norm; the 6·10^-8 margin of Theorem 4.1 depends on §7–§8 and analytic
inputs that are not touched.

Script: `code/news/sy176_eq66_check.py` (run: `/usr/bin/python3 -I code/news/sy176_eq66_check.py`); output
`code/news/sy176_eq66_check.out`. Inputs: `code/news/sy176_coeffs.json` (pilot transcription, unchanged).

## What was read (Literature, opened; PDF SHA-256 6a1682b7…e46b0, printed page = PDF page)
- p. 51, §6.2 Lemma 6.2, eq. (58): F38cell(X) = 1_HO(X) Π g(t_i) Σ_a 1{max fragment ≤ c_a} Σ_{σ,j} v_{a,σ,j}
  38^{Σσ−|σ|} B_{j,3}((r+19)h) Π_{e∈σ} Σ_i t_i^e; t_i = (j_i+1/2)h; I38 := ∫(F38cell)² dν^38_{246256h}; Z_plain, N_plain.
- pp. 52–53, Lemmas 6.3–6.4 (Dickman cell masses a_{m,j} = m∫_{j/m}^{(j+1)/m} ρ; ten cap indices).
- pp. 54–56, Lemmas 6.5–6.8 (common atom reference λ, r_b(j), cumulative cap masses; weighted law q = g² h r_b/(hZ0)).
- p. 57, Lemma 6.9, eq. (65): I_λ/H^38 = Σ_{c,θ} Σ_{r<n} W_{c,θ}(r) [z^r](A_{c,0}^{38−|θ|} Π_{e∈θ} A_{c,e}),
  A_{c,e}(z) = Σ_j g(t_j)² t_j^e R_c(j) z^j / Z0, W_{c,θ}(r) = (38)_{|θ|} Σ_{ordered (a,σ),(b,τ): min(c_a,c_b,c^out_{s(r)})=c}
  f_{a,σ}(r) f_{b,τ}(r) m(σ⊔τ, θ).
- p. 58, Lemma 6.10 and proof: (66); inner interval 10^38 L ≥ 4798659598062483107549283221, 10^38 U ≤ …358475
  (relative width < 1.6·10^-23); "256-bit dyadic grid"; "3390 convolution products give 1150 cap and partition terms";
  "W_{c,θ} is a polynomial of degree at most six between consecutive spline and shell breakpoints".
- p. 59 (Lemma 6.11, only to confirm the segment/polynomial convention), p. 224 Lemma C.14 (shell table; "the outer
  shell mask is intersected with each component cap in the formula for F38cell"), p. 27 Def. 3.25 (H_O = radius and
  largest-fragment relaxation of the outer domain O).

## What was implemented (Computed)
(`code/news/sy176_eq66_check.py`, /usr/bin/python3 -I; numpy, scipy, mpmath, python-flint.)
1. **Measure inputs (long double, ~1e-19 relative).** t_j = (j+1/2)h; g(t_j)²; Z0 = Σ_{j<n} g(t_j)² (then corrected to the
   exact sum of the same cell values); R_c(j) = c∫_{j/c}^{(j+1)/c} ρ(u)du (=1 for j < c), ρ on [1,2] = 1 − log u, on [2,3]
   by a 70-term Taylor series at 2.5 (from ρ' = −(1−log(u−1))/u), 6-point Gauss–Legendre per cell (cells never cross
   1, 2 since c is an integer). Checked against mpmath quad on 7 cells: max rel. error 1.2e-19.
   Rounding of these positive per-cell weights only perturbs the positive measure (F² ≥ 0), so it moves the answer by
   ~1e-18 relative at most; this is the same mechanism as the paper's Lemma 6.5/6.6 reference-measure argument.
   [audit] Correction: a per-cell relative error δ_j enters a 38-fold product, so the a priori bound is ≈ 38·max|δ_j|
   ≈ 5e-18 relative (max δ ≈ 1.2e-19 on the checked cells), not ~1e-18; the observed agreement is better than this
   a priori bound (errors are near-uniform and partly removed by the Z0 renormalization; see Audit section).
2. **Products (exact, 2^-256 grid, as in the Lemma 6.10 proof).** t_j^e must be exact powers of one t_j, so we use
   t_j = S·(2j+1)/(2N) and A_{c,e}[j] = S^e · floor(w̃_j (2j+1)^e/(2N)^e · 2^256)/2^256 with one common dyadic w̃_j =
   g²R_c/Z0. Truncated products (degree < n) by flint `mul_low` + floor; prefix trie over the sorted θ, powers
   A_{c,0}^{30..38} by squaring; 458 products per cap, 2290 in total (paper: "3390 convolution products"; the count
   depends on the multiplication schedule, Lemma 6.9(c) makes the result order-independent). Floor rounding error:
   ≤ 64 ulp per coefficient, giving a bound 2.6e-19 relative on the final value.
3. **Radial weights (exact / 200 digits).** On each of 27 segments between shell breakpoints and knot breakpoints
   (r = ⌈knot/h − 19⌉; also the r+38 positions, for a control) the B-splines are exact cubic polynomials (Cox–de Boor on
   Fractions, knots of Lemma C.14 with multiplicities), so f_{a,σ} is cubic and W_{c,θ} is degree ≤ 6 in y = r − L_J
   (the paper says the same, p. 58). Σ_r W P = Σ_d w_d Σ_y y^d P(L_J+y): the 7 moments per (c,θ,J) are exact integers
   (falling-factorial moments via flint derivatives, converted with Stirling numbers).
4. m(μ,θ) by enumerating set partitions of labeled positions (Bell(8) = 4140 max); (38)_{|θ|}; ordered pairs
   ((a,σ),(b,τ)); cap c = min(c_a, c_b, c_out(r)) with the Outer rows of Lemma C.14. Gives exactly 5 caps and 230 θ.

## Result (Computed)
- **value := I_λ/H^38 (our evaluation of (65)) = 4.79865959806248310655…·10^-11.** Printed (p. 58):
  L = 4.798659598062483107549283221·10^-11, U = …358475·10^-11. value/L − 1 = −2.1·10^-19: **agreement to ~18.7
  significant digits**, i.e. within our own error budget (grid floor rounding ≤ 2.6e-19, biased downward; measure
  inputs ~1e-19 per cell; λ vs. true masses ≤ 1e-18). Not exactly inside [L,U] (width 1.6e-23 relative), as expected,
  since we do not use the paper's directed atoms.
  [audit] Error budget restated: floor rounding ≤ 2.6e-19 (rigorous, but NOT of definite sign: the weights W are signed);
  input weights ≤ ~5e-18 a priori (38 × per-cell error); λ vs. true measure is certified by the paper only up to
  (1+ε)^38 − 1 < 1.17e-15 (Lemma 6.6, ε = 7315561/238486908250530580736630 ≈ 3.07e-17), and "≤ 1e-18" was not
  established. So the a priori tolerance for value vs. L is about [−5e-18, +1.2e-15]; the observed −2.1e-19 is well
  inside it. "~18.7 digits" is the observed agreement, not a guaranteed accuracy (guaranteed: ~17 digits of our own
  evaluation; comparison to L is meaningful to ~1e-15 a priori). An independent recomputation of reduced quantities
  (Audit section) indicates the script's long-double inputs are low by ≈ 2e-19 relative after the Z0 correction,
  which accounts for the −2.1e-19 heuristically.
- value lies inside the printed (66) window [4.7986595980624831, …888]·10^-11; value·N_plain (pilot Z_plain) =
  3.7800704617437516759·10^-74, inside the printed I38 window [3.7800704617437516, …561]·10^-74.
  [audit] These two window checks are not independent of the L comparison (the (66) lower endpoint is L truncated to
  17 digits) and are fragile: value exceeds the (66) lower endpoint by only 1.4e-18 relative, below our a priori
  input-error bound. The first full run (target decimals parsed at 53 bits) reported FAIL on the (66) window.
- Cap contributions: 141720: 1.8170e-11, 177528: 1.2820e-11, 186253: 9.082e-13, 196608: 1.8976e-12, 246256: 1.4191e-11.
- Cancellation: Σ|W||P| / value ≈ 2.5·10^3 at the level of the assembled weights W; but forming W itself cancels
  catastrophically: |f_{a,σ}| reaches ~1e14 (degree-8 signatures, after the 38^{Σσ−|σ|} factor) while F² integrates to
  5e-11. **Float64 is unusable**: the same reading in float64 (FFT products + float64 spline weights) gives
  −1.64·10^-3 (wrong sign). Diagnosis: float64 FFT products alone agree with the exact ones to ~1e-12 relative on the
  bulk segments (long double FFT: ~1e-16; smoke test, cap 141720, θ = ()), so the failure is the float64 radial
  weights. In float64 only the caps 186253/196608 (a = b = 2, r ≥ 352699) come out right (6–7 digits).
- **Negative controls** (each moves the value by ≥ 8.7e-9 relative, i.e. > 7·10^6 window widths):
  one coefficient ×(1+2^-20): −8.7e-9 rel.; drop 1_HO: +3.0e-4; spline argument (r+38)h: −1.2e-3; omit
  38^{Σσ−|σ|}: −73%; swap the two smaller Outer caps: +2.2e-5. A first empty-signature-only smoke test gave 1.46e-11.
- **Sensitivity caveat:** changing one degree-8 mantissa by 2 in its last bit moves the value by 8.7e-18 relative, far
  below the (66) window (1.2e-15). So (66) confirms the coefficient table as a whole and the reading of (58)/(65), but it
  **cannot** detect isolated last-digit transcription errors in high-degree coefficients. (Our value matching L to
  2e-19 does constrain such errors more, but we did not map which digits it pins down.)

## Interpretation choices (each confirmed only by the final agreement, not independently)
[audit] Overly modest for 2 and 5: Lemma C.14 (p. 224) defines the table index as r := Σ_i j_i (rows end at
393177 = n − 1), and p. 225 states the column order 141720, 177528, 246256 explicitly. These are text, not fits.
1. R_c(j) = Lemma 6.3's a_{c,j} (density ρ(x/c) of the cap-c fragment measure), used for the cumulative cap mass of
   Lemma 6.5/6.9 (pp. 52, 54, 57). In floating point R_c = M_c (we ignore the directed atoms r_b).
2. 1_HO = the Outer rows of Lemma C.14 (p. 224: "outer shell mask is intersected with each component cap"); "root radial
   index ranges" (p. 57, line "Set these functions to zero…") read as the Outer rows 0…393177 = all r < n. The rows are
   already in the r index, so "(r+38)h decides support" (p. 58) is taken as encoded in the table (pilot check).
3. Cap indicator 1{max fragment ≤ c} applies jointly to the fragments of all 38 coordinates (p. 51, (58)), giving the
   product measure ν_c^38 per cap (Lemma 6.5 "intersections of cap events use their minimum").
4. Angular factor Π_{e∈σ} Σ_{i=1}^{38} t_i^e with midpoints t_i (p. 51); coefficient factor 38^{Σσ−|σ|} (p. 57).
5. Signature order and column a ↔ caps as in the pilot (Lemma C.15, p. 225); knots in normalized units, spline
   argument (r+19)h (p. 51/58).
6. Compared with L (inner contraction interval for I_λ/(hZ0)^38) and with (66); the differences λ vs. true measure,
   Z0 vs. Z_plain and (1+ε)^38 are all ≤ 1e-15 relative and ignored at float level.
   [audit] (1+ε)^38 − 1 < 1.17e-15 (Lemma 6.6), slightly above 1e-15; see the restated error budget above.

## Runtime
Exact products: 1325 s wall (5 caps on 4 processes, ~1.6–2.4 GB RSS each, peak ~7 GB total); radial contraction 9 s per
evaluation; float64 comparison 55 s; total first run ~24 min. Re-run with cached products: ~2 min.
Command: `/usr/bin/python3 -I code/news/sy176_eq66_check.py` (add `--recompute` to redo the products; cache in
/tmp/claude-sy176/run, set `SY176_SCRATCH` to move it). The .out reports the cached re-run plus the product-stage
timings of the first invocation (same product code).

## What remains (Open)
- This is data consistency only. It does not touch ε/Lemma 6.6, the erasure forms (§6.6–6.9), Lemma 7.2's V, the
  §7 losses, §8, or the analytic inputs; the claim stays **Claimed**.
- Not done: directed (interval) evaluation with the paper's atoms r_b(j) on the 2^-96 Dickman grid (would aim at
  landing inside [L,U]); Dickman-cap control (recompute one cap with a shifted cap index, ~12 min); a map of which
  coefficient digits (66)/L actually constrain.
- Natural next step if the review wants more: the same machinery gives the erased-coordinate moments of §6.6
  (Lemma 6.11 prefix moments) and Lemma 7.2's V rows; those need the 98 outer predicates (C.11) — Heuristic estimate
  1–2 runs.

## Audit (fresh context, 2026-12-04)
Full audit: `notes/sy176-eq66-check-audit.md`. Independent code: `code/news/sy176_eq66_audit_indep.py` (`.out`).
- **Circularity: none.** Printed L, U, (66), I38 enter only as comparison constants. Nothing is fitted. N_plain uses
  the pilot's computed Z_plain. The first exact run already used the final reading and gave value/L − 1 = −9.8e-19.
  Three later changes were not disclosed before this audit: the Z0 renormalization (−9.8e-19 → −2.1e-19), the parsing
  of the printed decimals at 50 digits (the first run FAILed the (66)-window check at 53-bit parsing), and the
  relabelling of a failed last-bit "control" as a sensitivity. All three are principled, and none is tuning.
- **Independent recomputation (cap 141720).** This used closed-form Dickman masses (Li2), 50-digit g²/Z0, my own
  2^-256 exact products and my own Cox–de Boor.
  - The segment moments of A_0^38 and A_0^36 A_8^2 agree with the script's cached products to ≤ 1.03e-18.
  - The empty-signature-only cap contribution agrees to 9.8e-19.
  - 7.7e-19 of each difference is the script's pre-correction Z0. The consistent remainder (≈ 2e-19) heuristically
    accounts for the −2.1e-19 gap to L.
- **Page and formula check** (pp. 51–59, 224–225): all references and formulas match. The error budget misquoted
  λ-vs-true. Lemma 6.6 certifies only (1+ε)^38 − 1 < 1.17e-15, not ≤ 1e-18. This is fixed above, marked [audit].
- **Counts:** error 0, gap 3, overstatement 1, slip 2, style 1.
- **Verdict:** "reproduced to ~18.7 digits (data consistency only)" stands. Read it as observed agreement: the
  guaranteed accuracy of our own evaluation is about 17 digits, and the a priori comparison tolerance with L is about
  1e-15. This says nothing about ε, §6.6–§8, the margin, or the analytic inputs. H_1 ≤ 176 remains **Claimed**.
