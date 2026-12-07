# Card M follow-up: twin Chen re-tune of the quadratic weight, run 1 of 2 (2026-12-07, helper agent)

This is about Chen's theorem (p + 2 = P₂), not about twin primes. **The twin prime conjecture remains OPEN.** Labels:
Literature (opened; page) / Literature (secondhand) / Claimed (preprint) / Computed (script reproduces) / Proved
here / Heuristic / Open. Script: `code/parity/chen_twin_retune.py`, output `code/parity/chen_twin_retune.out`
(34 PASS, 0 FAIL, 115 s wall, deterministic, under 1 GB). Parent card: [2026-12-04-chen-quadratic-weight.md](2026-12-04-chen-quadratic-weight.md).

**Classification: inconclusive (partial, run 1 of 2).** No new twin constant was certified. Run 1 did three things.
(1) It built and validated our own engine: the sieve functions F and f, Lichtman's twin caps, and 3-dimensional
Buchstab pieces. (2) As a control, it reproduced R. Li's printed twin components (Claimed), including the largest
ones, S₁′, S₂′ and G₂, to ≤ 1e-4. (3) It found two facts that change the task. (a) The "θ-free" and θ = 7/32 twin levels
are preprint inputs, not refereed ones. (b) Re-tuning d₀ alone is not well defined, because both twin breakpoints
exceed WZS's σ. The success criterion was not met and neither was the no-go: the optimum was never computed.

## Criteria (copied from the task, fixed before work)
- Success: a lower bound > 1.104 Π(x), Π = 2C₂x/(log x)², certified by two independent programs, using only standard
  (refereed) level-of-distribution inputs, named exactly. A value above 1.2759 would first be presumed an error.
- No-go: the optimum stays ≤ 1.104 Π(x), or the gain needs a Goldbach-specific input.

## Read (curl + pdftotext; pages are PDF pages)
- [Li] R. Li, arXiv:2405.05727v4: p. 1–2 (history, Thm 1.3: π₁,₂ ≥ 1.2759 C₂x/log²x with Li's C₂ = 2∏, so Π-units);
  p. 3–5 (Lemmas 2.1–2.4: twin levels ϑ₀ = Lichtman's functions with θ₀ = 0, attributed to Pascadi [18]; maximum
  level 2497/4000); p. 6 (Lemma 3.2, the twin weight); p. 13–16 (§5, (35)–(53)); p. 17 (refs: [18] = Pascadi
  arXiv:2505.00653v1).
- [Lich] J. D. Lichtman, arXiv:2309.08522v1: p. 1–3 (Thm 1.7, (1.5)–(1.7)); p. 24–26 ((6.1)–(6.6), Prop. 6.1, 6.5).
- [WZS] arXiv:2612.04863v1: p. 3–6 (§3.1–3.2, caps (3.6)–(3.8)). The weight (p. 18) was taken from the parent card,
  not re-read.
- arXiv abstract pages (metadata only): 2309.08522 has no journal-ref. 2505.00653 (Pascadi, "On the exponents of
  distribution of primes and smooth numbers", v2 29 Jun 2025) has no journal-ref. 2404.04239 (Pascadi, large sieve for
  exceptional Maass forms) has journal-ref Forum Math. Pi 14 (2026) e8. 2109.02851 (Lichtman, modified linear sieve) has
  no journal-ref on arXiv; [Li] p. 17 cites it as Algebra & Number Theory 19 (2025).
- Not opened: Bombieri–Friedlander–Iwaniec 1986, Cai 2008 (both papers), Wu 2004 beyond the parent card's pages, and
  the Zenodo/GitHub supplements (not downloaded, per instructions).

## Finding 1: the inputs (this decides what "standard inputs" can mean)
- Literature: [Li]'s twin 1.2759 uses ϑ₀(t) = min((1+t)/2, 1 − 3t/2) and the 3-variable ϑ₀(t₁,t₂,t₃). These are
  [Lich] (6.2)/(6.4) at α = 0, θ = 0 ([Li] p. 3–4), and [Li] attributes them to Pascadi arXiv:2505.00653 ([Li] p. 2,
  p. 17). By its abstract, 2505.00653 removes the dependence on Selberg's conjecture ("x^{5/8−o(1)} ... triply-well-
  factorable weights"). It is a preprint (no journal-ref). The θ = 7/32 levels come from [Lich] 2309.08522, also with no
  journal-ref. **So neither twin level set behind [Li] is a refereed input, as far as arXiv metadata shows.** I found no
  other record of publication and did not search journals. The refereed level inputs are Bombieri–Vinogradov (1/2) and
  BFI's 4/7 for well-factorable weights with a fixed residue (Literature, secondhand: [Lich] p. 3, (1.3)). A twin
  re-tune that beats 1.104 with Lichtman's or Pascadi's levels would therefore not meet the success criterion as
  written.
- Literature, secondhand ([Li] p. 2): Cai's 1.123 ([2] = J. Number Theory 128 (2008)) and 1.13 ([3] = Chinese Ann.
  Math. Ser. B 29 (2008)) come after Wu's 1.104 and appear in refereed journals. **So the refereed record is probably
  1.13 Π, not 1.104 Π.** I did not open either paper. The threshold in the queue item should read "> 1.13 (Cai 2008,
  secondhand)" until checked.
