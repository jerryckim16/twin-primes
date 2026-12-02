# Rung 186: Baker-Irving [2] Lemma 5 ("Type I" sums to smooth moduli), as referred to by [8] footnote 4

2026-12-02, Session 73, helper agent. Status of [8] and [2]: [8] is **Claimed (preprint)**. [2] is published (Math. Z.
286 (2017)), but here it is read in its arXiv v1. [19] is a preprint (**Claimed**). Nothing here changes the project's
bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open. Audited 2 Dec 2026
(fresh context; see Audit).

## Audit (fresh context, 2 Dec 2026)

Adversarial re-check. [2] v1, [8], [15] v3 and [19] v3 re-fetched into `/tmp/claude-0/aud73-l5/{s2,s8,s15,s19}/`
(SHA-256 `eafa5de7...a5ef9e`, `456f05e0...0b930`, `f4b4556f...b65c`, `d356514b...e9ea399`, all match). Re-read [2]
pp. 3, 4, 6-8 (p. 7 also as a 130-dpi image), [8] pp. 11-13 (p. 13 as image), pp. 36-38 (A.5, A.6, Lemmas A.8-A.9,
reference list), [15] pp. 9-12 (Def 2.5, Def 2.6, Lemma 2.7, Thm 2.8, Lemma 2.10), p. 19 (Lemma 3.4), pp. 21-22
(Type 0), [19] pp. 34-37 (Lemma 18 and proof, Lemmas 19-20, set B). Script re-run (24 checks, 0 failures, 8 controls,
8.0 s; output identical apart from runtime and the reworded C3N label); the key numbers were recomputed independently
(θ0 − 0.5253 = 1/48 000 000; margin 9.92698·10^{−6}; δ cap 3.4722·10^{−8}; B4 margins; D1N's 96 mismatches are
1, 2, 4, 8, 16, 25, 40 at z = 2, 3, 5, 7, 11, 13, 31, i.e. only at prime z).

