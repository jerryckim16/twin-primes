# Audit of route card H (growing-level approximants Λ_R), 2026-12-02

This is a fresh-context adversarial audit of `notes/parity-attempts/2026-12-02-growing-level.md` and
`code/parity/growing_level_check.py` (+ `.out`). The twin prime conjecture stays OPEN, and nothing in the card or in
this audit bears on it.

**Verdict.** The classification **located** stands. The mathematical core holds:
- H1: verified.
- H2: GY ranges correctly quoted.
- H4: the Poisson computation is correct for (a, q) = 1, and the Minkowski step is right, since subtracting an
  a-independent constant does not change Var_a.
- H5 (formal part).
- H6 (i)–(iv) for x^{1/3} < R < x^{1/2}.
- The H7 identity.

The headline "first unresolved implication" overstated what is proved. One Computed claim was false. H6 was oversold.

**Counts:** 2 errors, 4 gaps, 5 overstatements, 7 slips, 4 style (22 in total). All are fixed in the card (marked
[corrected in audit], listed in its "Audit corrections" block) and, where relevant, in the script.

## Sources checked
- **[GY] arXiv:math/0111212v1.** The PDF hash matches the card (a2a867d1…). The following were checked against the
  text, and all quotations and labels are accurate:
  - p. 1: (1.1), and (1.3)/(1.4) define S_k, S̃_k.
  - p. 2: "We can not compute correlations which contain a factor Λ(n)Λ(n+k) …"; the shorter mixed range; EH
    "eliminate[s]".
  - pp. 4–5: Thm 1.1 with C₂(2) = C₂(1,1) = 1; the unpublished O(R^{2−δ}).
  - p. 5: Graham, for S₂(N,(0),(2)) = Σ Λ_R² (not the shift-2 sum; the card uses it correctly in H3 only).
  - p. 6: the Λ_R^aΛ identity.
  - p. 7: (1.30), Thm 1.4 (S̃₂ = (S(j) + o(1))N for N^ε ≪ R ≪ N^{ϑ−ε}).
  - p. 8: (1.33).
  - p. 13: Lemma 2.1 (φ₀(d) = d, φ₁ = φ, p(1) = 1, so j = 1, k = 2 gives S₂(2) = 2C₂; condition
    0 ≤ log|k| ≪ log R).
  - p. 26: Thm 5.1 with (5.3) = S₂(0) and Graham's removal of O(R²) for 1 ≤ R ≤ N.

  The p. 4 entry in the card should strictly read "pp. 4–5": Thm 1.1 runs onto p. 5, where the constants and the
  Graham remark are. Not counted.
- **[GPY] arXiv:math/0508185v1.** The hash matches. All of the following are verbatim or accurate:
  - p. 3: Questions 2 and 4.
  - p. 5: footnote 2.
  - p. 7: Prop. 1 (N^{1/2}(log N)^{−4M}).
  - pp. 7–8: Prop. 2 (N^{1/4}(log N)^{−B(M)}, and N^{ϑ/2−ε} under level ϑ).
- **Card F and the paper** (§2.1, Remark rem:meta, Props. prop:B-parity, prop:bomb-twin): the cross-references are
  accurate.

## Independent computation
Own code, not importing the card's script:
`/tmp/claude-0/-home-user-twin-primes/44b588ed-d0d8-5fd7-bab5-ae19b5092537/scratchpad/audit_H_indep.py`, output
`…/scratchpad/audit_H_indep.out`, about 8 s. It uses a linear-sieve μ, a brute-force double sum for T_R(2) and
direct exponential sums with no FFT. Results:
- **Pure sum against x·T_R(2) (brute-force T).** The difference is −0.5 at (x, θ) = (10⁶, 0.5), −705 at (10⁶, 0.6),
  1010 at (10⁷, 0.5) and 2426 at (10⁷, 0.6). This agrees with the script's G-decomposition and refutes the card's
  "≤ 120 at x^{0.6}, x = 10⁷" (finding E1).
- **G_R(q)φ(q)/μ(q) − 1 via the m-sum, up to R = 10⁸.**
  - q = 30: −0.195, −0.039, −6.6·10⁻³, −9.8·10⁻⁴, −1.4·10⁻⁴, −1.9·10⁻⁵.
  - q = 210: −0.64, −0.21, −0.050, −9.9·10⁻³, −1.7·10⁻³, −2.7·10⁻⁴.

  The convergence (GY Lemma 2.1) is real. The 10⁻² threshold was arbitrary.
