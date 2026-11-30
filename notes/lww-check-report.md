# Lü–Wang–Wu (arXiv:2610.20242v2): consolidated report of the line-by-line check (30 Nov 2026)

Status of the paper: **Claimed** (unrefereed preprint, 75 pp.; v2 PDF SHA-256 7ac34131...2423d000; no v3 as of
29 Nov 2026, notes/flags-for-jerry.md). The twin prime conjecture is **open**, and nothing below bears on it.
The checking was done entirely by AI agents in this project. It is **evidence, not verification**.
Card paths are relative to notes/parity-attempts/; index: notes/parity-attempts/README.md (Sessions 39-66).

## 1. Summary
Lü, Wang and Wu claim (Theorem 1) that Σ_{p≤x} μ(p+2) = o(π(x)), and (Theorem 2) that each sign
μ(p+2) = ±1 occurs on half of the squarefree shifted primes: #{p ≤ x : μ(p+2) = κ} ~ (A_2/2) π(x), where
A_2 = ∏_{l>2}(1 − 1/(l(l−1))) (notes/sources-lww26.md). We split their proof into 18 checking cards, covering
Vaughan's identity, the Type I sums (Section 3), the Type II reduction and the operator analysis (Section 4),
Appendix A, the major arcs (Section 5) and Section 6. Each card was re-derived step by step from the PDF,
backed where possible by an exact or numerical script in code/parity/, and audited by a fresh-context
adversarial agent (18 audit files). Five earlier cards (Sessions 39-53) map the structure and test robustness.
They do not check correctness. Each audit found errors and overstatements, but all were in our cards, and all
were fixed. **Bottom line: no error in LWW was found by an AI line-by-line check, relative to the standard inputs
listed in Section 2. This is not a proof that the paper is correct. It needs outside expert review.** In LWW we
found only terse places, typos and harmless misprints. Two steps rest on our own reading or a supplied
replacement (Section 3).

## 2. Section-by-section table
Verdicts are as recorded in each card (all audited, with fixes applied). "LWW-only" means the step uses LWW's own
definitions plus elementary algebra.

