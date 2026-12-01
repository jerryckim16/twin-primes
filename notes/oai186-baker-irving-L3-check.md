# Rung 186: Baker-Irving [2] Lemma 3 (smooth Type I/II on smooth moduli), as used by [8] App. A.5

2026-12-01, Session 71, helper agent. Status of [8] and [2]: [8] is **Claimed (preprint)**. [2] is published (Math. Z.
286 (2017)), but here it is read in its arXiv v1. Nothing here changes the project's bound. 186 stays **not
adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open. Audited (fresh context, 1 Dec 2026);
see the Audit block below.

## Audit (fresh context, 1 Dec 2026)

Adversarial re-check. [2] v1, [8] and [15] v3 re-fetched into `/tmp/claude-0/aud71-bi/{s2,s8,s15}/` (SHA-256
`eafa5de7...a5ef9e`, `456f05e0...0b930`, `f4b4556f...b65c`, all match). Re-read [2] pp. 4-6 (pp. 5-6 also as 130-dpi
images), [8] p. 7 (Prop 2.11 proof, (2.5)), p. 11 (Lemma 2.20, fn. 1), pp. 12-13 (Prop 2.22 and proof), pp. 31-32
(Lemmas A.1-A.3), p. 35 (A.4.2), p. 37 (A.5), and [15] pp. 6-7 ((1.4)), p. 19 (Lemma 3.4), p. 37 (Cor 4.16), pp. 43-50
(Lemma 5.2 to Thm 5.8). Script re-run (29 checks, 0 failures, 11 controls, 0.8 s; was 28/10).

Confirmed. **M2 stands**: the p. 6 image prints "x^{−1−28ϖ−8δ−31ε}" and "31ε/4"; from [2]'s own two preceding lines
(x^{6−δ−12ε} against N^{−4}x^{7+28ϖ+21ε+7δ}) the ε-coefficient is −12 − 21 = −33. Harmless (ε → 0). M1 confirmed on the
p. 5 image. RQ² = (RQ)²/R ⪅ x^{1+4ω+δ+O(ε)}/N with N = x^γ, γ > 1/4 + 7ω + 2δ, gives exponent
1 + 4ω + δ − γ < 3/4 − 3ω − δ (≈ 0.712 at [8]'s numbers). 7 · 253/20000 = 0.08855, so 1/4 + 7ω = 0.33855 exactly.
[15] p. 48 states the q0 dichotomy explicitly ("since q1, q2 have no prime factor less than D0, we have either q0 = 1 or
q0 ≥ D0"), and p. 49 uses it for Σ'_0. [15] uses (5.15) only once, for the ℓ = 0 diagonal (p. 47). τ in Prop 2.22 is fixed
on p. 13 ("0 < τ ≤ 10^{−10} ... with the three upper bounds in (2.24) decreased by τ"), which makes (2.17) at
σ = 1/2 − c* + τ exactly (2.24)_1 with c* − τ. No TERSE item is really a GAP: T1 follows from A.5's stated windows, and
T2's inputs are in [8] itself (Prop 2.11 proof, Lemma A.2, A.4.2). Labels are right ([Lit] for the statements read,
[Cl] for Shiu/(1.4), BV and Cor 4.16/Prop 4.12).

| # | Class | Location | Finding | Fix (applied) |
|---|---|---|---|---|
| X1 | SLIP | Parameters, "margin of (2.17) ≥ 3.2·10^{−5}" | 4(10^{−5} − 2δ − τ) with δ < 10^{−6}, τ ≤ 10^{−10} has infimum 4(8·10^{−6} − 10^{−10}) = 3.19996·10^{−5} < 3.2·10^{−5}; the script's own C1 prints 3.19996e-05 | Reworded to "> 3.19996·10^{−5} (infimum, not attained)"; new exact check C6 and control C6N |
| X2 | SLIP | M2 row | "the coefficient is 6 − 12 − 21 − 6 = −33": the 6s are spurious; the ε-coefficient is −12 − 21 | Corrected, with the two exponents named |
| X3 | SLIP | "What is checked"; Parameters | Prop 2.22's proof, with τ and "by the first inequality of (2.24)", is on p. 13, not p. 12 | Page corrected; τ's defining sentence quoted |
| X4 | OVERSTATEMENT | Result; T1 | "A.5 *does* need RQ² ≪ x". [15] uses (5.15) only for the ℓ = 0 diagonal (p. 47), whose "+1" terms total ⪅ RQ²; against the target N²M/R ≥ x^{1+2ε} any RQ² ⪅ x^{1+ε} suffices. RQ² ≪ x is [15]'s sufficient condition, used by [2] and hence A.5, not a necessity | "needs" → "uses", with the weaker condition noted |
| X5 | OVERSTATEMENT | Result ("[8] states neither"); T2 | A.5 states neither, but [8] has both inputs: Lemma A.2 (p. 32) is stated for "the dispersion reduction of [15, §5.3]" and sums over q0 ≥ D0; A.4.2 (p. 35) states "every q0 > 1 exceeds D0"; and the pointwise bound for Cor 5.3 is in the proof of Prop 2.11 (p. 7: E(q) ≪ xφ(q)^{−1}(log x)^{O(1)} via Shiu for coefficient sequences at scale x; α⋆β is one by Prop 2.10). "Exceptional" in A.5 may also mean the ℓ = 0 diagonal, where A.1 suffices. T2 stays TERSE (citation compression) | Result and T2 reworded |
| X6 | STYLE | Parameters | "(2.17) ⇔ (2.24)_1 + τ" is garbled | Replaced by "1/4 + 7ω + 2δ < c* − τ (first inequality of (2.24) with c* decreased by τ)" |
| X7 | STYLE | "What is checked"; Parameters | "Lemma 2.20(i)": [8] Lemma 2.20 has no item (i); it has a "first assertion" | Renamed |
| X8 | STYLE (weak checks) | Script | B12 is a tautology (already labelled); D1, D2 are elementary gcd facts true by construction; in A2, (d1, d2) = 1 is guaranteed by the sampling (r q0 q1 q2 squarefree), so A2 does not test the squarefreeness argument; A2N uses 3 hand-picked pairs. Not misleading, but the card presented them as on a par with A1/A3/A5 | Listed under Script |
| X9 | STYLE | Header; counts | "Not yet audited"; script counts | Updated |

Counts: 0 ERROR, 0 GAP, 2 OVERSTATEMENT, 3 SLIP, 4 STYLE. **Verdict:** the card's conclusions stand. [2] Lemma 3 is
correct up to M1 (known) and M2 (new, confirmed on the image); every hypothesis holds for [8]'s parameters with
(2.17) margin > 3.19996·10^{−5}; "No ERROR or GAP in [8]" stands, with T1/T2 as TERSE citation compressions.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact); **[Cl]** claimed in a source, proof not checked here; **[O]** open.
Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM / OK.

