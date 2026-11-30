# Rung 186: do the distribution inputs of [8] (Cor 2.19 / Prop 2.12(iii), Prop 2.22) instantiate [15] Thm 2.8 and [19] Prop 1/Prop 2 correctly?

2026-11-30, Session 68, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed exactly (script below); **[Cl]** claimed in [8], or a source statement whose proof was not checked;
**[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM (formulation difference).

## What is checked

This card takes item 1 of "Next first unresolved implication" in `notes/oai186-dense-div-check.md`. It checks the
**interface** between [8] and its two distribution sources:

- (a) [8] Props 2.16 and 2.17, and Cor 2.19 with Prop 2.12(iii), against [15] (Polymath 8a): Def 2.1, Def 2.2,
  Claim 2.3, Def 2.6 (Type I/II/III), Lemma 2.7 (Heath-Brown reduction), Thm 2.8, Thm 2.4, Lemma 3.1, Rem 3.6.
- (b) [8] Prop 2.18 and Prop 2.22 (with Prop 2.21), against [19] (Stadlmann): Prop 1, §2.1.1, Cor 2, Prop 2,
  Lemma 18, Lemma 19.
- Every ladder row of [14] (1.15), 29 old and 43 new, and the inner-square parameters (4.15), are tested directly
  against the **source** hypotheses. The previous card `notes/oai186-lemma11-analytic.md` tested them against [8]'s
  restatements.
- The levels in (1.7), and which estimate each one needs.

Not checked: the proofs inside [15] and [19]; [8] App. A.4 (Prop 2.18), A.5 (Lemma 2.20), A.6 and Lemmas A.8/A.9
(the minorant on dense moduli). For A.4, only its claim and its needs are stated (see "App. A.4" below). Baker-Irving
[2] was not opened.

## Sources

Each PDF was fetched with curl on 30 Nov 2026 into its own new empty directory under `/tmp/claude-0/distinputs/`,
then read with `pdftotext -layout`. Pages with formulas were rendered with `pdftoppm -r 110` and read as images.

- [8] OpenAI, "Improved short gaps between primes",
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf, 39 pp.
  - SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`, the same as the earlier cards.
  - Pages used: p. 2 ((1.7) and the levels, text layer), p. 7 ((2.5) E_r, text layer), pp. 10-12 (Props 2.15-2.18,
    Cor 2.19, Lemma 2.20, (2.19)-(2.26), Props 2.21/2.22), pp. 12-13 (proof of Prop 2.22, footnotes 2-4), pp. 24-26
    ((4.11), (4.15), (4.16)), pp. 34-36 (App. A.4, A.5 start).
  - Rendered as images: pp. 10, 11, 12.
  - The bibliography (PDF p. 39) says: "[15] ... Numbered references use arXiv:1402.0811v3"; "[19] ... Numbered
    references use arXiv:2309.00425v3"; "[2] ... arXiv:1505.01815v1".
- [15] D.H.J. Polymath, "New equidistribution estimates of Zhang type", arXiv:1402.0811v3, 107 pp.
  - Fetched from https://arxiv.org/pdf/1402.0811v3. SHA-256
    `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c`, the same as the dense-div audit.
  - Pages used (PDF = printed): p. 5 (Def 1.2, the notation ⪅), p. 6 ((1.1) ∆), p. 8 (Def 2.1, (2.2), Def 2.2,
    Claim 2.3), p. 9 (Thm 2.4, Def 2.5), p. 10 (Def 2.6), p. 11 (Lemma 2.7, Thm 2.8, Thm 2.9), p. 12 (Lem 2.10),
    pp. 14-15 (Lemma 3.1), p. 23 (Rem 3.6).
  - Rendered as an image: p. 11.
- [19] J. Stadlmann, "On primes in arithmetic progressions and bounded gaps between many primes", arXiv:2309.00425v3,
  43 pp.
  - Fetched from https://arxiv.org/pdf/2309.00425v3. SHA-256
    `d356514b423fbd799642e53ed92cad434b084da3630f444a2cc90c084e9ea399`.
  - Pages used: p. 5 (Defs 1, 2), p. 7 (Prop 1, §2.1.1), p. 8 (Lemma 1, Cor 2), p. 9 (Prop 2, Lemma 2), p. 33
    (end of the proof of Prop 1), p. 34 (§4.1), pp. 34-35 (Lemma 18, Lemma 19).
  - Rendered as images: pp. 7, 8, 9, 34, 35.

Script: `code/oai186_distinputs_check.py`, run with `python3.13 -I`. Output: `code/oai186_distinputs_check.out`.

- **83 checks, 0 failures, 14 of them negative controls** (each fails as required). Runtime 0.5 s. [corrected in audit:
  was 81; the audit added 2 checks in section [F], see the Audit section]
- All arithmetic is exact `Fraction`.
- The source conditions are transcribed separately from [8]'s restatements, as functions `pm_*` and `st_*`. The
  script then compares the two.
- The ladder rows are rebuilt by `build()` from `code/oai186_lemma11_check.py`, imported by path. Its rows were
  audited in `notes/oai186-lemma11-analytic-audit.md`.

## Source statements used (all [Lit])

- **[15] Claim 2.3, MPZ^(i)[ϖ,δ]** (p. 8).
  - Ranges: 0 < ϖ < 1/4, 0 < δ < 1/4 + ϖ.
  - Setup: I ⊂ ℝ bounded, Q ⪅ x^{1/2+2ϖ}, a an integer coprime to P_I.
  - Statement: Σ_{q≤Q, q∈D_I^(i)(x^δ)} |∆(Λ1_[x,2x]; a (q))| ≪ x log^{-A} x.
  - Definitions: D_I^(i)(y) = S_I ∩ D^(i)(y) (2.2). S_I is the set of squarefree numbers with all prime factors in
    I. For bounded I, S_I is the set of divisors of P_I (Def 2.2). X ⪅ Y means X ≤ x^{o(1)}Y (Def 1.2).
- **[15] Def 2.6.** Standing ranges 0 < ϖ < 1/4, 0 < δ < 1/4 + ϖ, 0 < σ < 1/2. The class a (P_I) is primitive.
  - Type I^(i): x^{1/2−σ} ⪅ N ⪅ x^{1/2−2ϖ−c}, for some fixed c > 0.
  - Type II^(i): x^{1/2−2ϖ−c} ⪅ N ⪅ x^{1/2}, for some sufficiently small fixed c > 0.
  - In Types I and II, β is Siegel-Walfisz.
  - Type III^(i): ψ1, ψ2, ψ3 are smooth, with N_iN_j ⪆ x^{1/2+σ} and x^{2σ} ⪅ N_i ⪅ x^{1/2−σ}.
- **[15] Lemma 2.7** (p. 11). Hypotheses: 0 < ϖ < 1/4, 0 < δ < 1/4 + ϖ, 1/10 < σ < 1/2, σ > 2ϖ, and Type I^(i),
  Type II^(i), Type III^(i) all hold. Conclusion: MPZ^(i). Lemma 3.1 (p. 14) is where 1/10 < σ comes from.
- **[15] Thm 2.8** (p. 11, image). Here ϖ, δ, σ > 0.
  - (i) 54ϖ + 15δ + 5σ < 1 ⇒ Type I^(1).
  - (ii) 56ϖ + 16δ + 4σ < 1 ⇒ Type I^(2).
  - (iii) (160/3)ϖ + 16δ + (34/9)σ < 1 and 64ϖ + 18δ + 2σ < 1 ⇒ Type I^(4).
  - (iv) 68ϖ + 14δ < 1 ⇒ Type II^(1).
  - (v) σ > 1/18 + 28ϖ/9 + 2δ/9 and ϖ < 1/12 ⇒ Type III^(1).
  - There is **no order-3 Type I estimate in [15]**.
  - Thm 2.4(i) (p. 9): MPZ^(4) holds if 600ϖ + 180δ < 7.
- **[15] Rem 3.6** (p. 23): [x, 2x] in Lemma 2.7 may be replaced by [x1, x2] for any x ≤ x1 ≤ x2 ≤ 2x.
- **[19] Prop 1** (p. 7, image).
  - Hypotheses: ω, δ, σ > 0 with 72ω + 24δ < 1, 48ω + 16δ + 4σ < 1 and 64ω + 20δ + 2σ < 1.
  - Scales: N ∈ [x^{1/2−σ}, x^{1/2}], M ≍ x/N, β Siegel-Walfisz.
  - Conclusion: the sum over q ≤ x^{1/2+2ω}, q | P(x^δ), (q,a) = 1 is ≪ x log^{-A} x, for every a ∈ ℤ.
  - So the moduli are **x^δ-smooth squarefree**.
- **[19] §2.1.1** (p. 7): "our proof could also be adapted to the case q ∈ D_I^(3)(x^δ)". This is an assertion
  **without proof**.
- **[19] Cor 2** (p. 8): MPZ[ω,δ] (smooth moduli) holds if 80ω + (80/3)δ < 1.
- **[19] Prop 2** (p. 9, image).
  - The minorant ρ = 1_P − (two sums). The region constants are 0.19038, 0.40481, 0.59519 and 0.23848.
  - ρ has "exponent of distribution 0.5253 to smooth moduli" (Def 1: for every ε there is a δ(ε), and the moduli are
    q ≤ x^{θ−ε}, q | P(x^δ)).
  - Mass: Σ_{[x,2x]} ρ ≥ (1 − 2·10^{-5} + o(1)) x/log x.
- **[19] Lemma 18** (pp. 34-35, image). Here δ = 10^{-10}, the level is q ≤ x^{0.5253}, and the moduli are smooth.
  - (I): β smooth, γ ≥ 0.33856 − δ. Proof: Baker-Irving Lemma 5 with η = 0.0138825, using
    0.33856 > 199/600 + 119η/240.
  - (II): both factors Siegel-Walfisz, γ ∈ [0.40481 − δ, 0.59519 + δ]. Proof: Prop 1 with ω = 0.01265, using
    0.40481 > max(1/4 + 12ω, 32ω).
  - (III): N_i ∈ [x^{0.19−δ}, x^{0.405+δ}], N_iN_j ≥ x^{0.595−δ}. Proof: [15] Thm 2.8(v).

## Step table

| # | Step | Check | Status |
|---|---|---|---|
| 1 | [8] Prop 2.16 = [15] Thm 2.8(i),(ii),(iv) with Def 2.6's ranges | Hypotheses identical as truth functions on 4000 random rational points per order [C]. [8] adds ω < 1/12, which 68ω + 14δ < 1 already implies (ω < 1/68). Combining the ranges: Type I^(r) covers [x^{1/2−σ}, x^{1/2−2ω−c}] and Type II^(1) covers [x^{1/2−2ω−c}, x^{1/2}]. Type II^(1) passes to D^(2) because D^(2) ⊆ D^(1) and E_r has nonnegative summands, so E_2 ≤ E_1 [P]. | [Lit] + [P] + [C] |
| 2 | [8] Prop 2.17 = [15] Thm 2.8(v) | Identical, with Def 2.6(iii) ranges (2.13) and σ < 1/2 [C]. | [Lit] + [C] |
| 3 | [8] Prop 2.18 hypotheses = [19] Prop 1 | (2.14) is exactly [19]'s three inequalities, with the same scale range [x^{1/2−σ}, x^{1/2}] [C]. The **moduli class differs** (finding 4): [19] proves smooth moduli, and [8] claims D^(3) ∩ {q \| P_I}. The extension is [8] App. A.4. [19] §2.1.1 only asserts it. | hypotheses [C]; conclusion [Cl] |
| 4 | [8] (2.5) E_r = [15]'s sums | q \| P_I with q ∈ D^(r)(x^δ) is D_I^(r)(x^δ) for finite I. "One primitive class a mod P_I, restricted to each q" is [15]'s "a coprime to P_I". The other differences are listed in finding 4. | [Lit] + [P] |
| 5 | Cor 2.19, r = 1, 2: (2.15) follows from [15] Lemma 2.7 + Thm 2.8 | Take σ(ω,δ) as the midpoint of (1/10, (1−54ω−15δ)/5) for r = 1, or of (1/10, (1−56ω−16δ)/4) for r = 2. All 18 source conditions are affine in (ω,δ): Lemma 2.7, Def 2.6, 2.8(i or ii), (iv), (v), and θ = 1/2+2ω < 2/3. Each is ≤ at the three vertices of the closed triangle (2.15) and < at one of them, so each is strict on the open triangle [P + C]. 500 random interior points pass [C]. **Sharp:** on the edge of (2.15), the bilinear cap on σ is exactly 1/10, so no σ > 1/10 exists [C]. | [P] + [C] |
| 6 | Cor 2.19, r = 3 | [8]'s σ = 1/10 + (3−240ω−80δ)/40. All 22 conditions ([19] Prop 1 + [15] 2.8(v) + Lemma 2.7 + Def 2.6 + θ < 2/3) pass the same vertex proof [P + C]. Identities: 48ω+16δ+4σ = 7/10+24ω+8δ and 64ω+20δ+2σ = 7/20+52ω+16δ [C]. (2.15) for r = 3 is exactly 3 × [19] Cor 2 (80ω + 80δ/3 < 1). [19]'s "careful computation" was checked as an equivalence on 3000 random points [C]. Feeding Prop 2.18 (E_3) into [15] Lemma 2.7 at i = 3 needs σ > 2ω + c for the Type I/II split. Lemma 2.7 assumes σ > 2ϖ, and c may be taken small. | [P] + [C], relative to Prop 2.18 [Cl] |
| 7 | Subinterval uniformity and P_x | [15] Rem 3.6 states exactly the subinterval version [Lit]. Prop 2.12(iii) needs θ = 1/2 + 2ω < 2/3, i.e. ω < 1/12, which (2.15) implies [C]. Prop 2.12(iii) itself (prime powers, partial summation) was read and is elementary; it was not re-derived here. | [Lit] + [C]; 2.12(iii) [Cl] |
| 8 | [15]'s own MPZ^(4) route (Thm 2.4(i), 600ϖ + 180δ < 7) | This is (iii) at σ → 1/10: the exact scaling 45/4 [C]. **[8] does not use it.** None of the 5 old order-3 rows satisfies it: the top row gives 600ω + 180δ = 7.49976. Type I^(4) fails there even at σ = 1/10 [C, NEG]. | [C] |
| 9 | Prop 2.22's constants against [19] Prop 2 | b* = 1 − a*, ξ* = 1 − 2a*, u* = 1 − 4ξ* and ζ = 1 − c* − a* = 0.25663 [C]. The b1/b2 regions are identical to [19] p. 9 (image) [Lit]. The mass bound 2·10^{-5} = 1/50000 [C]. 0.5253 = 1/2 + 2·(253/20000) [C]. | [Lit] + [C] |
| 10 | (2.14) at σ_m = 1/2 − a* against [19] L18(II) | Exact identities: (1−48ω−16δ−4σ_m)/4 = a* − (1/4+12ω+4δ), and (1−64ω−20δ−2σ_m)/2 = a* − (32ω+10δ) [C]. So [8]'s condition is [19]'s with the δ-terms restored. [19] at ω = 0.01265 has margins 0.00301 and 1e-5, and with δ = 1e-10 Prop 1 holds with margin 1e-10 [C]. | [C] |
| 11 | (2.24)b against [19] L18(III) | Each of [19]'s three inequalities (0.595 >, 0.405 <, 0.19 > 2(·)) is equivalent to 1/18 + 28ω/9 < 19/200 [C]. [8] adds 2δ/9. The derivation of (2.13) from σ3 < 19/200 − τ was checked [C]. | [C] |
| 12 | (2.24)a against [19] L18(I) | [19] uses Baker-Irving Lemma 5: 0.33856 > 199/600 + 119η/240 holds with margin 9.93e-6 [C]. [8] uses its own Lemma 2.20 (A.5, adapting [2, Lem 3]): (2.17) at σ = 1/2 − c* + τ becomes 1/4 + 7ω + 2δ < c* − τ. At ω = 0.01265 the margin is 1e-5 − 2δ. [2] was not opened. | [C]; Lemma 2.20 [Cl] |
| 13 | [8]'s example "ω = 253/20000, 0 < δ < 10^{-6}, level 0.5253" | All hypotheses of (2.24) and (2.14) hold. **δ < 10^{-6} is exactly the cap from (2.14)c** (64ω + 20δ + 2σ_m = 1 at δ = 1e-6) [C]. The ω-cap as δ → 0 is a*/32 = 0.0126503125, which is 3.125e-7 above 253/20000 [C]. [19]'s δ = 1e-10 lies inside the range. The source-side route also holds with τ = 1e-10 chosen after δ [C]. | [C] |
| 14 | Every ladder row ([14] (1.15)) against the source hypotheses | **Old rows, 29/29.** r = 1,2: [15] Lemma 2.7 + 2.8(i/ii),(iv),(v) at σ0 = 0.100001. r = 3: [19] Prop 1 + 2.8(v) + Lemma 2.7 at [8]'s σ. All rows satisfy (2.15) and θ < 2/3. Least margins: 1e-6 (σ > 1/10) at r = 1,2 and 2e-6 (δ > 0) at r = 3. **New rows, 43/43**, at σ_m + τ: [15] 2.8(i/ii),(iv) for r = 1,2; [19] Prop 1 for r = 3; 2.8(v) at a σ3 < 19/200 − τ with (2.13); Lemma 2.20's (2.17); and (2.18)'s b* + τ > 1/2 + 2ω. Least margins 1.5e-6, 1.6e-6 and 2.0e-6 (r = 3: [19] Prop 1's 64ω+20δ+2σ < 1) [C]. [corrected in audit: the
  r = 3 value was given as 9.0e-7, which is the positivity margin δ > 0 of the top row, not a hypothesis margin] **(4.15):** the prime route at r = 2 holds with margin 1e-6, and the minorant route holds [C]. | [C] |
| 15 | Levels (1.7) and the routes they need | A·B0 = 0.5242103033 needs ω > 0.0121052. This exceeds the order-2 prime cap 3/280 and [15]'s MPZ^(4) cap 7/600, and is below the order-3 cap 1/80, so **A·B0 needs Prop 2.18 (A.4)**. A·B1 = 0.5252997 exceeds every prime estimate (1/2 + 1/40) and is below the minorant level 0.5253 by 3e-7. B0² < 1/2 (Bombieri-Vinogradov). 2B1 = 0.502 < 0.5062 (order-2 inner squares). The outer square 0.5485994 lies beyond all of them. Of the 5 old order-3 rows, 4 have ω > 3/280, including the top row [C]. [added in audit] The order-2 conclusion survives [15] Rem 3.2's (unproved, Type IV/V-dependent) extension of Lemma 2.7 to σ > 1/14: Type III (v) still forces σ > 1/18 + 28ω/9, capping order 2 at ω < 1/88 [C]. | [C] |
| 16 | App. A.4 range bookkeeping | The overlap (1−72ω−24δ)/4, the distances (1−48ω−16δ−4σ)/4 and (1−64ω−20δ−2σ)/2, and the start 1/4+14ω+4δ of [15] 2.8(ii) all hold as identities (200 random points) [C]. The range (A.9) is verbatim [19]'s final-step range (p. 33). | [C]; A.4 itself [Cl] |

## App. A.4 (stated, not checked)

**What [8] claims** (Prop 2.18, pp. 10-11; proof pp. 34-36). [19] Prop 1 holds with the x^δ-smooth moduli replaced by
q | P_I with q ∈ D^(3)(x^δ), for one fixed primitive class a mod P_I. The hypotheses (2.14) are unchanged.

**How the proof goes.**
- (A.9) range: it reruns [19] Lemmas 3-16 and App. Lemma 27. The factorisations used are:
  - q = q·r with the (1,1) orientation of the starred order-3 class, so both factors are singly x^{δ0}-dense,
    with x^{-δ0-3ε}N ≤ r ≤ x^{-3ε}N;
  - small primes up to exp((log x)^{1/3}) moved into r via [15, §5.3, Cor 5.3] and Lemma A.1;
  - q1 = u1v1 from the single density of the quotient ([15] Lem 2.10(i));
  - d | r from the single density of r.
- Completion uses the new Lemma A.7 (double completion). Its prime-field input is Lemma A.4, which is Deligne-type
  and an explicit assumption in their Lean development.
- Larger γ: [15] Thm 2.8(ii),(iv) via nesting.

**What a check would need.**
1. Every step of [19] §3 (Lemmas 3-16, App. Lemma 27) that uses smoothness of q must use only these factorisations.
2. The bounds (A.10)-(A.15) must carry the extra q0 and g factors.
3. Lemma A.7 must be checked.
4. The exponent comparison at the end of A.4 (A, B, C ≪ x^{...}) must be checked. Its exponents match [19]'s
   (3.34)-type bound x^{1+48ω+16δ+400ε}/N^4, as read on p. 33.

## Findings

**No ERROR and no GAP at the interface.** (a) and (b) instantiate their sources correctly, with the
qualifications below.

1. **MISPRINT (in [19], corrected by [8]).**
   - What [19] prints: Lemma 19(6) (p. 35, image) has the region 0.19038 ≤ α4 < α3 < α2 < 0.40481 together with
     α4 ≥ α3. As printed, this region is empty [C, NEG: grid search finds no point].
   - [8]'s correction: footnote 3 (p. 13) replaces it by ξ* ≤ α3 < α2 < a*, keeps α4 ≥ α3, and says this is the
     region used in [19]'s proof of Lemma 22 [Lit, both].
   - [corrected in audit: this was "Not checked".] [8]'s correction is the intended one [Lit]: Lemma 19(6) is
     invoked exactly once in [19], on p. 39 (proof of Lemma 22), for the sum over 0.19038 ≤ α3 < α2 < 0.40481,
     α3+α4 < 0.40481, α2 < 0.25663, α4 ≥ α3 (p. 38), which is verbatim [8]'s corrected region. The printed region is
     empty by logic alone (α4 < α3 and α4 ≥ α3). [8] footnote 2, which corrects a reversal in [19]'s proof of
     Lemma 22, was not checked [Cl].
2. **TERSE ([19] Lemma 18(II)).** [19] writes 0.40481 > max(1/4 + 12ω, 32ω) and omits the δ-terms of Prop 1. With
   δ = 1e-10 the margin is 1e-5, well above the 1e-9 that is needed [C]. [8] (2.14) restores the δ-terms (step 10).
3. **TERSE (Cor 2.19 proof).** Three points are left implicit:
   - Lemma 2.7 is applied at i = 3 with Type I^(3) and Type II^(3) both supplied by the single estimate Prop 2.18.
     This requires the Type I/II split point x^{1/2−2ω−c} to lie in [x^{1/2−σ}, x^{1/2}], which follows from σ > 2ω
     and c small.
   - Lemma 2.7's Q ⪅ x^{1/2+2ϖ} is fed by [8]'s x^{1/2+2ω−ε}. This works because the open conditions let ω be
     increased first, as [8] says after (2.5).
   - Type II^(1) and Type III^(1) pass to orders 2 and 3 by nesting.

   All three are correct [P].
4. **FORM (formulation differences, all harmless in the direction used).**
   - Interval: [15] has Λ1_[x,2x] and [19] has n ∈ [x,2x] (Def 1, Lemma 18, Prop 2; Prop 1's (2.1) has no explicit
     range, α⋆β being at scale x) [corrected in audit: Prop 1 was implied to carry [x,2x]]; [8] uses half-open [x,2x). One endpoint changes the sum
     by x^{θ+o(1)}, as in Prop 2.12(ii).
   - Coefficients: [15] and [19] use real-valued coefficient sequences, [8] complex ones (split into real and
     imaginary parts, as [8] says).
   - Siegel-Walfisz: [8] (2.4) fixes C_SW, while [15] (2.5) has τ(qr)^{O(1)}. [15]'s O(1) is also a fixed exponent,
     so the two are equivalent; [8]'s hypothesis is at least as strong [corrected in audit: was "stronger"].
   - The set I: [15] allows any bounded I ⊂ ℝ; [8] takes a finite set of primes. These give the same S_I.
   - Moduli: [19] Prop 1 sums over q | P(x^δ) with any a ∈ ℤ and (q,a) = 1, at level x^{1/2+2ω}. [8] sums over
     q | P_I with q ∈ D^(3)(x^δ), one class mod P_I, at level x^{1/2+2ω−ε}. Neither moduli set contains the other.
     Squarefree x^δ-smooth q | P_I lie in D^(3) by [15] Lem 2.10(iii).
   - Mass: [19] Prop 2 gives only the lower bound Σρ ≥ (1 − 2·10^{-5} + o(1))x/log x. [8] Prop 2.21 asserts an
     asymptotic constant κ_true ≤ 1/50000, using its own prime-number-theorem argument for the two fixed regions.
     The bound matches exactly [C].
   - ρ: [19] uses 1_P(n) on all n; [8] uses P(n) on [x,2x) and extends by zero.
5. **FORM (Prop 2.22 is a re-proof, not an instantiation).**
   - [19] Prop 2 and Lemma 18 give the exponent 0.5253 only for **smooth** moduli, with δ = δ(ε) (Def 1) or
     δ = 10^{-10} (Lemma 18).
   - [8] Prop 2.22 claims E_r(ϱ) on D^(r)(x^δ), r ≤ 3, under explicit (ω, δ) conditions. To do so it reruns [19]'s
     Harman-sieve decomposition (Lemmas 18-22, §4.8) with substitute inputs:
     - Lemma 2.20 (A.5) in place of Baker-Irving Lemma 5;
     - Props 2.16/2.18 at σ_m + τ in place of [19] Prop 1;
     - Prop 2.17;
     - Lemmas A.8/A.9.
   - The numerical hypotheses match [19]'s (steps 10-13) [C]. The substitute inputs are [Cl].
   - σ_m = 0.09519 < 1/10, so [15] Lemma 2.7 cannot be used here [C, NEG]. The decomposition is the only route.
6. **TERSE / [O] (a length window in Prop 2.22's proof).**
   - The window: smooth factors of length N ∈ (x^{1/2}, x^{1/2+2ω+ε0}).
     - Lemma 2.20's first assertion stops at x^{1/2}.
     - (2.18) starts above x^{θ+ε0}.
     - [19] Lemma 18(I) has no upper limit on γ.
   - [8] covers this window by the bilinear estimate after interchanging the factors (p. 13: "so the two factors may
     be interchanged"). That requires the complementary non-smooth factor to be Siegel-Walfisz, which [8] asserts for
     the localized coefficients via Lemma A.8 (footnote 4).
   - Not checked here: it belongs to the A.6/A.8 card.
7. **Dependence (not a defect).**
   - The prime-side mixed level A·B0 = 0.5242103 lies beyond everything [15] proves: order 2 reaches 1/2 + 3/140,
     and MPZ^(4) reaches 1/2 + 7/300. It therefore rests on Prop 2.18, i.e. on [8] App. A.4, for which [19] offers
     only the unproved remark of §2.1.1.
   - A·B1 rests on Prop 2.22.
   - The project's [Cl] status for (3.11) is driven by A.4 (prime side) and A.5/A.6/A.8/A.9 (minorant side), not by
     the [15]/[19] citations themselves.

## Classification

**Interface verified, relative to Claimed inputs.**

- (a) Props 2.16 and 2.17 transcribe [15] Thm 2.8(i),(ii),(iv),(v) exactly [Lit + C].
- Cor 2.19's conditions (2.15) follow from [15] Lemma 2.7 and Thm 2.8 for r = 1, 2. For r = 3 they follow from
  [19] Prop 1 (adapted, Prop 2.18) together with [15] Thm 2.8(v) and Lemma 2.7. They are sharp, and (2.15) for r = 3
  equals [19] Cor 2 [P + C].
- (b) Prop 2.22's hypotheses reproduce [19]'s Lemma 18 numerics with the δ-terms restored. The minorant, the level
  0.5253 and the mass bound 2·10^{-5} match [19] Prop 2 exactly [Lit + C].
- Every [14] ladder row and (4.15) satisfy the **source** hypotheses directly [C].
- What remains Claimed:
  - Prop 2.18 (App. A.4, the order-3 dense extension of [19] Prop 1);
  - Lemma 2.20 (A.5);
  - Prop 2.22's re-run of the Harman decomposition (A.6, Lemmas A.8/A.9, footnotes 2-4);
  - the proofs inside [15] and [19].
- (3.11) remains **Open** in this project. 186 stays **not adopted**.

Counts: 16 steps. 7 findings: 1 MISPRINT (in [19], already corrected by [8]), 3 TERSE (one with an [O] item),
2 FORM, 1 dependence note. No ERROR, no GAP. 83 checks, 14 negative controls, 0 failures, 0.5 s. [corrected in
audit: was 81 checks]

**Next first unresolved implication.** [8] Prop 2.18 via App. A.4 (pp. 34-36). Without it A·B0 has no source.
1. Read [19] §3 (Lemmas 3-16, App. Lemma 27) and mark every use of q | P(x^δ).
2. Check that A.4's factorisations ((1,1)-orientation, small-prime transfer, u1v1 and d | r from single density)
   supply each such use, with the extra q0 and g factors in (A.10)-(A.15).
3. Check Lemma A.7 against [19] Lem 13 and [15] §§6-8.

After that: A.5 (Lemma 2.20 against [2, Lem 3], arXiv:1505.01815v1), then A.6/A.8/A.9 together with finding 6.

## Audit (fresh-context, Session 68)

**Verdict: the card stands. No ERROR, no GAP, no OVERSTATEMENT. Corrections: 3 SLIP, 2 STYLE, applied in place
above with the tag "[corrected in audit]". The classification "Interface verified, relative to Claimed inputs"
survives unchanged.**

Method.
- All four sources fetched again with curl into new empty directories under `/tmp/claude-0/audit-di/`. SHA-256
  values match the card: [8] `456f05e0...0b930` (39 pp.), [15] `f4b4556f...98b65c` (107 pp.), [19]
  `d356514b...9ea399` (43 pp.). [14] was fetched from the commit pinned in sources-186
  (`raw.githubusercontent.com/openai/PrimeGaps186/61340d0b74163003b32756bb16e91d9209a5e330/short_gaps_numerics.pdf`):
  SHA-256 `79190b2c...90031`, the same as the vendored copy.
- Read with `pdftotext -layout`. Rendered as images: [15] p. 11 (Lemma 2.7, Thm 2.8), [19] pp. 7 and 35 (Prop 1,
  §2.1.1, Lemmas 18-19), and [8] p. 13 (footnote 3).
- Script re-run with `python3.13 -I`; output identical to the committed `.out` apart from the runtime line.

What was re-verified against the sources.
- [15] Claim 2.3, Def 2.6 (standing ranges, (2.9), (2.11)-(2.13)), Lemma 2.7 (1/10 < σ < 1/2, σ > 2ϖ), Thm 2.8
  (i)-(v) including (iii) = 160ϖ/3 + 16δ + 34σ/9 < 1 and 64ϖ + 18δ + 2σ < 1, Thm 2.4(i) 600ϖ + 180δ < 7, Lemma
  2.10(0) (nesting), Rem 3.6. All quoted correctly.
- [19] Prop 1 (three inequalities, N ∈ [x^{1/2−σ}, x^{1/2}], q ≤ x^{1/2+2ω}, q | P(x^δ), any a with (q,a) = 1),
  §2.1.1, Cor 2, Def 1, Prop 2 regions and mass, Lemma 18 (I)-(III) with its proof numerics. All quoted correctly.
- [19] p. 33-34: (A.9) is verbatim [19]'s final-step range, and the "larger γ" step via [15] Thm 2.8(ii),(iv) is
  [19]'s own.
- [8] Props 2.16-2.18, Cor 2.19 (2.15) and its σ, (2.19)-(2.22), Prop 2.22 (2.24) and its example, (4.15)
  (σ = 100001/10^6, ω_s = 31/10000, δ_s = 21319/800000), and (1.7) (0.2742997, 0.2499106033, 0.251, 0.5242103033,
  0.4998212066, 0.5485994). All transcribed correctly.
- [14] (1.13)-(1.15): every constant used by `build()` matches (g0, ϵ_o, ϵ_n, τ, σ0, σ_{m,τ}, Ω_o, Ω_n, ρ, S, T0,
  T1, ζ, and the (c, s) table). The row counts (12, 12, 5) and (12, 12, 19) are as printed.
- Misprint: confirmed (see finding 1, now [Lit] in both directions).

Mutation tests. The script was imported and its source functions were patched one at a time. Every mutation was
caught:
- PM 2.8(v) 28/9 → 27/9: 1 failure (the P2.17 equivalence, but only on 7 of 4000 points);
- [19] Prop 1 64ω → 62ω: 1 failure (2 of 4000 points);
- PM 2.8(ii) 56 → 58: 6 failures (transcription, vertex proof, random interior points, ladder rows);
- ladder ϵ_o = 0: the old-row check fails ((2.15) r = 3 becomes an equality);
- Ω_n = 0.012655: 3 failures;
- c* = 0.33855: 8 failures;
- dropping Lemma 2.7's σ > 1/10: the corresponding NEG flips.

In section [A], 496, 603, 3350 and 618 of the 4000 points are "true", so both truth values occur.

Findings.
1. **SLIP (step 14).** The least margin quoted for the new r = 3 rows, 9.0e-7, is the positivity margin δ > 0 of
   the top row (δ = 8.9999e-7), not a hypothesis margin. The least hypothesis margin is 2.0e-6, on [19] Prop 1's
   64ω + 20δ + 2σ < 1 [C, audit recomputation]. Corrected.
2. **SLIP (finding 4, interval).** The card implied that [19] Prop 1 carries n ∈ [x,2x]. Its (2.1) has no explicit
   range. [x,2x] appears in [19] Def 1, Lemma 18 and Prop 2. Harmless; corrected.
3. **SLIP (counts).** The card's counts are updated to the 83 checks after the audit additions below.
4. **STYLE (finding 4, Siegel-Walfisz).** "stronger" → "at least as strong". [15]'s τ(qr)^{O(1)} is a fixed
   exponent too, and [8] Prop 2.15 itself says [15] uses the normalization (2.4).
5. **STYLE (finding 1).** The printed region of Lemma 19(6) is empty by logic alone (α4 < α3 together with
   α4 ≥ α3), so the grid NEG is illustrative only. More substantively, the card's "Not checked: whether [8]'s
   correction is the intended one" is now resolved [Lit]. Lemma 19(6) is invoked exactly once in [19]
   (grep "part (6)": p. 39, in the proof of Lemma 22). The region there (p. 38: 0.19038 ≤ α3 < α2 < 0.40481,
   α3 + α4 < 0.40481, α2 < 0.25663, α4 ≥ α3) is verbatim [8] footnote 3's replacement. The alternative repair
   (dropping α4 ≥ α3) would not cover that use. The partition I = {3,4}, J = {2} works on the corrected region.
   The MISPRINT label is right, and [8]'s correction is the natural one.

Strengthening added (script section [F], 2 checks).
- The claim that A·B0 lies beyond [15] does not hinge on Lemma 2.7's σ > 1/10 barrier at order 2. Even under
  [15] Rem 3.2's extension to σ > 1/14 (which needs Type IV/V estimates [15] does not prove), Type III (v) still
  forces σ > 1/18 + 28ω/9. With (ii), this caps order 2 at ω < 1/88 = 0.011364 < 0.0121052.
- The same relaxation would lift the order-4 (iii) cap to 8/659 = 0.012140, just above ω(A·B0). This is
  irrelevant, because [15] has no Type IV/V estimates and the moduli of [8] are only 3-tuply dense.
- So "A·B0 rests on Prop 2.18 / App. A.4" holds. More precisely, the moduli of A·B0 above x^{1/2+3/140} rest on it.

Not re-done: A.4 itself, Lemma 2.20/[2], A.6/A.8/A.9, footnote 2. These remain [Cl], as the card says.
