# Exploration (Session 101, 12 Dec 2026): re-tuning the parameters of Lichtman's twin upper-bound method

**Label: Heuristic / exploratory (float64 only, NOT a certificate).** This is about the *upper* bound
π₂(x) ≤ (C + o(1))Π₂(x), which the parity barrier does not block. It says nothing about the existence of twin primes.
The twin prime conjecture is open. Nothing here is a result until it passes interval certification, an independent
check of the framework's hypotheses at the new parameters, and outside expert review.

## Question
Lichtman (arXiv:2309.08522v1, §7.2) chose parameters (7.12) for the 2023 preprint (θ = 7/32), and Pascadi
(arXiv:2505.00653v2, Cor. 1.4) reused them at θ = 0. Both authors say they did not fully optimise (scoping note). Are the
parameters locally optimal for C in Prop. 7.1?

## What the framework allows (Literature, read in the sources this run)
- Prop. 7.1 of 2309.08522v1 (p. 31) is stated for all 0 < ε ≤ 0.1 ≤ ρ′ ≤ τ₁ < µ ≤ τ₂ < τ₃ ≤ ρ ≤ 0.3 with µ ≤ µ_α
  (µ₀ = 25/107 at θ = 7/32, = 1/4 at θ = 0).
- Its proof refers to Lichtman 2021 (arXiv:2109.02851v2), Lemma 6.2. That lemma is Wu's Lemma 4.2 (arXiv:0705.1652 =
  Acta Arith. 114 (2004), p. 17). Wu's hypotheses are only the ordering 1 ≤ s ≤ κ₃ < κ₂ < κ₁ ≤ s′ ≤ 10. So no hidden
  parameter constraint comes from the weighted inequality.
- The Wu savings table H_{4/7}(s) is a function of s and the level only (2021 Lemma 6.4). It does not depend on our
  parameters. We assert level ≥ 4/7 at t = ρ.
- **Not checked:** whether any other step of Prop. 7.1's proof needs more than the stated range. Examples are the
  2021 proof's use of c ∈ [1/5, 2/7] in (6.15), τ₃ > 1/4, and µ = τ₂.

## Method
- `code/explore/twin_upper_retune.py` evaluates C(ρ, ρ′, τ₁, τ₂, τ₃, µ) with the audited Program 2 engines
  (code/twinupper/pascadi2025_p2 at θ = 0; code/twinupper/indep2023 at θ = 7/32).
  - The 'derived' w-term is used. It is redundant on these domains, since all t ≤ µ ≤ 1/4 (S98 audit).
  - I₉..I₁₅ come from lichtman_In.I3.
  - I₁₆..I₁₉ are the true m = 1 counts δ_n (pilot §3), and I₂₀ = I₂₁ = 0.
  - Asserted at every point: the m = 1 forcing condition, 3-prime sums < 1, and emptiness for I₂₀ and I₂₁.