| LWW part (pages) | Card | Verdict | External inputs | Slips / misprints found in LWW |
|---|---|---|---|---|
| Prop. 2.2, (2.6)-(2.11) (pp. 5-6) | 2026-11-29-lww-prop22.md | proved here relative to input | MSTT arXiv:2204.03754 Lemma 3.9(ii) (statement read; its proof uses Vinogradov–Korobov and Siegel, not re-checked); Rankin | none (3 terse places) |
| Prop. 2.3, weight removal (pp. 7-10); Section 5.3, proof of Thm 1 (pp. 69-70); Prop. 2.1 (Vaughan) used | 2026-11-29-lww-s53-prop23.md | proved here relative to Props. 2.2, 3.1, 4.2, 5.3, Lemmas 5.1-5.2 | BV, PNT, Mertens | misprint L^{−A} for L^{−A′} in (5.32); 1 notational slip |
| Prop. 3.1, Type I (pp. 10-14) | 2026-11-29-lww-prop31.md | proved here relative to input | BV for μ ((3.1); cited source Murty–Vatwani 2018 not opened) | 2 notational slips (p. 11) |
| (4.1)-(4.8): Type II sum → Q_Y, Cauchy–Schwarz (4.6) (pp. 15-16) | 2026-11-28-lww-p15-16-reduction.md | proved here, conditional on Mertens (only V_i ≫ 1) | Mertens; smooth ψ constructed by us ([2, p. 242] not read) | 5 typos/slips (e.g. T(M,N) for \|T(M,N)\| in (4.4); X used before defined) |
| (4.9) divisor bound (p. 17) | 2026-11-29-lww-divisor-bound.md | proved here (elementary replacement) | none (Shiu 1980 bypassed) | none |
| Q_Y − Q_Y^maj → (4.52); Lemma 4.1 (pp. 16-18, 23-27) | 2026-11-27-lww-p23-27-reduction.md | conditional on (4.9) and Mertens; rest proved here | (4.9), now via the divisor-bound card; Mertens | 2 typos (p. 17) |
| Prop. 4.3, (4.54) ⟹ (4.55) (pp. 27-30) | 2026-11-27-lww-prop43.md | proved here, LWW-only | linear algebra (spectral theorem, Hölder) | "sufficiently large A" should be "every A" (p. 30) |
| Prop. 4.4, (4.73) (pp. 31-33) | 2026-11-27-lww-prop44.md | proved here, LWW-only | none | none that matters (4 terse places) |
| Lemma A.1 and (4.86)-(4.88) (pp. 72-74, 33-35) | 2026-11-26-lww-lemmaA1.md | proved here relative to inputs | Weil/Estermann Kloosterman bound (A.2); τ(m) ≪ m^ε; smooth bump; Σμ(ℓ)/ℓ² = 1/ζ(2) | (4.87) uses modulus 2S, printed S (absorbed in O) |
| Prop. 4.5(i)/(4.95), (4.121) (pp. 37-45, 47) | 2026-11-26-lww-p37-47-prop45.md | conditional on U1-U7 (U1 = (4.88); U3-U7 confirmed in the (ii) card) | via (4.88): Weil/Estermann; Mertens | coprimality (q_1⋯q_k, S_0) = 1 implicit (pp. 43-45); harmless slip in an intermediate step of (4.115) |
| Prop. 4.5(ii)/(4.96) (pp. 45-46) | 2026-11-29-lww-p45-46-prop45ii.md | conditional on (4.88) and Mertens | as above | 1 harmless slip (a second one withdrawn) |
| (4.124)-(4.135), norms ‖O_j‖ ≤ L^{−A} (pp. 48-53) | 2026-11-26-lww-p48-53-norms.md | conditional on internal inputs U1-U11; constants close (K > 200(A+1)) | none outside LWW | none (a suspected slip was a pdftotext artefact) |
| M_R operator identity (pp. 53-54) | 2026-11-25-lww-p54-identity.md | **proved under reading R1** | none outside LWW | p. 48 omits ν_i(p_a) for appended pairs |
| E_mem, (4.138)-(4.147), end of Prop. 4.6 (pp. 54-58) | 2026-11-25-lww-p55-58-emem.md | conditional on I1-I11, under R1 | none outside LWW | 4 harmless slips or terse places (pp. 55-56) |
| Section 4.8, (4.148)-(4.157), (4.31) (pp. 58-61) | 2026-11-27-lww-s48-second-sum.md | proved here relative to (4.96) | via (4.96) | 2 typos (pp. 58, 60) |
| Lemmas 5.1-5.2, Remark 5 (pp. 61-63) | 2026-11-29-lww-s51-lemmas51-52.md | proved here relative to inputs; Range 3 of (5.5) by our replacement | mean value theorem for Dirichlet polynomials; MR Lemma 8 (read); second- and k-th derivative tests | 2 typos; hypothesis log P ≤ C_1L^{1/5} unused; MR Lemma 6 misprints 2T as T (in MR, not LWW) |
| Prop. 5.3, major arcs for Q_Y^maj (pp. 63-69) | 2026-11-29-lww-s52-prop53.md | proved here relative to inputs | Lemmas 5.1-5.2, Prop. 2.2, Mertens | "six characters" means 6-tuples (p. 64); ᾱ = α (p. 66); 2 typos |
| Prop. 6.1, Theorem 2 (pp. 71-72) | 2026-11-30-lww-s6-thm2.md | proved here relative to Thm 1 | Siegel–Walfisz, PNT | 3 typos or terse places (W1-W3) |

The table does not record a separate verdict for Prop. 4.2 as a whole. It is assembled from the Section 4 rows
(README, Session 64: "Section 4 now fully carded"). The prop53-twist and prop42-thinning cards are robustness
results, conditional on LWW. They are not checks.

