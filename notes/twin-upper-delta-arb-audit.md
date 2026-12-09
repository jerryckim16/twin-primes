# Audit: code/twinupper/lichtman_delta_arb.py (interval enclosure of the m = 1 terms δ₁₆..δ₁₉)

Fresh-context adversarial audit, 2026-12-09. Nothing was edited except this file.

**Verdict: holds (one latent rigour hole, which this run never reaches; a one-line repair is recommended).**

## What was checked
- **Paper.** arXiv:2109.02851v2 was fetched (36 pp.) and read with pdftotext.
  - The domains D₁₆..D₁₉ in §6.2 and the Γ₁₆..Γ₁₉ prime ranges in Lemma 6.2 match the dictionary `D` exactly.
  - D₁₆ is τ₂<t<u<v<w<τ₃. D₁₇ is τ₂<t<u<v<τ₃<w<ρ. D₁₈ is τ₂<t<u<τ₃<v<w<ρ. D₁₉ is τ₁<t<τ₂, τ₃<u<v<w<ρ.
  - The parameters in (6.21) match the code: ρ = 0.27195, τ₁ = 0.16288, τ₂ = 0.20867, τ₃ = 0.24589.
  - The orderings are imposed as follows. t<u uses the diagonal indicator (n = 16, 17, 18). u≤v uses `lo ∋ u`, which binds for n = 16, 17, 19 and is harmless for n = 18. v≤w uses the cap S/2 (n = 16, 18, 19). For n = 17, v<w holds automatically.
  - The paper's differences are not substantive. It uses strict inequalities in D_n and ≤/< in Γ_n, and the boundary has measure zero. In the extracted text the Γ₁₉ range reads "x^τ₁ ⩽ p₁ x^τ₂" with the "<" missing (a typesetting artefact); D₁₉ is unambiguous.
- **Model.** Since t+u+2v+w > 1 on every D_n (minimum 1.043), the cofactor must be m = 1. The density of p₁p₂p₃p₄ ≤ x then sits on the simplex t+u+v+w = 1, so δ_n = ∫dt du dv/(tuvw) with w = 1−t−u−v is the right quantity.
- **Closed form.** ∫dv/(v(S−v)) = [log(v/(S−v))]/S is correct. lo = max(v_low, u, S−w_high) and hi = min(v_high, S−w_low, S/2 when v≤w is needed) give exactly the v-section.
- **Interval helpers.** `imax2`/`imin2` take the max/min of the lower ends and of the upper ends separately, which is correct. `arb.lower()` returns exact points (radius 0, checked), so `_mx` never raises.
  - L is increasing on (0,S). So `pos(L(hi)−L(lo))/(S t u)` encloses the integrand, and the empty case `hi.upper() ≤ lo.lower()` → 0 is sound.
  - The decimal parameters enter as balls containing the exact decimals, which is sound.
- **Covering and bookkeeping.**
  - Each popped box is replaced by its 4 children. The final sum runs over the heap, so every leaf is summed exactly once.
  - Midpoints computed in arb may become balls. This is still sound: siblings share the same ball, the exact midpoint lies in it, and the widths `(tb−ta)` are ball arithmetic.
  - `float` is used only for the heap key, the stopping test and printing. The final sum and the two printed comparisons are pure arb.
  - The `u ≤ t ⇒ 0` and `u ≥ t ⇒ 1` tests are certain-only arb comparisons, so they are safe.
- **Strip correction.** The boxes cover the outward rectangle [lower(tl), upper(th)] × [lower(ul), upper(uh)], so the sum is a valid upper bound. The lower bound subtracts sup g × strip area. Here sup g comes from the first-box enclosure over the outward rectangle, and the strip area uses widths 2·rad, which is correct.
- **Runs.**
  - `1e-6 400000`: 8 s; δ₁₈ ∈ [4.6147e-4, 4.7628e-4].
  - The stored full output (3·10⁶ boxes) gives δ₁₈ ∈ [4.65886e-4, 4.71828e-4] and Σ ∈ [5.7861e-4, 5.8729e-4]. δ₁₆ = 0 exactly: the v-range is empty on the whole box, since S − w_high ≥ 1−3τ₃ > τ₃.
- **Independent check of δ₁₈** (scratchpad script, not committed). Two other methods both fall inside the enclosure:
  - Reordered quadrature with (v,w) outer and the t-integral in closed form, u = 1−t−v−w: 4.68851e-4.
  - Monte Carlo over (t,u,v) with 4·10⁷ points: 4.6951e-4 ± 3.2e-7.
  - The float values for δ₁₇ = 6.3566e-6 and δ₁₉ = 1.0773e-4 also lie inside their enclosures.

## Issues
1. **gap (latent; no effect on the result).** `pos()` maps a non-finite ball to 0: `pos(arb('nan'))` returns `0`, and log of a ball reaching ≤ 0 gives nan. A box whose log argument straddled 0 would therefore be dropped silently, which breaks the upper bound.
   - Instrumented, the 400k run had 0 non-finite inputs in 789 790 calls.
   - It also cannot happen analytically. The argument v/(S−v) ≥ min(τ₁, τ₂) > 0. On every box S ≥ 0.508, while hi ≤ τ₃ (n = 17) or hi ≤ S_up/2 ≤ 0.292 (n = 16, 18, 19), so S−hi > 0.
   - Repair: `assert x.is_finite()` in `pos` (and on `first`).
2. **slip.** The default run stops at the 3·10⁶-box cap, not at the tolerance (boxes = 3000001), so the "tol 2e-8" in the docstring is not what the output certifies. The enclosures are still valid, but they are wide: δ₁₈ ±0.6 %, δ₁₉ ±1.2 %, δ₁₇ ±0.6 %. They are amply sufficient for the two stated comparisons: δ₁₈ > 2.69e-4, and Σ < 8.794e-4.
3. **style.** The docstring says Γ₁₆..Γ₁₉ in one place and Γ₁₆..Γ₂₁ in the title. Γ₂₀ and Γ₂₁ are only handled by the exact emptiness check, which is correct: τ₂+4τ₃ = 1.19223 > 1 and 6τ₃ > 1.
4. **style.** The comment "exact endpoints, comparable" depends on an undocumented property: python-flint's `arb.lower()` returns a radius-0 ball. This was verified, but a sentence in the code would help.

## Addendum (main session, Session 92)
- Repairs applied: `pos()` and the first box now assert finiteness (issue 1); docstring and the endpoint comment fixed
  (issues 3, 4). Issue 2 (box cap reached before tolerance) is accepted: the enclosures are valid and suffice for both
  printed claims. Re-run after the repairs: identical output.
- 2023 extension `lichtman_delta_arb_2023.py` (same engine, parameters (7.12) of arXiv:2309.08522v1, regions (7.1)
  read in the source): not separately audited; its enclosures contain the S91 audit's independent float values.