- **a-independence of Λ_R twists** (X = 2·10⁵, θ = 0.3, direct sums). The spread over reduced a is 2.5·10⁻⁸ at
  q = 7 and 1.6·10⁻⁹ at q = 30, and Var(E_R)/Var(Λ) − 1 is about 10⁻⁹. For non-reduced a at q = 30, S varies from
  −1302 to 426, so "(a, q) = 1" is needed (S1).
- **R-rough composites ≤ 10⁶:** 19971 at θ = 0.4, 366 at θ = 0.49, and 0 at θ = 0.5 (E2).
- **Mixed sum Σ Λ_R(n)Λ(n+2)/x** at x = 10⁶, θ = 0.4: 1.33943, against M̃_R = 1.33834. M̃_R is re-derived a priori
  as Σ_d μ(d)log(R/d)ψ(x+2; d, 2)/x, where only odd d have a main term x/φ(d).
- The script re-runs bit-identically to the committed .out before changes (59 PASS). After the audit's changes it
  gives 58 PASS, 0 FAIL under /usr/bin/python3 -I and python3.13 -I.

## Findings

### Errors (2)
- **E1 (H2, Computed).** "Σ Λ_RΛ_R(+2) = x·T_R(2) + O(R²) holds even at R = x^{0.6}, x = 10⁷, with |difference|
  ≤ 120" is false. The difference is 2426 = 2.4·10⁻⁴x (−705 at x = 10⁶). The ≤ 120 bound was apparently taken from
  the θ ≤ 0.4 Σ Λ_R² rows. At θ = 0.6, R² > x, so the O(R²) statement is vacuous anyway.
  - *Fix:* state ≤ 57 for θ ≤ 0.4 and give the θ = 0.6 numbers. The script now prints RR(+2) − x·T_R(2) for every θ.
- **E2 (H6).** "If Σ_{𝒮 comp} a_n = 0, put mass c′ on the 𝒮-composites instead; (i)–(iii) still hold" fails when
  𝒮 has no composites ≤ x, which is exactly the case R ≥ x^{1/2} (p₁p₂ > R² ≥ x). Then the only R-rough site left
  in [1, x] is n = 1.
  - *Fix:* stated, together with the degenerate version.

### Gaps (4)
- **G1 (first unresolved implication; most serious).** "Inside the Λ_R family, (a) holds only when R ≥ 2X + 2" is
  stated as fact. H4 only kills (a) for qR ≤ X^{1−ε}. For X^{1−o(1)} ≤ R < 2X one has E_R(n) =
  Σ_{d|n, d>R} μ(d)log(R/d), a sum over complementary divisors e < n/R. Then (a) would need χ-twisted μ-sums at
  scale X/e to be O(X^{1/2−η}). That is expected false (Ω-results for 1/L), but nothing here proves it.
  - *Fix:* "fails for R ≤ X^{1−ε}/q (H4), holds for R ≥ 2X + 2, Open in between".
- **G2 (H3, Computed).** ‖E_R‖²/N = log(N/R) − 1 + c_R relies on Σ Λ_R² = N·T_R(0) + O(R²), so it is meaningful only
  for R ≤ N^{1/2−ε}. It cannot hold up to R = N (it would turn negative), and at θ = 0.8 it gives 1.156 against
  1.302.
  - *Fix:* range restricted, mismatch stated. (The Proved-here formula N log(N/R) + O(N), via Graham, is fine.)
- **G3 (H7, Heuristic reading).** "Rigid twists at all q ≤ R control the arcs near a/q" is generous. Rigidity is a
  statement about the variance in a at the points a/q. It says nothing about S_E(a/q + β) on the arcs, nor about
  the mean.
  - *Fix:* sentence added.
- **G4 (H5, conditional extension).** The O(X^{−B}) twisted-sum bound is for cusp forms. Eisenstein components (τ,
  dilates) have a polar term. That term is a-independent (Estermann: it depends only on the denominator), so the
  conclusion survives, but it must be said.
  - *Fix:* sentence added.

