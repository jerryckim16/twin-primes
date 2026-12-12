# Fresh-context audit of the S101 re-tune of Lichtman's twin upper-bound parameters

**Audited claim (Heuristic / float).** Re-tuning the parameters of Prop. 7.1 / (7.10) of arXiv:2309.08522v1 at
Pascadi's θ = 0 (arXiv:2505.00653v2, Cor. 1.4) lowers the float value of C:
- at θ = 0, from 3.20267 at the printed parameters to 3.19438 at (ρ, τ₃, τ₂, µ, τ₁, ρ′) = (0.274, 0.2579, 0.203,
  0.203, 0.174, 0.12313);
- at θ = 7/32, from 3.22905 to ≤ 3.22636.

**Inputs read.**
- The write-up notes/twin-upper-retune-s101.md.
- The drivers code/explore/twin_upper_retune.py and twin_upper_retune_p1.py.
- The reused engines:
  - pascadi2025_p2/{run2d, run3d, assemble, level, tri, twod, sieve2}.py;
  - lichtman_In.py and lichtman_delta.py.
- The run files runs/s101/*.jsonl and p1_optB.json.
- The sources, as text:
  - 2309.08522v1 §6.1–7.2 (pp. 24–32);
  - 2109.02851v2 §6 (Lemma 6.2, the proof of Prop. 6.3, Lemma 6.4 and the paragraph after it);
  - Wu 0705.1652, Lemma 4.2 and its proof (pp. 17–22);
  - Pascadi 2505.00653v2, Thm. 5.4 and the proof of Cor. 1.4 (p. 32).

**Spot checks run here** (single core, scripts in the session scratchpad audit/ folder):
- the driver at the new point with m = 7 and m = 10;
- continuity probes at τ₃ = 0.2499 / 0.2501 and at τ₂ = 0.2031;
- G₆ in closed form;
- plain Monte Carlo of I₁₀, I₁₃ and I₁₄;
- the Wu term split at t = 1/4;
- a Monte Carlo measure of the region where the "b well-factorable" condition fails.

## Verdict: **holds with repairs** (as a float, heuristic statement)

Three things hold up:
- The number 3.19438 is reproduced by the code.
- It is numerically robust.
- No parameter value is stale anywhere in the pipeline.

Every hypothesis that Prop. 7.1 and its proof chain state is satisfied at the new point. Two repairs are needed:
- One hypothesis is implicit and not asserted by the driver: b = p₁p₂ must be well-factorable in G₆. It holds now,
  but with a margin of only 0.007, and the search direction pushes against it (F7).
- One gap is inherited from the source and affects the printed point as well. It concerns well-factorability in the
  µ-corner for µ > 1/5 (F8). It is about ten times smaller at the new point, so it does not threaten the
  *comparative* claim. It does bear on every θ = 0 and θ = 7/32 constant computed from (7.10), Pascadi's 3.203
  included.

## Findings

1. **(holds) Parameter propagation (attack 1).**
   - Every printed value hard-coded in the reused engines sits in a module header:
     - `rho, t3, mu, rhop, t2, t1, eps = 0.275, …` in run2d.py, run3d.py, assemble.py and check_args.py;
     - the 2021 values in lichtman_In.py and lichtman_delta.py.
   - The driver overwrites the run2d and assemble globals with `setattr` on every call (all seven names). Both
     modules read them only at call time, through closures such as `K(eps)` inside `parts`.
   - The 3-d domains are rebuilt in the driver. `run3d.DOMAINS` is never used.
   - The I₉..I₁₅ domains come from the driver's own `LI_D3`, passed explicitly to `LI.I3`. The `LI.rho…`
     assignments are inert.
   - `LD.D` is replaced before `LD.delta` is called.
   - `level.py`, `twod.py` and `tri.py` contain no parameters, only θ, the kinks MU0 = 1/4 (θ = 0) and X23 = nan,
     and the s-planes. `PAPER` in assemble.py is used for printing only.
   - Grep finds no other occurrence of 0.275, 0.211, 0.210, 0.163, 0.12313, 0.24589 or 1/5 in an executed path.
   - I checked `LI_D3` and the δ boxes line by line against D₉..D₁₉ of (7.1) in the 2023 paper and (6.1) in the
     2021 paper. They match.
2. **(holds) Independent numerics at the new point.**
   - G₆ in closed form (F = 2e^γ/s on its range, s ≤ 2.24) gives 1.2502503680593. The driver gives 1.2502503681.
     At the printed point the two agree to 1e-15 (0.62868788).
   - Monte Carlo with 4·10⁶ points, against the driver:

     | integral | Monte Carlo | driver |
     |---|---|---|
     | I₁₄ | 0.041608 ± 2.1e-5 | 0.0416116 |
     | I₁₃ | 0.0462666 ± 4.4e-6 | 0.0462667 |
     | I₁₀ | 0.009808 ± 5.0e-6 | 0.0098152 |

   - Quadrature order: C(m = 7) − C(m = 10) = 1.6e-13.
   - The Program 1 cross-check (3.1943769 ± 2e-6) uses different engines for the G's and for I₉..I₁₅. The δ's agree
     with the driver's quad values within about 1σ of the Monte Carlo error. The `quad` roundoff warnings in
     lichtman_delta are therefore harmless.
3. **(holds) No artefact at the coincident or crossing boundaries (attack 4).**
   - **µ = τ₂.** Every ∫_µ^{τ₂} term (Ḡ(τ₂), M₅, M₈) has zero width. `integrate2` returns exactly 0 there, which is
     the correct value (see F5). Moving τ₂ from 0.203 to 0.2031 changes C by +3.7e-7, so there is no jump.
   - **τ₃ crossing the kink 1/4 of ϑ (new at this point).** Ḡ(τ₃) and G₆ now cross t = 1/4. `integrate2` puts
     MU0 = 1/4 into its t-breaks.
     - Probes: C(τ₃ = 0.2499) = 3.1964877 and C(0.2501) = 3.1963904, a slope of −0.49 in line with the gradient.
     - δ₁₆ switches on continuously, from 0 to 1.1e-10.
   - **Ordering and empty domains.** ρ′ < τ₁ < µ holds with margins 0.051 and 0.029, so no Tri or twod domain has
     negative width. The silent `if hi <= lo: continue` in `integrate2` and `inner` never fires on a domain that
     should be non-empty.
4. **(plausible) Where the gain comes from (attack 3).** All figures are new point minus printed point, at θ = 0.
   - **Contributions to ΔC = −0.008291:**
     - G(µ)·ΣI: −0.013177;
     - ΣG: +0.005025;
     - the Wu term: −0.000139.
   - **ΣI falls by 0.01944:**
     - I₁₀: −0.01497 (τ₁ < t < u < τ₂ shrinks from both sides);
     - I₁₃: −0.01042;
     - I₁₅: −0.00653;
     - I₉: −0.00363;
     - I₁₂: −0.00356;
     - partly offset by I₁₄: +0.01517 and I₁₁: +0.00410;
     - the four-prime terms move by +3.9e-4 in total (δ₁₆ is new because 4τ₃ > 1; δ₁₇ grows 38×).
   - **G(µ)** falls by 0.0236, because µ is lower.
   - **The G's:**
     - G₆ nearly doubles (+0.62). This matches its log-area ratio [log(τ₃/τ₂)·log(τ₁/ρ′)]: 0.0827 / 0.0429 = 1.93.
     - Other moves: G₄ −0.318, G₅ −0.306, G₁ −0.263, G₈ −0.223, G₃ +0.277, G₇ +0.239.
   - In short, the search trades a larger Γ₆ for smaller switched sets. That is coherent and does not look like
     numerical noise.
5. **(slip, in the source; handled correctly) G(c) at c = µ.** The 2023 paper defines G(c) by (7.5) for c ≤ µ and
   by (7.6) for c > µ.
   - Read literally at τ₂ = µ, G₃ = G₀ + G(τ₂) would use (7.5), which gives about 5.8. That is wrong for
     Γ₃ = −Σ_{ρ′≤p<τ₂} S(A_p, x^{ρ′}), whose split at µ leaves only G₀.
   - The intended object is Ḡ(c), given by (7.6), with Ḡ(µ) = 0. This is what `assemble.py` uses.
   - Prop. 7.1 explicitly allows µ = τ₂. Wu/Lichtman Lemma 6.2 needs τ₂ > τ₁ strictly, but not µ < τ₂.
6. **(holds) The stated hypotheses at the new point (attack 2).**
   - **Wu, Lemma 4.2.** The proof (pp. 17–22) is Buchstab identities plus dropping terms by positivity. It uses only
     1 ≤ s ≤ κ₃ < κ₂ < κ₁ ≤ s′ ≤ 10.
   - **Lichtman 2021, Lemma 6.2.** Its conditions 3/10 ≥ ρ ≥ τ₃ > τ₂ > τ₁ ≥ ρ′ ≥ 1/20 hold.
   - **The (6.15) range c ∈ [1/5, 2/7]** becomes [µ, 2/7] in 2023. It needs ρ ≤ 2/7, which is the same condition as
     p² < D for p = x^ρ (2ρ < ϑ(ρ)).
     - At θ = 0 and at θ = 7/32 this is exactly equivalent to the driver's assertion ϑ(ρ) ≥ 4/7. At θ = 7/32,
       ϑ(t) = 4/7 also falls exactly at t = 2/7.
     - So the assertion enforces it: 0.274 < 0.2857.
   - **Pascadi Thm. 5.4** requires t₁ ≤ 1/4 for ϑ(t₁, t₂, t₃). Here µ = 0.203.
   - **m = 1 forcing** for D₁₆..D₁₉ (1 − Σ of the lower bounds < lower bound of v):

     | set | 1 − Σ lower bounds | bound on v |
     |---|---|---|
     | D₁₆ | 0.188 | < 0.203 |
     | D₁₇ | 0.133 | < 0.203 |
     | D₁₈ | 0.078 | < 0.258 |
     | D₁₉ | 0.052 | < 0.258 |

     The driver's `sorted(lows)[2]` equals the true lower bound of v for all four boxes.
   - **Other sets.**
     - I₂₀ and I₂₁ are empty: τ₂ + 4τ₃ = 1.235 > 1.
     - The three-prime sums are at most 0.735 < 1, so the m = 1 products are o(x/log x).
     - Every element m of the three-prime switched sets has at most 7 prime factors (ρ′ > 0.1).
   - **τ₃ > 1/4.** No step of Prop. 6.3 / 7.1 needs τ₃ ≤ µ_α. τ₃ enters only:
     - through Ḡ(τ₃) and G₆, with single-variable level ϑ(t), which Prop. 6.6 / Thm. 5.4 gives for any t₁;
     - through the switched sets, which are parameter-generic.

     Γ₁₆ is now non-empty near Σ = 1 and is counted exactly by δ₁₆.
   - **The Wu term.** s ∈ [2, 3] is enforced by H = 0 outside that interval. ϑ(t) ≥ 4/7 holds on all of [µ, ρ],
     with its minimum at the end points (0.6015 and 0.589). The pair (p, q) is well-factorable, since s ≥ 1.56 > 1.
7. **(gap, specific to the re-tune; satisfied but not asserted) Well-factorability of b = p₁p₂ in G₆.**
   - **Requirement.** Prop. 6.6 / Thm. 5.4 apply to b = p₁⋯p_r only when (D₁, …) ∈ D_r^well(x^ϑ). For G₆
     (p₂ = x^t ∈ [τ₂, τ₃], p₁ = x^u ∈ [ρ′, τ₁], sifting at x^{ρ′}, level ϑ(t)) this means t + 2u < ϑ(t). The
     condition binds at (τ₃, τ₁).
   - **Margins:**

     | point | τ₃ + 2τ₁ | ϑ(τ₃) | margin |
     |---|---|---|---|
     | θ = 0, new | 0.6059 | 0.6132 | 0.0073 |
     | θ = 0, printed | 0.572 | 0.623 | 0.051 |
     | θ = 7/32, re-tuned | 0.5939 | 0.5992 | 0.0053 |

   - **Effect on the search.** At θ = 0 the condition caps τ₁ at about 0.1776 for τ₃ = 0.2579. The gradient
     (∂C/∂τ₁ < 0) pushes toward this cap.
   - **Repair.** Add `assert t3 + 2*t1 < vt1(t3)` (and the analogous `2t < vt1(t)`) to `check()` before any further
     search.
   - **Elsewhere at the new point:**
     - Ḡ(c) and H₂ satisfy t + 2u ≤ 0.520 < 0.589.
     - G₈ satisfies at most 0.551 < 0.58.
     - The terms G(ρ′), G(τ₁), G₀ and G₇ have at most 0.52 against a level of at least 0.56.
8. **(gap, inherited from 2309.08522 and 2505.00653; present at both points) Well-factorability in the µ-corner.**
   - **2021.** The proof of Prop. 6.3 sieves A_{p₁p₂} and A_{p₁p₂p₃} with p_i < x^{1/5} at level about 3/5. This
     keeps p₁p₂² < x^{3/5}, essentially. The 2023 paper puts µ in place of 1/5.
   - **2023, for µ > 1/5.** When t, u ∈ [1/5, µ], p₁p₂² = x^{t+2u} exceeds the level ϑ(t, u, ε) ≈ (1 + t)/2
     (condition 3t > (1 + t)/2, i.e. t > 1/5). So b is not in D^well, and Prop. 6.6 as stated does not cover these
     terms.
   - **Where this enters.** The 2-d F/ε term and the 3-d f-term of G(µ) (domain TC; this is the G(µ) that also
     multiplies ΣI) and of G₅ (domain T5).
   - **Size by Monte Carlo.** The part of the domain where f > 0 and b is not well-factorable is 0.19% of the TC box
     at µ = 0.21, against 0.029% at µ = 0.203. The (t, u) corner is [0.2, 0.21]² against [0.2, 0.203]².
   - **Repair cost.** I did not determine the cost of a correct fallback for S(A_{p₁p₂}, p₂) on this corner. A
     crude size estimate is O(10⁻³) in C at the printed point and about ten times less at the new point.
   - **Consequence.** This does not weaken the re-tune, which is if anything favoured. But it is an unverified step
     behind the printed constants 3.22899 / 3.20254 themselves. It should go to the ledger as a source-level
     question, possibly with a check of how 2021 Prop. 5.4 is applied.
9. **(gap, inherited; does not affect the comparison) Range of the Wu term.**
   - **2021.** The 2021 paper (p. 34) applies the Wu substitution only for t ≥ 1/4, because Lemma 6.4 for the
     switched sets was available only up to level 7/12.
   - **2023.** (7.9) integrates over [µ, ρ] at levels ϑ(t) between 0.589 and 0.6015 (θ = 0), all above 7/12. So it
     implicitly needs the switched sets to be equidistributed at level ϑ(t). The 2023 paper's "just as in [25]" does
     not show this.
   - **Measured split of H₂:**

     | point | t ∈ [µ, 1/4] | t ∈ [1/4, ρ] |
     |---|---|---|
     | printed | 0.010275 | 0.008023 |
     | new | 0.011848 | 0.007687 |

   - **Worst case.** Dropping H₂ entirely raises C by 0.00205 (printed) and 0.00219 (new). The gain changes by only
     1.4e-4.
10. **(gap) The θ = 7/32 figure is weaker evidence.** "≤ 3.22636" is a single evaluated point from an early-stopped
    search (search2023.jsonl has 2 records). It was computed by the indep2023 Program 2 engine only. Program 1 and
    the Monte Carlo cross-check were run only at θ = 0. As a float upper bound for that one point it is fine. It
    needs the same independent re-evaluation before it is quoted.
11. **(slip, in the write-up) Where the µ ≤ µ_α condition is stated.** The write-up says Prop. 7.1 is "stated
    for … with µ ≤ µ_α". The statement of Prop. 7.1 on p. 31 does not contain µ ≤ µ_α. That condition sits in the
    preamble of §7.1 ("Given µ ≤ µ_α…") and in Pascadi's t₁ ≤ 1/4. This is harmless, since the driver asserts it.
12. **(overstatement risk) Certification claim not checked.** The write-up's remark that the certifiers are
    "parameter-generic" was not verified here. Certifiers written around the printed point may contain the same
    kind of header constants found in F1, or may not handle the kink at τ₃ > 1/4 (F3). Check this before trusting a
    certificate at the new point.

## First unresolved implication

The only open implication specific to the re-tune is that the float value 3.19438 is not yet certified. It needs
interval certification, run after F7's assertion has been added and with a check that the certifiers have no stale
parameter constants (F12).

Every hypothesis that the sources state is satisfied at the new point. One step is unproved at both points: Prop. 6.6
is used for p₁p₂ that are not well-factorable when µ > 1/5 (F8). It is the first place the framework might fail for
any µ > 1/5. It is not a reason to prefer the printed parameters over the re-tuned ones.
