# Margin map of §7 of Song–Yue (arXiv:2612.03693v1, claims H_1 ≤ 176): where the 6·10^-8 lives

Helper run, 7 Dec 2026. Status: **Claimed**. Data and reading only. Nothing here verifies or refutes the bound.
PDF SHA-256 6a1682b7…e46b0 (re-downloaded, matches); printed page = PDF page. Script: `code/news/sy176_margin_map_check.py`
(`python3 -I …`, <1 s, 90 PASS / 0 FAIL, output `.out`). Labels: **[L p.]** read in the source; **[C]** computed by the script;
**[H]** heuristic. I opened only this PDF. Cited works ([Ope26a], [Pol14a], [SW25] …) were **not opened**.

## 0. How the final ratio is assembled [L pp. 36–37, 158–161, 255–256, 311–321]
Thm 4.1 ← Lemma 4.2 ← Thm D.1. The weight is U_h = PF + 0.93·G_h. The removed mass v = ‖(1−P)F‖²/I lies in [0, V],
V = 0.000016238421666689 (Lemma 7.2). [0,V] is cut at V/2, 3V/4, 7V/8, 15V/16. On row i the numerator is
S_i = p0,i + A_i + J_i + H_i (Lemma 8.41, D.35), evaluated at v_i. The denominator is D_i = ceil15(1 − v_{i−1} − 0.0825717535995349),
taken at the left endpoint. The §7 outputs that reach this chain are: V; its eight rows (D.7 projection charges, D.36 group ceilings);
and the **individual** high/rank/low rows of Lemmas 7.31–7.34 (via fo, fn in D.31). Theorem 7.1's b_original, the C (subtraction) rows
and the Lemma 7.37 scores are **not** inputs of Lemma 4.2 [L p. 311–312; C §C].
[C] Every link re-adds exactly: p0+A+J+H gives the Lemma 4.2 numerators; D_i follows the formula above; the five Thm D.1 integers
⌊10^11 N/d⌋ match; least ratio − 1 = 5.93568652·10^-8.

| row (v ≤) | 1/2 V | 3/4 V | 7/8 V | 15/16 V | V |
|---|---|---|---|---|---|
| S − D (abs., units I(F)) [C] | 5.58e-6 | 1.89e-6 | 9.23e-7 | 8.88e-7 | **5.45e-8** |

[H] The binding row is mostly a **binning artifact**. Its D uses v_4 = 15V/16 while its S uses V. With D evaluated at v = V, the
row-5 slack would be 5.45e-8 + V/16 = **1.07e-6**. From finite differences, dS/dv ≈ −1.82 near V; of that, dp0/dv = −1.90, and
−2(dC_F + b·dC_G) − 2ρ*·d(XT) also gives −1.90. So a finer partition would raise the minimum margin to ~5e-7–1e-6. Below, "tol"
is the change that flips row 5 **as printed**.