### Overstatements (5)
- **O1 (classification bullet 2, H6 lead).** "It is Selberg's example at level R" overstates it. The construction is
  a support redistribution: level-R divisor data cannot see how mass is spread over R-rough integers, and any
  reweighting on 𝒮 that keeps the total works.
  - The mass factor is c = 10180/2028 ≈ 5.0, not Selberg's 2.
  - The λ = +1 reading is automatic, and only for x^{1/3} < R < x^{1/2}.
  - For R ≥ x^{1/2} the construction degenerates (E2).

  Selberg's example has force because it matches level x^{1−ε}, which the paper leaves heuristic/Open.
  - *Fix:* call it "a trivial Selberg-type fake", much weaker than the paper's.
- **O2 (Overlap).** "H4 is new": it is new to the project, but it is a two-line Poisson computation and probably
  folklore.
  - *Fix:* reworded.
- **O3 (Overlap).** "This answers F's audit item 6." F's item 6 also lists dilates 1_{d|n}τ(n/d), χ₁∗χ₂, r₂ and
  mixed τ×cusp. H4/H5 cover divisor sums and, conditionally, bounded-conductor automorphic forms.
  - *Fix:* restricted.
- **O4 (first unresolved implication).** "(b) is known (GY) only for R ≤ X^{1/2−ε}" reads as a literature claim, but
  no search was made. GY p. 4 itself mentions an unpublished O(R^{2−δ}).
  - *Fix:* "by the sources read", with the GY remark.
- **O5 (script C5, card H4).** The window e ∈ [0.8, 1.3] was labelled "not rigid", but an exponent of 0.85 is
  *consistent* with rigidity (Var = O(X^{1−η})). A two-point finite-X exponent cannot certify non-rigidity.
  - *Fix:* the check is now |e − 1| ≤ 0.1, where 1 is the a priori prediction, labelled illustration-only.

### Slips (7)
- **S1 (H4).** "If q | d (β ∈ Z)": β = ad/q ∈ Z ⟺ q | d needs (a, q) = 1, and the twist is a-independent only on
  reduced a (audit check at q = 30). This is harmless because Var_a is over reduced a.
  - *Fix:* made explicit in H4 and summary item 4.
- **S2 (H3).** "Even at R = N it is only O(N)": for R ≥ N + 2, E_R vanishes on [2, N + 2], and E_R(1)E_R(3) = 0, so
  Σ_{n≤N} E_R E_R(+2) = 0.
  - *Fix:* replaced.
- **S3 (H6).** "Σ g(n)Λ(n) = O(R)": unconditionally it is O(R log x), counting prime powers p^k ≤ x with p ≤ R
  (π(R)·log²x). The observed value was 572, against R log x ≈ 3470.
  - *Fix:* replaced.
- **S4 (H4).** "To 10⁻⁶ relative accuracy": the test is |mean − Xŵ(0)G_R(q)| ≤ 10⁻⁶·Xŵ(0), which is absolute. At
  q = 210 the mean itself is 8.5·10⁻⁴·Xŵ(0).
  - *Fix:* reworded.
- **S5 (H4).** "The non-principal character parts of E_R are exactly those of Λ": this holds up to O(X^{−B}).
  - *Fix:* reworded.
- **S6 (H4).** "Selberg-type λ_d-weights" of level D means (Σ_{d|n, d≤D} λ_d)², a divisor sum of level D². So the
  condition is D² ≤ X^{1−ε}.
  - *Fix:* stated.
- **S7 (script).** The comment "RA ~ 61.6" should read 61.8. Fixed.

### Style (4)
- **St1 (H7).** The identity is orthogonality (an autocorrelation formula), not Parseval. Relabelled.
- **St2 (§B).** The Σ E_R E_R(+2) check is implied by the pure and mixed checks through the exact four-term
  identity, so it is not independent evidence. Noted in the card's weak spots.
- **St3 (§C3).** The tolerance 10⁻³ is lax compared with the predicted O(X^{−B}); the audit's direct sums give about
  10⁻⁹. Left as is, since it cannot pass for a wrong reason.
- **St4 (post-hoc checks).** See the next section. Two of the three revisions left a post-hoc gate or threshold
  behind. Fixed in the script.

## The three post-first-run changes (script)
The repo holds only the final version (one WIP commit), so the earlier version could not be inspected. Each change
is judged on its merits.

