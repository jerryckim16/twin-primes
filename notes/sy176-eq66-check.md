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
RESULT_PLACEHOLDER