## (i) Loss / credit terms entering the final ratio (row 5; main term D ≈ 0.91741)
| term | where | printed size | / main | tol (row 5) | nature | analytic input |
|---|---|---|---|---|---|---|
| V (sum of 8 rows) | L7.2, p. 77 | 1.6238e-5 | 1.8e-5 | +6.2e-8 (+0.38 %) [H] | computed enclosure (192/256-bit grouped contractions); cover L7.3 is pointwise | none in the integral; admissibility of O38 "uses distribution inputs separately" (p. 78; L3.4/3.5) |
| · G2 rank | L7.2, p. 77 | 1.4341e-5 (88 % of V) | 1.6e-5 | ≈0.2 % via C_F (dC_F/dm = 0.82, p0 ∝ −2C_F) [H] | computed | none |
| C_F,5 / C_G,5 (projection charges) | D.7 p. 261, D.32 p. 315 | 3.5885e-5 / 1.0946e-5 | 3.9e-5 / 1.2e-5 | p0 −= 2(C_F + bC_G + …) | computed from the L7.2 rows (ceil m_C match all 12 classes [C]) | none |
| fn (6 new-row losses) | L7.31/7.33/7.34 → D.31 p. 311 | 4.4866e-5; Un² = 5.364e-5 | 5.8e-5 | +4.98e-8 (**+0.11 %**) [C/H] | computed (count-sector / renewal, 192-bit) | "transfer … has the distribution hypotheses of Thm B.1" (p. 86) |
| · G6 rank (affine, L7.24) | L7.33 p. 110 | 1.6647e-5 | 1.8e-5 | +0.30 % | computed; the constant hull (9.920e-5) would fail by 8.3e-5 | none |
| · G6 low | L7.31 p. 105 | 1.3299e-5 | 1.4e-5 | +0.37 % | computed (63 bins) | none |
| fo (old rows ×135) | L7.32/7.33/7.34 → D.31 | 1.1778e-3 | 1.3e-3 | enters only via T_i → K_i (XT cancels between p0 and A, L8.41) | computed | as fn |
| A5 = 2ρ(XT − K) (annulus) | D.32 p. 313–315 | +4.918e-5 (charge 2ρK5 = 2.68e-5) | 5.4e-5 | 0.11 % of A5 | computed + Lemma C.27 | 55 sharp-minorant rows; five-prime bilinear grouping (p. 159) |
| κ (mean deficit) | B.20/B.24 p. 202–206 | 9.3307e-5 (width 3e-20) | 1.0e-4 | via k = √(0.5843κ), H(c*) in K_i | computed rational enclosure of a prime-density integral | Lemma 3.37 / B.21 (prime counting) |
| **J5** (26 inner tests) | D.36 p. 321–322; L8.42/8.43 | 5.5795e-3 | 6.1e-3 | **9.8e-6 rel.** of J5 | computed S_j, C_ij + hull (**recomputed exactly** [C]) | L8.42: order-one prime test L3.3 [SW25] + L3.5(a) [Ope26a Cor 2.19], 108ω+30δ < 0.976; prices use the five-prime minorant |
| **H5** (16 excluded roots) | D.36 p. 321–323 | 1.6674e-4 | 1.8e-4 | 3.3e-4 rel. | computed + hull (**recomputed exactly**); uses g1, g0, gr from L7.2 | product exponent < 0.49934: square-root (BV) range (p. 162) |
| p0 base square N0 | D.31 (J0, J+ from Thm 6.1) | p0,5 = 0.911618 | ~1 | **6e-8 rel.** | computed (§6) | base legs ≤ 0.4982: BV; mixed ≤ 0.525: L3.5(a) rows (p. 159) |
| b_original, b̄, L7.37 scores | Thm 7.1, L7.36–7.37 | 5.8023e-5; scores 1+1.07e-7…1.86e-7 | — | not on the Thm 4.1 path | computed | seven masked pairings (p. 112) |

## (ii) The three smallest-slack non-main terms (as printed; [H] tolerances from the printed rows)
1. **Inner credit J5 = 0.005579490001289266** (D.36, p. 321). A uniform 8.0e-6 relative drop of the 26 signals S_j flips row 5
   [C], and so does a uniform 2.2e-5 relative rise of the 26 exterior norms C_5j [C]. To check: the S_j are physical integrals of the
   erased (PF+bG)² on nested inner sets (L. D.23, not read), and the C_ij are exterior prices. The analytic content is L8.42
   (prime distribution on every Cartesian pair) and L8.43 (layer orthogonality). The hull/Abel step itself reproduces **exactly**
   for all five rows.
2. **Excluded-root credit H5 = 1.66736357104e-4** (D.36, pp. 321–323). Tolerance 3.3e-4 relative; a uniform 0.71 % rise of the
   C^h_5j flips row 5 [C]. To check: the signals S^h (they reuse g1, g0, gr of Lemma 7.2 through min(g, v); those match the L7.2 rows
   [C]), the prices C^h (Q_v, K*, h5 = 35339/2e8; p. 318–320), and the BV-range claim (p. 162). Columns 4 and 5 of S^h coincide
   because gr = 1.4341e-5 lies in (7V/8, 15V/16] [C].
3. **fn = 4.48661628277e-5, the §7 inner new-row losses** (enters −Un², Un = √fn + 0.93√gn, D.31). +4.98e-8 absolute (+0.11 %)
   flips row 5. Inside fn, the load-bearing rows are G6 rank, 1.6646529423e-5 (L7.33 p. 110; the six affine integers sum below it
   [C]), and G6 low, 1.3299308095601e-5 (L7.31). To check: the G6 affine coarse-class enclosure (L7.24: secant slopes, P1
   adjoined, 44 signatures/912 bases, degree 18) and the count-sector recurrences. Without the affine step the bound fails.
Next after these: V (+0.38 %, mostly G2 rank via C_F). The main term (6e-8 relative) belongs to §6 and is outside this map.