Confirmed. Every quotation (Lemma 5, Lemma 4's three conditions, the case-1 condition with 46/685, fn 4 word for word,
the sentence it is attached to, [19] Lemma 18(I)-(II) and its proof sentence, property (3)) and every page number is
right. All constants are exact. A grep of [8] for "[2", "Baker", "Irving" and "Lem. 18" finds [2] only on pp. 3, 11
(three times), 13 (fn 4), 37 (A.5) and in the references, and [19, Lem. 18] only on p. 13 ("Lemma A.8 and ... Lemma A.9
prove the version of [19, Lems. 18-22 and §4.8] needed here", and fn 4). So **[8] does not use [2] Lemma 5 as a proof
step**: it re-proves the Lemma 18 role with its own inputs (Lemma 2.20, Props 2.16/2.18, (2.18)), and Lemma A.8's
"free factor of length at least x^c ... give Type I" goes to those inputs. The three cases do cover every allowed N
(interval arithmetic now written in L0). At [19]'s numbers all stated hypotheses and δ-constraints hold, with Thm
2.8(iii)'s first condition binding. Labels are right apart from X3-X6.

| # | Class | Location | Finding | Fix (applied) |
|---|---|---|---|---|
| X1 | GAP | "Statement" (Def 1 paraphrase); [19] table | Def 1 is for "an arithmetic function f with support contained in [x, 2x]". The card dropped this. Lemma 5's f = α ∗ ψ with MN ≍ x is supported in [c²x, C²x] (Def 2.5(i)), not in [x, 2x], and [19] Lemma 18 puts n ∈ [x, 2x] into its conclusion. A sharp cutoff of a convolution is not itself a convolution, so neither Lemma 5 nor [15] Def 2.6 gives the cut-off sum directly. [2] p. 8 defers this to "a suitable smooth partition of unity ... [15, Section 3]"; [8] Lemma A.8 "controls the associated boundary majorants". Not an error in the mathematics, but the card claimed a full hypothesis check and did not record it | Def 1 paraphrase corrected; new FORM finding F5 (in [2] and [19]); counts updated |
| X2 | OVERSTATEMENT | U4; script C3N label | "Lemma 5 would need η slightly larger, as [19] takes." [8]'s E_r (2.5) sums over q ≤ x^{1/2+2ω−ε}, the same "θ − ε" format as Def 1. At η = 59/4250, Lemma 5 gives level 0.5253 − ε for every ε, which is what [8]'s format needs. Only [19]'s ε-free q ≤ x^{0.5253} needs η > 59/4250 | U4 reworded; C3N label corrected and `.out` regenerated |
| X3 | OVERSTATEMENT | L2, T1, classification, Inputs | "[15] Lemma 3.4(iii)" cited for "smooth ⇒ SW". Lemma 3.4(iii) (p. 19) is stated for the Heath-Brown factors α_k (and their convolutions). The general fact is one sentence in its proof: "For k > j, α_k is smooth, and the SW property follows from the Poisson summation formula". Details are omitted there, including the 1_{(·,r)=1} twist of Def 2.5(ii) | Citations changed to "the Poisson argument in the proof of [15] Lemma 3.4(iii)" |
| X4 | SLIP | Result; L0; Script | Coverage was credited to [C: A11], and Script says "the proof of coverage is the interval arithmetic in L0", but L0 contained no interval arithmetic | L0 now states γ0(η) < 2/5 + η (199/600 < 2/5, 119/240 < 1) and 2/5 + η < 3/5 − η (η < 1/10), and N ≪ x (M ≫ 1). Coverage relabelled [P], with A11 as a sanity check |
| X5 | STYLE | Result | "[2] Lemma 4 = [15] Thm 2.8(iii),(iv)". Lemma 4 is derived from Thm 2.8 together with Def 2.6 and Lemma 2.10(iii) (L3-L7) | "=" → "derived from" |
| X6 | STYLE | Sources ([15]) | "[2] cites the journal version ...; the cited items match v3's content [Lit]". The journal version was not consulted. What was checked is that [2]'s quoted Thm 2.8 constants and the Def 2.5/Def 2.6/§3 content agree with v3 | Reworded |
| X7 | STYLE (weak checks) | Script | A12 is true by construction (min(g, 1 − g) for g ∈ [2/5 + η, 3/5 − η]) and tests nothing about SW. A12N is trivially false (3/5 − η > 1/2). C3N is the negation of C1's equality, so it adds nothing. D1N's "(z prime)" was not checked by the script (the auditor verified it). The Script section listed only A1, A10, B6, A11/A12 as weak | Script section extended |
| X8 | STYLE | Result, "Where SW is used" | As written, [2]'s case 2 goes through Lemma 4, which assumes both factors SW, so [2] invokes α SW throughout case 2. "Only when N > M" is what is *needed* if one goes to [15] Def 2.6 directly | "used" → "needed"; [2]'s literal route noted |
| X9 | STYLE | Header; Script counts | "Not yet audited"; runtime | Updated |

Counts: 0 ERROR, 1 GAP, 2 OVERSTATEMENT, 1 SLIP, 5 STYLE. **Verdict:** the card's conclusions stand.
- [2] Lemma 5 is correct relative to its inputs, with no ERROR, GAP or MISPRINT in [2] or in [8] fn 4.
- [8] does not use Lemma 5 as a proof step.
- At [19]'s parameters every stated hypothesis holds, with δ < 3.47·10^{−8} binding.
- The new FORM F5 (the [x, 2x] cutoff) is a standard technicality, handled by [15] §3 and by [8] Lemma A.8's boundary
  majorants. It does not change the conclusion.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact); **[Cl]** claimed in a source, proof not checked here; **[O]** open.
Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM / OK.

**Result.**
- No ERROR, GAP or MISPRINT in [2] Lemma 5, in its proof, or in [8] footnote 4.
- [2] Lemma 5 is **[P] relative to** [2] Lemma 3 (checked in `notes/oai186-baker-irving-L3-check.md`), [2] Lemma 4
  (derived from [15] Thm 2.8(iii),(iv) **[Cl]**; *audit X5*), and [15]'s Type 0 argument and Lemma 3.4(iii) [Lit]. Every constant in the proofs
  of Lemmas 4 and 5 (2/95, 62/1445, 46/685, 199/600 + 119η/240, 7/600 − 3δ/10 + 17η/240, 1/80 − 9δ/32 + η/32,
  1/68 − 7δ/34) was re-derived as an exact identity [C: A1-A10]. Coverage of all N ≥ x^{199/600+119η/240} by the
  three cases [P] (interval arithmetic in L0; sanity check [C: A11]; *audit X4*).
