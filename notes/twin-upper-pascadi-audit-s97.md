# Audit (fresh context, adversarial): Pascadi's 3.203 at θ = 0, Session 97 claims 1-4

**Verdict: the claims hold, with small wording repairs.** I found no computational error. Claim 3 needs the
caveat that H₂^Wu and G(µ) *do* depend on θ (both were recomputed, so the result is unaffected). Claim 4 needs a
wording fix: most of the gap between 3.20267 and 3.20254 comes from Lichtman's I-terms, not from Pascadi's G's.
G₁ was **not** spot-checked independently (time). Everything here is float, not interval.

Sources were downloaded into scratchpad/audit/ (not committed): arXiv:2505.00653v2 and arXiv:2309.08522v1, read
with `pdftotext -layout`. My own code is in scratchpad/auditcode/spot.py.

## (i) Hidden θ = 7/32 constants; the exact reductions
- I grepped both programs for 7/32, 25/107, 0.2336, MU0 and X23. Program 1 overrides `P.TH = 0`. Every θ-dependent
  quantity in `lichtman2023_Gn.py` (th_lin, wlin) is a function of TH, and the kinks come from min_segments, so
  none is hard-coded. In Program 2, `level.py` builds everything from TH. `MU0 = (1-TH)/(4-3TH)` gives 1/4 at θ = 0,
  which is the correct kink. X23 is nan at θ = 0, which is correct because pieces 2 and 3 of (6.2) coincide, and
  `twod.py` reads its kinks from these two values.
- Stale comments only: `check_args.py` docstring ("for t ≤ 25/107") and `twod.py` l.6 ("25/107, 2/7"). Cosmetic.
- The H-table is Wu's H for ϑ = 4/7, used as a lower bound because H is increasing in ϑ. At θ = 0, ϑ(t) on
  [µ, ρ] is at least ϑ(0.275) = 0.5875, which is above 4/7, so the table is valid. Lichtman's parameters (7.12)
  satisfy 0.1 ≤ ρ′ ≤ τ₁ < µ ≤ τ₂ < τ₃ ≤ ρ ≤ 0.3 and µ = 0.21 ≤ µ₀ = 1/4. Pascadi's Thm 5.4 needs t₁ ≤ 1/4 for
  ϑ(t₁,t₂,t₃), and the triple integrals use t ≤ µ = 0.21, so that holds.
- I re-ran `pascadi2025_p2/check_args.py` for all three variants. Minimum 1/ε-weighted arguments: 207.12, 92.50,
  87.00, 149.16, 156.25 (|F−1|, |f−1| at 14 are below 1e-16). So the reductions F = f = 1 hold at θ = 0.

## (ii) Papers
- Lichtman (6.2) at θ = α = 0 gives ϑ(t) = min((1+t)/2, 1 − 3t/2), which is exactly Pascadi's (5.7). Lichtman's w
  at θ = 0 is ψ(min((5−3t₃)/8, 1−2t₂), (1+t₁)/2), which is Pascadi's w with δ → 0. Pascadi's (5.8) has
  w(t₁,t₂,t₃), w(t₂,t₁,t₃) where Lichtman has w(t₁,t₃,t₂). So "θ = 0 plus the typo fix" is an accurate description.
- **Claim 2 confirmed.** `diag_G1.out` gives printed = derived = none = 38.8995204, and S93 found the same at
  θ = 7/32.
- **Claim 3 confirmed for the I's.** The I_n of (7.1) are defined through ω and the domains D_n only (Lichtman p. 29).
  Overstatement to avoid: **H₂^Wu (7.9) and G(µ) depend on θ** through ϑ(t). Both programs recomputed them at θ = 0
  (0.0182982857 against 0.0193098 at θ = 7/32; 5.841065801 against 5.90066), so this does not affect the result.
- **Parameters (7.12).** Pascadi does **not** state them explicitly. He says "we very closely follow …" and "we have
  omitted various parameter optimizations". "Unchanged" is an inference. It is supported by G₅-G₈ matching to
  ≤ 8e-7, but the note should say "inferred", not "stated".