## (iii) Lemma 7.2 rows vs the existing contraction code (`sy176_eq66_check.py`)
That code computes Σ_r W_{c,θ}(r)[z^r]ΠA_{c,e} for **unmarked** Dickman cell laws: functions of r and the cap only, exactly on 2^-256.
Every V row integrates a **marked** event (offender marks, kernels dt/t, tilts e^{-βL}), so no row is a pure re-run.
| row (mass/I) | reuse | extra data/code needed |
|---|---|---|
| L7.4 radial ceiling ∫1{r ≥ 352699}F² (not a row; an upper bound for u) | **direct**: mask r ≥ 352699 | none; cheap sanity check |
| per-piece masses (G1 352699–376450 cap 196608; 376451–376488 cap 186253; G2 376451–393177 cap 186253) | direct (r mask + cap) | none; ceilings for each group |
| G2 rank 1.4341e-5 (88 %) | partial | second series per bin: Lebesgue (density ≤ 1) small-mark law ⊗ K1, K2; 66 bins = 64 equal parts of (U2/(m+1), z] + cap splits; U2, m = 5/2, p2 = 78643h, z = 186253h (p. 78); z1z2 coefficient |
| G1 rank 1.261e-7 | partial | same, 18 bins, G1 params (p. 78) |
| G2 high 5.283e-7 | partial | y³ coefficient of dt ∗ (δ0 + yKc + …), 3 cap increments (p. 75) |
| G1a/G1b high 1.3e-10/1.8e-10 | partial | count-three bounds; split p1 = 98304h |
| G1 low 3.435e-7 (58 bins) | no | bin schedule not found in §7 ("starts at U1 − a1"); renewal envelope (L7.8) |
| G2 low (≤ 21/500) 6.80e-8; (> 21/500) 8.310e-7 (9 groups) | no | tilt B per group (p. 77), M = 12 coarse grid, secant + residual hull, 7-state count recurrence, exterior factor (p. 76) |
Best first target: the L7.4 ceiling and the piece masses. Then G2 rank (88 % of V), at ~1–2 runs.

## (iv) Inconsistencies / slips (none affects the Thm 4.1 arithmetic chain)
- **Stale v̄.** L7.9 (p. 84), L7.16 (p. 90), L7.19 (p. 93) and L7.27 (p. 100) use v̄ = 0.000188665107427017 "by Lemma 7.2", but Lemma 7.2
  prints V = 0.000016238421666689; v̄/V = 11.62 [C]. Logically harmless (V < v̄), but it is a cross-reference to a number that L7.2
  does not contain. All L7.9 numbers (Φ, Θ_free, eq. 90) and L7.19 (96) at both ℓ reproduce with v̄ [C].
- **L7.33 (p. 108).** The displayed high rows sum to 8.460234197e-6 and the rank rows to 3.5123476095e-5. The text's "exact sum <"
  values are 8.460234196e-6 and 3.5123476092e-5. That is consistent only if the row round-ups total ≥ 1e-15 and ≥ 3e-15 (possible:
  5 rows). b_covered = 8.460234199e-6 needs an exact high sum < 8.460234195944e-6. These are undecidable from print.
- **L7.37 (p. 112).** The printed u (0.000058010188185 and …031828912) are reproduced by (U0 − UC) + cUC only if the unprinted exact U0
  lies ≥ 4.3e-16 (5.0e-16) below the sum of the printed component bounds. b_original's printed slack is 4.0e-16 on that sum. Undecidable.
  uC, capped k and all four score rows reproduce to ≤ 1e-18 [C].
- Checked and consistent [C]: L7.2 sums (both tables, to the digit); L7.31, 7.32 (= 37249271743/5e17), 7.34 sums; the G6 affine
  integers; b_original from the printed bounds (slack 4.0e-16); L7.35; D.31's fo/fn constituents; D.36's g1, g0, gr and D.7's 12 class
  masses; L7.28 hinge table and 0.0167203066; L7.29(b) volume bound; L7.30 (110), both ends and the exact lower fraction; C = 783/50000;
  indices 352699, 376451/376488, R_e = 367380/374863, 359897, 7483. pdftotext artifact (not the paper's error): "1361/105" = 1361/10^5.
- Not touched: §6 main term J0/J+, the S_j/C_ij/S^h/C^h integrals, K_i (Lemma C.27), §8 analytic lemmas, Appendix A.