- **Where the Siegel-Walfisz (SW) hypothesis on α is needed.** As written, [2] invokes it throughout case 2 (Lemma 4
  assumes both factors SW). It is *needed* only in case 2, and only when the smooth factor is the longer one (N > M, roughly N ∈ (x^{1/2}, x^{3/5−η}]). [15] Def 2.6 asks SW only of the factor at the
  smaller scale, so there α is the factor that must be SW [P; A12 only checks the interval arithmetic] (*audit X8*). This is the "interchange" of [8] p. 13, to
  which footnote 4 is attached. [2] states neither the interchange nor that ψ (smooth) is SW (T1).
- **[8]'s use.** [8] does **not** use [2] Lemma 5 as a step. Footnote 4 (p. 13) is a remark on [19]'s route: [19]
  Lemma 18(I) invokes [2] Lemma 5 without stating Lemma 5's SW hypothesis on α. Every checkable statement in
  footnote 4 is correct: Lemma 5 has the SW hypothesis [Lit, [2] p. 7]; [19] Lemma 18(I) invokes it [Lit, [19]
  p. 35]; the identity µ_{<z} = µ ∗ ψ(·, z) holds [P, C: D1, D2]; and [19]'s property (3) is on p. 37 [Lit]. [8]'s
  own Prop 2.22 replaces each case of Lemma 5 by its own input (table U below).
- At [19]'s parameters (η = 0.0138825, δ = 10^{−10}, level 0.5253) every hypothesis of Lemma 5 and every
  δ-constraint inside its proof holds [C: B0-B6]. The binding one is [15] Thm 2.8(iii)'s first condition, which
  needs δ < 3.47·10^{−8} at that η [C: B5, NEG B5N].

## What is checked

- [8] footnote 4 (p. 13; text layer and 130-dpi image): what it says, where it is attached, and each of its claims.
- [2] Lemma 5 (p. 7, image), with its proof line by line, and the parts of Def 1 (p. 3), (1.4) (p. 3), Lemma 3
  (p. 4) and Lemma 4 (pp. 6-7, image) that the proof uses.
- The [15] statements that the proof cites: Def 2.6 (p. 10), Thm 2.8 (p. 11), Lemma 2.10(iii) (p. 12), Lemma 3.4
  (p. 19), and the Type 0 case of the proof of Lemma 2.7 (pp. 21-22). Read, not re-proved.
- The hypotheses at [19]'s numbers (Lemma 18(I), pp. 34-35) and the comparison with [8]'s numbers ((2.19), p. 11;
  Prop 2.22, p. 12).

How [2] enters [8] (grep of [8]'s text for "[2"): p. 3 (sieve antecedent), p. 11 (Lemma 2.20 proof: [2, Lem. 3];
footnote 1; §2.3 "the Harman-sieve minorant of Baker and Irving [2]"), p. 13 (footnote 4: [2, Lem. 5]), p. 37 (A.5:
[2, Lem. 3]). Lemma 3 is covered by the L3 card. This card covers footnote 4 only.

## Sources

All files were fetched with curl on 2 Dec 2026, each into its own new empty directory under `/tmp/claude-0/h186bi5/`
(`s2`, `s8`, `s15`, `s19`). Text was read with `pdftotext -layout`. [2] pp. 6-7, [8] p. 13 and [19] p. 35 were
rendered with `pdftoppm -r 130` and read as images.

- [2] R.C. Baker, A.J. Irving, "Bounded intervals containing many primes", arXiv:1505.01815v1,
  https://arxiv.org/pdf/1505.01815v1. SHA-256 `eafa5de75e20a226bb151fce3463de2248c05d2d455410717f1371adb0a5ef9e`
  (matches). Read pp. 1-8 (Lemma 1 to Lemma 6, Def 1, (1.4), the SW remark on p. 8) and p. 12 (Lemma 7's use of
  Lemma 5).
- [8] OpenAI, short_gaps.pdf, https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf.
  SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (matches). Read p. 11 (Lemma 2.20,
  (2.18), (2.19)), p. 12 (Prop 2.22, (2.24)), p. 13 (proof of Prop 2.22, footnotes 2-4; also as image), p. 37
  (Lemma A.8 statement and start of proof).
