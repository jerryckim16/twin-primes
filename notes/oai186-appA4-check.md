# Rung 186: does [8] App. A.4 supply every factorisation that [19]'s proof of Prop 1 uses (Prop 2.18 on triply dense moduli)?

2026-11-30, Session 68, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed exactly (script below); **[C-num]** floating-point illustration only; **[Cl]** claimed in a source,
proof not checked here; **[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

## What is checked

Item 1 of "Next first unresolved implication" in `notes/oai186-distinputs-check.md`: [8] Prop 2.18 via App. A.4
(pp. 34-36), the adaptation of Stadlmann [19] Prop 1 from x^δ-smooth moduli to q | P_I, q ∈ D^(3)(x^δ).

1. Every place in [19] §3 (Lemmas 3-17), App. A (Lemmas 23-27) and the final step where a property of the moduli is
   used, and which property (table T1).
2. Whether A.4's factorisation statements and Lemma A.7 supply each, on the whole range (A.9) (table T1, steps).
3. A.4's self-contained divisor combinatorics, algebra and exponent bookkeeping, line by line, with exact checks.
4. (Time remained.) A.5 (first assertion of Lemma 2.20) against Baker-Irving [2] Lemma 3.

Not re-proved (named where they enter, step table): Deligne/Katz bound for Kl3 (Lemma A.4), [15] §5.3 dispersion
set-up, [15] Lemma 4.9 completion, Shiu (Lemma A.1), Lemma A.2, Bombieri-Vinogradov (Prop 2.15), [19] Lemmas 23-25
(transcriptions of [15] §5C), Lemma A.3 (masked [15] Cor 4.16), and the "larger γ" range ([15] Thm 2.8(ii),(iv)).

## Sources

Each PDF fetched with curl on 30 Nov 2026 into its own new empty directory under `/tmp/claude-0/appA4/`, read with
`pdftotext -layout`; pages with formulas rendered with `pdftoppm -r 150` and read as images.

- [8] OpenAI, "Improved short gaps between primes",
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf, 39 pp.
  SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (same as earlier cards).
  Pages used: p. 4 (Def 2.1, Lemma 2.10 restatement), p. 10 (Prop 2.18 and its proof sketch), p. 11 (footnote 1),
  pp. 31-34 (Lemmas A.1-A.7), pp. 35-36 (A.4.2), p. 37 (A.5). Rendered as images: pp. 11, 34, 35, 36, 37.
- [19] J. Stadlmann, arXiv:2309.00425v3, 43 pp. Fetched from https://arxiv.org/pdf/2309.00425v3.
  SHA-256 `d356514b423fbd799642e53ed92cad434b084da3630f444a2cc90c084e9ea399` (same as earlier cards).
  Pages used: pp. 10-33 (§3: (3.1), Defs 3-7, Lemmas 3-17, final step), pp. 39-43 (App. A, Lemmas 23-27).
- [15] D.H.J. Polymath, arXiv:1402.0811v3, 107 pp. Fetched from https://arxiv.org/pdf/1402.0811v3.
  SHA-256 `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (same as earlier cards).
  PDF pages used: p. 12-13 (Lemma 2.10 and proof of (i), (ii)), pp. 42-45 (§5.3: (5.6)-(5.15), Lemma 5.2, Cor 5.3,
  the q·r factorisation), p. 50 (Thm 5.8 with its (j,k) per case), p. 57 (§5.6, u1v1 split), pp. 94-95 (§8.1,
  (8.3)-(8.8)).
- [2] R.C. Baker, A.J. Irving, "Bounded intervals containing many primes", arXiv:1505.01815v1, 24 pp.
  Fetched from https://arxiv.org/pdf/1505.01815v1 (**opened without error**).
  SHA-256 `eafa5de75e20a226bb151fce3463de2248c05d2d455410717f1371adb0a5ef9e`.
  Pages used: pp. 4-7 (Lemma 3 and proof, Lemmas 4-5). Rendered as image: p. 5.

Script: `code/oai186_appA4_check.py`, run with `python3.13 -I`. Output: `code/oai186_appA4_check.out`.
**54 checks, 0 failures, 12 of them negative controls** (each required to fail the claim it negates).
Runtime 3.5 s. All arithmetic exact (`Fraction`, integers) except C1-C2, which are `[C-num]` illustrations of the
Deligne input and prove nothing.

## T1. Where [19] uses a property of the moduli, and what A.4 supplies

"Smooth" = q | P(x^δ). A.4's moduli: q | P_I, q ∈ D^(3)(x^δ0), δ0 < δ after enlargement.

| # | Place in [19] | What is used | A.4's supply | Verdict |
|---|---|---|---|---|
| U1 | Lemma 23 = [15] §5.3 (pp. 2118-2125 journal; arXiv pp. 42-45), (A.1) | each modulus d = q·r with x^{-δ-4ε}N ≪ r ≪ x^{-2ε}N; q, r themselves need no property at this point | (1,1) orientation of D^(3): r ∈ [x^{-δ0-3ε}N, x^{-3ε}N], q, r ∈ D^(1)(x^δ0) ([8] Def 2.1 requires every j+k = 2) | supplied [Lit + C: A2]; NEG A2: D^(2) does not give (1,1) |
| U2 | Lemma 23 / [15] Lemma 5.2, Cor 5.3 | q has no prime ≤ D0 = exp((log x)^{1/3}); moduli with D0-part > exp((log x)^{2/3}) discarded | same discard; small primes moved q → r; transferred c = x^{o(1)}; [15] Lem 2.10(i) keeps q/c, rc singly c·x^δ0-dense ⊂ x^δ-dense; r ≤ c x^{-3ε}N inside (A.10) | supplied [Lit + C: A3, A4] |
| U3 | Lemmas 23, 26: (b1 b2, P(x^δ)) = 1, (rq0q1q2, ab1b2) = 1 | classes coprime to every modulus | the fixed primitive class mod P_I and moduli dividing P_I ([15] (5.18) uses a, b1, b2 coprime to P_I) | supplied [Lit] |
| U4 | Lemma 25 / Lemma 26(ii): q0 = (q1,q2), (q0, P(D0)) = 1 | q0 > 1 ⇒ q0 > D0 (zero-frequency and q0 ≠ 1 terms) | "Every q0 > 1 exceeds D0"; Lemma A.2, (A.3) | supplied [Lit]; Lemma A.2 [Cl] |
| U5 | Lemma 27 (p. 42): q1 ≍ Q/q0, q1 \| P(x^δ) ⇒ q1 = u1v1 with q0^{-1}x^{-δ-5ε}Q/H ≤ u1 ≤ q0^{-1}x^{-5ε}Q/H, i.e. (3.5)-(3.7) | single density of q1 at a q0-shifted window | q1 = q^(1)/q0 singly q0x^δ-dense ([15] 2.10(i)); target X = x^{-5ε}Q/H; (A.11): U ∈ [q0^{-1}x^{-δ-5ε}Q/H, x^{-5ε}Q/H], V ∈ [q0^{-1}x^{5ε}H, x^{δ+5ε}H], UV ≍ Q/q0 = [15] (8.3)-(8.5) | supplied with a **wider window** (finding 1) [Lit + C: A5]; NEG A5: [19]'s window is not supplied by density |
| U6 | Lemma 4 (p. 12): r \| P(x^δ), r ≍ R ⇒ d \| r with x^{-δ}D ≤ d ≤ D | single density of r at target D, 1 ≪ D ≪ x^δ r | r singly x^δ-dense; 1 ≪ D ≪ x^δ r from (A.9), (A.10) | supplied [C: A6, G4] |
| U7 | Def 5(ii), Lemma 5 (p. 13: "\| P(x)"), Lemma 6 (p. 15) | m = r1q0u1[v1,v2]q2 squarefree, (d,m) = 1, ω(m) = O(log x) | "original products rq0u1v_iq2 squarefree ⇒ m squarefree, (d,m) = 1"; divisor partition costs x^{o(1)} | supplied [P + C: A7] |
| U8 | Def 7(iii)(a) m \| P(x^δ); Lemmas 12, 13 (p. 30) | stated for m \| P(x^δ); Lemma 13's proof uses only m squarefree; Lemma 12 is [15] (8.21) | Lemma A.7 (no density assumption), same bound | supplied; identical bound after expansion [P + C: B1-B4] |
| U9 | Lemmas 7, 10, 11, 14-16 (pp. 17-32) | only squarefreeness of m, τ(m) = x^{o(1)}, q3 \| m/q0 | unchanged | no density used [Lit, grep of pp. 10-33 for P(x^δ) and every use read] |
| U10 | Lemma 17 / final step (pp. 32-33) | ranges (3.5)-(3.7) via m's lower bound, (3.30)-(3.34) | (A.12)-(A.15) with the factor K = max{1, x^{5ε}H/V} ≪ q0 | supplied; same exponents [C: G6-G15] |
| U11 | Final step, larger γ (p. 33) | [15] Thm 2.8(ii) (q ∈ D^(1), (j,k) = (1,0)) and (iv) | D^(3) ⊂ D^(2) ⊂ D^(1) nesting | supplied [Lit + C: A1]; Thm 2.8 [Cl], Lemma A.3 [Cl] |

No other use of a moduli property was found in [19] §3 or App. A. [19] §2.1.1's remark (adaptation to D^(3)) is not
used.

## Step table

| # | Step | Check | Status |
|---|---|---|---|
| 1 | (A.9) = [19] Lemma 17's range; implies [19]'s side ranges γ ∈ (12ω+6δ, 1/2−2ω−8ε), γ > 8ω+6δ, γ ≥ 8ω+2δ+64ε | 60 random admissible (ω,δ,ε,γ) [C: G16] | [Lit + C] |
| 2 | (1,1) factorisation from D^(3); the (2,0)/(0,2) orientations are not needed by [19] | exhaustive on 396 squarefree m, 7 values of Y (115 members of D^(3)) [C: A1, A2, NEG A2] | [P + C] |
| 3 | Small-prime transfer keeps single density; (A.10) | [15] 2.10(i) both halves on finite sets [C: A3, A4, NEG A3]; ranges [P] | [Lit + C] |
| 4 | q1 = u1v1 with (A.11); X ≫ q0x^{2ω+2δ+43ε}; X ≤ q0x^δq1; whole-quotient branch | 37026 (q, Y, q0, X) [C: A5, G3]; X/q1 ≍ q0x^{-5ε}/H < q0x^δ [P] | [P + C] |
| 5 | d \| r, 1 ≪ D ≪ x^δ r | [C: A6, G4] | [P + C] |
| 6 | m squarefree, (d,m) = 1 | [C: A7] | [P + C] |
| 7 | (A.12): K ≪ q0, H ≪ H0/q0 (derived, not imposed), m bounds | vertex enumeration, 7985 points [C: G1, G2, G6] | [P + C] |
| 8 | Lemma 27's progression remainder: q0 ≪ H0 ⇒ N/q0 ≫ x^η | [C: G5] | [P + C] |
| 9 | Lemma 4 diagonal ≪ x^{o(1)}∆HVN ≪ q0x^{-5ε}∆NV² (uses V ≥ q0^{-1}x^{5ε}H; [19]'s target carries q0) | [P] | [P] |
| 10 | Taylor separation of φ⋆H, φ⋆⋆H on d = d0 + O(∆1): phase size x^ε, so ∆1^j\|∂^jφ\| ≪ x^{-4jε} | exponent identity [C: G9]; see finding 2 | [P + C] |
| 11 | Lemma 6 fibres O(1 + gH/V) = O(gK); loss K² | exact enumeration [C: E1]; NEG E1: [19]'s O(g) fails when V < H | [P + C] |
| 12 | Lemma 7 counts O(H²/s2 + H), independent of V; remainder x^{-47ε}N² ≤ new target since K ≪ q0 | [C: E2]; [P] | [P + C] |
| 13 | (A.13) target = [19] Lemma 8's target divided by K² | [Lit] both; [P] | [P] |
| 14 | Lemma 9-10 linearisation: n = un1+Fd, ñ = vn1+Gd; w2 \| k forced; (G+B)/v − (F+B)/u ≡ (Jk/w2)/((λ*/w2)uv) mod m; (w2A1L1, m) = (Jk, m) | 5988 exact instances [C: D1-D3, NEG D3] | [P + C] |
| 15 | Lemma A.7 vs [19] Lemma 13: q-reduction identity; numerator AL/q³; (AL/q³, m1) = (AL, m1); scale identity gives the 1/q; (A.8) = expanded Lemma 13 bound | [C: B1, B1b, B2, B3, B4] | [P + C] |
| 16 | Lemma A.7 at p ∤ AL: affine change (d,n) → (F1,F2) gives Σ_{u,v} e_p(AL/(uv)+au+bv); for ab ≠ 0 this is p·Kl3(abAL; p); ab = 0 gives ≤ p; p \| AL trivial p² | multiset identities exact [C: B5, B6, NEG B6]; size bound ≤ 3p is **Lemma A.4 = Deligne/Katz [Cl]**, numerically 2.03p max for p ≤ 31 [C-num: C1, C2] | [P + C] relative to A.4 |
| 17 | Fourier ℓ¹ cost O(1 + X/m)(log x)^{O(1)} and CRT product 3^{ν(m)}m(AL,m) | read; standard ([15] Lemma 4.9 type), not re-derived | [Cl] |
| 18 | (A.14) = [19] Lemma 14 with A.7; gcd sum Σ_k (Jk,m) ≪ x^ε s2 T with k = w2j, (sw2, m) = s2; T ≥ x^{100ε}·range | [C: F1, F2, G8] | [P + C] |
| 19 | (A.15) reduction; A ≪ x^{-1+2γ+8ω+3δ+100ε}, B ≪ x^{32ω+10δ−γ+400ε}, C ≪ x^{1+48ω+16δ−4γ+400ε}; worst case is q0 = 1 (K³/q0² loss absorbed); (A.9) makes all ≤ 1 | my derivation reproduces (A.15) term by term [P]; vertex enumeration [C: G10-G15]; NEG G1-G4 (γ outside (A.9), or K ~ q0²) | [P + C] |
| 20 | Larger γ: [15] Thm 2.8(ii),(iv), overlap (1−72ω−24δ)/4 | checked in previous card (step 16) [C]; Thm 2.8 and Lemma A.3 not re-proved | [C]; inputs [Cl] |
| 21 | A.5 vs [2] Lemma 3 | see "A.5" below [Lit + C: H1-H3] | [Lit + C] |

Deep or external inputs and where they enter (all **[Cl]** here): Deligne/Katz (Lemma A.4, |Kl3| ≤ 3) only in step 16;
[15] §5.3 set-up and Lemma 5.2 (step 3, U1-U2); Lemma A.1 (Shiu) and Lemma A.2 (U2, U4); [15] Lemma 4.9 via [19]
Lemma 24 (completion in m, App. A); Bombieri-Vinogradov (Prop 2.15) for q ≤ x^{1/2−ε}; [15] Thm 2.8(ii),(iv) and
Lemma A.3 (step 20).

## A.5 against Baker-Irving [2] Lemma 3 (time permitted)

- [2] Lemma 3 (p. 4) [Lit]: β smooth, x^{1/2−σ} ⪅ N ⪅ x^{1/2}, d \| P (primes < x^δ), condition (2.2)
  4σ + 28ϖ + 8δ < 1. [8] (2.17) is the same linear condition [Lit].
- [2] (p. 5, image) applies [15] Cor 4.16 with (d, d1, d2) = (q0, rq0q1, q2) and uses "[d1,d2] is x^δ-smooth". A.5
  uses instead that rq0q1 and rq0q2 are the complete moduli (singly dense) and their lcm rq0q1q2 is singly dense
  ([15] Lemma 2.10(ii)) [Lit], and Lemma A.3 in place of Cor 4.16 [Cl].
- The normalised estimate in A.5 (image p. 37; the text layer drops the square in g0Q²N/q0²) is exactly [2]'s last
  display divided by g0Q²N/q0² [Lit]. The two exponents (1+28ω+8δ−4γ)/6 and −1/2 and N/Q ≫ x^{12ω+3δ} hold
  [C: H3]. The first is < 0 iff (2.17) [C: H3].
- Footnote 1 of [8] corrects [2]: see finding 6.
- So A.5 = [2] Lemma 3 with smooth → singly dense moduli via the lcm, relative to Lemma A.3 [Cl].

## Findings

**No ERROR, no GAP.** Every use of the moduli property in [19] §3 and App. A is supplied by A.4 (table T1).

1. **FORM (window of the u1v1 split).** A.4's (A.11) has U ≤ x^{-5ε}Q/H and V ≥ q0^{-1}x^{5ε}H. [19] (3.5)-(3.6)
   have U ≤ q0^{-1}x^{-5ε}Q/H and V ≥ x^{5ε}H. A.4's window is [15]'s own (8.3)-(8.5) / §5.6 [Lit]. Single
   density of q1 at Y = q0x^δ cannot supply [19]'s narrower window [C: NEG A5], so the change is necessary. The cost
   is the factor K = max{1, x^{5ε}H/V} ≪ q0, which enters in three places: Lemma 4's diagonal (absorbed by the q0 in
   [19]'s target), Lemma 6's fibres (K², step 11), and m's lower bound (K, (A.12)). All are absorbed, and the worst
   case of the final comparison is q0 = 1, i.e. [19]'s own [P + C: G13]. This is the content of [8]'s phrase "the
   divisor choices retain the density loss after division".
2. **TERSE (in [19], made explicit by [8]).** φ⋆H, φ⋆⋆H have modulus rq0u1v_iq2 with r = dr1, so they depend on d.
   [19] Lemma 6 (p. 16) bounds \|φ\| ≪ (log x)^{O(1)} and moves the h-sums outside the d-sum, as read, without
   saying how the d-dependence is removed. A.4 separates them by a Taylor expansion on d = d0 + O(∆1). The needed
   derivative size holds exactly: the phase is of size x^ε and ∆1 = x^{-5ε}∆ [C: G9]. Not a defect of [8]; my
   reading of [19] here may miss an implicit step.
3. **TERSE (A.4).**
   - "The error is admissible since K² ≪ q0²g0²" does not name the error. It covers Lemma 7's remainder
     x^{-47ε}N² against the K^{-2}-reduced target, which holds since K ≪ q0 [P].
   - For B and C only K²/q0² ≤ 1 is needed. The text states only the K³ bounds that A uses. Both are correct
     [P + C].
   - Lemma A.7's "Poisson summation and two integrations by parts" Fourier ℓ¹ bound is standard but not spelled out
     (step 17).
4. **MISPRINT (wording, harmless).** p. 36: "The sum vanishes unless λ* \| sk. Otherwise choose 0 ≤ F < u ...".
   "Otherwise" should read "If so". The construction is correct [C: D1].
5. **FORM.**
   - [19] Lemmas 12-13 are stated for m \| P(x^δ), but smoothness of m is not used in the proof of Lemma 13 (only
     squarefreeness). Lemma A.7 proves the same bound with no density assumption. The two bounds are identical:
     (N/√m + √m)(D/√m + √m) = m + N + D + ND/m [C: B4].
   - A.4 renames [19]'s R as R0 and reuses ℛ for max{x^{δ+10ε}H³, H⁴}.
   - [19] states its estimates for every a with (q,a) = 1; [8] uses one fixed primitive class mod P_I, as [15] (5.18)
     does.
6. **MISPRINT (in [2], corrected by [8] footnote 1).** [2] p. 5 item 5 prints (c1, δ1) = (h, q1). With c1 = zh/q2,
   (z, rq0q1) = 1 and δ1' = rq1, one has (c1, δ1') = (h, rq1) [C: H1; NEG H1 shows (h, q1) differs in 291/3000
   cases]. The mean term then has (h, rq1q2), and Σ_{h≤H}(h,m) ≤ Hτ(m) [C: H2] preserves [2]'s estimate, as footnote
   1 says [Lit].
7. **Dependence (not a defect).** What remains [Cl] for Prop 2.18 is no longer the combinatorics of the moduli. It
   is the analytic inputs named above: Deligne/Katz through Lemma A.4, [15] §5.3 and Lemma 4.9, Lemmas A.1-A.3,
   Bombieri-Vinogradov, and [15] Thm 2.8(ii),(iv) for larger γ.

## Classification

**A.4's factorisation supply verified; Prop 2.18 reduced to named analytic inputs.**

- (1) T1 lists eleven kinds of use of the moduli property in [19] §3, App. A and the final step. Only U1 (q·r split),
  U5 (u1v1 split of the quotient) and U6 (d \| r) need density. The rest use squarefreeness, coprimality to the
  classes, or absence of small primes.
- (2) A.4 supplies each one on the whole range (A.9): the (1,1) orientation of D^(3), the small-prime transfer, the
  single density of the quotient at Y = q0x^δ, the single density of r, and Lemma A.7 for U8 [Lit + P + C].
- (3) The self-contained parts of A.4 were checked line by line: (A.10)-(A.15), the K-bookkeeping, the
  linearisation, the gcd sum and Lemma A.7's reduction. They are correct as stated, up to the wording slip of
  finding 4 [P + C].
- A.5 matches [2] Lemma 3, with footnote 1's correct repair of a misprint in [2] [Lit + C].
- Prop 2.18 as a whole stays **[Cl]**: Deligne/Katz, [15] §5, Lemmas A.1-A.3 and [15] Thm 2.8 were not re-proved.
- The prime-side level A·B0 above x^{1/2+3/140} therefore rests on those named inputs, not on an unverified divisor
  argument.
- (3.11) remains **Open** in this project. 186 stays **not adopted**.

Counts: 21 steps, 11 rows in T1. 7 findings: 0 ERROR, 0 GAP, 2 TERSE (one in [19], one in A.4), 2 MISPRINT (one
wording slip in [8], one in [2] corrected by [8]), 2 FORM, 1 dependence note. Script: 54 checks, 12 negative
controls, 0 failures, 3.5 s; 2 of the checks (C1, C2) are numerical illustrations only.

**Next first unresolved implication.** [8] A.6 with Lemmas A.8/A.9 (the minorant on dense moduli, Prop 2.22),
together with finding 6 of `notes/oai186-distinputs-check.md`. That finding is the length window
(x^{1/2}, x^{1/2+2ω+ε0}) covered by interchanging the factors, which needs Lemma A.8's Siegel-Walfisz property for
the localized coefficients. After that: Lemma A.3 (masked reciprocal phases) against [15] Prop 4.12 / Cor 4.16. It
is used by A.5 and by the larger-γ range of A.4.
