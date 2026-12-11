# Audit of the S98 θ = 0 interval work (Pascadi arXiv:2505.00653v2, Cor. 1.4) — fresh-context auditor, 11 Dec 2026

**Verdict: holds with repairs.** The level function matches Pascadi's (5.7)/(5.8). The substitution does not break
`certify()`. The G₁ enclosure [38.899518994, 38.899522032] is reproduced, an independent crude quadrature agrees with
it, and it excludes Pascadi's printed 38.8989 by 5.7e-4. The repairs are about wording: R0/G0 was not finished when I
audited, the precision-goal claim has no source, and "consistent with" says less than it seems to.

## (a) Level function vs (5.7)/(5.8) (p.txt l. 1800-1815), with (t,u,v) = (t₁,t₂,t₃)
- At θ = 0, THL = {(1+t)/2, 1-3t/2}, which is Pascadi's ϑ(t) = min((1+t)/2, (2-3t)/2). Lines 2 and 3 of (6.2) coincide
  exactly (both (1, -3/2)). WL = {5/8 - 3v/8}. `dict.fromkeys` removes only exact Fraction duplicates, so the min is
  unchanged. `certify_R_pascadi.py:44-48`.
- Components (l. 80-87): ϑ(t), ϑ(u), ϑ(t+u), ϑ(t+u+v) (slope b in v); w(t,u,v) = ψ(min(5/8-3v/8, 1-2u), (1+t)/2);
  w(u,t,v) = ψ(min(5/8-3v/8, 1-2t), (1+u)/2), with the threshold (1/2, 0, 1/2) applied to u, which is correct;
  ψ(ϑ(t+v), t+2u+v); ψ(ϑ(u+v), 2t+u+v). All of these match (5.8). The δ terms (−2δ in w, +2δ in ψ) are dropped,
  i.e. the δ → 0 limit; the integrand is bounded and the affected sets have measure O(δ). The gate is "off iff
  m < thr", so the gate is on at equality, as in 1_{x≥y}; this differs only on a null set.
- Numerical check. My own transcription from p.txt (scratchpad `audit98/spot.py`, `TH`) against the code's exact
  `theta_at` at 20000 random rational points with v<u<t<µ: max difference 1.1e-16.
- **New observation: the corrected sixth component w(t₂,t₁,t₃) is redundant whenever t₁ ≤ 1/4.** Proof: u ≤ t gives
  min(5/8-3v/8, 1-2t) ≤ m := min(5/8-3v/8, 1-2u). If m ≥ (1+t)/2, then w(t,u,v) = m already dominates. Otherwise
  m < (1+t)/2 = ϑ(t) (since t ≤ 1/4). So Pascadi's typo fix only *removes* Lichtman's w(t₁,t₃,t₂); it adds nothing.
  This matches the S97 finding that the readings "derived" and "none" agree, and it means the S98 change at l. 86
  cannot affect any R.
- De-duplication and ties. Identical lines in different components (comps 4 and 5 share 5/8-3v/8) give
  `crossing()` = None, the same as any parallel pair. The tie checks in `certify()` use `check_nonneg(d)` with d = 0,
  which passes. The gate of the active component is checked separately. I found no hidden "3 lines" assumption.

## (b) Hidden dependence on TH or line counts
`grep` finds TH only in THL/WL (l. 44-47). No code indexes THL or WL by position. `COMP`, `ALL_LINES` and `EVENTS`
(137 events) are rebuilt from the de-duplicated lists, and `g_jet` reads `COMP[ci][0][li]` from the current lists.
The `kinds` test (s ≤ 2 ⇔ c + (β-3)v ≤ 0) and the exact fallback do not depend on θ. The parameters (7.12) are
unchanged, which is an inference (pilot §13). The `fl` references at l. 591-610 are only float comparisons and
cannot affect any enclosure. Nothing was missed.
- R0 (θ = 0) relies heavily on the exact fallback: 'exact' was 112656 against 'cert' 182496 at 80% of the area after
  1570 s, still running. The S94 2023 R0 strip runs show the same pattern. This is a cost problem, not a correctness
  problem: every fallback structure still goes through `certify()`. Repair: run R0 as t-strips (K = 8), as in S94.