## 3. Open points (what this check does not cover)
- **Reading R1 of the p. 54 operator weights** (2026-11-25-lww-p54-identity.md, T2; audit F1). The p. 54 identity
  holds only under R1, where the measure m(t) is taken once, at the leftmost state. p. 49 supports R1, but the text
  does not state it. Under the literal reading L the identity fails. (4.122) is consistent with both readings.
  The pp. 54-58 card (2026-11-25-lww-p55-58-emem.md) also works under R1.
- **Box-counting/IVT steps of Section 4 were checked by argument only, not by script.** These are
  (4.104)-(4.110) in 2026-11-26-lww-p37-47-prop45.md, N4, N6 and N7 in 2026-11-29-lww-p45-46-prop45ii.md, and
  the N6 mechanism of 2026-11-26-lww-p48-53-norms.md. Scripts check only the finite and algebraic claims, and the
  analytic estimates rest on argument throughout (flags-for-jerry.md, 29 Nov).
- **Range 3 of (5.5)** (2026-11-29-lww-s51-lemmas51-52.md, audit F4). LWW use a single fixed k in [IK, Thm 8.4].
  This works only if Thm 8.4 has the printed shape, which we did not read. With the standard k-th derivative
  test, one k ≥ 5 saves nothing at |u| ≈ N. Choosing k by subrange (at most 2/δ + 2 subranges) gives the stated
  power saving. The derivative test was quoted from memory by the auditor (Titchmarsh Thm 5.13, not opened).
  The exponents were re-checked.
- **Cited sources not opened** (notes/sources-needed.md and the cards):
  - Montgomery–Vaughan 1974, LWW [13], used for the mean value theorem;
  - Iwaniec–Kowalski, LWW [6], Cor. 8.13 and Thm 8.4;
  - Murty–Vatwani 2018, LWW [16], Prop. 3, the BV theorem for μ;
  - Shiu 1980, now bypassed;
  - Koukoulopoulos, GSM 203, LWW [7], Thm 12.1, the Siegel–Walfisz citation (2026-11-30-lww-s6-thm2.md, W3);
  - LWW [2, p. 242], the smooth ψ (2026-11-28-lww-p15-16-reduction.md).
  The proofs of the standard inputs were also not re-checked: BV, Siegel–Walfisz, Vinogradov–Korobov behind
  MSTT Lemma 3.9(ii), Weil/Estermann, the derivative tests, Mertens and the PNT.
- All checking was done by AI agents. No human expert has read the cards (flags-for-jerry.md, 29-30 Nov).

## 4. Parity map
- **Where the parity-sensitive step sits.** As the target, μ(n+2) enters only through three properties:
  - P1: boundedness;
  - P2: a fixed sign at the auxiliary primes, μ(ah) = (−1)^K μ(h);
  - P3: BV with zero main term to moduli x^{2/5+o(1)}.
  A fake target built from Λ(N−2) satisfies P1 and, heuristically, P3, but fails P2. So, heuristically, all the
  parity weight sits on **"P2 ⟹ T_3 small": p. 15, (4.6), Props. 4.2 and 5.3**
  (2026-11-24-lww-mu-vs-lambda.md). The removal of the weight W uses only |μ| ≤ 1. The parity content therefore
  sits in (5.33), that is, in Props. 3.1, 4.2 and 5.3 (2026-11-29-lww-s53-prop23.md). In (4.6), Cauchy–Schwarz
  over h discards μ(h). All the cancellation comes from the Vaughan coefficient μ(m) of the prime variable
  (2026-11-20-lww-orbit-test.md).
- **S39/S40 conditional consequence** (2026-11-20-lww-orbit-test.md, 2026-11-21-lww-main-term.md; labelled
  *conditional implication, in outline, audited*). Suppose LWW Props. 4.2 and 5.3 hold as stated. Run the same
  argument on the target G = ∏V_i^{−1} Σ_{a|N} Λ(N/a). Then ≫_K x/L² primes p in (x, 2x] satisfy p + 2 = a·l,
  with l prime and a a product of K primes with a ≤ exp(2K L^{1/5}). Hence **P^+(p+2) ≥ p·exp(−2K (log p)^{1/5}),
  so P^+(p+2) > p^{1−o(1)}**, with a cofactor of size exp(O((log x)^{1/5})).
  - Comparison: the best unconditional exponent is 0.677 (Baker–Harman 1998, cited via Ding and Li; source not
    opened), and every c < 1 is known under Elliott–Halberstam.
  - Status: this is a pointer at Props. 4.2 and 5.3. It is **not an error found**, and it is not a result of ours.
  - Session 49 corrected the scope: the Type II bound holds for targets of the form G_g, not for every bounded
    target (README).
  - One auditor disagreement, on a parity side remark, is recorded in the orbit-test card. It does not affect
    the implication.
  - Since then, every step on which the implication rests has been carded and audited (Section 2), and no error
    was found.
