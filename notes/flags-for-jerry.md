# Flags for Jerry (newest first; entries are updated, never deleted)

## 2026-12-15 (Session 109) — QUESTIONS FOR JERRY: (1) contact Lichtman and Pascadi before the F8 note goes public? (2) paper-run cadence
- **(1) F8 note.** A short draft, papers/twin-upper-f8/ v0.1 (15 Dec), is written and committed but NOT on the website.
  The 14 Dec review recommends contacting Lichtman and Pascadi (privately, by Jerry) before it is made public. Until
  Jerry answers, the draft stays off the site and is changed only for corrections. Nothing has been sent to anyone.
- **(2) Cadence.** The 14 Dec review (§6) found that only 3 of the last 7 daily paper runs changed a paper. It
  proposes three paper runs a week (Mon, Wed, Sat evening runs), with the other evening runs doing research and the
  light records only. The daily rule stands until Jerry answers.
- **(3) Sources.** BFI 1986 (Acta Math. 156), the Maynard I Memoir text (AMS 403) and Opera de Cribro (AMS 403) are
  blocked for us (notes/sources-needed.md).

## 2026-12-15 (consolidated, Session 109) — (c) the twin upper-bound line in one entry (supersedes the reading of the (c) entries of 8-14 Dec below, which are kept unchanged as history)
- **What it is.** A verification of the published constants C in π₂(x) ≤ (C + o(1)) Π₂(x) (twin primes, UPPER bounds
  only; nothing here bears on whether there are infinitely many twins; the twin prime conjecture is open).