- No Goldbach-specific input enters on the twin side: [Lich] (6.2) at α = 0 has no |a|^θ entry. Proved here, reading
  the formula; checked in B.

## Finding 2: a re-tune is a redesign, not a parameter change (Computed, part D, exact rationals)
WZS's classes are [α,β), [β,d₀), [d₀,σ), [σ,τ), [τ,·) with α = 9/100, β = 31/200, d₀ = 25/128 (the Goldbach balance
point μ), σ = 29/125 and τ = 29/100. The twin balance points are μ = 25/107 = 0.23364 (θ = 7/32) and μ = 1/4 (θ = 0).
Both exceed σ = 0.232. Replacing d₀ by the twin μ therefore empties the class [d₀, σ) and breaks the ordering. σ and τ
(and the weight's class coefficients) must be re-optimized jointly, and the 7 certificate components of WZS must be
recomputed. The parent card's proposed substitution "d₀ → 25/107 or 1/4" is not well defined as it stands.

## Setup implemented (our own code)
- A. F and f (Jurkat–Richert normalization; [Li] p. 7 DDE) by two methods. A1: exact Chebyshev-spectral recursion on
  unit pieces in mpmath (dps 40, degree 56, s ≤ 64). Beyond 64 we set F = f = 1; the A1 value of |F(40) − 1| is 1.7e-38.
  A2: an independent numpy grid DDE with Richardson extrapolation. The two agree to 1e-14. Closed forms on [2,5], piece
  joints (1e-39) and the DDE residual (6e-37) all pass.
- B. Twin caps [Lich] (6.2)/(6.4) with α = 0 and θ ∈ {0, 7/32}, in exact and vectorized forms. Checks:
  (32 − 34t)/39 at θ = 7/32; peak 66/107; μ = 25/107 and 1/4; w(·,·,1/500) = 2497/4000 at θ = 0 (= [Li]'s maximum level).
- C. The Buchstab pieces of [Li] (37), (38) and (49). With all sieve functions set to 1, the four terms telescope to 1/Z
  (checked to 1e-20), so only the deviations g − 1 are integrated, in log variables. Methods: Gauss–Legendre at n = 60,
  100, 120 and 150, and scrambled-Sobol RQMC (4 × 2²¹ points).

## Numbers (Π-units; Computed unless marked)
| [Li] item (page) | printed (Claimed) | ours | note |
|---|---|---|---|
| S₁′ (37) p. 14 | ≥ 6.737439 | 6.7375031 (GL60 = GL120) | ours ≥ printed, gap 6e-5 |
| S₂′ (38) p. 14 | ≥ 4.011646 | 4.0117359 (GL120) | gap 9e-5; with θ = 7/32 caps 4.008827 |
| G₂ (49) p. 16 | < 5.81637 | 5.816264 (GL150); RQMC 5.816173 ± 2.3e-4 | ours ≤ printed |
| S₅′ (41) p. 14 | ≥ 0.282826 | 0.2828266 | with θ = 7/32: 0.251421 |
| S₉′ (51), S₁₀′ (52) p. 16 | ≤ 0.111039, 1.169696 | 0.1110387, 1.1696956 | |
| S₁₂′, S₁₃′, S₁₄′ (44)–(46) p. 15 | 1.960955, 1.699112, 0.152213 | 1.9609569, 1.6991135, 0.1522132 | using printed G₂ |
| sum, Lemma 3.2 coefficients | 4π ≥ 5.1036 | 5.103889 → π₁,₂ ≥ 1.275972 Π | arithmetic on printed values |

- **Control reproduced:** every [Li] twin component we recomputed agrees to ≤ 1e-4, on the correct side of the printed
  inequality. This includes the three largest A-side and switching pieces. It is an independent partial check of the
  Claimed 1.2759, but not of S₃′, S₄′, S₆′, S₇′, S₁₅′ and S₁₆′ (not recomputed), nor of Lemma 3.2 itself. Slip in [Li]
  p. 16: the final combination lists S₁₇′–S₁₉′, which Lemma 3.2 does not define. The printed values still sum correctly.
  The parent card's verbatim transfer 1.98819/2 = 0.994 Π is re-checked.
- Heuristic (printed by the script, not asserted). Keep WZS's Goldbach L = 5.20025515 and J = 0.473563690. They should
  remain valid for twins because the caps are monotone (parent card, Heuristic). Replace K = 6.7827 by [Li]'s twin
  switched constant 2G₂/e^γ = 6.5312 (H-units). Then L − KJ = 2.1073 H = **1.054 Π**: below 1.104 and far below 1.2759.
  So any gain has to come from re-tuning the A-side (L), which [Li] shows is worth about 29% for twins (10.21 H twin
  vs 7.89 H Goldbach in 4π-units). Identifying WZS's K with 2 × (per-prime upper constant) is my reading, not verified
  (Lichtman's Goldbach 2 × 3.3907 = 6.7814 ≈ K, per the parent card).

## First unresolved implication
Does the WZS quadratic weight, with classes redesigned for μ_tw (σ > μ_tw), components recomputed with the twin caps,
and K_tw from the switched G₂-type bound, give (L_tw − K_tw J_tw)/2 > 1.13 Π (refereed record, secondhand), or
> 1.2759 Π (the [Li] preprint)? Open. If it uses [Lich]/Pascadi levels, success would in any case be conditional on
those preprints (Finding 1).

## Resume steps (run 2)
1. Decide the input set with the coordinator. (a) Refereed only: BV plus BFI 4/7 one-variable. This needs a BFI-type
   cap for the products b·λ (the BFI paper must be opened), and is likely far below 1.13. (b) Preprint levels as in [Li]
   (θ = 0), as a conditional result. The engine supports θ ∈ [0, 1/2].
2. Re-read WZS p. 18–23 (weight (5.1)–(5.4), Table 1, §6). Code its components S₁..S₁₀ and S_BB with `buchstab3`-style
   pieces and `cap3v`, with the class endpoints as free parameters subject to α < β < d₀ = μ_tw < σ < τ.
3. Reuse J (Monte Carlo; chen_weight_check.py part D) with the new endpoints, and take K_tw from a G₂-type switched
   bound per class product family.
4. Optimize the endpoints (coarse grid), then certify the optimum with GL at two orders plus RQMC, and with outward
   rounding on the sum.
5. Before trusting anything: reproduce WZS's L = 5.20025515 with α = 1, θ = 7/32 caps (the Goldbach control). Only then
   switch to α = 0.

## What was not checked
Lemma 3.2 of [Li] and its weight inequality. [Li] S₃′, S₄′, S₆′, S₇′, S₁₅′, S₁₆′ and the G₂-type claims behind (44)–(48)
(only arithmetic given G₂). Whether [Lich] 2309.08522 or Pascadi 2505.00653 have since appeared in a journal. Cai 2008
(not opened). The Buchstab-piece integrals carry no rigorous error bound: they rest on GL convergence and RQMC
agreement, not on interval arithmetic. The cutoff F = f = 1 beyond s = 64 is justified only by the computed decay.
No part of WZS §3 was audited.