**Result.**
- No ERROR or GAP, in [2] Lemma 3 or in [8]'s use of it (A.5 = first assertion of [8] Lemma 2.20).
- The proof of [2] Lemma 3 was re-derived line by line. It is correct up to two harmless MISPRINTs:
  - M1, the gcd (h, q1) should be (h, rq1). [8] footnote 1 already corrects it.
  - M2, the coefficient 31ε should be 33ε.
- [8]'s parameters satisfy every hypothesis, with the order-three example's thin margin quantified (C1-C4, C6).
- **The open item of `notes/oai186-pm53-setup-check.md` (audit B2, H3, H5) is settled.** A.5 *uses* both
  RQ² ≪ x and "q0 = 1 or q0 ≥ D0". (RQ² ≪ x is [15]'s sufficient condition for the ℓ = 0 diagonal, its only use;
  RQ² ⪅ x^{1+ε} would do there. The q0 dichotomy is needed for Σ'_0.) Both come in through [2]'s "follow the
  reduction in [15, §5.3] until (5.28)".
  - [2] checks (5.15) RQ² ≪ x explicitly (p. 4).
  - The q0 dichotomy comes from [15] Lemma 5.2 / Cor 5.3 and the move of the primes ≤ D0 (p. 44).
  - Both hold for [8]'s parameters [C: B5, B6, B14, C3, D1, D2]. A.5 states neither (T1, T2); [8] has the q0 ≥ D0
    sum in Lemma A.2 (p. 32) and the move of small primes in A.4.2 (p. 35).

## What is checked

- The "[2, Lem. 3]" input that `notes/oai186-pm53-setup-check.md` (rows U3, H3, H5 and audit B2) left open, and the
  A.5 paragraph of `notes/oai186-appA4-check.md`. That paragraph compared A.5 with [2]'s p. 5 only and did not
  re-derive [2]'s proof. Its finding 6 (= M1 here) is confirmed, not re-counted.
- How [2] enters [8]. Only one place uses [2] Lemma 3: §A.5, p. 37, which proves the first assertion of Lemma 2.20
  (p. 11) ("Apply [2, Lem. 3, (2.3)-(2.4)] ..."), together with footnote 1 (p. 11). [8] cites [2] elsewhere only for the sieve: p. 3, p. 11 (§2.3), and footnote 4 on p. 13, which cites [2, Lem. 5]. Those citations are not part of this card. [grep of the text of [8] for "[2"]
- The first assertion of Lemma 2.20 is used in the proof of Prop 2.22 (p. 13) for smooth factors of length x^{c*−τ} to x^{1/2} ("by the first
  inequality of (2.24)").

## Sources

All files were fetched with curl on 1 Dec 2026, each into its own new empty directory under `/tmp/claude-0/s71-bi/`. Text was read with
`pdftotext -layout`. [2] pp. 4-6 and [8] p. 37 were rendered with `pdftoppm -r 130` and read as images.

- [2] R.C. Baker, A.J. Irving, "Bounded intervals containing many primes", **arXiv:1505.01815v1** (the only version;
  the arXiv API search for the title returns it). https://arxiv.org/pdf/1505.01815v1, 24 pp.
  SHA-256 `eafa5de75e20a226bb151fce3463de2248c05d2d455410717f1371adb0a5ef9e` (same as the A.4 and A.6 cards).
  Read pp. 1-8 (Lemmas 1-6, Def 1); pp. 4-6 also as images. Its [8] is Polymath, "New equidistribution estimates
  of Zhang type", ANT 8 (2014), the journal version of [15].
- [8] OpenAI, short_gaps.pdf, https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf.
  SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (matches).
  Read pp. 6-7 (Defs 2.5-2.9, (2.5)), p. 10 (Prop 2.15), p. 11 (Lemma 2.20, footnote 1), p. 12 (Prop 2.22), p. 13 (footnote 4),
  pp. 31-32 (Lemmas A.1-A.3), p. 35 (A.4.2, for comparison), and p. 37 (A.5; also read as an image).
- [15] D.H.J. Polymath, arXiv:1402.0811v3, https://arxiv.org/pdf/1402.0811v3.
  SHA-256 `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (matches). Read:
  - Def 2.1 (p. 9) and Lemma 2.10 (pp. 12-13);
  - Lemma 3.4(iii) (p. 19: a smooth sequence has the Siegel-Walfisz property, by Poisson summation);
  - Cor 4.16 and its proof (pp. 37-38);
  - Thm 5.1 (5.1)-(5.2) and §5.3, pp. 42-51 ((5.5)-(5.34), Thm 5.8).

  The equation numbers [2] cites from the journal version ((5.12), (5.13), (5.15), (5.28), (5.29), (5.31), (5.32),
  (5.34), Cor 4.16, Thm 5.8) match v3's content at each place [Lit].

No source failed to open.

## Statement ([2] p. 4, image) [Lit]

**Lemma 3.** Fix ϖ, δ, σ > 0. Hypotheses:
- β is a **smooth** coefficient sequence at scale N ([15] Def 2.5), with (2.1) x^{1/2−σ} ⪅ N ⪅ x^{1/2}.
- α is a coefficient sequence at scale M, with MN ≍ x. No Siegel-Walfisz condition is placed on α.
- P is a product of distinct primes < x^δ, and (a, P) = 1.

Conclusion: Σ_{d ≤ x^{1/2+2ϖ}, d | P} |Δ(α⋆β; a (d))| ≪ x log^{−A} x for every A, provided **(2.2) 4σ + 28ϖ + 8δ < 1**.

**[8] Lemma 2.20, first assertion** (p. 11) [Lit] makes these changes:
- α and β are the same kinds of sequence, with x^{1/2−σ} ≤ N ≤ x^{1/2} and MN ≍ x.
- (2.17) 4σ + 28ω + 8δ < 1, which is (2.2) with ω = ϖ.
- The conclusion is E1(α⋆β; ω, δ, ε) ≪ x(log x)^{−L}. That is, the sum runs over q ≤ x^{1/2+2ω−ε} with
  q | P_I and q ∈ D^(1)(x^δ), for one fixed primitive class a mod P_I ((2.5), p. 7).
- I is any finite set of primes, so the moduli are **singly densely divisible**, not smooth.

## Re-derivation of [2]'s proof (pp. 4-6)

| # | Step ([2] page) | Re-derivation | Status |
|---|---|---|---|
| L0 | "Follow [15, §5.3] until (5.28)" (p. 4) | This is [15] pp. 42-50. BV (5.5) for d ≤ x^{1/2}log^{−B} needs β Siegel-Walfisz, which a smooth β at scale N ≥ x^{1/4} has ([15] Lemma 3.4(iii), p. 19). Next comes Lemma 5.2 / Cor 5.3 (discard d with Π_{p\|d, p≤D0} p > exp(log^{2/3}x)). Then d = qr with r in (5.11), and the primes ≤ D0 are moved to r, which makes q D0-rough. Then come Lemma 5.6 (Δ2, BV), Δ1 → Δ0, Cauchy-Schwarz, (5.20)-(5.21), the ℓ = 0 diagonal, completion (Lemma 4.9(ii)), X, Σ'_0, (5.26), (5.27) and (5.28). For i = 1 we have (j,k) = (0,0), so the only density input is that d = qr is in D^(1)(x^δ), and q_i r = d_i stays an original modulus | Steps up to Σ'_0: [P] in `notes/oai186-pm53-setup-check.md` (S0-S15). Cor 5.3 rests on [15] (1.4) (Shiu) [Cl]. BV [Cl] |
| L1 | (5.15) RQ² ≪ x is "the only detail to check" (p. 4) | RQ² = (RQ)²/R ⪅ x^{1+4ϖ+3ε+δ}N^{−1} ⪅ x^{1/2+σ+4ϖ+δ+3ε}. So (5.15) holds if 2σ + 8ϖ + 2δ < 1, and (2.2) implies that | [P] [C: B4, B5, B6] |
| L2 | (5.26) → (5.28) and (5.31) ⇒ (5.21) | 1/H = M/(x^ε[q1,q2]r) and [q0q1', q0q2']r = rq0q1'q2' ≍ RQ²/q0. Enlarging each h-range to the common bound ≪ x^εRQ²/(q0M) only adds nonnegative terms. Then Σ_r Σ_ℓ Σ_{q0} q0 · x^{−ε}Q²RN(q0,ℓ)q0^{−2} · M/(RQ²) ≤ x^{−ε}MN Σ_{q0} τ(q0)/q0 · L ⪅ x^{−ε}MN²/R. The ℓ = 0 term is excluded | [P] [C: A0, A6, NEG A6N] |
| L3 | Per r, prove (5.32): Υ_{ℓ,r} ⪅ x^{−ε}Q²N(q0,ℓ)q0^{−2} (p. 4). Summing over r ≍ R gives (5.31) | trivial in r | [P] |
| L4 | Phase merge (p. 5): e_r(ah/(nq0q1q2)) e_{q0q1}(b1h/(nrq2)) = e_{rq0q1}(zh/(nq2)) | z ≡ a (mod r) and z ≡ b1 (mod q0q1), so (z, rq0q1) = 1. z depends on a, b1, r, q0q1 only | [P] [C: A1, NEG A1N] |
| L5 | (2.4): Σ_n C(n)ββ̄Φ_ℓ ≪ (q0,ℓ) \|Σ_{n≡t (q0)} ...\| | C(n) is a union of ≤ (q0,ℓ) classes mod q0 ([15] p. 48, the remark before (5.34)), so the sum is ≤ (q0,ℓ) times the largest class sum | [P] [C: A5] |
| L6 | Corollary 4.16, first bound, with ψ_N(n) = β(n)β̄(n+ℓr), d = q0, d1 = rq0q1, d2 = q2 | (d1, d2) = 1 because r q0 q2 is squarefree and (q1', q2') = 1. Then [d1,d2] = rq0q1q2, δ_i = d_i, δ'_1 = rq1, δ'_2 = q2, and d \| [d1,d2]. ψ_N = ψ(u)ψ̄(u + ℓr/N) with \|ℓr/N\| ≪ 1 is inside Cor 4.16's class (fixed support, derivatives ≪ log^{O(1)}, log N ≍ log x). N ≤ [d1,d2]^{O(1)} holds, since [d1,d2] ≥ r ≥ x^{−δ−3ε}N and N ≥ x^{1/4}. [2] does not state it (T4) | [P] [C: A2, NEG A2N] |
| L7 | Item 5: c1 = zh/q2, c2 = b2h/(rq0q1), "(c1, δ1) = (h, q1)", (c2, δ'_2) = (h, q2) | Correct values: (c1, δ'_1) = (h, rq1) and (c1, δ1) = (h, rq0q1). (c2, δ'_2) = (h, q2) is right. The mean factor is therefore (h, rq1q2)/(rq1q2), not (h, q1q2)/(rq1q2) | **M1** [C: A3; NEG A3N: (h, q1) differs in 14929/71220 cases] |
| L8 | The two displays after (2.4) (p. 5) | q0^{−1/2}(RQ²/q0)^{1/6} = q0^{−2/3}(RQ²)^{1/6}, and q0^{−1}N/(RQ²/q0²) = q0N/(RQ²) | [P] [C: B1] |
| L9 | Sum over 1 ≤ \|h\| ≤ H ≪ x^εQ²R/(q0M) and q1, q2 ≍ Q/q0 (p. 5) | The count is x^εQ⁴R/(q0³M). Multiplying out gives x^ε(q0,ℓ)Q²q0^{−2}(q0^{−5/3}N^{1/2}(RQ²)^{7/6}x^{δ/6}/M + N/M). With M1 corrected, the mean term picks up Σ_h (h, rq1q2) ≤ Hτ(rq1q2) ≤ H x^{o(1)} ([8] fn. 1), and ⪅ absorbs that | [P] [C: B2, NEG B2N, A4, NEG A4N] |
| L10 | "We now need" bracket ⪅ x^{−2ε}N (p. 6) | With the x^ε in front, this gives (5.32). N/M ⪅ x^{−2ε}N because M ⪆ x^{1/2}. The first term needs N³(RQ²)⁷ ⪅ x^{6−δ−12ε} | [P] [C: B7] |
| L11 | Substitution (p. 6) | N³(RQ²)⁷ ⪅ N^{−4}x^{7+28ϖ+21ε+7δ}, so the requirement is N^{−4} ⪅ x^{−1−28ϖ−8δ−**33**ε}, i.e. N ⪆ x^{1/4+7ϖ+2δ+33ε/4}. [2] prints 31ε (twice; confirmed on the p. 6 image in the audit) | **M2** [C: B8, B9; NEG B9N] |
| L12 | Conclusion | N ⪆ x^{1/2−σ} with 1/2 − σ > 1/4 + 7ϖ + 2δ ⇔ (2.2). Small ε finishes it | [P] [C: B10] |

**Classification of [2] Lemma 3.** [P] relative to these inputs:
- [15] §5.3 up to (5.28). The steps up to Σ'_0 are [P] in the pm53 card; L2 here covers (5.26)-(5.28).
- [15] Cor 5.3 (via (1.4), Shiu) and BV: **[Cl]**.
- [15] Lemma 4.9(ii): [Lit]. Its proof was read in the pm53 and L23-24 cards.
- [15] Cor 4.16, which rests on [15] Prop 4.12 / Lemma 4.8 (Weil-type complete sums): **[Cl]** here.

## [8]'s use (A.5, p. 37, image) against [2]

| # | Item | [8] | Check | Status |
|---|---|---|---|---|
| U1 | γ = 1/2 − σ > 1/4 + 7ω + 2δ | the same as (2.17) | [C: B10] | OK |
| U2 | R window x^{−δ−O(ε)}N ≪ R ≪ x^{−2ε}N | [15] (5.12) has x^{−3ε}N at the top; [8] has x^{−2ε}N, as in A.4.2 (A.10) | the diagonal and Σ'_0 save x^{2ε} (pm53 card E4, E12) | OK |
| U3 | RQ ≪ x^{1/2+2ω+O(ε)} | the lower bound x^{1/2−ε} ⪅ RQ is implicit in "Proposition 2.15 below x^{1/2−ε}" | the computation uses only the upper bound. N ≤ q³ holds anyway | OK / FORM |
| U4 | **RQ² ≪ x** ((5.15), the diagonal) | not stated. "Substitute RQ² ≪ x^{1+4ω+δ+O(ε)}/N" gives it | exponent 1 + 4ω + δ − γ < 3/4 − 3ω − δ [C: B14, C3] | **T1** |
| U5 | **q0 = 1 or q0 ≥ D0** (Σ'_0 via Lemma A.2 / (A.3): harmonic sum over q0 ≥ D0) | "Lemmas A.1 and A.2 for the exceptional and zero-frequency terms" | needed. It is supplied by [15] Cor 5.3 and the move of the primes ≤ D0 from q to r. The moduli are unchanged by the move, so d^(i) = rq0q_i stays in D^(1)(x^δ) without any c-enlargement (unlike A.4.2) [C: D1, D2, NEG D2N] | **T2** |
| U6 | H := x^εRQ²/(q0M); nothing to sum if H < 1 | = [15] (5.28), (5.30) | [Lit] | OK |
| U7 | lcm of singly dense rq0q1 and rq0q2 is singly dense ([15] Lemma 2.10(ii)) | replaces [2]'s "[d1,d2] is x^δ-smooth" | Lemma 2.10(ii) is for D^(1) [Lit, p. 12]. [d1,d2] = rq0q1q2 = [rq0q1, rq0q2] [C: A0, A2] | OK |
| U8 | Lemma A.3 with (d, d1, d2) = (q0, rq0q1, q2), "retaining the source's CRT unit restrictions" | replaces Cor 4.16. A.3 adds the unit masks that [2] and [15] leave implicit (T3) | A.3's hypotheses: N ≥ d holds because N/Q ⪆ x^{12ω+3δ} [C: B13]. N ≤ q³ holds. The proof of A.3 is checked in `notes/oai186-mass-A3-check.md` and `notes/oai186-masked-qvdc-check.md` | OK, relative to A.3 |
| U9 | Footnote 1: (c', δ') = (h, rq'), mean term (h, rq1q2), Σ_{h≤H}(h,m) ≤ Hτ(m) | corrects M1 | [C: A3, A4] | OK |
| U10 | Normalised display Υ/(g0Q²N/q0²) ≪ x^{ε+o(1)}{q0^{−5/3}(RQ²)^{7/6}x^{δ/6}/(MN^{1/2}) + 1/M} | [2]'s last display divided by g0Q²N/q0². The text layer drops the square; the image shows it | [C: B3] | OK |
| U11 | Exponents (1+28ω+8δ−4γ+O(ε))/6 and −1/2 + o(1) | correct | [C: B11, B12] | OK |
| U12 | The x^{−ε} saving | after the x^ε prefactor the braces need ⪅ x^{−2ε}. At [8]'s shortest factor the brace exponent is about −5.3·10^{−6}, a fixed amount, so a fixed ε ≪ 10^{−6} works (and [8] takes ε < 10^{−100}δ in A.4.2) | [C: C4, NEG C4N] | OK |
| U13 | Moduli and range | q ≤ x^{1/2+2ω−ε}, q \| P_I, q ∈ D^(1)(x^δ), one class: this sits inside [15] §5.3's own setting (D_I^(i), i = 1), which [2] specialised to smooth d | [Lit] | FORM |
| U14 | Coefficient sequences | [8] Def 2.6 is complex and Def 2.8 is smooth ([15] Def 2.5(iii)). α needs no Siegel-Walfisz condition in either source | [Lit] | OK |

**Parameters ([8] p. 12, Prop 2.22; proof on p. 13).** The first assertion of Lemma 2.20 is applied with
σ = 1/2 − c* + τ, c* = 0.33856, 0 < τ ≤ 10^{−10} (chosen on p. 13 so that (2.24) holds with its upper bounds decreased
by τ), ω = 253/20000, 0 < δ < 10^{−6}.
- 1/4 + 7ω = 0.33855 exactly. (2.17) at this σ ⇔ 1/4 + 7ω + 2δ < c* − τ (the first inequality of (2.24) with c*
  decreased by τ, as p. 13 requires) ⇔ 2δ + τ < 10^{−5} [C: C1, C2; NEG C1N at δ = 5·10^{−6}].
- The margin of (2.17) is 4(10^{−5} − 2δ − τ) > 4(8·10^{−6} − 10^{−10}) = 3.19996·10^{−5} (infimum, not attained)
  [C: C6; NEG C6N refutes "≥ 3.2·10^{−5}"].
- E_r ≤ E_1 for r = 2, 3, because D^(r) ⊂ D^(1) ([15] Lemma 2.10(0)) [Lit].
- Smooth factors longer than x^{b*+τ} go to (2.18), not to [2], since 1/2 + 2ω = 0.5253 < b* [C: C5].

## Findings

| # | Class | Where | Finding |
|---|---|---|---|
| M1 | MISPRINT ([2]) | p. 5, item 5 | "(c1, δ1) = (h, q1)". The correct values are (c1, δ'_1) = (h, rq1) and (c1, δ1) = (h, rq0q1), so the mean term has (h, rq1q2). [8] footnote 1 corrects it, and the cost is τ(rq1q2) = x^{o(1)} [C: A3, NEG A3N, A4]. Already recorded as finding 6 of the A.4 card; confirmed here |
| M2 | MISPRINT ([2]) | p. 6 | "N^{−4} ⪅ x^{−1−28ϖ−8δ−31ε}" and "N ⪆ x^{1/4+7ϖ+2δ+31ε/4}". From the two lines above, the ε-coefficient is −12 − 21 = **−33** (x^{6−δ−12ε} divided by x^{7+28ϖ+21ε+7δ}), i.e. 33ε/4 [C: B9, NEG B9N]. Harmless: ε is taken small |
| T1 | TERSE ([8]) | A.5 | RQ² ≪ x ([15] (5.15)) is needed for the ℓ = 0 diagonal, which [2] inherits and checks on p. 4. [8] does not state it in A.5. ([15] uses it only there, p. 47; the diagonal needs only RQ² ⪅ x^{1+ε}, given R ≪ x^{−2ε}N.) It holds with room: RQ² ⪅ x^{3/4−3ω−δ+O(ε)} [C: B14, C3]. This settles pm53 audit B2 / H5 for A.5 |
| T2 | TERSE ([8]) | A.5, "Lemmas A.1 and A.2 for the exceptional ... terms" | A.5 needs q0 = 1 or q0 ≥ D0: Lemma A.2's (A.3) sums 1/q0 over q0 ≥ D0. It also needs the exceptional moduli of [15] (5.8) discarded. Both come from [15] Lemma 5.2, Cor 5.3 and the move of small primes, which [2]'s "follow §5.3" includes. Cor 5.3 needs the pointwise bound \|Δ(α⋆β; a(d))\| ≪ xd^{−1}τ(d)^{O(1)}log^{O(1)}x ([15] (1.4), Shiu). Lemma A.1 as stated gives only x^ε(N/q+1) per progression, which loses x^ε against a log-power saving, so A.1 alone does not do this step (A.1 does suffice for the ℓ = 0 diagonal, which may be what "exceptional" refers to). The pointwise bound is nevertheless inside [8]: the proof of Prop 2.11 (p. 7) gives E(q) ≪ xφ(q)^{−1}(log x)^{O(1)} via Shiu for any coefficient sequence at scale x, and α⋆β is one (Prop 2.10). Lemma A.2 (p. 32) is stated for "the dispersion reduction of [15, §5.3]" with its D0, and A.4.2 (p. 35) cites "[15, §5.3, Cor. 5.3] and Lemma A.1" and states "every q0 > 1 exceeds D0". So this is a citation compression, not a missing input. This settles pm53 H3 for A.5 |
| T3 | TERSE ([2], shared with [15]) | p. 5 | Cor 4.16 is stated for e_{d_i}(c_i/(n+l_i)) without saying what happens at non-units. Υ's n-sum carries the CRT unit restrictions implicitly. [8] Lemma A.3 handles this with explicit masks ("retaining the source's CRT unit restrictions") |
| T4 | TERSE ([2]) | p. 5 | Cor 4.16's hypothesis N ≤ [d1,d2]^{O(1)} and the smoothness of ψ_N ("easy to verify") are not checked in [2]. Both hold (L6). [8] checks N ≤ [rq0q1, q2]³ and N ≥ d (U8) |
| F1 | FORM | moduli | [2]: d \| P, primes < x^δ (smooth), with "[d1,d2] is x^δ-smooth". [8]: singly x^δ-dense d \| P_I, with Lemma 2.10(ii). [8]'s version is [15] §5.3's native setting with (j,k) = (0,0) |
| F2 | FORM | ranges | [2] sums d ≤ x^{1/2+2ϖ} for every a with (a, P) = 1. [8] sums q ≤ x^{1/2+2ω−ε} for one fixed class mod P_I. This is a sub-case |
| OK1 | OK | all hypotheses | Every hypothesis of [2] Lemma 3, and every step of its proof that depends on parameters, holds for [8]'s Lemma 2.20 setting and for the Prop 2.22 numbers (tables above) |

**Counts.** 9 findings:
- in [8]: 0 ERROR, 0 GAP, 2 TERSE (T1, T2);
- in [2]: 2 MISPRINT (M1, already known and corrected by [8]; M2, new) and 2 TERSE (T3, T4);
- 2 FORM and 1 OK.

13 proof steps (L0-L12) and 14 use items (U1-U14). Script: 29 checks, 0 failures, 11 controls, 0.8 s (was 28/10
before the audit).

## Inputs and labels

- [15] §5.3 up to Σ'_0: [P] in `notes/oai186-pm53-setup-check.md`. (5.26)-(5.28) and (5.31) ⇒ (5.21): [P] here (L2).
- [15] Lemma 5.2: [Lit]. Cor 5.3 via (1.4) (Shiu): [Cl]. Bombieri-Vinogradov ((5.5), Lemma 5.6; [8] Prop 2.15): [Cl].
- [15] Lemma 3.4(iii), smooth ⇒ Siegel-Walfisz: [Lit] (sketch in the source; not re-proved).
- [15] Cor 4.16 / Prop 4.12 / Lemma 4.8: [Cl]. [8] Lemma A.3: see the mass-A3 and masked-qvdc cards (relative to
  [15] Lemma 4.2, Weil, [Cl]).
- [8] Lemma A.2 and (A.3): [P] (`notes/oai186-lemmasA1-A2-check.md`).
- [15] Lemma 2.10(0), (ii): [Lit] (checked in `notes/oai186-dense-div-check.md`).

## Script

`code/oai186_baker_irving_L3_check.py` (`/usr/bin/python3 -I`, standard library, seed 20261201), output
`code/oai186_baker_irving_L3_check.out`: **29 checks, 0 failures, 11 controls; 0.8 s.** Everything is exact
(integers, Fractions, phases as rationals mod 1).
- Part A: A0 is the (5.29) CRT split. A1 is the phase merge with z. A2 checks Cor 4.16's (d, d1, d2, δ_i, δ'_i). A3
  checks the gcds (M1). A4 is footnote 1's Σ(h,m) ≤ Hτ(m). A5 counts the classes of C(n). A6 is the ℓ-sum.
- Part B: exponent bookkeeping of [2] pp. 4-6 and [8] p. 37, as monomials and linear forms.
- Part C: [8]'s numbers. C6 (audit) is the exact infimum of the (2.17) margin.
- Part D: the q0 dichotomy after moving the small primes.
- Controls: A1N, A2N, A3N, A4N, A6N, B2N, B9N, C1N, C4N, C6N and D2N. Each is a wrong variant that must fail, and each fails.
  A2N uses 3 hand-picked examples. B2N and B9N compare formulas symbolically. C6N refutes the pre-audit "≥ 3.2e-5".
- Weak checks (audit X8): B12 is a tautology (labelled as such). D1 and D2 are elementary gcd facts (a gcd of two
  D0-rough numbers is D0-rough), true by construction. In A2, (d1, d2) = 1 holds by construction, since the tuples
  are sampled with r q0 q1 q2 squarefree; A2 checks the arithmetic of δ_i, δ'_i, not the squarefreeness argument.
  B6 and B14 check linear-form identities; positivity of the difference is read off by eye.

## Not checked

- [15] Cor 4.16 / Prop 4.12 / Lemma 4.8 (the exponential-sum input) beyond reading the statement and proof outline.
- [15] Cor 5.3's input (1.4) (Shiu), and Bombieri-Vinogradov.
- [2]'s other lemmas (1, 2, 4-6) and the sieve. [8] cites [2, Lem. 5] in footnote 4 (p. 13); that is a separate item.
- The published Math. Z. version of [2] was not opened, only arXiv v1. Whether it corrects M1/M2 is unknown.

Next unresolved: [15] Cor 5.3 / (1.4) (Shiu's bound in progressions) as the exceptional-moduli input shared by A.4.2
and A.5, or [2, Lem. 5] as invoked by [8] footnote 4 via [19, Lem. 18(I)].