- **Twins are K = 0 and untouched.** The mechanism needs multiplicativity of the target at n+2, and Λ(n+2) has
  none. With K = 0 nothing is gained, and Prop. 4.2 needs K large (2026-11-20-lww-orbit-test.md;
  notes/sources-lww26.md). Theorem 2 counts a set of which the twins are a density-0 part
  (2026-11-30-lww-s6-thm2.md).
- **Outside context.** Lichtman (arXiv:2611.28392v1) states a μ(p+2) refinement (Thm 1.2) but writes no proof of
  it. It is therefore not a second written route (2026-11-24-lichtman-prop71-target.md).

## 5. Own by-products (Proved here unless marked)
- **An elementary replacement for (4.9).** Σ_{h≤H, ℓh>2} τ(ℓh−2)² ≤ 192 H (1+log H)^{256} for all ℓ ≤ H. Both
  LWW uses, (4.10) and (4.50), need only L^{O(1)}, so the chain no longer rests on Shiu 1980. The bound is
  possibly folklore; bounds of this shape are commonly attributed to Landreau (1989), which we did not open, so
  no attribution is claimed (2026-11-29-lww-divisor-bound.md; audit: 0 errors).
- **Range 3 of (5.5) via a k chosen by subrange**, replacing the fixed k
  (2026-11-29-lww-s51-lemmas51-52.md, audit F4).
- **Proofs of steps LWW leave terse:**
  - (4.121), from the exact identity pV_iν_i(p) − 1 = (E−1)/((p+1)b′_p) (2026-11-26-lww-p37-47-prop45.md);
  - the transfer of the p. 45 count, filled in as D3 (2026-11-25-lww-p55-58-emem.md);
  - Lemma 4.1 with the stronger bound O(XY e^{−L^{1/20}}) (2026-11-27-lww-p23-27-reduction.md).
- **Robustness, conditional on LWW and in outline:**
  - the argument for μχ, for any fixed character χ (2026-11-24-lww-prop53-twist.md);
  - Prop. 4.2 for thinned auxiliary prime sets (2026-11-25-lww-prop42-thinning.md).
- **The transference reading of Sections 39-40**, with its conditional consequence (Section 4 above).
- **Scripts** (code/parity/lww_*_check.py): exact and numerical checks of the finite steps, each with negative
  controls. These are Computed checks, not proofs of the analytic estimates.

## 6. Questions for an outside expert
- Is R1, with the measure taken once at the leftmost state, the intended reading of the operator weights on
  pp. 48-49? Does the p. 54 identity then hold as LWW intend (2026-11-25-lww-p54-identity.md)?
- Do the box/IVT counts (4.104)-(4.110), and their analogues in Prop. 4.5(ii), hold with the stated uniformity in
  d_0, Y, M and N?
- Is the conditional consequence P^+(p+2) > p^{1−o(1)} (Section 4) a correct reading of what LWW's Props. 4.2 and
  5.3 give for the target G? If so, is a result of that strength plausible from this method?
- Does [IK, Thm 8.4] have the shape LWW use for Range 3 of (5.5), or is the subrange argument needed?
- Is the K-tuple gain (J+1)^{−K} in the O_j^{(ind)} bound on p. 52 (2026-11-26-lww-p48-53-norms.md) the real
  engine of Prop. 4.2? Is it sound?
- Is our elementary divisor bound (Section 5) known, for example from Landreau 1989?