- Pattern search (step 0.004 → 0.001; 4 processes): outputs in runs/s101/*.jsonl.
- Base-point checks: the driver reproduces the certified constants. At θ = 0 it gives 3.2026705 ∈ [3.2026645, 3.2026765].
  At θ = 7/32 it gives 3.2290547 ∈ [3.2290484, 3.2290611].
- Independent re-evaluation at the θ = 0 optimum (`code/explore/twin_upper_retune_p1.py`) uses different engines
  throughout:
  - the G's from Program 1 (lichtman2023_Gn via pascadi2025_Gn);
  - I₉..I₁₅ from the S91 helper's indep_In;
  - δ_n by plain Monte Carlo (4·10⁶ points).
  It gives **3.1943769** (MC s.e. 2e-6), against **3.1943799** from Program 2. They agree to 3e-6.

## Results (float)
| setting | printed parameters: C by the method | re-tuned C | re-tuned parameters (ρ, τ₃, τ₂, µ, τ₁, ρ′) |
|---|---|---|---|
| Pascadi θ = 0 (stated 3.203) | 3.20267 (certified S99) | **3.19438** (two engines) | 0.274, 0.2579, 0.203, 0.203, 0.174, 0.12313 |
| Lichtman 2023 θ = 7/32 (stated 3.2290) | 3.22905 (certified S96) | **3.22636** (search stopped early; two engines: 3.2263619 / 3.2263614) | 0.270, 0.2539, 0.203, 0.199, 0.170, 0.12313 |
| Lichtman 2021, refereed, (6.22) without Wu | 3.30029 | 3.29979 (search to step 0.001) | 0.26995, 0.24189, 0.20667, 1/5 (fixed), 0.16288, 0.12513 |

- ρ′ was held at 0.12313 in both preprint searches. In the θ = 0 finite-difference gradient, raising ρ′ also helps
  (single moves: ρ′ = 0.133 gives −3.3e-3). So the θ = 0 optimum is not reached either.
- Gradient at Pascadi's printed point (h = 5e-4): ∂C/∂τ₃ ≈ −0.60, ∂C/∂τ₁ ≈ −0.59, ∂C/∂ρ′ ≈ −0.64, ∂C/∂µ ≈ +0.12,
  ∂C/∂ρ ≈ 0, ∂C/∂τ₂ ≈ 0, ∂C/∂ε = 0.
- **Interpretation (heuristic).** The 2021 parameters (6.21) look close to optimal for the 2021 level function:
  - the 2021 search from a shifted start ran back toward them;
  - from (6.21) itself, the first step gained only 2.6e-4.

  The 2023 parameters are the 2021 ones with τ₁, τ₂, ρ and µ moved slightly. But the 2023 and θ = 0 level functions are
  much stronger, so their optimum lies elsewhere. That would explain why reusing the parameters leaves 2.7e-3
  (θ = 7/32) and 8.3e-3 (θ = 0) on the table.

## Lichtman 2021 (refereed), Prop. 6.3 (6.22) without the Wu term
`code/explore/twin_upper_retune2021.py` (helper's Program 2 for 2021; µ = 1/5 fixed; 0.1 ≤ ρ′ ≤ τ₁ < 0.2 ≤ τ₂ < τ₃ ≤
ρ ≤ 2/7). The base point reproduces 3.3002944 (S91 value with the true δ's).
- Search from (6.21), step 0.002 → 0.001 (runs/s101/search2021.jsonl): 3.30029 → 3.29979, a gain of 5e-4.
- A search from a shifted start ran back toward (6.21) (search2021_from_shifted.jsonl).
- So the refereed parameters are near-optimal for the refereed level function. Re-tuning without the Wu term does not
  reach the refereed 3.29956, so nothing here bears on the refereed theorem.

## Certificate at a nearby point (Session 101; Computed, interval)
- **Point.** (ρ, τ₃, τ₂, µ, τ₁, ρ′, ε) = (0.274, 0.2579, 0.204, 0.203, 0.174, 0.12313, 0.002).
  - τ₂ is moved from 0.203 to 0.204 to avoid zero-width domains.
  - Float value 3.1943969 (runs/s101/point_cert.json).
- **Code.** Text-substituted copies of the audited S94-S99 certifiers (code/twinupper/*_s101.py; only the parameter
  header changed), outputs in runs/s101/cert/. The interval assembly is code/twinupper/assemble_retune_s101.py.
- **Result.** At θ = 0, with every input an arb interval, the method gives **C ∈ [3.19438813, 3.19440575]**:
  - below Pascadi's stated 3.203, by at least 8.5e-3;
  - below the printed-parameter certificate [3.2026645, 3.2026765] (S99).
- **Pieces.**
  - R(µ) is split into t-strips (quarters 0-2 at budget 1e-4; sixteenths 12-15 at budget 1e-3). The pieces sum to
    0.89138, matching the float 0.89137.
  - Every G_n interval contains the Program 2 float value. G₆ agrees to double precision.
  - Σ I₉..I₂₁ ∈ [0.1610996, 0.1611248]. δ₁₆ is now non-zero (4τ₃ > 1): [5.55, 5.68]·10⁻⁵.
- **Computation audit:** notes/twin-upper-retune-s101-cert-audit.md.
- **What the certificate does NOT cover.**
  - It does not verify the analytic inputs: Pascadi Thm 5.4, Lichtman Prop. 6.6 / 7.1, and Wu's H-table.
  - It does not settle F8 of the first audit: Prop. 6.6 is applied to non-well-factorable p₁p₂ in the µ-corner when
    µ > 1/5. This affects the printed constants as well.
  - It is not a new method: it re-optimises other authors' parameters.

## What this is and is not
- If it survives the checks, this would be a **parameter optimisation of other people's method under their (unrefereed,
  claimed) analytic inputs**. It is not a new method. Lowering Pascadi's claimed 3.203 to about 3.195 would sit below
  every published value, so per the honesty rules it is **presumed wrong until fully checked** and flagged.
- Checks still missing:
  1. ~~interval certification~~ done for θ = 0 (§Certificate). θ = 7/32 is still float only (two engines agree to 6e-7, runs/s101/p1_opt2023.json);
  2. a line-by-line check that Prop. 7.1's proof holds at τ₃ > 1/4, µ = τ₂ and the new τ₁ (the first unresolved
     implication);
  3. a fresh-context audit of the driver;
  4. outside expert review.
- Classification: **promising** (exploration). It goes to the ideas ledger and flag (a)/(b) for Jerry.