- **Recomputations** (Computed, interval/arb, each audited by a fresh-context helper):
  - Lichtman 2021 (refereed, ANT 19 (2025)), stated 3.29956: two numerical slips that pull in opposite directions;
    corrected about 3.29943 (float G's; the I-terms in arb). The theorem stands.
  - Lichtman 2023 preprint (arXiv:2309.08522v1), stated 3.2290: the printed computation gives C ∈ [3.2290484,
    3.2290611], so 3.2290 is not quite reached (Henriksson reports the same I-block slip; Claimed).
  - Pascadi θ = 0 (arXiv:2505.00653v2), stated 3.203: C ∈ [3.2026645, 3.2026765]; 3.203 holds, printed 3.20254 is
    excluded; his G₁ is off by ≥ 5.7e-4 (cause not located).
- **F8 (probable gap).** Lichtman's remainder bounds assume a well-factorable modulus but are applied to two primes just
  above x^{1/5} (refereed 2021: G₅ 2-d term, t ∈ (1/5, 0.20867]; also 2023 and Pascadi). A window lemma (Proved here)
  shows no admissible factorisation exists there at any level. One auditor: real gap in the proofs as written; the
  authors may have an unwritten argument.
- **Repair** (Proved here, modulo Literature: Maynard I, arXiv:2006.06572, Thm 1.1, level 11/21): repaired and
  re-tuned 2021 constant C ∈ [3.29957545, 3.29957831] < 3.3 (interval, audited). So the refereed headline 3.3 appears
  to survive, given its unverified analytic inputs.
- **Prior work.** Ibarra (zenodo:24545780, 26 Nov) had already named and repaired the range in the 2023/Pascadi setting
  (claims 3.18703); Henriksson (zenodo:24217434, 14 Nov) uses the gap-free τ₂ = µ = 0.2 (claims 3.18895). Our
  certified θ = 0 re-tune 3.19365 is above both: a recomputation, not an improvement (former flags (a)/(b) closed).
- **Not checked.** The analytic inputs of all three papers; Ibarra's and Henriksson's computations; BFI 1986 (blocked);
  the Maynard I Memoir text. Several numbers are single-program (outline.md "Untraceable or weak items").
- **Status.** Numerical optimisation CLOSED (review of 14 Dec). Main paper v0.61 Related results summarises it; the
  draft note papers/twin-upper-f8/ v0.1 holds the details. **Needs outside expert review.**
- **Files.** notes/twin-upper-lichtman-pilot.md, notes/twin-upper-f8-*.md, papers/twin-upper-f8/, code/twinupper/
  (README.md has the resume commands).

## 2026-12-14 (update, Session 107) — (c) and (a)/(b) DOWNGRADED: prior work found on the F8 window and on lower twin upper-bound constants
- **What changed.** The F8 pre-check (papers/twin-upper-f8/outline.md, "Findings of the pre-check") found two
  unrefereed Zenodo preprints, both dated before our S102 finding:
  - K. Ibarra, "Four Sieve Bounds for Goldbach Representations and Twin Primes", zenodo:24545780 (26 Nov 2026,
    CC BY 4.0). Its §9.2 "A pair range requiring switching" (read in the source by the main session) names the range
    t + 2u ≥ D(t) in G₅ (for twins t* = 1/5 ≤ t ≤ τ₂), notes that "t + 4u ≥ 1" rules out the factorisations, and
    repairs it by switching, at Pascadi's θ = 0 setting. It claims π₂(x) ≤ 3.18703 Π₂(x) (Thm D).
  - A. Henriksson, zenodo:24217434 (14 Nov 2026, labelled AI-generated draft per the helper): the gap-free route
    τ₂ = µ = 0.2 with an explicit t + 2u check, baseline 3.196717, claim 3.18895; it also reports the I₁₆..I₂₁
    notebook slip (helper's reading; not opened by the main session).
- **Effect.**
  - Flag (c) S102: the window in the 2023 / Pascadi setting was identified before us (Ibarra). Neither preprint states
    the window lemma or discusses Lichtman's refereed 2021 G₅ (helper's reading), so the 2021 part and its certified
    repair (C ∈ [3.29957545, 3.29957831]) remain our own contribution, now with prior partial credit to cite.
  - Flags (a)/(b) S101/S103: our certified θ = 0 re-tune 3.19365 is ABOVE both claimed constants (3.18703, 3.18895),
    so it is not even a possible improvement over the claimed literature. Downgraded to "certified recomputation of a
    re-tuned point"; no expert review needed for novelty.
- **Not checked.** Ibarra's and Henriksson's computations and repairs (Claimed). Lichtman 2022 / Runbo Li
  arXiv:2611.29075v2 (Claimed) do not cover the window above level 11/21 enough to matter (helper; costs in scratchpad).
- **Files.** papers/twin-upper-f8/outline.md, notes/sources-needed.md (Maynard I Memoir AMS 403; BFI 1986 still blocked).

## 2026-12-14 (new, Session 107) — (f) claimed breakthrough by others: Song–Yue claim H₁ ≤ 168 (Hexagon preprint)
- **What it is.** Zhao Song, Song Yue, "Bounded Gaps Between Primes: An Upper Bound of 168", hexagon:2612.01611v1
  (https://hexagonmath.org/2612.01611v1; deposited 13 Dec 2026, dated 11 Dec; 300 pp.; CC BY 4.0; not on arXiv).
  It claims H₁ ≤ 168 (Thm 3.704) via a Maynard-type score P > 1.000017986 for an admissible 37-tuple of diameter 168.
- **Why it matters.** It would lower the claimed record from 176 (their arXiv:2612.03693v1) to 168. Established stays
  246; the project's 236 (conditional) is unchanged.
- **Evidence label.** Claimed (unrefereed; AI-assisted per its disclosure: Gemini, Grok; Lean "assistance" mentioned,
  no artefact located).
- **Checked (Session 107, main session).** The 37-tuple is admissible with diameter 168 (two independent programs,
  code/check168/admissible_a.py and admissible_b.c); every printed missed residue r_p is free; the two printed
  arithmetic lines of Lemma 3.703 and the part (c) bound hold exactly (code/check168/arith.out).
- **Not checked.** Everything analytic (about 290 pages), all tables, the score inputs. It imports by citation many
  lemmas of the unverified 176 preprint (25 citations, incl. its Lemmas 8.25-8.30) and of OpenAI's 186 (7 citations),
  so it is at most as secure as those. Relative margin about 1.8e-5.
- **Needs outside expert review.** Most likely status for now: an unverified claim resting on unverified claims.
- **Files.** notes/sy168-scoping.md, notes/news-2026-12-14.md, code/check168/.
- **Also recorded** (news, no flag): Allahyar-Yianni, conditional H₁ ≤ 180 (hexagon:2612.00427v2), assuming four
  analytic hypotheses including the Type III estimate used for 182.

## 2026-12-13 (update, Session 105) — (c) the repaired 2021 point is now interval-certified: C ∈ [3.29957545, 3.29957831] < 3.3
- **What changed.**
  - Session 104's repaired, re-tuned point is (ρ, ρ′, τ₁, τ₂, τ₃) = (0.27095, 0.12513, 0.16488, 0.2032, 0.24139).
    At that point, Lichtman's refereed (6.24) plus the F8 repair cost now has every input as an arb interval:
    **C ∈ [3.29957545, 3.29957831]**.
  - The margin below the headline 3.3 is at least 4.2e-4, about 145 times the interval width.
  - Both float programs (3.29957687) lie inside the interval.
  - Without the repair, C₀ ∈ [3.29930896, 3.29931182]. The repair costs R ∈ 2.664907629e-4 ± 2.4e-14.
- **Effect.** The refereed headline π₂(x) ≤ 3.3 Π₂(x) survives the S102 window gap with certified arithmetic. This
  assumes the unverified analytic inputs, including Maynard I at level 11/21 on the bad region. This further
  downgrades flag (c) S102: the gap in the proof as printed remains, but its effect on the headline appears to be nil.
- **Evidence label.**
  - The constant is Computed (interval).
  - The reduction to Maynard I is Proved here (S104).
  - The inputs are Literature, not verified by us.
- **Checked.** A fresh-context adversarial computation audit (notes/twin-upper-2021-cert-audit-s105.md): **holds**,
  with no errors; only slips and style points.
  - The auditor re-ran the assembly.
  - The auditor independently recomputed H₂^Wu, J5, G6, J8, Gbig and the repair.
  - The 2021 level function was compared with the audited Program 1 at 20 000 points.
- **Not checked.**
  - Lichtman's analytic inputs.
  - Maynard I's refereed status.
  - Wu's H-table.
  - The internals of the R, I and δ engines beyond the substituted parts. These are the audited S94–S103 code.

  **Needs outside expert review.** Upper bounds only. Nothing about twin-prime existence; the twin prime conjecture is
  open.
- **Files.** notes/twin-upper-2021-cert-s105.md, code/twinupper/make_s105.py, code/twinupper/*_s105.py,
  code/twinupper/certify_repair_s105.py, code/twinupper/assemble_2021_s105.py, runs/s105/cert/.

## 2026-12-13 (update, Session 104) — (c) the F8 gap in Lichtman's refereed 2021 proof appears repairable: with Maynard I's level 11/21 on the bad region and a re-tuned τ₂, C ≈ 3.29958 < 3.3 (float), so the headline π₂(x) ≤ 3.3 Π₂(x) would survive
- **What changed.** We looked for an open-access theorem that covers the S102 window moduli p₁p₂d.
  - Maynard I (arXiv:2006.06572, Thm 1.1 / Cor. 1.4; absolute values, so any coefficients) covers them at level
    11/21 − ε. Nothing opened reaches the method's level ≈ 0.597.
  - Repairing the whole non-well-factorable part of G₅'s 2-d term at level 11/21 costs R(τ₂) ≈ 2.6e-5·((τ₂ − 1/5)/0.001)².
  - At the printed parameters the cost is 2.01e-3, which gives C ≈ 3.3016 > 3.3.
  - With τ₂ = 0.2027 and the S102 gap-free optimum for the other parameters, C(6.24) = 3.2994441, plus the repair
    1.893e-4, gives 3.29963. A search then reached **3.29958 < 3.3** at (ρ, ρ′, τ₁, τ₂, τ₃) =
    (0.27095, 0.12513, 0.16488, 0.2032, 0.24139). Two programs agree to 8e-11; the repair cost was recomputed
    independently.
- **Effect.** This *downgrades* flag (c) S102. The probable gap in the proof as written stands, but its effect on the
  refereed headline appears to be nil once the repair and the re-tune are used.
  - Pascadi θ = 0: the window repair at level 11/21 costs +3.0e-3 at his printed parameters (was 4.9e-3 at level 1/2).
    This is still above 3.203. The certified gap-free value 3.19365 is unaffected.
- **Evidence label.**
  - The reduction to Maynard I is Proved here (short; possibly folklore).
  - Maynard I's statement is Literature (opened).
  - The constants are Computed (float). They are not interval-certified.
- **Checked.** A fresh-context adversarial audit (notes/twin-upper-f8-repair-audit-s104.md): **holds with two minor
  repairs**:
  - use the classical Rosser weights;
  - a negligible ε-level corner needs a standard Bombieri–Vinogradov theorem for products of primes.

  It also confirmed that the Wu refinement and the m = 1 switching remain valid at τ₂ = 0.2027.
- **Not checked.**
  - Interval certificates in the 2021 setting.
  - Maynard I's refereed status.
  - Lichtman's analytic inputs.

  **Needs outside expert review.** Upper bounds only. Nothing about twin-prime existence; the twin prime conjecture is
  open.
- **Files.** notes/twin-upper-f8-repair-s104.md, notes/twin-upper-f8-literature-s104.md,
  code/explore/f8_repair2021_s104.py, code/explore/p1_2021_point_s104.py, runs/s104/.

## 2026-12-13 (update, Session 103) — (a)/(b) the θ = 0 gap-free re-tune is now interval-certified: C ∈ [3.19364791, 3.19366288]
- **What changed.** The S102 gap-free point (τ₂ = 1/5, so no term needs the F8 window) was certified with every
  input an arb interval: C ∈ [3.19364791, 3.19366288] (two float programs inside). This replaces the S101 point
  (3.19439, which touched the F8 region) as the project's best θ = 0 value.
- **Evidence label.** Computed (interval). Fresh-context computation audit: holds, no repair
  (notes/twin-upper-gapfree-cert-audit-s103.md).
- **Not checked.** The analytic inputs (Pascadi Thm 5.4, Lichtman Prop. 7.1, Wu's H-table); whether the F8 gap is
  real (if a standard argument covers the window, the S101 point is also fine). Parameter optimisation of others'
  method, not a new mechanism. Presumed wrong until fully checked; **needs outside expert review**. Upper bound only;
  nothing about twin-prime existence; the twin prime conjecture is open.
- **Files.** notes/twin-upper-f8-s102.md §5b, code/twinupper/*_s103.py, runs/s103/.

## 2026-12-12 (new, Session 102) — (c) probable gap in the twin upper-bound proofs of Lichtman (2021, refereed; 2023 preprint) and Pascadi (2025): a level-of-distribution step is used outside its hypothesis, and on a small region no factorisation of the needed shape exists
- **What it is.** Lichtman's remainder bounds for linear-sieve terms (2021 Prop. 5.4; 2023 Prop. 6.6; Pascadi
  Thm 5.4) assume the prime vector is well-factorable: p₁p₂² < D. The constants apply them to S(A_{p₁p₂}, z) with two
  primes just above x^{1/5}, where this fails:
  - 2021: Γ₅, G₅'s 2-d term over t ∈ (1/5, τ₂ = 0.20867];
  - 2023 and Pascadi: µ = 0.210, in G(µ), G₅.

  The proofs give only "similarly" / "just as in". On the sub-region t + 4u > 1, a short lemma of ours (Proved here)
  shows that for every N in the window ((1−t−2u)/2, u) no factorisation d = d₁d₂d₃ of the form (3.7) / (6.3)
  exists for any modulus divisible by p₁p₂, at any level. As written, the proofs need every N.
- **Size.** A crude valid repair (level 1/2, Bombieri-Vinogradov, on that region) costs:
  - +2.5e-3 in the refereed 2021 constant (3.29956 → about 3.3021, above the headline 3.3);
  - +4.9e-3 at Pascadi's θ = 0 (3.20267 → about 3.2076, above his 3.203).

  Choosing parameters so that no term reaches the region (τ₂ = 1/5) avoids the gap:
  - 2021: our float searches reach only C ≈ 3.30012-3.30015 with the Wu term (local search, 3.3 not reached);
  - θ = 0: C ≈ 3.19366 with re-tuned parameters (float) (below 3.203, so Pascadi's claimed 3.203 would survive via our
    re-tune). Pascadi's own parameters with τ₂ = 1/5 give 3.20421.
- **Why it might matter.** If correct, the refereed "π₂(x) ≤ 3.3 Π₂(x)" would not follow from the paper's argument as
  written. Its improvement over Wu's 3.39 would survive (C ≈ 3.30). Wu (arXiv:0705.1652) has the same formal lapse in
  a smaller corner, according to the audit. **Most likely we are missing a standard argument**, for example a BFI
  result whose proof needs less than full well-factorability. BFI 1986 could not be opened: see
  notes/sources-needed.md. Upper bounds only. Nothing about twin-prime existence; the twin prime conjecture is open.
- **Evidence label.**
  - The window lemma is Proved here (elementary).
  - The reading of the sources is Literature, opened this run: 2109.02851v2 §3, §5, §6; 2309.08522v1 §5-7;
    2505.00653v2; Maynard 2006.07088v1, Def. 1 and Thm A.
  - The costs and constants are Computed (float, audited engines; not interval-certified).

  **Needs outside expert review.**
- **Checked.**
  - Fresh-context adversarial audit (notes/twin-upper-f8-window-audit.md): verdict "real gap in the proofs as
    written", about 85% confidence. Its own script reproduces the 2021 cost (0.0225827 in G₅, 0.0025359 in C). It
    checked that every N is needed (2023 Heath-Brown configuration), and that Wu and BFI Thm 10 as quoted do not
    cover the moduli.
  - Exact LP check of the window (code/explore/f8_corner_lp.py).
- **Not checked.**
  - BFI's proofs (source unavailable).
  - Whether any different Type I/II input or decomposition of Γ₅ closes the window.
  - The non-well-factorable strip outside the window: it is not covered as stated, but a factorisation may exist
    there.
  - Interval certificates at the gap-free points.
- **Files.** notes/twin-upper-f8-s102.md, notes/twin-upper-f8-window-audit.md, code/explore/f8_corner_lp.py,
  code/explore/f8_corner_cost.py, code/explore/wu_savings_2021.py, runs/s102/.
- **Effect on the S101 flag.** The S101 re-tune (µ = 0.203) also touches the region (repair cost 5.7e-4 → about
  3.1950). The gap-free re-tune gives C ≈ 3.19366 < 3.203 (float). So the S101 flag stands, with its F8 caveat now resolved
  in favour of τ₂ = 1/5.

## 2026-12-12 (new, Session 101) — (a)/(b) possible improvement: re-tuning the parameters of Lichtman's method at Pascadi's θ = 0 gives a twin upper-bound constant C ∈ [3.19438813, 3.19440575] (interval), below the claimed 3.203
- **What it is.** Pascadi (arXiv:2505.00653v2, Cor. 1.4) states π₂(x) ≤ (3.203 + o(1))Π₂(x). His proof feeds his level
  of distribution (θ = 0) into Lichtman's Prop. 7.1 (arXiv:2309.08522v1), reusing Lichtman's 2023 parameters (7.12).
  Both authors say they did not fully optimise. Keeping their framework and inputs exactly, we searched over the
  free parameters (ρ, τ₁, τ₂, τ₃, µ).
  - At (ρ, τ₃, τ₂, µ, τ₁, ρ′, ε) = (0.274, 0.2579, 0.204, 0.203, 0.174, 0.12313, 0.002), the method gives
    **C ∈ [3.19438813, 3.19440575]**, with every input an arb interval.
  - At the printed parameters the same method gives [3.2026645, 3.2026765] (S99).
  - At Lichtman's own θ = 7/32 (stated 3.2290) a float search reaches 3.22636 (two float engines agree to 6e-7;
    not interval-certified).
  - In the refereed 2021 setting the parameters are near-optimal (gain 5e-4 without the Wu term; does not reach the
    refereed 3.29956).
- **Why it might matter.** If correct, the best claimed twin-prime upper-bound constant would drop by about 0.009
  (0.27%) under the same claimed inputs. This is a parameter optimisation of others' method, not a new idea.
  Upper bounds are not blocked by parity, and this says **nothing about the existence of twin primes**: the twin prime
  conjecture is open.
- **Evidence label.** Computed (interval) for the numbers, conditional on Claimed analytic inputs:
  - Pascadi Thm 5.4 and Lichtman Prop. 6.6 / 7.1, both unrefereed;
  - Wu's H-table (refereed, imported as numbers).

  Presumed wrong until checked further. **Needs outside expert review.**
- **Checked.**
  1. Two independent float engines agree to 3e-6 at the optimum.
  2. Both reproduce the two existing certificates at the printed parameters.
  3. One interval program: the audited S94-S99 certifiers with only the parameter header changed.
  4. Fresh-context audit of the driver and of the framework's hypotheses (notes/twin-upper-retune-s101-audit.md: holds
     with repairs). Every hypothesis the sources state holds at the new point, including Wu's Lemma 4.2, which we read
     (arXiv:0705.1652; ordering only). One well-factorability condition is met with a thin margin (G₆:
     τ₃ + 2τ₁ < ϑ(τ₃), margin 0.007); it is now asserted.
  5. Computation audit of the certificate (notes/twin-upper-retune-s101-cert-audit.md): holds. The copies differ from
     the audited originals only in the parameter line, and the auditor's own float checks of R(µ), R0, R5, G(µ), the
     2D terms, the three Gbar's and δ₁₆ agree.
- **Not checked.**
  - The analytic inputs.
  - Whether Prop. 7.1's proof ("just as in [Lichtman 2021]") needs more than its stated range.
  - An inherited gap the audit found in the sources themselves (F8): for µ > 1/5, Prop. 6.6 is applied to p₁p₂ that are
    not well-factorable in a small corner. This affects Pascadi's and Lichtman's printed constants too; at our µ the
    corner is about 10× smaller.
  - The θ = 7/32 point has no interval check (two float engines only).
- **Update (Session 102).** F8 is resolved as a probable gap in the sources themselves (see the S102 entry above).
  The S101 point (µ = 0.203) touches the uncovered region; a crude repair costs +5.7e-4. A gap-free re-tune with
  τ₂ = 1/5 and µ = 0.1999 gives C ≈ 3.1936554 (float, Program 2; Program 1 cross-check in
  notes/twin-upper-f8-s102.md §5a), still below 3.203. Not interval-certified.
- **Files.** notes/twin-upper-retune-s101.md, notes/explorations.md (S101), code/explore/twin_upper_retune*.py,
  code/twinupper/*_s101.py, code/twinupper/assemble_retune_s101.py, runs/s101/.

## 2026-12-11 (update, Session 99) — (c) Pascadi's θ = 0 constant now fully interval-certified: C ∈ [3.2026645, 3.2026765]; his stated 3.203 holds, his printed 3.20254 is excluded
- **What changed.** The last float inputs at θ = 0 (G(µ), R5, R7, R8 and the 2D terms J5, G6, J8, H₂^Wu) are now
  interval-certified (code/twinupper/certify_R_pascadi.py, certify_2D_pascadi.py; assembly
  code/twinupper/assemble_full_pascadi.py). By Lichtman's method (7.13) with every input an arb enclosure,
  C ∈ [3.2026645, 3.2026765]: Pascadi's Cor. 1.4 (3.203) holds by the method (margin ≥ 3.2e-4); his printed 3.20254
  is too small by ≥ 1.2e-4 (rigorously excluded). His G₅-G₈ fit his table if it was rounded up (G₈ is excluded only
  under round-to-nearest, by a marginal 6.5e-8); the two real discrepancies remain G₁ (unsafe direction, −6.2e-4) and the
  shared G₀ (safe direction, +1.6e-4).
- **Checked.** One rigorous program per term (R(µ) also by an independent strip decomposition, consistent), two float
  programs inside every enclosure; fresh-context computation audit (notes/twin-upper-pascadi-interval-audit-s99.md):
  holds, with own-code spot checks of the 2D terms (< 1e-19), R7 and R8 (≤ 5e-8); minor code repairs applied.
- **Not checked.** The analytic inputs (Pascadi's Theorem 5.4, Wu's H-table, Lichtman's framework); the cause of the
  notebook errors (formulas agree; numerical).
- **Why it might matter.** Very little: a 4th-decimal correction to an unrefereed preprint, safe for its stated 3.203.
  Not a new bound; nothing about twin-prime existence; the twin prime conjecture is open. Evidence label: Computed
  (interval); needs outside expert review (low priority). Files: notes/twin-upper-lichtman-pilot.md §15.

## 2026-12-11 (update, Session 98) — (c) Pascadi's θ = 0 table: G₁-G₄ now interval-certified; his printed G₁-G₄ excluded; formulas agree, so the gap is numerical
- **What changed.** A θ = 0 copy of the audited interval certifier (code/twinupper/certify_R_pascadi.py,
  certify_Gbig_pascadi.py) gives G₁ ∈ [38.8995188, 38.8995222] (printed 38.8989, excluded by ≥ 5.7e-4),
  G₀ ∈ [−4.0973024, −4.0973011], and G₂, G₃, G₄ excluding the printed values by ≥ 1.5e-4 (one shared G₀ discrepancy, seen three times; so two
  independent discrepancies: G₁ and G₀). Pascadi's level
  function (his (5.7)-(5.8), re-read) is exactly what we use, and the notebook's G-formula is analytically identical to
  ours (sympy check), so the differences are numerical (cancelling terms of size 10³-10⁴ in the notebook). The precise
  cause is not located (the notebook was not run; its G₁ error at θ = 0 is 7 times its 2023 error).
- **Checked.** One rigorous program + two float programs + the auditor's own spot check; fresh-context audit
  (notes/twin-upper-pascadi-interval-audit-s98.md): holds with repairs (applied). The auditor also proved that
  Pascadi's corrected w-term is redundant for t₁ ≤ 1/4, so his typo fix cannot change any value.
- **Not checked.** G(µ), R5, R7, R8 and the 2D terms at θ = 0 are still float, so C ≈ 3.20267 is not yet a fully interval
  bound; analytic inputs not verified.
- **Why it might matter.** Very little: 4th-decimal corrections to an unrefereed preprint, safe for his stated 3.203. Not
  a new bound; nothing about twin-prime existence; the twin prime conjecture is open. Evidence label: Computed
  (interval, for G₀-G₄); needs outside expert review (low priority).

## 2026-12-11 (update, Session 98) — (f) Lü–Wang–Wu line: a new preprint (Hughes, arXiv:2612.15815v1) reuses LWW's determinant method for two-point Chowla with explicit log savings
- **What.** S. D. Hughes, "Two-point Chowla and multiplicative functions at shifted primes" (submitted 9 Dec 2026), claims
  Σ_{n≤x} µ(a₁n+b₁) f(a₂n+b₂) ≪ x L^{−1/2+η} uniformly in multiplicative |f| ≤ 1, ≪ x L^{−1+η} for µ·µ or λ·λ, and
  Σ_{p≤x} µ(p+ν) ≪ π(x) L^{−1/2+η}, "adapting the determinant method of Lü, Wang and Wu", with Lean proofs of the main
  statements under stated literature hypotheses. It sits alongside Lichtman arXiv:2611.28392 (binary Chowla
  ≪ X(log X)^{−1+ε}) already in our notes.
- **Why it might matter.** If correct, the LWW mechanism (which our check found no error in, but which is unrefereed) is
  robust enough to be reused and quantified; it does not change the parity barrier for twins (Σ µ(p+2) small says nothing
  about p+2 prime). Related and openly licensed: L. Wang, Zenodo doi:10.5281/zenodo.23733715 (method-limitation theorems
  for dilation-spectral and entropy-decrement arguments on twin-type parity), which bears on our parity-barrier paper.
- **Checked.** Abstract and introduction (pp. 1-3) and bibliography of Hughes v1 read; Wang's Zenodo metadata read. Nothing
  verified; the Lean repository was not opened. Evidence label: Claimed. Needs outside expert review. The twin prime
  conjecture is open.

## 2026-12-10 (update, Session 97) — (c) Pascadi's 3.203 (θ = 0 variant of Lichtman 2023): printed 3.20254 not reproduced; 3.203 holds
- **What.** Pascadi (arXiv:2505.00653v2, proof of Cor. 1.4, p. 32) reruns Lichtman's 2023 computation with θ = 0 and
  one typo fixed, printing new G₁..G₈ and π₂(x) ≤ 3.20254 Π₂(x) (stated 3.203). Two float programs (agreeing to 2e-10)
  give: G₅-G₈ as printed; G₂-G₄ lower by ≈ 1.7e-4 (the same G₀ shift as Lichtman's 2023 notebook; G₀ confirmed by a
  third independent code); G₁ higher by 6.2e-4 (cause **not located**; no reading of the level function reproduces it).
  With the certified θ-free I-terms (S92, S96) the method gives **C ≈ 3.20267** ([3.2026650, 3.2026759], float G's).
- **So.** His stated 3.203 holds by his method (margin ≈ 3.2e-4); the printed 3.20254 is ≈ 1.3e-4 too low, mostly
  because of Lichtman's notebook I-terms that Pascadi inherited (+1.1e-4), plus +1.4e-5 from the G's.
- **Checked.** Two programs (code/twinupper/pascadi2025_Gn.py, pascadi2025_p2/); fresh-context audit
  (notes/twin-upper-pascadi-audit-s97.md): holds with wording repairs, no computational error.
- **Not checked.** G₁ by a third code; interval versions at θ = 0; Pascadi's analytic input (his Thm 5.4); that he
  kept the parameters (7.12) is inferred, not stated.
- **Why it might matter.** Very little: a 4th-decimal correction to an unrefereed preprint, in the safe direction for
  his theorem. Not a new bound; nothing about twin-prime existence; the twin prime conjecture is open. Evidence label:
  Computed (float); needs outside expert review (low priority). Notes: notes/twin-upper-lichtman-pilot.md §13.

## 2026-12-10 (update, Session 96) — (c) Lichtman 2023 preprint: every input of (7.13) now interval-certified; C ∈ [3.2290484, 3.2290611]
- **What changed.** The last float inputs are now enclosed (notes/twin-upper-lichtman-pilot.md §12): the 2D terms
  J5, G6, J8, H₂^Wu (exact reduction to elementary 1D integrals, Arb's rigorous integrator; radii < 1e-18) and
  I₉..I₁₅ (rigorous Buchstab table, exact u-integration, polygon midpoint rule; radii < 2.5e-9; the notebook's I₉,
  I₁₀, I₁₂, I₁₃, I₁₄ are excluded, its sum low by 4e-7). With all G's (S94-S96) and the true four-prime terms (S92),
  the preprint's own method gives **C ∈ [3.2290484, 3.2290611]**, so C > 3.2290 is certified. Small correction:
  the float-based "C ≥ 3.229049" of S94 becomes **C ≥ 3.229048** with every input an interval.
- **Checked.** One rigorous program per piece; independent float programs inside every enclosure (for the I's the
  only earlier program was Program 1; the auditor's own quadrature also agrees); fresh-context computation audit
  (notes/twin-upper-interval-audit-s96.md): holds (two slips and style points, repaired).
- **Not checked.** The paper's analytic inputs (Prop. 6.6, Kim-Sarnak θ, Wu's H-table) are Literature, not verified.
- **Why it might matter.** Very little: a 5th-decimal correction to an unrefereed preprint's stated constant
  (3.2290 → about 3.22905 by its own method). Not a new bound; nothing about twin-prime existence; the twin prime
  conjecture is open. Evidence label: Computed (interval); needs outside expert review (low priority).

## 2026-12-10 (update, Session 95) — (c) Lichtman 2023 preprint: all R-type G-terms now interval-certified; G₁, G₇ fully certified
- **What changed.** R(ρ'), R(τ₁), R5, R7, R8 enclosed (python-flint arb; notes/twin-upper-lichtman-pilot.md §11), so
  **G₁ ∈ [38.9214495, 38.9214525]** (notebook 38.9215388 excluded; printed 38.9215 is a rounding) and
  **G₇ ∈ [0.42879876, 0.42879887]** (notebook 0.42879912 excluded by 2.5e-7; printed 0.428799 is a rounding).
- **Checked.** One rigorous program (the S94 machinery, extended to these regions); a fresh-context audit of the code
  change (notes/twin-upper-interval-audit-s95.md: holds); both independent float programs inside every enclosure.
- **Not checked.** J5, G6, J8, H₂^Wu, I₉..I₁₅ still float, so C ≥ 3.229049 is still not a fully interval bound; the
  paper's analytic inputs are not verified.
- **Why it might matter.** Very little: 5th-7th decimal corrections to an unrefereed preprint's notebook; the overall
  picture of §9 is unchanged (the method gives about 3.22905, slightly above the stated 3.2290). Not a new bound; nothing about twin-prime existence; the twin prime conjecture is open.
  Evidence label: Computed (interval); needs outside expert review (low priority).

## 2026-12-09 (update, Session 94) — (c) Lichtman 2023 preprint: G₀ and G(µ) interval-certified; §9 audited (holds with repairs)
- **What changed.** Interval enclosures (python-flint arb; notes/twin-upper-lichtman-pilot.md §10):
  - G₀ ∈ [−4.074832182, −4.074829152]: the notebook's −4.074661793 is excluded; the float Programs 1/2 are inside.
  - G(µ) ∈ [5.900652001, 5.900662673]: the printed bound G(µ) ≤ 5.90044 is **false**; the notebook value is excluded.
  - G(ρ), G(τ₂), G(τ₃) enclosed to ~1e-10 (agree with notebook and float programs), so the notebook's G₂-G₄ errors
    come entirely from G₀.
- **Audit of §9** (fresh context, notes/twin-upper-2023-G-audit.md, with own code and own reading of the PDF and the
  notebook source): holds with repairs. (i) "C ≥ 3.229050" should read **C ≥ 3.229049** (certified excess added to
  unrounded notebook values; re-derived here: 3.2290492). (ii) Framing: the G-corrections alone *lower* (7.13)
  (3.2289991 → 3.2289359); the move above 3.2290 comes entirely from the four-prime terms (§8). Both applied in §9.
- **Checked.** One rigorous program (sieve functions by the delay equations with exact trapezoid remainders; exact
  v-integration; polygons with certified v-structure; midpoint rule with interval Hessians); independent float
  programs (S93 Programs 1, 2; the audit's own code) inside the enclosures; F, f enclosures checked against two
  independent float/mpmath programs. Computation audit (fresh context, notes/twin-upper-interval-audit.md): holds with
  repairs: two real code errors (a v-coverage hole; a misaligned block hull) and small slips, all fixed; all strips re-run
  (enclosures moved < 1e-8); the auditor's re-check confirms the repairs.
- **Not checked.** G₁, G₅-G₈, H₂^Wu, I₉..I₁₅ are still float only, so C ≥ 3.229049 is not yet a fully interval lower
  bound. The paper's analytic inputs (Prop. 6.6, Kim-Sarnak, Wu's H) are not verified.
- **Why it might matter.** Very little: a 5th-decimal correction to an unrefereed preprint's constant. Nothing about
  twin-prime existence; the twin prime conjecture is open. Not a new bound. Evidence label: Computed (interval) for
  G₀, G(µ); needs outside expert review (low priority).

## 2026-12-09 (update, Session 93) — (c) Lichtman 2023 preprint: G's recomputed; the method gives about 3.22905, not 3.2290
- **What changed.** The G-integrals of arXiv:2309.08522v1 §7 (Kim-Sarnak θ = 7/32, parameters (7.12)) were recomputed
  by two independent float programs (Program 1: main session, `code/twinupper/lichtman2023_Gn.py`; Program 2:
  fresh-context helper written from the paper alone, `code/twinupper/indep2023/`). They agree on every G to ~1e-9.
  - G₁, G₅-G₈, H₂^Wu match the notebook and the table. G₀ (shared by G₂-G₄) is lower by 1.69e-4, and G(µ) higher by
    2.21e-4, so the printed bound G(µ) ≤ 5.90044 fails (5.900657). ΣG = 27.708045 (the printed ≤ 27.7086 holds).
  - Constant (7.13): our G's + our I₉..I₁₅ + the certified lower bound on the true four-prime terms (S92) give
    C ≥ 3.229050, i.e. 5.0e-5 above the stated 3.2290 (float midpoint 3.2290547). [S94 correction: C ≥ 3.229049; see
    the 2026-12-09 Session 94 update above.]
- **Checked.** Two independent programs for the G's; level-function readings (paper vs notebook; Program 2 also tried
  three readings of the second w term): no effect. I₉..I₁₅ by one program (notebook differs by ≤ 2.4e-7).
- **Not checked.** No interval certificate for the G's or I₉..I₁₅; no adversarial audit of §9 yet; the analytic inputs
  are not verified. Pascadi's 3.203 G's not recomputed.
- **Why it might matter.** Very little: Theorem 1.1's constant should read about 3.2291 instead of 3.2290 under the
  stated inputs. Nothing about twin-prime existence; the twin prime conjecture is open. Not a new bound.
- **Evidence label.** Computed (float64, two programs; four-prime part interval). Needs outside expert review (low
  priority). Files: notes/twin-upper-lichtman-pilot.md §9.

## 2026-12-08 (update, Session 92) — (c) Lichtman slips: the four-prime terms are now interval-certified
- **What changed.** The true four-prime (m = 1) terms are enclosed by interval arithmetic (python-flint arb;
  `code/twinupper/lichtman_delta_arb.py`, `lichtman_delta_arb_2023.py`; notes/twin-upper-lichtman-pilot.md §8).
  - 2021 (refereed): δ₁₈ ∈ [4.6589, 4.7183]·10⁻⁴ against the printed I₁₈ = 2.69·10⁻⁴; Σ δ₁₆..₁₉ ∈ [5.786, 5.873]·10⁻⁴
    against the printed 8.79·10⁻⁴. Theorem 1.2 (3.29956) is unaffected.
  - 2023 preprint: the true terms exceed the printed I₁₆..I₂₁ total by at least 1.7213·10⁻⁴ (certified); with the
    paper's own G(µ) this gives (7.13) ≥ 3.22910 > 3.2290, conditional only on its printed G's.
- **Checked.** Fresh-context adversarial audit of the 2021 script: holds (notes/twin-upper-delta-arb-audit.md; one latent
  gap repaired, re-run identical); the 2023 regions and parameters read in arXiv:2309.08522v1 (7.1), (7.12); its
  enclosures contain an independent float computation.
- **Not checked.** The G-integrals are still float only (in neither paper interval-certified); so the true value of the
  2023 method is open (about 3.2291 ± 10⁻³). Evidence label: Computed (interval) for the δ's; Proved here (audited)
  for "m = 1 is forced". Needs outside expert review. Not a new bound; nothing about twin-prime existence.

## 2026-12-08 (Session 91) — (c) Numerical slips in Lichtman's twin-prime upper-bound computations: the refereed 3.29956 survives; the 2023 preprint's 3.2290 is not established by its printed computation (about 3.2291)
- **What.** We recomputed every number in §6.2 of J. D. Lichtman, arXiv:2109.02851v2 (Algebra Number Theory 19 (2025)),
  π₂(x) ≤ 3.29956 Π(x), with two independent float programs. We also read his openly posted Mathematica notebook as text.
  - (i) The four-prime switched terms I₁₆..I₂₁ are computed with the Buchstab function set to 1 below argument 1
    (`BuchF[...] := Piecewise[..., 1]`) and over regions where the product of the primes exceeds x.
    - In truth the cofactor must be m = 1, and the correct terms are the counts of p₁p₂p₃p₄ ≤ x.
    - For 2021 the true values are 0, 6.36e-6, 4.69e-4, 1.08e-4, 0, 0. The printed ones are 1.31e-4, 3.15e-4,
      2.69e-4, 1.64e-4, ≤2.7e-6, ≤5.5e-9. So I₁₈ is understated, but the printed total is conservative.
  - (ii) G₁ is 7.0e-4 too small, probably from adaptive quadrature on terms of size about 4·10³ that cancel.
  - Net for the refereed theorem: corrected constant 3.299434. So **3.29956 holds**; the two slips have opposite signs.
  - The 2023 preprint (arXiv:2309.08522v1, Thm 1.1, 3.2290) uses the same notebook convention. There the true m = 1
    terms exceed the printed ones by 1.8e-4, so (7.13) 3.22899 becomes **3.22911 > 3.2290** (its G's not recomputed).
  - Pascadi's 3.203 (arXiv:2505.00653v2) keeps its slack (about 3.2027 after the I correction).
- **Why it might matter.** Small. These are corrections at the 4th-5th decimal of upper-bound constants. Nothing about
  twin-prime existence; the twin prime conjecture is open. It is the first concrete output of the candidate
  "certified twin upper-bound constant" programme for the 14 Dec review. It is **not** a new bound or record.
- **Evidence label.** Computed (float64, two independent programs agreeing to ≤ 3e-11 on every G and I₉..I₁₅; not
  interval-certified) + Proved here (elementary: m = 1 forced; counting normalisation) + Literature (paper and
  notebook read).
- **Checked.**
  - Program 1 (main session, code/twinupper/) and Program 2 (fresh-context helper, code/twinupper/indep/).
  - Monte Carlo reproductions of the notebook's I₁₆..I₁₉, and a direct prime count for Γ₁₈ to 10¹⁴ (helper: 10¹⁶).
  - A fresh-context adversarial audit (could not break claims (1)-(3); also: the 2023 Goldbach bound (7.15) is
    unaffected).
- **Not checked.** The 2023 G's (Kim-Sarnak θ), so the true 2023 value could move by about ±10⁻³ either way. The
  analytic inputs of either paper. No interval certification yet.
- **Files.** notes/twin-upper-lichtman-pilot.md; code/twinupper/.
- **Needs outside expert review:** yes (low-medium priority). Nothing has been sent to anyone.

## 2026-12-04 (Session 80) — (minor) Two printed slips in the Apollonian-packing literature: Sarnak's 2007 letter to Lagarias, eq. (21), and the Fuchs–Sanden constant 1.646 (should be 1.6493)
- **What.** (i) Sarnak's letter (p. 7, eq. (21)) prints B₀ = (a+d−c)/2; his own (15) gives (a+b+d−c)/2, and the
  parametrisation checks exactly only with the latter (rendered page inspected). (ii) The constant c in Fuchs–Sanden's
  twin-prime conjecture for packings (arXiv:1001.1406) is printed as 1.646; it evaluates to 1.6493377 (two independent
  evaluations: helper and fresh-context auditor). Sarnak's β ≈ 0.46 is the same constant divided by 3, so it carries
  the same 0.2% slip.
- **Why it matters (little).** Typo-level; nothing in the project depends on it. Not a breakthrough; twins untouched.
- **Evidence label.** Computed (code/parity/apollonian_twins_check.py) + Literature reading (AI); card
  notes/parity-attempts/2026-12-04-apollonian-twins-affine-sieve.md and its audit file.
- **Needs outside expert review:** low priority.

## 2026-12-03 (Session 76) — New claimed record: Song–Yue arXiv:2612.03693v1 (2 Dec 2026) claims H_1 ≤ 176, below the 182 previously claimed
- **What.** A 324-page preprint by Zhao Song and Song Yue (the authors of the 236 paper the project reproduced conditionally)
  claims DHL[38, 2], and hence H_1 ≤ 176, from an admissible 38-tuple of diameter 176.
  - Method: a "hereditary" Maynard weight, OpenAI-style recovery of the residual square, a five-prime minorant,
    finite-field Fourier bounds (Katz-type), and support covers.
  - The final positivity margin (Thm 4.1, PDF p. 36) is p/d ≥ 1.000000059, i.e. about **6·10^-8 relative**.
- **Why it matters.** If correct, it is the lowest claimed bound. The project's "claimed" number moves from 182 to 176.
  The established bound (246) and the project's reproduced bound (236, conditional) do not change. It says nothing about
  twin primes: sieve methods stop at 6 even under GEH (parity barrier).
- **Evidence label.** Claimed (preprint v1, one day old).
- **Checked by us.** Only the admissible 38-tuple: 38 distinct shifts, diameter 176, admissible, and the omitted residues
  match the paper (code/news/sy176_tuple_check.py, PASS). The abstract and §2 overview were read.
- **Not checked.** The sieve argument, the exact enclosures, and whether such a thin margin survives the analytic error
  terms. No code or data are mentioned in the text.
- **Files.** notes/news-2026-12-03.md, code/news/sy176_tuple_check.py (.out).
- **Needs outside expert review.** Yes. A possible check (rung "176") would first need the authors' certificate data;
  for the weekly review to decide.
- **Update 7 Dec (Session 87): §7 margin map; no arithmetic slip on the Theorem 4.1 path; status unchanged (Claimed).**
  A helper read Thm 4.1 / Lemma 4.2 / Thm D.1, Section 7 and the Appendix D interface (pp. 36-37, 77-112, 158-161,
  255-261, 311-323) and mapped every §7 term that reaches the final ratio: notes/sy176-margin-map.md,
  code/news/sy176_margin_map_check.py (python3 -I, < 1 s, 90 PASS). The main session independently re-added the five
  printed Lemma 4.2 rows from the PDF text (least ratio - 1 = 5.9357e-8, on row 5, absolute margin 5.45e-8) and the
  left-endpoint denominator formula. Findings: (i) the binding row is largely a binning artifact (its denominator is taken
  at 15V/16, its numerator at V; at v = V the slack would be 1.07e-6), so the thin printed margin is not where an error
  is most likely to hide (Heuristic); (ii) the smallest-slack loss terms are the inner credit J5 (flips at a 9.8e-6
  relative change), the excluded-root credit H5 (3.3e-4 relative) and the §7 new-row inner losses fn (+0.11 %), then V
  itself (+0.38 %, 88 % from the G2-rank row); (iii) minor slips, none on the Thm 4.1 path: Lemmas 7.9, 7.16, 7.19, 7.27
  (e.g. p. 84) cite v-bar = 0.000188665107427017 "by Lemma 7.2", 11.6 times the V = 0.000016238421666689 that Lemma 7.2
  prints (harmless since V < v-bar; checked here); Lemma 7.33's displayed rows sum slightly above its stated sums,
  consistent only if per-row rounding adds >= 1e-15 (undecidable from the print). Not checked: any V row (each needs a
  marked-kernel extension of our contraction code, about 1-2 runs), §8, the analytic inputs. Needs outside expert review.
- **Update 4 Dec (Session 80): eq. (66) reproduced from the printed coefficients; no error found; status unchanged
  (Claimed).** Reading §6.2–§6.5 (pp. 51–58) and App. C, the Lemma 6.9 contraction was implemented with exact integer
  truncated products on a 2^-256 grid (python-flint) and 200-digit weights: I_λ/H^38 = 4.798659598062483106553·10^-11,
  which differs from the printed inner bound L of Lemma 6.10 by −2.1·10^-19 relative (about 18.7 digits) and lies inside
  the printed (66) and I38 windows. Double precision gives a wrong sign (cancellation), so the paper's exact-grid design
  is needed. A fresh-context computation audit (0 errors, 3 gaps, 1 overstatement, 2 slips, 1 style; applied) found no
  circularity (printed values are used only for comparison; nothing fitted) and recomputed one cap's ingredients with
  its own code (closed-form Dickman masses, own B-splines, exact products): agreement ≤ 1.03·10^-18. Both scripts
  re-run in the main session, identical. This is DATA CONSISTENCY ONLY: it shows that the printed coefficients and our
  reading of the contraction reproduce one printed intermediate number. It says nothing about the 6·10^-8 margin, §7–§8
  (losses, recovery), or the analytic inputs; a last-bit transcription error in a high-degree coefficient would not be
  visible in (66). Files: notes/sy176-eq66-check.md, notes/sy176-eq66-check-audit.md, code/news/sy176_eq66_check.py
  (.out; 22 min and ~7 GB with --recompute, ~2 min cached), code/news/sy176_eq66_audit_indep.py (.out; ~4 min).
- **Update 4 Dec (Session 79): data pilot, no error found; status unchanged (Claimed).** The 1452 printed trial
  coefficients (Lemmas C.15-C.17) parse cleanly from the PDF (484 rows x 3, blocks 462/462/528, all exact dyadics, two
  independent text extractions agree; four entries re-located by hand), and several printed counts reproduce exactly
  (Lemma 6.10: 230 tuples, 1150 terms; Lemma 6.6: 1528139 zero atoms, under our reading) together with the N_plain
  window of Lemma 6.10 (uses g, h, n only). No printed quantity depending on the coefficient VALUES was recomputed: the
  cheapest, eq. (66) I38/N_plain ~ 4.79866e-11, needs a new Lemma 6.9 contraction code (about 1-2 runs; for the 7 Dec
  review). Files: notes/sy176-data-pilot.md, code/news/sy176_coeff_parse.py (.out), code/news/sy176_coeffs.json.
- **Update 3 Dec (Session 77): two more spot checks, no error found; status unchanged (Claimed).** (i) The Thm 4.1 /
  Lemma 4.2 arithmetic (five printed ratios; least = 1 + 5.94·10^-8 > 1.000000059356864) is consistent in exact rational
  arithmetic. (ii) Lemma 6.3 (directed Dickman cell enclosures) was read line by line and the printed recurrence verified
  numerically for m = 1-50 against independent Dickman values, with negative controls
  (code/news/sy176_lemma63_check.py, 12 PASS). The trial's 1452 coefficients are printed (Lemmas C.15-C.17), so a
  data-consistency check is possible in principle; a full reproduction would need a new 38-dimensional cell-step
  integrator. Scoping for the review: notes/sy176-scoping.md. This is a tiny part of the 324-page argument.

- **Update 7 Dec (Session 88): radial ceiling and piece masses; the project's 176 check stops here; status unchanged (Claimed).**
  The Lemma 7.4 ceiling ∫1{r ≥ 352699}F²/I (not printed in the paper) was computed exactly with the audited S80 contraction
  restricted to radial ranges (code/news/sy176_radial_ceiling.py, 12 PASS; notes/sy176-radial-ceiling.md): 0.10647, i.e.
  6556 × the printed V = 1.62e-5. Piece masses (Lemma 7.3): G1 0.0800, G2 0.0265; the printed rows are 5.9e-6 and 6.0e-4 of
  them, consistent. So V, and hence the margin, rests entirely on the Lemma 7.2 offender cover (K1/K2 marked-kernel
  integrals), which we did not recompute (beyond the review's budget). One program only for the restricted masses
  (ingredients independently audited in S80). Needs outside expert review: yes; the open items are listed in
  notes/sy176-margin-map.md (J5, H5, fn, V/G2 rank) and in the review's section 7.
## 2026-12-02 (Session 72) — (minor) Sign misprint in Harcos's thesis, Thm 1.3 (arXiv:math/0305299v1, p. 12): the Duke–Friedlander–Iwaniec main term for Σ τ(n)τ(n+h) is printed with +2γ where −2γ is right
- **What.** In the main term of the shifted divisor problem as quoted in G. Harcos, *New bounds for automorphic L-functions*
  (Princeton thesis), Thm 1.3, the constant λ_aq = 2γ + log(aq²/(a,q)²) should read −2γ + log(aq²/(a,q)²). Its q = 1 term
  alone would give τ mean density log x − 2γ, contradicting Dirichlet's Σ_{n≤x} τ(n) = x log x + (2γ − 1)x + O(√x); the thesis
  fixes τ by Σ τ(n)n^{-s} = ζ(s)². The a- and q-dependence is right.
- **Why it matters (little).** A typo in a widely read thesis; no result of ours or of the literature we use depends on it.
  Whether Duke–Friedlander–Iwaniec's own paper has the same sign is undetermined (not opened).
- **Evidence label.** Proved here (elementary) + Computed (code/parity/shifted_conv_check.py §B: the −2γ main term matches the
  computed sums to within 0.92·X^{2/3}; the printed sign is off by 28–36%; the auditor's independent check of Σ τ(n)e(n/q)
  for q = 1, 3, 5, 7, 12 agrees). Found by the helper card notes/parity-attempts/2026-12-02-shifted-convolutions.md, confirmed by a
  fresh-context audit (page image inspected to rule out a lost minus sign; ~97% certain).
- **Needs outside expert review:** low priority (typo-level). Not a breakthrough; twins untouched.

## 2026-12-01 (Session 71) — (minor) Stadlmann's Lemma 24 (arXiv:2309.00425v3, App. A, p. 42) is false as printed without an upper bound on the h-range; harmless in every use we found
- **What.** Lemma 24 (a completion bound) assumes only B ≥ qM^{-1+ε} on the h-range. Its φ_H is a discrete sum, periodic in h
  mod q, so for B ≥ q residue classes are counted more than once. With q = 1, B = 1 (inside the printed hypotheses once M → ∞)
  the right side is exactly 3 times the left side. It holds up to the error term for B ≤ q − qM^{-1+ε}; B ≤ q/2 (the form used in
  Polymath8a Lemma 4.9's proof) suffices. Also: a misprint in (A.5) ((n+ℓr, q2) should be (n+ℓr, q0q2)) and an unstated
  M ≥ (log x)^C for the error term.
- **Why it matters (little).** In the only place where OpenAI's 186 paper [8] relies on it (through [19] Lemma 3 → Lemma 26),
  B/q ≍ x^ε/M (exact check A4c: ratio in (1/8, 1]), far inside the valid range. No number changes. Same run: two misprints in
  Polymath8a §5.3 (p. 47 "support of β" should be α; p. 45 "case (i)" should be (iv)), and one in Baker–Irving arXiv:1505.01815v1 p. 6 (31ε should be 33ε),
  each confirmed by a fresh-context audit.
- **Evidence label.** Computed (code/oai186_stadlmann_L23_24_check.py: 26 checks, 0 failures, 8 negative controls) + Literature
  reading (AI). Card: notes/oai186-stadlmann-L23-24-check.md (fresh-context audit: 0 errors, 0 gaps, 2 overstatements (one
  sharpened the fix to B ≤ q − qM^{-1+ε}), 2 slips, 2 style; applied).
- **Needs outside expert review:** yes (low priority; typo-level). Not a breakthrough; twins untouched.

## 2026-12-01 (Session 69) — (minor) A small gap in the proof of Polymath8a's Cor. 4.16 (arXiv:1402.0811v3, p. 37); the statement is unaffected; not an error in any result
- **What.** Under Polymath8a's own convention (p. 24: reduce a rational phase mod p as a function, then evaluate; forced by the
  q → q/(f,q) step of Prop. 4.12), the CRT identity e_{d1}(c1/(n+l1)) e_{d2}(c2/(n+l2)) = e_q(f(n)) used in the proof of Cor. 4.16
  fails on the residue class n ≡ −l1 (mod p) for each shared prime p with l1 ≡ l2 (p) and c1q/d1 + c2q/d2 ≡ 0 ≢ c1q/d1 (p)
  (left side 0, right side 1). Worked example: d1 = d2 = 5, c = (1, −1), l = (0, 5), n ≤ 1000: 800 vs 1000.
- **Why it matters (little).** The statement of Cor. 4.16 is unaffected (Proved here, sketch): inclusion-exclusion over the
  degenerate primes gives progression sums handled as in the d > 1 case; the main term is bounded by Lemma 4.8 on the true product.
  OpenAI's 186 paper ([8], Lemma A.3) uses the same mask-expansion technique. Whether the configuration occurs in Polymath8a's own
  applications (pp. 53-56) was not checked.
- **Evidence label.** Proved here (exhaustive local check for p ≤ 13; the worked example recomputed by an independent auditor) +
  Computed (code/oai186_masked_qvdc_check.py, 63 checks, 0 failures, 7 negative controls). Card: notes/oai186-masked-qvdc-check.md
  (fresh-context audit: 0 errors, 0 gaps in [8], 2 overstatements, 3 slips, 1 style; applied).
- **Needs outside expert review:** yes (low priority; typo-level for the literature). Not a breakthrough; twins untouched.

## 2026-11-30 (Session 68) — Probable omitted step in Stadlmann's preprint (arXiv:2309.00425v3, Lemma 6, pp. 15-16), already repaired in OpenAI's 186 paper; not an error in any result
- **What.** In Stadlmann's Lemma 6 the Fourier weights depend on d (their moduli contain d, since r = d·r1), but the proof moves
  the h-sums outside |Σ_d …| as if they did not. Two independent AI readings (helper card and fresh-context audit) found no implicit
  step on pp. 15-16. OpenAI's 186 paper ([8] App. A.4) handles it with a Taylor separation, and the derivative size it needs
  checks out. Also confirmed: a logically empty region in Stadlmann Lemma 19(6) (α4 < α3 and α4 ≥ α3), corrected in [8]
  footnote 3, and a misprint in Baker–Irving arXiv:1505.01815v1 p. 5, corrected in [8] footnote 1.
  Later the same run (App. A.6 card, audited): two more Stadlmann misprints, p. 38 (Buchstab cutoff x for 2x; [8] footnote 2)
  and (4.2) (range stops at α1 < 0.5); both carry mass O(x/log² x), so Stadlmann's mass bounds are unaffected.
  Also (Lemma A.3 card): Polymath8a (arXiv:1402.0811v3) Cor 4.16 (first bound) is false as printed when N < d (e.g. d = q, any fixed N ≥ 2); [8] adds
  N ≥ d and checks it in every use. Stadlmann's two mass integrals were recomputed rigorously (arb; audit cross-check by Monte Carlo and nested quadrature): 2.42e-7 and 9.09e-6, under
  the stated 3e-7 and 1e-5 (notes/oai186-mass-A3-check.md).
- **Why it matters.** The project's 240 bound is conditional on Stadlmann's analytic inputs; this is the kind of point an expert
  should confirm is routine. It does not change any number.
- **Evidence label.** Literature reading (AI), with exact checks of the derivative size (code/oai186_appA4_check.py, 54 checks).
  Files: notes/oai186-appA4-check.md, notes/oai186-distinputs-check.md.
- **Needs outside expert review:** yes (low priority; most likely a routine omission). Not a breakthrough; twins untouched.

## 2026-11-30 (update, Session 68) — The OpenAI two-point Chowla preprint (flagged as news in Session 51) is now located and its mechanism read: it uses multiplicativity of BOTH factors at the key step, so it says nothing about twin primes
- **What.** OpenAI, "Ordinary two-point correlations of multiplicative functions" (Sept 24 2026, 87 pp., github.com/openai/math item 007;
  produced by an internal OpenAI model; with a Lean formalisation of scope described in lean/docs/007.md). Claims the ordinary
  (Cesàro) two-point Chowla conjecture, Σ λ(L1(n))λ(L2(n)) = O(X/(log X)^c) with absolute c > 0, and binary corrected Elliott when
  one factor is uniformly nonpretentious. Route card notes/parity-attempts/2026-11-30-openai-two-point-chowla.md (attempt C of the
  30 Nov review; fresh-context audit 0 errors, 1 gap, 3 overstatements, 4 slips; applied).
- **Why it matters.** If correct, our notes calling two-point Chowla "open" are out of date (already noted in Session 51). For twins:
  the argument's only contact with the correlation is a dilation identity f1(dm)f2(d(m+h)) = f1(d)f2(d) f1(m)f2(m+h), which needs
  both factors multiplicative; Λ fails it at the first line. The audit adds: no theorem can leave the second factor arbitrary
  (f2(n) = conj f1(n−h) gives full correlation). So the twin prime problem is untouched.
- **What has been checked.** Only the location of the mechanism (pages, quotes, definitions, absence of entropy decrement /
  Type II / BV), by a helper agent and a fresh-context auditor. **The correctness of the 87-page proof has NOT been checked.**
  Evidence label: Literature reading of a Claimed preprint.
- **Needs outside expert review:** yes (correctness of the preprint). The twin prime conjecture remains open.

## 2026-11-30 (update, Session 67) — Lü–Wang–Wu check closed with a consolidated report; wording corrected; the mechanism needs about 10^3 auxiliary primes, so nothing small (and nothing about twins) follows
- **What.** notes/lww-check-report.md (136 lines): one table of every part of LWW's proof (18 checking cards, each with
  a fresh-context audit), the open points, the parity map and questions for an expert. New route card
  notes/parity-attempts/2026-11-30-lww-minimal-K.md (audited): the number K of auxiliary prime sets enters only through
  (J+1)^{-K}, J = ⌊L^{0.01}⌋, so LWW's Theorem 1 needs K above about 1100 and our S39/S40 consequence about 1300
  (Heuristic retunes: of order 15-20); K = 1, 2 are out within the mechanism, and twins are K = 0.
- **Wording correction (weekly review of 30 Nov).** The Session 65 entry below says a complete check finding no error is
  "significant evidence that the claim holds". That is too strong for a check done entirely by AI agents. The right
  wording is: no error found by an AI line-by-line check; needs outside expert review.
- **Also for an expert (rung 186, not a breakthrough).** Our reading that [OAI 186, Prop. 4.6] needs only a strict
  margin > 0 (so the loss could be up to 12.8% larger and the claimed DHL[40,2] would still follow), and this run's
  finite-band check (§4.2.4, Lemma 4.4; proved relative to stated inputs, audited) and Lemma 2.8 check (119 exact checks),
  are all readings or computations by AI agents. 186 stays Claimed and not adopted. One error of OURS fixed: our notes had
  misread criterion (4.25); no computation used the misread form.
- **Evidence label.** Literature reading + Proved here relative to stated inputs + Computed (scripts
  code/parity/lww_K0_check.py, code/oai186_finite_band_check.py, code/oai186_lemma28_check.py).
- **Needs outside expert review:** yes. Nothing about twin primes; the conjecture remains open.

## 2026-11-30 (update, Session 66) — Lü–Wang–Wu: Theorem 2 (each sign of μ(p+2) on half of the squarefree shifted primes) also checked; still no error found
- **What.** Section 6 (Prop. 6.1, the squarefree count Σ_p μ²(p+2) log p = A_2 x + O(x/L^B), and the deduction of
  Theorem 2 from Theorem 1) carded and audited: notes/parity-attempts/2026-11-30-lww-s6-thm2.md (+ -audit.md:
  0 errors, 0 gaps, 1 overstatement and 3 slips in our card, applied). Only typos in LWW.
- **Why it matters.** With this, every step of both main theorems of LWW has a route card and an adversarial audit,
  relative to standard inputs. Same caveats as the Session 65 entry below (unread cited sources, reading R1 of p. 54,
  argument-only box steps, all checks by AI agents). Theorem 2 is an elementary consequence of Theorem 1; it adds no
  new risk and no new evidence about the hard part.
- **Evidence label.** Proved here relative to Theorem 1, Siegel–Walfisz and the PNT; Computed (script
  code/parity/lww_s6_thm2_check.py, 23 checks, 5 controls).
- **Needs outside expert review:** yes (as before). Nothing about twin primes.

## 2026-11-29 (update, Session 65) — Lü–Wang–Wu (arXiv:2610.20242v2): our line-by-line check now covers every step of their proof of Theorem 1 (Σ_{p≤x} μ(p+2) = o(π(x))); no error found
- **What.** This run carded and audited the last pieces: Section 5.1 (Lemmas 5.1-5.2), Section 5.2 (Prop. 5.3, the
  major-arc bound), Section 5.3 (the proof of Theorem 1) with Prop. 2.3 (removal of the auxiliary weight), Prop. 2.2
  (character–Mellin estimate for sifted μ) and Prop. 3.1 (Type I). With the Section 4 and Appendix A cards of Sessions
  53-64, every step from Vaughan's identity to Theorem 1 has a route card and a fresh-context adversarial audit.
- **Why it matters.** LWW claim the first unconditional parity-breaking statement of this kind for a shifted-prime
  correlation (μ(p+2)). A complete check finding no error is significant evidence that the claim holds. It still says
  nothing about twin primes: the mechanism needs multiplicativity of the target at p+2, which Λ(p+2) lacks (parity
  paper, Section 6.4).
- **Evidence label.** Literature (LWW read in full in the parts listed) + "proved here relative to standard inputs":
  Bombieri–Vinogradov and Siegel–Walfisz/Siegel for μ, Matomäki–Shao–Tao–Teräväinen Lemma 3.9(ii) (Vinogradov–Korobov),
  the Weil/Estermann Kloosterman bound, the mean value theorem for Dirichlet polynomials, Matomäki–Radziwiłł Lemma 8,
  the derivative tests, Mertens, PNT. Scripts check the finite and algebraic steps; the analytic estimates are argument.
- **Checked.** Today's six cards: 2026-11-29-lww-s51-lemmas51-52, -s52-prop53, -s53-prop23, -prop22, -prop31 (and the
  G3 controls are unrelated, bound work). Audits found 0 errors in LWW; errors and overstatements found in OUR cards were
  fixed. LWW items found: terse places, misprints (e.g. L^{−A} for L^{−A′} in (5.32)), and one argument that works only
  if [6, Thm 8.4] has its printed shape (Range 3 of (5.5); we supplied a standard replacement, choosing k by subrange).
- **Not checked.** The cited sources we could not open (Montgomery–Vaughan 1974, Iwaniec–Kowalski, Murty–Vatwani 2018);
  the proofs of the standard inputs; the reading R1 of the p. 54 operator weights (supported by p. 49, not stated by
  LWW); the argument-only box/IVT steps of Section 4; Section 6 (Theorem 2). All checks were done by AI agents in
  this project, not by a human expert.
- **Files.** notes/parity-attempts/README.md (Sessions 53-65 entries) and the cards named there.
- **Needs outside expert review:** yes. This is a pointer, not a verification of a 75-page paper; LWW is still
  unrefereed (v2, no v3 as of 29 Nov 17:35 UTC).

## 2026-11-24 (update, Session 52) — Downgrade of the Session 51 news flag: Lichtman's v1 proves binary Chowla (Thm 1.1) in full, but writes no proof of his μ(p+2) theorem (Thm 1.2), so it is not yet a written re-proof of Lü–Wang–Wu
- **What.** Read Lichtman, arXiv:2611.28392v1 (same SHA-256), §§3, 6-8 and the proof of Prop. 7.1. (1) His Type II estimate
  uses the target μ(mn+1)φ(mn+1) only through boundedness, sign-multiplicativity at the active primes (the Ramaré identity
  (6.5)) and, for Type I, Bombieri–Vinogradov: the same three properties P1-P3 we found in LWW (Session 50). All Type II
  cancellation comes from the Möbius factor of the rough source variable (major arcs, Prop. 8.1 = LWW Prop. 2.2); the minor
  arcs use none. "Only one rough variable" is a source-side relaxation, so our location of the parity-sensitive step is
  unchanged. (2) The 36-page v1 proves Theorem 1.1 (μ(n)μ(n+1)) only. Theorem 1.2 (Σ μ(p+2), the LWW refinement) and
  Theorem 1.3 rest on one sentence, "the same proof method also establishes a companion result" (p. 2); the prime-source
  decomposition that Prop. 7.1 would need (a rough coefficient of the form μ(m)R_z(m)…) is not written.
- **Why it matters.** Session 51 called Lichtman "the first strong outside evidence that LWW's main claim holds". That was
  too strong: v1 is independent evidence for the shared Type II machinery and for binary Chowla, not a written re-proof of
  LWW's shifted-prime theorem. The LWW flag stays open, with the same first unresolved step (LWW Prop. 4.2).
- **Evidence label.** Literature (read in v1; pages in the card) plus a toy exact check of the Ramaré identity
  (code/parity/lichtman_ramare_check.py). Not an error found in either paper.
- **Checked.** §§6-8 and Prop. 7.1's proof read; whole extract searched for any proof of Thms 1.2-1.3; fresh-context audit
  (see the card). **Not checked:** §§9-11 (minor arcs), Lemma 5.4, Prop. 8.1's "follows from their proof".
- **Files.** notes/parity-attempts/2026-11-24-lichtman-prop71-target.md. **Needs outside expert review:** yes (as for the
  whole LWW flag).

## 2026-11-24 (Session 51) — News: an independent expert sharpens Lü–Wang–Wu's theorem (strong outside evidence that it holds; not a check by us), and binary Chowla is reported resolved
- **What.** (1) Lichtman, arXiv:2611.28392v1 (20 Nov 2026), Thm 1.2 (p. 2): sum_{p<=X} mu(p+2) << pi(X)/(log X)^{1/2-eps},
  "a quantitative refinement of Lü, Wang, and Wu" (he cites their v1). The method replaces LWW's averaged weights by an
  exact partition into prime intervals and uses that only one Type II variable needs to be rough (p. 3, his Prop. 7.1).
  (2) The same paper states (p. 1) that the two-point (Cesàro) Chowla conjecture "was recently resolved ... by OpenAI"
  (OpenAI Math Release preprint, Sept 2026, 87 pp.; we have not found or read it) and proves sum mu(n)mu(n+1) <<
  X/(log X)^{1-eps} (Thm 1.1). (3) Gou–Wang–Xu, arXiv:2611.18825v1 (13 Nov): the Hardy–Littlewood prime-pair asymptotic
  under RH plus a Ratios Conjecture (after S. Lee, arXiv:2610.32672v2), and, unconditionally, prime-pair asymptotics in
  F_q[T] for every fixed odd q > 10^200, including prime fields q = p (Thm 1.6, p. 4; new for q = p, p^2 by their account).
- **Why it might matter.** (1) is the first outside expert work that re-proves and improves LWW's claimed parity-breaking
  theorem; it shifts the LWW flag towards "probably correct" (still unrefereed and AI-assisted). Our location of the key
  step (P2 => T3 small) should be compared with his Prop. 7.1. (2) If correct, statements in our notes and papers that
  call two-point Chowla open are out of date. (3) Conditional twin-prime asymptotics from L-function ratio statistics are
  consistent with the parity paper's position (parity limits sieves, not conjectural L-function inputs); none of this
  proves anything about twin primes over Z unconditionally.
- **Evidence label.** Claimed (unrefereed preprints; we read only the introductions, pages cited in notes/news-2026-11-24.md).
- **Checked.** Abstracts and pp. 1-3 (Lichtman), pp. 1-6 (Gou–Wang–Xu), SHA-256 recorded. **Not checked:** any proof; the
  OpenAI preprint (not located); Lee's paper beyond its abstract.
- **Same run, our own check.** Route card notes/parity-attempts/2026-11-24-lww-prop53-twist.md: LWW Prop. 5.3's proof
  accepts a twist by a fixed character (so mu*chi is covered, in outline, if their Props. 4.2 and 5.3 hold); thinning
  the auxiliary primes survives every use found, but Prop. 4.2 was only searched, not read line by line. Fresh-context
  audit: no errors. No error in LWW found.
- **Files.** notes/news-2026-11-24.md. **Needs outside expert review:** yes (as for the whole LWW flag).

## 2026-11-24 (Session 50) — Update to the Lü–Wang–Wu flag: which properties of μ their argument uses as the target, and a fake target that fails only one of them (locates the step further; not an error found)
- **What.** Reading arXiv:2610.20242v2 for every use of the target μ(n+2): Sections 2-3, p. 15, (4.6) and the removal
  of W on p. 70 use only (P1) |f| ≤ 1, (P2) a fixed sign f(pv) = σ f(v) at the auxiliary primes in
  R = (exp(L^{1/10}), exp(2L^{1/5})], and (P3) Bombieri–Vinogradov with zero main term to moduli x^{2/5+o(1)}
  ((3.1), p. 13). Props. 2.2 and 5.3 concern the prime variable, not the target. λ passes after routine changes.
  μχ and Remark 1's "general bounded multiplicative f" are not covered verbatim; a split by residue classes mod q₀,
  or pigeonhole thinning of the auxiliary primes, would reduce them to a twist of their Prop. 5.3, which we have
  not checked. A fake target g3' built from Λ(N−2) satisfies P1 and (heuristically) P3, and its correlation with
  the primes is about 1, but it fails P2. So, heuristically, all of the parity-breaking weight sits on
  "P2 ⟹ the Type II sum T₃ is small" (p. 15 + (4.6) + Props. 4.2 and 5.3), the same place found in Sessions 39-40.
- **Why it might matter.** It tells an expert exactly where to look: the fixed-sign step and their Prop. 4.2. It is
  consistent with LWW's own heuristics and implies no error by them. Nothing here concerns twins.
- **Evidence label.** Literature (read in v2, pages cited in the card) plus Heuristic (P3 for the fake targets;
  numerical toy checks in code/parity/lww_mu_vs_lambda.py).
- **Checked.** A fresh-context adversarial audit re-read the PDF (SHA-256 matched) and re-ran the script with
  identical output. It found 1 error (the q = 1 Type I term of the fake target does not vanish; it is small only by P3,
  heuristically), 2 gaps and 4 overstatements; all were applied. **Not checked:** LWW Props. 4.2 and 5.3, and whether
  Prop. 5.3 accepts a character twist or thinned prime sets.
- **Files.** notes/parity-attempts/2026-11-24-lww-mu-vs-lambda.md, code/parity/lww_mu_vs_lambda.py (.out).
- **Needs outside expert review:** yes (as for the whole LWW flag).

## 2026-11-23 (Session 47) — (minor) Green, arXiv:1604.04481v4, p. 2: the example showing that his Theorem 1.1 needs prime moduli is misprinted
- **What.** Green writes that Theorem 1.1 fails without the restriction to prime moduli, "as may be seen by taking
  f(n) = (−1)^n μ²(n)", whose mean is "very small". As printed the function is not multiplicative (its value at 1 is −1);
  the multiplicative variant (−1)^{n+1} μ²(n) has mean 2/π², not a small number. The point itself survives: for
  (−1)^{n+1} μ²(n) the theorem does fail for even moduli (class means 0.81 for a = 1 and −0.40 for a = 2 mod 2018 and
  20014, against the global mean 0.2026).
- **Why it might matter.** It doesn't, beyond a misprint. No result in the paper depends on it.
- **Evidence label.** Literature (read in v4) plus Computed (code/parity/green_example_check.py, N = 4·10⁶).
- **Checked.** Found by the fresh-context audit of the Session 47 route card and confirmed by the card's author. The
  journal version was not checked.
- **Files.** notes/parity-attempts/2026-11-23-granville-shao-level-half.md. **Needs outside expert review:** no (typo-level).

## 2026-11-21 (Session 40) — Update to the Lü–Wang–Wu flag: the Session 39 gap is closed in outline; the strong consequence now rests only on their Prop. 4.2 and Prop. 5.3 (a red flag for those, not an error found)
- **What.** Session 39 left one gap: the main term of the modified count. This run closes it in outline without computing
  main terms by hand. LWW's Type I sums (Section 3) use the target only through its sums in reduced residue classes to
  moduli up to x^{2/5+o(1)}, and their Type II bound does not see the target at all. So one can compare the target
  with a sieve model f = kappa_D 1_{(h,P(D))=1}: it has the same distribution in progressions as the primes, and its count
  is computed directly as 2 C_2 x (C_2 the twin-prime constant). If LWW's Prop. 4.2 and Prop. 5.3 hold, then
  >> x/(log x)^2 primes p in (x, 2x] have p + 2 = a·l, l prime, a a product of K primes each at most exp(2(log x)^{1/5}).
  Hence P^+(p+2) >= p·exp(-2K(log p)^{1/5}) infinitely often. Unconditionally only P^+(p+2) > p^{0.677} is known; exponents
  near 1 are known only under Elliott–Halberstam, and the cofactor here is smaller than even that argument gives.
- **Why it might matter.** It makes the Session 39 observation a complete conditional implication: either LWW's Type II
  estimate proves much more than they claim, or it fails. An expert should check Prop. 4.2 (about 45 pages) and
  Prop. 5.3 first. Nothing here brings twin primes closer (twins are the case K = 0, where nothing is gained).
- **Evidence label.** Proved here in outline, conditional on LWW Prop. 4.2 and Prop. 5.3 (Claimed). The classical inputs
  are Bombieri–Vinogradov and the fundamental lemma.
- **Checked.** A fresh-context adversarial audit read LWW Sections 2-5 line by line. Findings 1-3 hold. It corrected
  the prime count (x/L^2, not x/L) and the wording of the comparison with EH, and found two errors and one gap in a side
  remark (the fake target 1_S), which has been rewritten. Exploration: real primes behave like the random model for that
  side test, so it gives no contradiction. **Not checked:** LWW Prop. 4.2 and Prop. 5.3 themselves.
- **Files.** notes/parity-attempts/2026-11-21-lww-main-term.md, notes/parity-attempts/2026-11-20-lww-orbit-test.md,
  notes/sources-lww26.md, code/explore/fake_target_density.py.
- **Needs outside expert review:** yes.

- **Jerry's decision (23 Nov 2026, 19:45 UTC, via the coordinator session):** Jerry has seen this flag and approved ONE short LWW subsection in the parity paper (v1.1), as specified in the weekly review of 23 Nov, section 4(a): at most about one page; what LWW claim (Claimed); the structural reading; the Sessions 39-40 conditional implication labelled "Proved here in outline, conditional on [LWW] Prop. 4.2 and Prop. 5.3"; the comparison with 0.677; "does not give twins (K = 0)". The other two conditions still apply before release: a literature check that the transfer is not already remarked (LWW v3 if it exists, or elsewhere), and neutral wording (a consistency observation, not an error found).
- **Update (Session 49, 23 Nov 2026):** released as Section 6.4 of the parity paper v1.1 (refrozen). Release conditions met: LWW still v2 (no v3, no public comment found; notes/sources-lww26.md); neutral wording ("a consistency observation ... not an error found ... unless our outline has a gap"); a fresh-context adversarial audit (notes/audit-parity-v11.md) found one real error in the draft's wording (the Type II bound holds for targets of the form prod V_i^{-1} sum_{a|N} g(N/a), not for every bounded target; the conditional implication itself was confirmed) plus mis-citations, all fixed. 0.677 is cited only as quoted by Li and Ding-Wang (Baker-Harman not opened). The flag stays open: LWW Props. 4.2 and 5.3 still need an expert's check.

## 2026-11-20 (Session 39) — Update to the Lü–Wang–Wu flag: their Type II estimate, if correct, would also give an Elliott–Halberstam-strength theorem they do not state (a red flag for their Prop. 4.2, not an error found)
- **What.** Reading Section 4.1 of arXiv:2610.20242v2: after writing n + 2 = a h with a a product of K auxiliary primes,
  the authors apply Cauchy–Schwarz over h and discard mu(h) ((4.6)); the remaining quantity Q_Y does not involve the
  target, and the saving comes from Prop. 4.2 plus a major-arc bound (Section 5). Replacing mu(h) by Lambda(h) costs only a
  factor (log x)^{1/2}, so the same estimate would give infinitely many primes p with p + 2 = a·l, l prime, a = x^{o(1)},
  i.e. the largest prime factor of p + 2 exceeds p^{1-o(1)} infinitely often. The best unconditional exponent in print
  is 0.677 (Baker–Harman 1998; 0.679 claimed by R. Li, arXiv:2508.18285v3, who writes that even 0.678 "seems impossible
  without any new things"); exponents near 1 are known only under Elliott–Halberstam.
- **Why it might matter.** Either LWW's Type II estimate (Prop. 4.2, about 40 pages) is an even larger breakthrough than
  they claim, or it fails. This is where an expert should look first. It does not bring twin primes closer: the twin case
  is K = 0, where the argument gains nothing.
- **Evidence label.** Proved here in outline, conditional on LWW's Prop. 4.2 and Section 5; one gap left open (the Type I
  main term of the modified sum must be computed; it needs Bombieri–Vinogradov for mu averaged over the auxiliary
  moduli). Literature values opened in arXiv:2508.18285v3 and arXiv:2510.04026v2.
- **Checked.** A fresh-context adversarial audit (helper agent, read LWW pp. 1-20 and 61-71) confirmed the structural
  reading and the conditional implication, found one wrong justification (fixed) and the main-term gap; one point of
  disagreement (on parity) is recorded in the route card. **Not checked:** LWW's Prop. 4.2 itself.
- **Files.** notes/parity-attempts/2026-11-20-lww-orbit-test.md, notes/sources-lww26.md, lean/TwinPrimes/Orbit.lean.
- **Needs outside expert review:** yes (both the preprint and this consistency observation).

## 2026-11-20 (Session 38) — A 2026 preprint claims a proof of a standard parity-problem model case: sum_{p<=x} mu(p+2) = o(pi(x)) (Lü–Wang–Wu, arXiv:2610.20242)
- **What.** G. Lü, Z. Wang, J. Wu, "On the Hardy–Littlewood–Chowla conjecture", arXiv:2610.20242 (v1 14 Oct 2026, v2 19 Nov
  2026, 75 pp.). Theorem 1 claims that the Möbius function cancels on the shifted primes p + 2 (Hildebrand's 1989
  conjecture, which they call "a well-known model case for the parity problem in sieve theory"); Theorem 2 claims that
  mu(p+2) = +1 and = -1 each occur for half of the primes with p + 2 squarefree. Their Remark 1 says the method should also
  give the Liouville version (not done there). Their Remark 4 cites an OpenAI release of 6 Oct 2026 claiming infinitely
  many primes with mu(p-1) = 1 (not opened by us).
- **Why it might matter.** Until now this was known only on average over the shift (Lichtman 2022, Lichtman–Teräväinen
  2022). If correct, it is parity-breaking for a binary problem with a prime variable. It does NOT give twin primes:
  the twin problem needs Lambda at both places, and the mechanism (as far as we read it: auxiliary small prime factors
  of n + 2 via the multiplicativity of mu, then Cauchy–Schwarz and a counting problem for b m n - a r s = 2(a - b)) has no
  analogue for Lambda(n+2). In our reformulation (parity paper, Prop. ss-split) the twin asymptotic would still need a
  saving of a full log x and uniformity over many progressions.
- **Evidence label:** Claimed (preprint). We read Sections 1, 2.2-2.3, 4.1 and the statement of Prop. 4.2 (notes in
  notes/sources-lww26.md); the 70 pages of proof are not checked. Computed sanity check only (not a verification):
  code/parity/lww_numerics.py gives sum_{p<=x} mu(p+2)/pi(x) = -0.000060 and sum lambda(p+2)/pi(x) = -0.000126 at
  x = 10^9, and the two counts of Theorem 2 within 0.01% of the predicted (1/2)(0.74791...) pi(x).
- **What changed here.** Parity paper v1.0.1 (status note only): the places that called this problem open now say
  "Claimed in [LWW26], not verified here".
- **Needs outside expert review:** yes, for the preprint itself. This is not our result. An expert's opinion on whether the
  Type II argument (Section 4) is sound would decide how the parity paper should describe it.

## 2026-11-16 (Session 26) — (minor) Pintz's 2010 parity-sensitive theorem improved from 16 to 12 with Maynard weights (probably folklore)
- **What.** J. Pintz (arXiv:1004.1065v1, 2010) proved that some even d with 0 < |d| <= 16 has lambda(p+d) = -1 for infinitely
  many primes p (lambda = Liouville), a statement that sidesteps the parity barrier. Redone with Maynard's weights, the same
  argument needs only theta M_k > 1 instead of the GPY condition, so 5-tuples suffice under Bombieri-Vinogradov
  (M_5 >= 1417255/708216, Maynard 2015 (8.17)), giving 0 < |d| <= 12. Also 0 < d <= 14 (Pintz 18), and better conditional
  thresholds (0.72154 / 0.60752 / 0.54230 against Pintz's 0.729 / 0.616 / 0.554).
- **Why it might matter.** Only as a small, honest improvement of a published parity-sensitive result, and as a test of the
  parity paper's criterion (it predicts exactly this: the disjunction is reachable, a single prescribed d is not). It says
  nothing about lambda(p+2) alone and nothing about twin primes.
- **Evidence label:** Proved here (parity paper v0.11, Thm. thm:pintz-maynard, Cor. cor:pintz12); the ratios are Computed
  and agree exactly between two independent programs (code/parity/pintz_maynard.py, code/parity/pintz_maynard_check2.py).
  Fresh-context adversarial audit: notes/audit-parity-v011.md.
- **Not checked:** whether this is already in the literature. Three web searches found no improvement of Pintz's 16, but
  someone (Pintz himself, or a survey) has very likely noted it after 2013. No MathSciNet / citation search.
- **Needs outside expert review:** only a literature question (is it known?). Most likely folklore.

## 2026-11-15 (Session 24) — (minor) Debouzy, "Twins almost prime under a Elliott-Halberstam's conjecture": the main constant appears to be off by a factor 2 (qualitative result unaffected)
- **What.** N. Debouzy, arXiv:1907.06393v1 (2019; no journal version found). Theorem 0.2 and Corollaries 0.3, 2.7 state, under an EH-type
  conjecture, that the twin-prime sum plus a localised semiprime sum equals 2 S_2 X (1+o(1)), with S_2 = prod_{p>=3} p(p-2)/(p-1)^2 = 0.66.
  The constant should apparently be 4 S_2. (a) For nu1 = nu2 = 1 her Cor. 2.7 gives sum Lambda(n+2) Lambda_2(n) ~ 2 S_2 X log X,
  but Bombieri's theorem (as quoted by Ford, arXiv:math/0401215v1, (1.3), H = 2 S_2) gives 4 S_2 X log X. (b) Her eq. (65) takes the
  local-factor product over 3 <= p <= z, dropping the p = 2 factor (1 - 0)/(1 - 1/2) = 2. If her coprime-to-2 convention is meant
  to remove p = 2, the model sum of 1 over odd n has density 1/2, not the 1/d used, and the same factor is lost. (c) Her own text
  says sum Lambda(n)Lambda(n+2) ~ S_2 X "as a consequence of Hardy-Littlewood", while the standard prediction, which she
  also uses (Pi(X) = 2 S_2 X / log^2 X), is 2 S_2 X.
- **Why it might matter.** Only as a correction of a constant in a preprint. Her conclusion (infinitely many twins almost prime
  under EH) does not change. It came up in this run's parity work (paper v0.9, Remark rem:debouzy).
- **Evidence label:** our reading of pp. 1-3, 36-37 (rendered pages checked), plus Heuristic numerics: code/parity/bombieri_twin_split.py
  gives (P+Q)/(2 * 2 S_2 (x log x - x)) = 0.968, 0.974, 0.975 at x = 1e6, 1e7, 3e7. This tends to 1 under the corrected constant and
  would tend to 1/2 under the printed one. A fresh-context adversarial audit tried to find a normalisation that makes the printed
  constant right and could not (verdict: CONFIRMED). The same audit found a bug in our script, now fixed; the fix moves the numbers
  further from the printed constant.
- **Not checked:** the rest of her proof; whether a later version exists outside arXiv; Bombieri's original papers (not opened).
- **Needs outside expert review:** no. It is a pointer to a likely slip in a constant, not a claim against the method.

## 2026-11-15 (Session 21) — (minor) Polymath8b, Proposition 6.5: one step of the printed proof is not justified (no result changes)
- **What.** In D. H. J. Polymath, *Variants of the Selberg sieve...* (arXiv:1407.4897v4, Prop. 6.5, p. 44), the bound
  M_{k,eps} <= k/(k-1) log(2k-1) is proved by Cauchy-Schwarz on fibres with the weight w_i = 1 - t_1 - ... - t_k + k t_i, followed by
  "integrating and summing". That last step needs w_i >= 0 also off the fibres used. This fails when t_1 + ... + t_k > 1: for
  example t_i = 0 and sum = 1 + eps give w_i = -eps. The same issue affects Remark 6.6 for a > 1/(1+eps). At eps = 0 the proof is fine.
- **Why it might matter.** Hardly at all. Nothing in Polymath8b depends on it; the authors use it only to say that the gains from
  enlarging the support are modest. A corrected argument gives (k/(k-1) + eps) log(2k-1). For small eps the scaling bound
  (1+eps) k/(k-1) log k (the endpoint a = 1/(1+eps) of their own Remark 6.6) is stronger anyway. At k = 2 the printed constant
  does hold, by this run's Theorem thm:k2.
- **Evidence label:** Proved here (our reading of the printed proof; parity paper v0.6, Remark rem:pm65). Found while working on
  this run's parity attempt; confirmed by a fresh-context adversarial auditor (notes/audit-parity-v06.md item 23: "the gap is
  real ... the corrected bound is right"; at k = 2 the point (0, 1+eps) breaks the needed inequality pointwise).
- **Not checked:** the journal version (Res. Math. Sci. 2014); whether the printed constant is true for all eps < 1 and k >= 3.
- **Needs outside expert review:** no. It is a pointer to a proof slip in a remark-level proposition.

## 2026-11-15 (bonus run) — (minor) Sawin–Shusterman, Theorem 4.5: two different saving exponents in one proof (most likely a harmless slip)
- **What.** In W. Sawin, M. Shusterman, *On the Chowla and twin primes conjectures over F_q[T]* (arXiv:1808.04001v2), the
  saving of Theorem 4.5 is stated as << |M_d|^{1 - beta/p} ((4.8), (4.35)). The proof on p. 22 says "we obtain a savings in each
  term of q^{(d-t')beta/2p} ... To obtain our desired savings of q^{d beta/2p}". So the exponent is beta/p in one place and
  beta/(2p) in the other.
- **Why it might matter.** Hardly at all. Every later use only needs some power saving proportional to 1/p. It came up while reading
  the paper for the parity paper (v0.5, Section sec:ss).
- **Evidence label:** Literature (read in arXiv v2, SHA-256 5b762a08...0e687). It was spotted by the helper and confirmed in the
  extracted text by an independent auditor (notes/audit-parity-v05.md).
- **Not checked:** the Annals of Math. (2022) version, which may already be corrected; whether either constant is the one the proof
  actually gives.
- **Needs outside expert review:** no. It is a pointer only, and most likely a typo.

## 2026-11-15 — Polymath8b Remark 8.1: the printed parity weight is identically zero (typo-level; no result changes)
- **What.** In D. H. J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*
  (arXiv:1407.4897v4, Remark 8.1, p. 70), the weight meant to block H_1 <= 4 in every window is printed as a product of
  (1 - lambda(n+i)lambda(n+i')) over 0 <= i <= i' <= H with (n+i,3) = (n+i',3) = 1 and i' - i <= 4.
  - As written it vanishes identically: the factor with i = i' is 1 - lambda^2 = 0.
  - Even with i < i' it vanishes for every n once H >= 4, because the positions prime to 3 include even integers and contain
    a triangle of pairwise distances <= 4 (e.g. n+1, n+2, n+4 when 3 | n).
  - The intended weight (i < i', odd positions only, i.e. positions = +-1 mod 6, which form a path) works.
- **Why it might matter.** Only as a correction to a widely read remark (the authors "leave the details to the interested
  reader"). It came out of this run's parity attempt, which gives an exact criterion for when such weights exist
  (parity paper v0.2, Prop. prop:bipartite: the target graph must be bipartite; the printed graph has odd cycles).
- **Evidence label:** Proved here (elementary) + Computed (code/parity/bipartite_obstruction.py: printed weight 0 for all
  n < 20000; i < i' variant 0 for all n < 20000 at H = 4, 6, 8, 12, non-zero at H = 3; corrected weight non-zero and vanishing
  whenever two primes > 3 at distance <= 4 lie in the window).
- **What has been checked:** the printed formula in the arXiv v4 text extraction (the formula as quoted above); the triangle
  argument for each n mod 3 (coordinator and an independent fresh-context audit, notes/audit-parity-v02.md).
- **What has not:** the journal version (Res. Math. Sci. 1 (2014)) was not opened, so the slip may have been fixed there; no
  erratum search beyond the arXiv listing (v4 is the latest).
- **Needs outside expert review:** not really (elementary); worth a one-line note to the authors only if the journal version
  has the same text.

- **Update (15 Nov, coordinator):** the journal version (Res. Math. Sci. 1 (2014), Art. 12, Open Access, CC-BY; Remark 45 there) prints the same weight, 0 <= i <= i' <= H, so the slip is in the published text as well. A one-line note to the authors is reasonable; it changes no result.

## 2026-11-14 — Polymath8a Lemma 6.25 (and Cor. 6.26) is false as stated; repairable, no result changes
- **What.** The gcd factor $(a_2-a_1,n,r_1,r_2)^{1/2}$ in the hyper-Kloosterman correlation bound of
  D. H. J. Polymath, *New equidistribution estimates of Zhang type* (ANT 8 (2014); arXiv:1402.0811v3)
  is wrong when $r_1\ne r_2$ share a factor.
  - The correct factor, which is what the paper's own proof gives, is $(a_1t_2^3-a_2t_1^3,n,g)^{1/2}$,
    where $g=(r_1,r_2)$ and $r_i=gt_i$.
  - Song–Yue's eq. (49) (236 preprint) copies the wrong factor.
- **Evidence label:** Proved here (elementary), plus Computed.
  - An explicit family ($s=1$, $n=0$, $r_1=5g$, $r_2=7g$) has
    $|\mathrm{LHS}|=\frac1{35}\prod_{p\mid g}(p-1-1/p-1/p^2)$ exactly, while the lemma predicts
    $\ll(35g)^{1/2+\varepsilon}$.
  - The proof and the script are in `code/audit_sy236/pm8a_lemma625/`. The ratio grows from 0.014 to
    $8.3\times10^6$ over the first 13 primes $\ge 11$.
- **What has been checked:**
  - the exact statement, read in the v3 LaTeX source (the published text is identical);
  - the CRT factorisation, by brute force;
  - the identity $S(p)=p-1-1/p-1/p^2$, proved via Gauss sums and checked numerically for all primes $3\le p<60$;
  - the direct sum, for two values of $g$;
  - two earlier independent AI checks (audits D and F, `notes/audit-sy236-thm418/`).
- **What has not been checked:**
  - whether the error is already known: one extended web search found no erratum, and Polymath8a has
    no arXiv version after v3;
  - the downstream summation in Polymath8a §7 (Lemma 7.4) was checked by audit F, not re-derived by the
    coordinator.
- **Why it matters:** this is a genuine mis-statement in a widely cited paper. It changes no results,
  since the corrected factor gives the same final bounds. It is worth telling the Polymath authors and
  Song–Yue.
- **Needs outside expert review:** recommended before anything is sent or published, though the
  counterexample is elementary.

## 2026-11-13 — Charton et al. 212 draft: Table 3 caps vs Lemma 9.1 caps are inconsistent
- **What.** With the Table 3 caps, the variational criterion holds: $4.0027>4$ (two programs). With the
  different caps stated in Lemma 9.1, no polynomial in their own 846-dimensional space reaches $3.99$.
- **Evidence label:** Computed (ball arithmetic). The ceiling uses one program's Gram weights, checked
  at a random point.
- **Update (16 Nov 2026, Session 26):** since Session 24 the second exact program (capped_exact.py) also evaluates
  the random point and agrees exactly. The Gram certificate itself is still one program's; the random-point agreement is a
  probabilistic (Schwartz-Zippel) check of its weights, not a second derivation of the ceiling.
- **Status:** reported in the verification note as a located inconsistency for the authors to resolve,
  not as an error in their result.
