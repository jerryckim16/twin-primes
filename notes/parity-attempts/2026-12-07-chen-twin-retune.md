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

## Run 2 (8 Dec, Session 89)

Twin prime conjecture: still OPEN. Nothing here is about p + 2 prime. Script: `code/parity/chen_twin_retune_run2.py`
(engine `code/parity/chen_retune_engine.py`), output `code/parity/chen_twin_retune_run2.out`. Run command:
`/usr/bin/python3 -I code/parity/chen_twin_retune_run2.py > code/parity/chen_twin_retune_run2.out`. Result: 16 PASS,
2 FAIL (the two FAILs are the control lines, by design of the gate), 29 s script time (34 s wall), under 1 GB, deterministic.

**Classification: inconclusive (control failed).** Our code does not reproduce WZS's L = 5.20025515 to 4 digits. Exact
integrals give 5.20863 (+8.4e-3). A partial emulation of WZS's certificate programs gives 5.20224 (+2.0e-3). By the
pre-stated rule I stopped there. No twin constant was certified. No record is claimed.

### Read (curl + pdftotext into /tmp/claude-chen/; pages are PDF pages)
- Literature (opened). [WZS] arXiv:2612.04863v1, p. 2–6 (Prop. 2.1; normalization of F, f on p. 3; caps (3.6)–(3.8)
  on p. 5), p. 15–16 (Lemma 3.12, (3.37): densities 4F(T/z)/z, 4f(T/z)/z in H_N units), p. 16–17 (§4, (4.1)–(4.4)),
  p. 18–21 (weight (5.1)–(5.4), component prescriptions (5.5)–(5.10), Table 1, §6), p. 22–23 (§7 certificate method:
  grids M, step lower bounds for Q_F and Q_f), p. 23 (§8).
- Literature (opened). [Li] arXiv:2405.05727v4, p. 2 and p. 17 (refs [1]–[3], Cai).
- Literature (opened, abstract only). Y. Cai, "A remark on Chen's theorem (II)", Chinese Ann. Math. Ser. B 29(6)
  (2008) 687–698, doi:10.1007/s11401-007-0234-8. The Springer landing page abstract says the constant 1.13
  "constitutes an improvement of the previous result 1.104 due to J. Wu". The formula itself is an image and was not
  visible. The full text is paywalled ("This is a preview of subscription content"). So 1.13 is confirmed from the
  abstract; the normalization (Π units, same as Wu's 1.104) is inferred from "improvement of 1.104", not read.
- Not accessible. Y. Cai, "On Chen's theorem (II)", J. Number Theory 128(5) (2008) 1336–1357,
  doi:10.1016/j.jnt.2007.04.010, https://www.sciencedirect.com/science/article/pii/S0022314X07001217: HTTP 403 from
  ScienceDirect. The 1.123 value stays secondhand ([Li] p. 2).
- Threshold used: 1.13 Π (Cai 2008, abstract).

### Control (step 2): what was computed
- Computed. All 12 entries of Table 1 (S4–S6 merged, since they share coefficient −2) as exact integrals of the
  Sect. 5 prescriptions, at two quadrature resolutions (composite Gauss–Legendre, log variables). Every entry is stable
  to < 4e-5 between resolutions. Every entry lies on the certified side of its Table 1 endpoint (lower terms ≥ Table,
  upper terms ≤ Table), 12 of 12.
- Computed. Exact-integral L = 5.208632. Gap to 5.20025515: +8.38e-3 (relative 1.6e-3). Gap by component (coef ×
  (ours − Table)/7): g8 +0.0036, S2 +0.0012, g9 +0.0009, sav3 +0.0008, S3 +0.0007, S1 +0.0007, others < 0.0003 each.
- Computed. Partial emulation of the certificate (§7, p. 22–23). (a) Upper Riemann sums on the M = 32000 grid for S3,
  S4, S7 match Table 1 to ≤ 2e-5 (9.699719 vs 9.699736). (b) Lower grid sums for S8, S9, S10, SBB match to ≤ 4e-4.
  (c) The derivative gains g8, g9, sav3 with WZS's step lower bounds for Q_F (1, 23/36, 3/10, 2/11, 1/15) and
  quarter-step Q_f fall between Table 1 and our exact values (g8: Table 0.017663, step 0.018990, exact 0.030295).
  (d) g1 with the root.py grid M = 4000 loses 0.0032 in S2. With these substituted, L = 5.202239 (+1.98e-3).
- Heuristic. The remaining +2e-3 is consistent with grid losses I did not emulate: g2, g3 in S1/S2 (3-dim grid
  M = 4000), the grid part of the gains, the S5/S6 jump at 57/224, and the directed F, f tables. All gaps point the
  way a directed lower bound should. I found no sign of a wrong formula. But I did not close the gap, so the control
  fails the 4-digit gate.
- Computed (negative controls). Dropping SBB lowers L by 0.0326 (= SBB/7). Swapping in twin caps changes L (below).

### Twin step (step 3): not done
- Not computed, by the gate. No re-optimised endpoints, no K_tw, no J_tw, no RQMC certification.
- Computed, sensitivity only. The same code with twin caps (Lichtman (6.2)/(6.4), a = 0, θ = 0: input set (b),
  Pascadi's preprint levels) at WZS's Goldbach endpoints gives exact-integral L_tw = 5.4984 H.
- Heuristic, not a bound. Keep WZS's K = 6.78273257 and J = 0.473563690 (valid for twins only if K_tw ≤ K_Gb by cap
  monotonicity, not checked). Then (L_tw − KJ)/2 = 1.143 Π, or 1.139 Π after subtracting the Goldbach certificate
  loss. This is above 1.13 and below 1.2759 (R. Li, same preprint levels). Even if certified, it would be a
  conditional result that does not beat the existing conditional 1.2759. A re-tune of the endpoints would have to add
  about +0.27 H to L to pass 1.2759.
- Open. Input set (a), BV + BFI 4/7 only. It would need: the BFI well-factorable level as a cap (BFI 1986 must be
  opened); all components re-derived with a cap ≤ 4/7 in place of v, w, V; the 3-variable caps replaced by
  one-variable ones; and K from a BV-only switched sieve. I expect a large loss (the weight's gains come from levels
  above 4/7), but did not compute it.

### What was NOT checked
- The remaining +2e-3 in L (g2, g3 grid losses not emulated). The Zenodo supplement was not run (untrusted code).
- K = 6.78273257 and J were not recomputed in this run (J: card M, MC). K_tw for twins was never computed.
- Whether the Goldbach endpoints, caps and square conditions stay legal for twins in every component (Heuristic: the
  twin caps are larger, so the same factorizations apply).
- Integrals rest on quadrature convergence (two resolutions), not interval arithmetic. No RQMC run this time.

### First unresolved implication
Open. Can our code be brought to WZS's 5.20025515 within 5e-4, by emulating root.py's 3-dim grid for g2, g3? Only
then would a twin L_tw, K_tw, J_tw computation count. This was the last scheduled run; the item stays open.