1. **Exact finite-R main terms instead of 2C₂.** Legitimate.
   - The main terms come from the divisor-sum expansion before any data are seen:
     - T_R(2) from #{n ≤ x : d | n, e | n + 2} = x/[d, e]·1_{(d,e)|2}.
     - M̃_R from Σ_d μ(d)log(R/d)ψ(x + 2; d, 2), where even d have no main term.
   - The audit re-derived both and cross-checked T_R(2) by brute force.
   - GY's theorems give 2C₂ + o(1) with no rate, so comparing with 2C₂ at R = 16–250 was never a prediction. The data
     confirm it: T_R(2) − 2C₂ = 0.12 at R = 16.
   - *But* the retained check "pure sum within 2% of 2C₂ once R ≥ 500" admits exactly one case (x = 10⁷, θ = 0.4,
     R = 631, 1.2% off). That is a gate fitted after seeing the data. It is now print-only, which is why the count
     drops from 59 to 58 PASS. T_R(2) → 2C₂ is still tested at R = 2·10⁴.
2. **Loosened tolerance.** It cannot be identified for certain. The only threshold with a thin margin was C1's
   "|G_R(q)φ(q)/μ(q) − 1| < 10⁻²" at R = 10⁶, which q = 210 passed at 9.9·10⁻³.
   - Lemma 2.1 gives O(e^{−c√log(R/q)}) with no usable constant, so 10⁻² is not a prediction. That is post-hoc
     threshold fitting.
   - The underlying fact is a theorem, and the convergence is real (−1.7·10⁻³ at R = 10⁷, −2.7·10⁻⁴ at 10⁸).
   - Replaced by a scale-free decay test: |error| at R = 10⁶ is at most 1/10 of |error| at R = 10³. The margin for
     q = 210 is then 0.015 against 0.1. R = 10⁷ is printed where the μ table allows.
   - The other tolerances (‖E_R‖² within 0.1 against ≤ 0.011 observed; C3 at 10⁻³) are lax but not fitted.
3. **Pooled exponent (C5).** Pooling over 53 prime moduli is legitimate. The per-q variance is an oscillating sum
   over zeros whose mean growth is predicted to be ≍ X, and pooling only reduces the fluctuation.
   - The window [0.8, 1.3] and the label "not rigid" were wrong (O5).
   - The window is now |e − 1| ≤ 0.1 around the a priori exponent 1. The observed values are 0.986 for E_R and 1.007
     for the ±1 control.

## Classification and novelty
- **"Located" stands.** The no-go criterion fixed in advance ("(ii) fails for every A in a natural class") is met
  for 𝒟(X^{1−ε}) with polynomially bounded coefficients. This follows from H4 (Poisson: such A is rigid at fixed q),
  Minkowski, and card F's audited P3 (Λ is not rigid at any fixed q ≥ 3). The argument is complete and correct.
- **The content is modest.** The failure is card F's P3, inherited unchanged by any residual Λ − A with A of level
  < X/q. Growing the level only matches the principal (mean) part.
- **Relation to card F and the paper.** Nothing in the card contradicts them.
  - H2 is F's P2 tautology with GY ranges.
  - H3 and H7 are standard.
  - H6 is new but trivial (level R < x^{1/2}).
  - H4 is the one genuine (if elementary) extension: card F's Mellin argument needs A independent of X, and H4's
    Poisson argument removes that restriction for divisor sums.
  - The paper's open level-x^{1−ε} twin analogue of Selberg's example (after prop:bomb-twin) is untouched.
- **First unresolved implication.** It is honest after G1's correction. (a) is necessary for a rigid residual and
  forces level X^{1−o(1)} within 𝒟. Inside the Λ_R family the window X^{1−o(1)} ≤ R < 2X is Open, not "(a) fails".
- **Twins untouched.**

## Files changed by the audit (not committed)
- `notes/parity-attempts/2026-12-02-growing-level.md`: 24 in-place corrections and an "Audit corrections" block.
- `code/parity/growing_level_check.py`: C1 decay test, C5 window and label, the 2C₂ check made print-only, the
  RR − xT_R(2) print, and a comment fix. SHA-256 f8696d4813d5735eefd0be9bc6b69c9cad4a68999531fbd5dbc80302596d6b9a.
- `code/parity/growing_level_check.out`: regenerated, 58 PASS, 0 FAIL. SHA-256
  70d7a055695ce7e26a798d7112c9fcaa20d76e7c28f0f53ea63e70b045918f47.
- This file.