- [15] D.H.J. Polymath, arXiv:1402.0811v3, https://arxiv.org/pdf/1402.0811v3. SHA-256
  `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (matches the earlier cards). [2] cites the
  journal version as its [8] (not consulted). [2]'s quoted Thm 2.8(iii),(iv) constants and the Def 2.5 / §3 Type 0
  content it uses agree with v3 [Lit] (*audit X6*).
- [19] J. Stadlmann, arXiv:2309.00425v3, https://arxiv.org/pdf/2309.00425v3. SHA-256
  `d356514b423fbd799642e53ed92cad434b084da3630f444a2cc90c084e9ea399` (matches the earlier cards). Read pp. 34-35
  (Lemma 18 and proof; p. 35 also as image), pp. 36-37 (Lemma 20, set B, property (3)).

No source failed to open.

## [8] footnote 4 (p. 13, image) [Lit]

Attached to the sentence (proof of Prop 2.22, p. 13): "The localized coefficients are those in [19, Lems. 19-20],
with the corrected sixth region. They satisfy Siegel-Walfisz uniformly in their endpoints and auxiliary coprimality
conditions by Lemma A.8, so the two factors may be interchanged.⁴"

Footnote 4: "The nonsmooth factor in [2, Lem. 5], invoked by [19, Lem. 18(I)], must satisfy Siegel-Walfisz. The
identity µ_{<z} = µ ∗ ψ(·, z), where µ_{<z}(n) := µ(n)1_{P⁺(n)<z} and z = x^{ξ*}, does not by itself remove the
first-crossing and prime-order restrictions. Lemma A.8 proves the property for the actual localized coefficients,
uniformly in endpoints and auxiliary coprimality, with one fixed divisor exponent, and controls the associated
boundary majorants. The corresponding hypothesis is explicit in [19, proof of Lem. 20, property (3)]."

| # | Claim in fn 4 | Check | Status |
|---|---|---|---|
| N1 | [2] Lemma 5's nonsmooth factor must be SW | [2] p. 7: "α satisfies the Siegel-Walfisz theorem" is a hypothesis. It is used in case 2 when N > M (A12) | OK [Lit + P] |
| N2 | [19] Lemma 18(I) invokes [2] Lemma 5 | [19] p. 35: "For option (I), we use Lemma 5 of Baker and Irving [2]." Lemma 18(I) (p. 34) has no SW hypothesis on α; (II) has one for both factors | OK [Lit]. Confirms the FORM finding 2 of `notes/oai186-appA6-check.md` |
| N3 | µ_{<z} = µ ∗ ψ(·, z) | Euler products: Σ µ(n)1_{P⁺(n)<z}n^{−s} = ∏_{p<z}(1 − p^{−s}) = ∏_p(1 − p^{−s}) · ∏_{p≥z}(1 − p^{−s})^{−1}. Needs ψ(1, z) = 1 ([8] p. 11) and P⁺(1) < z. Strict "<" matters: with "≤" the identity fails when z is prime | OK [P, C: D1, D2, NEG D1N] |
| N4 | The identity "does not by itself remove the first-crossing and prime-order restrictions" | A remark about why SW of the localized coefficients needs an argument. Not checkable as a statement | [Cl]; the argument it points to (Lemma A.8) is [P] in `notes/oai186-appA6-check.md` step 9 |
| N5 | Lemma A.8 proves SW for the localized coefficients, uniformly | Lemma A.8 statement read (p. 37) | [Lit]; proof: appA6 card |
| N6 | The hypothesis is explicit in [19, proof of Lem. 20, property (3)] | [19] p. 37: "(3) If S ⊆ {1, ..., k} with ∏_{i∈S} N_i(x) ≥ x^δ = x^{10^{−10}}, then ⋆_{i∈S} β_i has the Siegel-Walfisz property." | OK [Lit] |

## Statement ([2] p. 7, image) [Lit]

**Lemma 5.** Suppose 0 ≤ η < 2/95. Let f = α ∗ ψ, where α and ψ are coefficient sequences at scales M and N. Assume
that MN ≍ x, that **α satisfies the Siegel-Walfisz theorem**, that **N ≥ x^{199/600+119η/240}**, and that ψ(n) is
smooth. Then f has exponent of distribution θ0(η) to smooth moduli.

Here θ0(η) = 1/2 + 7/300 + 17η/120 ((1.4), p. 3). Def 1 (p. 3): an arithmetic function f **with support contained in
[x, 2x]** (*audit X1*) has exponent θ to smooth moduli if for every ε > 0
there is δ > 0 such that, for every P that is a product of distinct primes < x^δ, every a with (a, P) = 1 and every
A > 0, Σ_{q ≤ x^{θ−ε}, q | P} |Σ_{n≡a (q)} f(n) − φ(q)^{−1}Σ_{(n,q)=1} f(n)| ≪ x(log x)^{−A}.

Write ϖ0(η) := 7/600 + 17η/240, so θ0 = 1/2 + 2ϖ0 [C: A1]. For a target level θ0 − ε one runs Lemmas 3 and 4 at
ϖ = ϖ0 − ε/2 with δ small; this is the room the proof uses for its strict inequalities.

## Re-derivation of the proof ([2] p. 7, with Lemma 4 on pp. 6-7)

| # | Step ([2]) | Re-derivation | Status |
|---|---|---|---|
| L0 | "We consider 3 cases, depending on the size of N" | Case 1: N ≥ x^{3/5−η}. Case 2: x^{2/5+η} ≤ N ≤ x^{3/5−η}. Case 3: x^{199/600+119η/240} ≤ N ≤ x^{2/5+η}. They cover every N allowed by the hypothesis: γ0(η) = 199/600 + 119η/240 < 2/5 + η (since 199/600 < 2/5 and 119/240 < 1), 2/5 + η < 3/5 − η (since η < 2/95 < 1/10), and N ≪ x since M ≫ 1. So the three closed ranges are contiguous and reach every N ≥ x^{γ0(η)} (*audit X4*) | [P] [C: A11 (sanity); NEG A11N: without case 2, N = x^{1/2} is uncovered] |
| L1 | Case 1, "very trivial ... Type 0 sums near the end of [8, Section 3]": if θ0 < 3/5 − η, i.e. η < 46/685, then N ≥ x^ε q for all q ≤ x^{θ0−ε} | (3/5 − η) − θ0(η) = (137/120)(46/685 − η), so the threshold is exact. Then x^ε q ≤ x^{θ0} < x^{3/5−η} ≤ N. [15] pp. 21-22: for ψ smooth at scale N, Poisson gives Δ(ψ; b (q)) ⪅ (N/q)(N/q)^{−2}, and (3.14) sums Σ_q \|Δ(α ⋆ ψ; a (q))\| ⪅ M·N·(Q/N)² = x^{1−2ε+o(1)} with Q = x^{θ0−ε}. Only (m, q) = 1 contributes to either side, and no hypothesis on α beyond being a coefficient sequence is used | [P] [C: A6, NEG A6N]; Type 0 [Lit] |
| L2 | Case 2: "the result follows by Lemma 4" | Lemma 4 needs x^{2/5+η} ≤ N ≤ M ≤ x^{3/5−η} with both factors SW. If N ≤ M, apply it to (α, ψ): ψ is SW because it is smooth at scale N ≥ x^{2/5} (the Poisson argument in the proof of [15] Lemma 3.4(iii), p. 19, which is stated there for the Heath-Brown factors; *audit X3*). If N > M, apply it with the roles exchanged, which needs α SW. In both cases the shorter scale min(N, M) lies in [x^{2/5+η}, x^{1/2}] up to constants | [P] [C: A12; NEG A12N]. **T1** |
| L3 | Lemma 4: [15] Thm 2.8(iii) at σ = 1/10 − η; (160/3)ϖ + 16δ + (34/9)σ < 1 ⇔ ϖ < 7/600 − 3δ/10 + 17η/240 | Exact identity 1 − (160/3)ϖ − 16δ − (34/9)(1/10 − η) = (160/3)(7/600 − 3δ/10 + 17η/240 − ϖ) | [C: A2; NEG A2N] |
| L4 | 64ϖ + 18δ + 2σ < 1 ⇔ ϖ < 1/80 − 9δ/32 + η/32; weaker than L3 for small δ iff η < 2/95 | 1 − 64ϖ − 18δ − 2σ = 64(1/80 − 9δ/32 + η/32 − ϖ), and (1/80 + η/32) − ϖ0(η) = (19/480)(2/95 − η) | [C: A3, A4] |
| L5 | (iv): 68ϖ + 14δ < 1 ⇔ ϖ < 1/68 − 7δ/34; weaker for small δ iff η < 62/1445 | 1/68 − ϖ0(η) = (17/240)(62/1445 − η) | [C: A5] |
| L6 | "either part (iii) or (iv)" | [15] Def 2.6 (p. 10): Type I^(i) covers x^{1/2−σ} ⪅ N ⪅ x^{1/2−2ϖ−c}; Type II^(i) covers x^{1/2−2ϖ−c} ⪅ N ⪅ x^{1/2}; each needs SW only for β, the factor at scale N (the smaller). Thm 2.8 (p. 11): (iii) gives Type I^(4), (iv) gives Type II^(1). At σ = 1/10 − η the union is [x^{2/5+η}, x^{1/2}], which is Lemma 4's N range. The Type I range is nonempty iff σ > 2ϖ0 iff η < 46/685 (the same constant as L1); if it were empty, Type II alone would cover the range. x^δ-smooth squarefree q \| P lie in D^(i)_I(x^δ) for every i ([15] Lemma 2.10(iii), p. 12), with I the primes dividing P | [Lit + P] [C: A9]; Thm 2.8(iii),(iv) [Cl] |
| L7 | "recalling θ = 1/2 + 2ϖ" | Q ⪅ x^{1/2+2ϖ} in Def 2.6, and θ0 − ε = 1/2 + 2(ϖ0 − ε/2) | [P] [C: A1] |
| L8 | Case 3: "if N ≤ x^{2/5+η} we appeal to Lemma 3. This requires N ≥ x^{1/4+7ϖ+2δ}" | Lemma 3 needs x^{1/2−σ} ⪅ N ⪅ x^{1/2} and (2.2) 4σ + 28ϖ + 8δ < 1. With σ = 1/2 − γ this is γ > 1/4 + 7ϖ + 2δ. N ⪅ x^{1/2} holds since 2/5 + η < 1/2. No hypothesis on α | [P] [C: A8, A10] |
| L9 | "satisfied provided we choose a sufficiently small δ and N ≥ x^{199/600+119η/240}" | 1/4 + 7ϖ0(η) = 199/600 + 119η/240 exactly. With ϖ = ϖ0 − ε/2 the requirement is γ > γ0 − 7ε/2 + 2δ, which N ≥ x^{γ0} satisfies once δ < 7ε/4. So the non-strict "≥" in the statement is fine | [P] [C: A7, NEG A7N] |

**Classification of [2] Lemma 5.** [P] relative to:
- [2] Lemma 3: [P] in the L3 card, relative to [15] §5.3, Cor 5.3 (see `notes/oai186-pm-cor53-check.md`; Shiu
  inside the deep inputs stays [Cl]), BV and Cor 4.16 [Cl];
- [15] Thm 2.8(iii) (Type I^(4); needs Deligne, [15] p. 11) and (iv) (Type II^(1)): **[Cl]**;
- [15] Type 0 argument (pp. 21-22) and the Poisson argument for "smooth ⇒ SW" in the proof of Lemma 3.4(iii)
  (stated there for the Heath-Brown factors; sketched, details omitted): [Lit] (*audit X3*).

## [19]'s use and [8]'s use

**[19] Lemma 18(I)** (pp. 34-35) [Lit]: δ = 10^{−10}; f = α ⋆ β, α a coefficient sequence, β smooth at scale
N = x^{γ(x)}, γ(x) ≥ 0.33856 − δ; conclusion for q ≤ x^{0.5253}, q | P(x^δ), (q, a) = 1, any a ∈ Z. Proof: "we use
Lemma 5 of Baker and Irving [2]. We take η = 0.0138825 to get θ = 0.5253 and observe that 0.33856 > 199/600 +
119η/240."

| # | Item | Check | Status |
|---|---|---|---|
| S1 | η = 0.0138825 < 2/95 (and < 62/1445, 46/685) | [C: B2] | OK |
| S2 | θ0(0.0138825) ≥ 0.5253 | θ0 = 0.5253 + 1/48 000 000 (exact). That excess is the ε of Def 1 | OK [C: B1] |
| S3 | 0.33856 − δ ≥ 199/600 + 119η/240 | 0.338550072917 < 0.33856 − 10^{−10}; margin 9.927·10^{−6} (the distinputs card's 9.93e-6) | OK [C: B3] |
| S4 | Def 1's δ ("there exists δ") at [19]'s fixed δ = 10^{−10} | Every δ-constraint in L1-L9 at ϖ = 0.01265, δ = 10^{−10} holds; Thm 2.8(iii)'s first condition is the tightest, with δ < (10/3)(ϖ0(η) − 0.01265) = 3.47·10^{−8}. [19] does not state this; it holds | OK [C: B4, B5; NEG B5N at δ = 10^{−7}] |
| S5 | (q, a) = 1 for arbitrary a ([19]) vs (a, P) = 1 ([2] Def 1) | q \| P and (q, a) = 1 iff q \| P' := P/(a, P), and (a, P') = 1 | FORM, OK [C: B6] |
| S6 | α SW | not in the statement of Lemma 18(I). Supplied where (I) is applied: property (3) of B in Lemma 20 (p. 37), and "after verifying ... Siegel-Walfisz" in Lemma 19 (p. 35) | FORM in [19] (known; appA6 card finding 2). [8] fn 4 says exactly this |

**[8]'s use** (Prop 2.22, proof on p. 13) [Lit]. [8] needs densely divisible moduli (E_r, r ≤ 3), so it cannot quote
[2] Lemma 5 (smooth moduli; and its case 2 goes through [15] Thm 2.8(iii), a Type I^(4) estimate). It reproduces
Lemma 5's three cases with its own inputs:

| # | Lemma 5 case | [8] replacement (p. 13) | Check | Status |
|---|---|---|---|---|
| U1 | Case 3 (Lemma 3), N from x^{1/4+7ϖ+2δ} to x^{2/5+η} | Lemma 2.20 (first assertion, A.5) for x^{c*−τ} ≤ N ≤ x^{1/2} | at η = 59/4250, ϖ0 = 253/20000 = ω and Lemma 5's threshold is 1/4 + 7ω = 0.33855 = c* − 10^{−5}, which is (2.17)'s threshold at δ → 0 | OK [C: C1, C2]; L3 card |
| U2 | Case 2 (Lemma 4, with interchange when N > M) | Props 2.16 / 2.18 on [x^{a*−τ}, x^{b*+τ}], "so the two factors may be interchanged" (needs the localized coefficient SW: Lemma A.8) | same structure; the window and the coverage are checked in `notes/oai186-appA6-check.md` steps 4-6 | OK [Lit]; appA6 card |
| U3 | Case 1 (Type 0) | (2.18): N ≥ x^{θ+ε0}, "the Type 0 argument [15, §3 ...]" (p. 11) | same argument ([15] pp. 21-22) | OK [Lit] |
| U4 | η and ε | [8]'s level 0.5253 is exactly θ0(59/4250). [8]'s E_r (2.5) runs over q ≤ x^{1/2+2ω−ε}, the same "θ − ε" format as Def 1, so η = 59/4250 would match it. Only [19]'s ε-free q ≤ x^{0.5253} needs η slightly larger, as [19] takes (*audit X2*) | [C: C1, C3, NEG C3N] | FORM |

## Findings

| # | Class | Where | Finding |
|---|---|---|---|
| T1 | TERSE ([2]) | p. 7, case 2 | "the result follows by Lemma 4". Lemma 4 assumes N ≤ M and both factors SW. When N ≤ M one needs ψ SW (true: smooth at scale ≥ x^{2/5}, by the Poisson argument in the proof of [15] Lemma 3.4(iii); *audit X3*); when N > M the roles must be exchanged, and that is where α SW is needed. [2] states neither. [15] Def 2.6 asks SW only of the smaller-scale factor, so Lemma 5's SW hypothesis on α is *needed* exactly for N > M (*audit X8*: [2]'s literal route via Lemma 4 invokes it throughout case 2) [P; A12, A12N only check the interval arithmetic]. Not an error |
| F1 | FORM ([2]) | p. 6, Lemma 4 | "x^{2/5+η} ≤ N ≤ M ≤ x^{3/5−η}" with MN ≍ x: at the ends of case 2, M can fall below x^{2/5+η} by a constant factor. Harmless: [15] Def 2.6's ranges are stated with ⪅ |
| F2 | FORM ([2]) | p. 7, case 3 | "N ≥ x^{1/4+7ϖ+2δ}" where Lemma 3 needs a strict inequality with σ fixed. The ε of Def 1 gives the room (L9) |
| F3 | FORM ([19]) | p. 34, Lemma 18(I) | No SW hypothesis on α although [2] Lemma 5 needs it. Already recorded (appA6 card); confirmed. [8] fn 4 makes it explicit |
| F4 | FORM ([19]) | p. 35 | (q, a) = 1 with arbitrary a ∈ Z, versus (a, P) = 1 in [2] Def 1; equivalent after replacing P by P/(a, P) [C: B6] |
| F5 | FORM ([2], [19]) | [2] p. 3 Def 1 and p. 7; [19] p. 35 | Def 1 is for f supported in [x, 2x], but Lemma 5's f = α ∗ ψ (MN ≍ x) is supported in [c²x, C²x]. [19] Lemma 18's conclusion restricts to n ∈ [x, 2x]. A sharp cutoff of a convolution is not a convolution, so neither statement follows literally from [15] Def 2.6. The standard fix is the smooth partition of [15] §3, to which [2] p. 8 defers. [8] Lemma A.8 controls the boundary majorants explicitly. Harmless (*added by audit X1*) |
| O1 | OK ([8]) | p. 13, fn 4 | Every checkable claim is correct (N1-N3, N5, N6). N4 is a remark [Cl]. [8] does not rely on [2] Lemma 5 |
| O2 | OK ([2]) | p. 7 | Every constant in Lemmas 4-5 is exact (A2-A10); no misprint |

**Counts.** 8 findings: 0 ERROR, 0 GAP, 0 MISPRINT; 1 TERSE (T1, in [2]); 5 FORM (F1, F2 in [2]; F3, F4 in [19]; F5 in
[2] and [19], added by the audit); 2 OK. 10 proof steps (L0-L9), 6 footnote items (N1-N6), 6 [19] items (S1-S6), 4 [8] items (U1-U4).

## Inputs and labels

- [2] Lemma 3: [P] in `notes/oai186-baker-irving-L3-check.md` relative to [15] inputs, some [Cl].
- [15] Thm 2.8(iii) (Type I^(4), Deligne) and (iv) (Type II^(1)): [Cl]. [15] Def 2.6, Lemma 2.10(iii): [Lit].
- The Poisson argument for "smooth ⇒ SW" in the proof of [15] Lemma 3.4(iii), and the Type 0 case (pp. 21-22): [Lit]
  (sketch and argument read, not re-proved; *audit X3*).
- [8] Lemma A.8 (SW of the localized coefficients): see `notes/oai186-appA6-check.md` step 9.

## Script

`code/oai186_baker_irving_L5_check.py` (`/usr/bin/python3 -I`, standard library, seed 20261202), output
`code/oai186_baker_irving_L5_check.out`: **24 checks, 0 failures, 8 controls; 8.0 s** (audit re-run). Everything is exact
(Fractions; linear forms compared coefficient by coefficient).
- Part A: the constants of Lemmas 4-5 as linear-form identities (A1-A10), the coverage of the three cases (A11, exact
  grid plus random rationals), and which factor is the shorter one in case 2 (A12).
- Part B: [19]'s numbers: θ0, η bounds, the threshold margin, the δ budget, and the (q, a) reduction.
- Part C: [8]'s numbers against Lemma 5's case-3 threshold.
- Part D: footnote 4's identity µ_{<z} = µ ∗ ψ(·, z) and its inverse, for n ≤ 3000 and 11 values of z.
- Controls: A2N, A6N, A7N, A11N, A12N, B5N, C3N, D1N. Each is a wrong variant that must fail, and each fails.
- Weak checks: A1 and A10 are one-line arithmetic; B6 is an elementary gcd fact. A11/A12 sample exponents on a grid;
  the proof of coverage is the interval arithmetic in L0. *Audit X7:* A12 is true by construction and tests nothing
  about SW; A12N is trivially false (3/5 − η > 1/2); C3N is the negation of C1's equality and adds nothing; D1N's
  "(z prime)" is not checked by the script (the auditor verified it: mismatches only at z = 2, 3, 5, 7, 11, 13, 31).

## Not checked

- [15] Thm 2.8(iii),(iv) themselves (Type I^(4) via Deligne; Type II^(1)).
- [19] Lemma 19's "after verifying ... Siegel-Walfisz" and the Baker-Weingartner input (see the appA6 card).
- [2]'s other lemmas (1, 2, 6-13) and its sieve; [2] Lemma 7's use of Lemma 5 (p. 12).
- The published Math. Z. version of [2].

Next unresolved: [15] Cor 4.16 (first bound) / Prop 4.12, the complete-exponential-sum input shared by [2] Lemma 3
(hence A.5) and [8] Lemma A.3, which is still [Cl].