## (c) Independent spot check (scratchpad `audit98/spot2.py`: my own ϑ; Gauss-Legendre in log t and log u; composite midpoint in w = 1/v, truncated where s ≥ 25; only f comes from `sieve_functions.f_fast`)
| | n_t = 80 / 160 / 240 (n_w = 8000; n_w = 16000 changes it by ≤ 1.6e-7) | certified (S98) |
|---|---|---|
| R(ρ') | 0.01622777 / 0.01622770 / 0.01622769 | [0.0162277 ± 2.6e-7] ✓ |
| R(τ₁) | 0.21365502 / 0.21365310 / 0.21364925 (kinks, so the sequence is not monotone; spread ≈ 6e-6) | [0.2136498 ± 5.0e-7] ✓ |

This gives G₁ ≈ 38.89952 ± 1e-5, independently. That spread is about 60 times smaller than the 6.2e-4 gap to
Pascadi's 38.8989. (Not a certificate; it agrees to 5-6 digits.)

## (d) The G₁ formula
The notebook has `G1 = 4*G[R1] + G[T1]` with R1 = ρ' = 0.12313 and T1 = τ₁ = 0.163 (cells.txt). `G[l]` is
F(ϑ_ε/ε)/ε − (1/ε)∫_ε^l f((ϑ(t,ε,ε)−t)/ε)dt/t + (1/ε)∬F((ϑ(t,u,ε)−t−u)/ε)du dt/(tu) − ∭ f(s) dv du dt/(tuv²). With
F = f = 1 at the 1/ε arguments (all ≥ 87 by S97 `check_args`), this is exactly 1/l + R(l). I rederived this by hand,
and the sympy line in `notebook_cancellation_s98.py` confirms it. The same formula is used in
`pascadi2025_assemble.py:17`, and the 2023 analogue reproduced the printed 38.9215. The assembly arithmetic in
`assemble_G1_G0_pascadi_s98.py:22` is correct: 4/ρ' + 1/τ₁ = 38.6209597; radii 4·2.55e-7 + 4.98e-7 = 1.5e-6.
- Minor rigor gap. "F = f = 1" is an approximation, not an identity, and the enclosure does not include its error.
  The S94 tail bound |1−F|, |1−f| ≤ δ = 2.8e-12 (s ≥ 23) times Σ|1/ε-terms| ≈ 3.5e4 is ≤ 1e-7. Repair: widen G₁ by 1e-7
  (or cite F(s)−1, 1−f(s) ≪ e^{−s}) and say so in the `assemble` docstring. The conclusion is unchanged.

## (e) The cancellation claims (`notebook_cancellation_s98.py`)
- The identity claim (l. 6) is correct. The notebook was not run, and l. 7 says so.
- **Unsourced precision goal (l. 4, l. 27).** "Default PrecisionGoal = WP/2" is the NDSolve convention. As far as I
  know, NIntegrate's Automatic PrecisionGoal is WorkingPrecision − 10, i.e. 5 digits at WP = 15. That would make the
  goal 1e-5 relative, not 3e-8. Either way a precision goal is a target, not a bound. Repair: cite the documentation
  or drop the number.
- **"Consistent with" does not discriminate.** The G₁ discrepancy is 6.2e-4, which is 2.8e-8 of the largest term but
  about 1.3e-8 of Σ|terms| ≈ 4.9e4. Any discrepancy below roughly 1e-3 (or below 0.5 at PG = 5) would be equally
  "consistent". The same notebook and settings gave 8.8e-5 for G₁ in 2023, so the 7-times-larger, opposite-sign θ = 0
  discrepancy is not explained. Honest wording: "plausible but unverified (notebook not run); the size of the
  cancellation does not exclude NIntegrate error, and the cause of G₁'s −6.2e-4 is not located".
- **Mislabelled row (l. 21).** It is labelled "G0", but the Pascadi column compares **G₂** (= G₀ + Gbar(ρ), float),
  while the 2023 column is G₀. The "rel" column (l. 25) divides by the largest single term, not by Σ|terms|.
- **Overstatement in notes/proposals-2026-12-14.md:53-54.** "S98 interval-certified G₁ and G₀" is wrong for G₀:
  R0 had no RESULT line when I audited (`runs/s98/certify_pascadi_R0.out` was still running). Also, "located the
  notebook's discrepancies as consistent with numerical cancellation" overstates the case; "located" should read
  "found them not inconsistent with". The cited pilot §14 does not exist yet (the last section is §13).

## Repairs, in order
1. Fix proposals-2026-12-14.md:53-54 (G₀ pending; "located" → "not inconsistent with; cause unverified").
2. Finish R0, as strips if needed, before claiming G₀ or G₂-G₄ (G₂-G₄ also still use the float Gbig).
3. notebook_cancellation_s98.py: source or drop PG = WP/2; relabel l. 21 as G₂; scale "rel" by Σ|terms|.
4. Add the ≤ 1e-7 F = f = 1 reduction error to the G₁ enclosure.
5. Pilot §14: record that w(t₂,t₁,t₃) is provably redundant for t₁ ≤ 1/4, and record the independent spot check above.

## Follow-up (same auditor, after the repairs)
**Verdict: holds.** One wording repair is needed, plus a negligible allowance.
- **certify_Gbig_pascadi.py vs certify_Gbig_2023.py.** The diff has only four changes: the docstring, `TH = arb(0)`,
  `LINES` reduced to {(1+t)/2, 1−3t/2}, `range(3)` → `range(len(LINES))`, and the float references. Nothing else uses
  TH or the number of lines. `kinks()` loops over pairs of the current LINES. `piece()` needs a strict minimum, so
  keeping the coincident lines would have raised "ambiguous piece" (and divided by b1−b2 = 0): the reduction was
  necessary, not optional. The only kink left is t = 1/4, which lies in [µ, ρ] only. G(τ₂) is unchanged from 2023, and
  that is correct: (1+t)/2 is the active line on [0.210, 0.211] at both θ values (the 2023 crossing is at t = 0.2336).
  G(τ₃) changes because [µ, τ₃] crosses 0.2336. The notebook's `Gbar[l]` reduces to −log(l/µ)/ρ' + ∬(F−1), which is
  what this code integrates. All three enclosures (radius ≤ 8e-11) contain the Program 1 floats.
- **R0 and G0.** `R0 ∈ [0.238496 ± 9.1e-7]` (full region, no strips, 2256 s, contains the float). G0 = −log(µ/ρ')/ρ' + R0
  (+1e-7) ∈ [−4.097302359, −4.097301114]. This is the reduction in lichtman2023_Gn.py. It contains −4.0973017362
  (my recomputation from the R0 midpoint), the S97 programs' −4.097301747, and the S97 third code's −4.097301744.
  The 1e-7 allowance is generous: G0's 1/ε terms total ≈ 267 + 1100 ≈ 1.4e3, times δ = 2.8e-12, which is ≤ 4e-9.
- **Assembly.** Re-running it reproduces `assemble_G1_G0_pascadi_s98.out` byte for byte. The regex parsing,
  G_n = G0 + G(c_n) (notebook `G2=G0+Gbar[R]` etc.) and the ±5e-6 (G₂-G₄) and ±5e-5 (G₁) rounding allowances are all
  correct. The gaps are 1.62e-4, 1.52e-4 and 1.65e-4 against radii of about 6e-7, so the exclusions are robust.
  Minor: G(c) has a 1/ε term (log(c/µ)/ε ≤ 135) with no F = 1 allowance; it is ≤ 4e-10 and should be added for form.
- **Wording repair.** G₂, G₃ and G₄ share G₀, and all three miss by the same amount, about +1.6e-4 (Pascadi minus ours). That is one
  discrepancy, located in G₀ (2023: +1.69e-4), seen three times; it is not three independent exclusions. Say
  "Pascadi's printed G₁ and G₀-based G₂-G₄ are excluded (two independent discrepancies: G₁ −6.2e-4, G₀ +1.6e-4)".