## (iii) Independent spot check (own F, f by DDE marching with h = 1e-5; own ϑ(t,u,v) from the PDFs; nested scipy quad, tol 1e-8)
G₀ = −log(µ/ρ′)/ρ′ + R₀, where R₀ = ∫_{ρ′}^{µ}∫_ε^{ρ′}∫_ε^u (1 − f((ϑ−t−u−v)/v)) dv du dt/(t u v²). I checked the
reduction by hand.

| θ | my R₀ | my G₀ | programs | notebook / Pascadi-implied |
|---|---|---|---|---|
| 0 | 0.2384963792 | **−4.097301744** | −4.097301747 | G₂-G₄ imply ≈ −4.09714 |
| 7/32 (control) | 0.2609674445 | −4.074830679 | −4.074830695 | notebook −4.074661793 |

The agreement is about 3e-9 (θ = 0) and 2e-8 (θ = 7/32). The 1.6e-4 to 1.7e-4 shift in Pascadi's G₂-G₄ is
therefore real on our side and matches the 2023 notebook's G₀ offset (+1.69e-4). Inheriting it from the adapted
notebook is the most plausible explanation; it is not proven. **Not done:** an independent G₁ (R(ρ′), R(τ₁)). The
G₁ excess of +6.2e-4 rests on the two programs only, which share a lineage (P2 is a copy of indep2023). It is still
unexplained. Its sign means Pascadi's G₁ implies a *higher* level or a smaller (1−f) region than any reading tried.

## (iv) Arithmetic
I re-ran `python3 pascadi2025_assemble.py`; its output is byte-identical to the committed `.out`. An independent
hand evaluation of C = (ΣG − H₂^Wu + G(µ)ΣI)/(5e^γ) gives:
- 3.2026650 / 3.2026759 with ΣI = certified I₉..I₁₅ plus the true I₁₆..I₂₁ (lower and upper ends);
- 3.2025533 with the notebook I's;
- 3.2025392 with Pascadi's printed G's (ΣG = 27.482727).

All confirmed. Sensitivity: 1e-4 in ΣG moves C by 1.1e-5. Decomposition of 3.20254 → 3.20267: +1.4e-5 from ΣG
(our 27.4828492 against 27.482727) and about +1.1e-4 from the I's (the four-prime terms with ω := 1 below 1, and
I₉..I₁₅). So the I-part, which is inherited from Lichtman's notebook, dominates. The margin to 3.203 at the upper end is
3.203 − 3.2026759 = 3.24e-4, so the note's "≈ 3.2e-4" is correct.

## Errors and overstatements found
1. "parameters (7.12) not changed" is presented as stated by Pascadi. It is inferred.
2. "the I_n do not depend on θ" is correct, but a reader may extend it to H₂^Wu and G(µ), which do depend on θ.
   Say so explicitly.
3. "3.20254 is not what the method gives": true, but attribute the gap mainly (about 90%) to Lichtman's I₁₆..I₂₁
   and I₉..I₁₅ inputs, not to Pascadi's G's.
4. The G₁ discrepancy is unverified by any code outside the program lineage.
5. Stale comments in `check_args.py` and `twod.py` (harmless).

## Suggested wording
"Recomputing Pascadi's θ = 0 version of Lichtman's §7 (parameters (7.12), which Pascadi appears to keep) with two
float programs gives ΣG₁..G₈ = 27.48285 (Pascadi's table: 27.48273). G₀ was confirmed by an independent third code
to 3e-9. With the corrected I-terms, (7.13) gives C ≈ 3.20267 (float G's; I-terms certified), so Corollary 1.4's
3.203 holds by its method (margin 3.2e-4). The printed 3.20254 is about 1.3e-4 too low, mostly because of Lichtman's
notebook I-terms. A G₁ difference of +6.2e-4 against his table remains unexplained."
