# Literature check: L. Wang, Zenodo 23733715 (v1.1; concept DOI 10.5281/zenodo.23687596 -> v1.3) vs parity-barrier v1.1

Session 99 (11:34 AM CT research run, 11 Dec 2026). Fresh-context helper report (below, verbatim apart from this header),
spot-checked by the main session:
- VERIFIED by the main session: our paper already cites Wang ([Wan26, Remark 6.17], papers/parity-barrier/main.tex
  l. 1241, 1289; bibitem l. 1710 names v1.3). So notes/proposals-2026-12-14.md l. 48 ("neither cites nor compares") was
  wrong (corrected there). notes/news-2026-12-11.md transcribed the LWW reach as exp((log x)^{cη}); Wang has
  exp((log x)^c), c < 1/5 (corrected there).
- VERIFIED by the main session (source opened: Guth-Maynard, arXiv:2405.20552, PDF p. 3, Corollary 1.4): PNT in almost
  all intervals [x, x+y] with y in [X^{2/15+ε}, X^{0.99}]. Hence the sentence in our parity-barrier v1.1, §7.3
  (main.tex l. 1456-1459) that PNT in most intervals [X, X+X^{1/6-ε}] "is not known" (quoting MRT 2017, p. 5) is OUT OF
  DATE since 2024 (2/15 < 1/6). Proposed: dot release v1.1.1 in a paper run (rephrase as "was not known when [MRT17]
  was written; Guth-Maynard [GM24, Cor. 1.4] now give 2/15"; check Rem. 7.5 l. 1555 too). This is an error in our own
  frozen paper (not a flag category; recorded in STATE.md for the paper run).
- NOT verified by us: Wang's proofs beyond the helper's reading; the helper did not open Tao16, HR21, Pil23.
- Recommendation adopted for the 14 Dec review: one sentence citing [Wan26, Thm 6.6, Cor. 6.11, Thm 6.15] in a
  dot/minor release; optional note that Prop. 5.3's split appears in [Wan26, §2.3, Thm 3.9] (attributed there to
  Tao's 2016 notes). Labels: Wang's results Claimed (unrefereed, AI-assisted per its D.6). Nothing here bears on
  twin-prime existence; the twin prime conjecture is open.

---

# Literature check: L. Wang, "Why expansion methods for Chowla do not reach twin primes" (Zenodo record 23733715, v1.1) against our parity-barrier paper v1.1

**What I read.** I fetched the record through the Zenodo API: v1.1, CC-BY-4.0, three files. I downloaded the PDF (48 pp.), `latex_source.zip` and `code_and_data.zip` into `scratchpad/wang/dl/`. No code was run.
- **Read in full from the .tex:** §§1–4, §6 (all of it), §7, §9 (discussion), Appendices A–B, and Appendix D's verification table (p. 41) and limitations (D.6, p. 46).
- **Skimmed:** §5 (the dynamics section) and §8 (numerics).
- **Not read:** the code bundle (file names listed only), and every source Wang cites (Tao16, HR21, Pil23, Tao's blog notes, Guth–Maynard).
- **Page numbers** are PDF pages. Labels are Wang's printed numbers.

**Version note.** v1.1 is superseded. The concept DOI (10.5281/zenodo.23687596) resolves to record 23736249, which is v1.3 (created 28 Oct 2026, 16:02 UTC). Our bibitem `Wan26` (main.tex l. 1710) already cites "v1.3; read: Remark 6.17". I also downloaded the v1.3 LaTeX and diffed it against v1.1 (`scratchpad/wang/v13/`):
- §6 (ll. 741–1152) is identical in the two versions.
- v1.3 only adds material to §7: Remark 7.4 (Conjecture A, 7/30), Prop. 7.8 and Cor. 7.9 (an absolute-value barrier).

**Correction to our notes.** `notes/proposals-2026-12-14.md` says our v1.1 "neither cites nor compares with it". That is wrong. Our paper cites [Wan26, Remark 6.17] in §6.4 (main.tex ll. 1240–1244 and 1289; PDF p. 18, ref. [22]). Also, `notes/news-2026-12-11.md` l. 50 writes "exp((log x)^{cη})". Wang has exp((log x)^c) with c < 1/5.

## 1. What Wang proves, and what is only claimed
**Proved, with complete proofs in the text** (all conditional on Wang's own definitions):
- **Thm A** (= Thm 6.6, p. 22).
  - *Setting:* 0 < η ≤ 1/10, z = x^η, 0 < κ ≤ 1−4η.
  - *Statement:* every certificate as in **Def. 6.1** (p. 21) has res_R ≥ c₃c₀ η min(1, η/κ) log x.
  - *Def. 6.1:* dilators D ⊂ [2, x^κ] with weights w_d ≥ 0. A symmetric matrix A with A_{n,n+2d} = w_d c_d(n), where |c_d| ≤ 1 and c_d(n) ≥ c₀ when d | n. Multiplicative F, G of modulus at most 1, with |F| = |G| = 1 on z-rough integers and on the smooth parts of D. X keeps at least half of the closure set 𝒦.
  - *Resolution:* res_R = ‖A‖‖f‖₂‖g‖₂ / cap_R, where cap_R is the trivial bound for the edges (dm, d(m+2)) with m, m+2 both z-rough.
  - *Proof:* one edge forces ‖A‖ ≥ c₀ max w_d (Lemma 6.4). Two sieve bounds give |𝒦| ≫ x(1+V_s)/log z and E_R ≪ xV/log²z (Lemma 6.5). I checked every step and found no error.
- **Cor. 6.11** (p. 24). The same bound holds uniformly for z₀ ≤ z ≤ x^{1/10} and D_max ≤ x/z⁴. So res_R < 1 forces log z ≤ C₄/c₀ + C₄√(log x / c₀). For purely smooth dilators the reach is z = O_{c₀}(1). The algebra checks.
- **Thm E** (= Thm 6.15, p. 26), built from Def. 6.12 (p. 24), Lemma 6.13 (p. 25) and Prop. 6.14 (p. 26).
  - *Statement:* an "entropy-decrement certificate" of precision ε for λ·1_{z-rough}, with σ ≤ C/log²z and budget h₀ ≥ c₁/log z, forces z ≤ (e log x)^{ε⁴/c₅}.
  - *Nature of the result:* it is a relativised barrier. The class is defined by what the argument "uses only": (E1) a budget, (E2) Tao's decrement inequality, and (E3) decoupling from boundedness and sparsity alone. Lemma 6.13 and Prop. 6.14 are explicit counterexamples to anything stronger. I checked both and they are correct.
  - *Not checked:* the claim that this class contains Tao's argument (Tao16 (3.8), (3.12), Lemmas 3.2, 3.3, 3.5). I did not open Tao16.
- **Prop. 6.19** (p. 28). For damping t, the resolution satisfies res_t ≥ c c₀ (log z)^{(1−|t|)² − t⁴/2}, for any nonnegative weights, so these certificates fail for |t| < 0.676. **Prop. 6.21** (p. 29) shows that ℓ^p norms never beat ℓ². I checked the exponent algebra. Nair–Tenenbaum and Selberg–Delange are used as black boxes, uniformly in t and z, which Wang himself flags in D.6.
- **The parity compiler.**
  - **Thm B** (= Thm 3.9, p. 11) is an unconditional exact identity: Σ_{n≤X} Λ(n)Λ(n+2)/n = ¼𝓜(1+ρ) + O(1), using Λ₂♭ = μ²Λ₂. On EH and GEH, 𝓜 ~ 8Π₂ log X.
  - **Prop. 3.7** (p. 10) gives the one-sided split.
  - **Thm C** (= Thm 4.5, p. 14), on EH and GEH: u(s,r') = (δ_x − 1)(−1)^{s+r'} + o(1) on x^η-rough pairs. It rests on Wang's own proof of Bombieri's one-sided theorem (Thm 4.1, p. 12).
- **Also proved:** Cor. 4.7; Prop. 4.9; Props. 4.12 and 4.14; Thm 4.15 (GEH plus the comparison SC_ν implies twin primes); Prop. 7.1 (on GEH the de Polignac numbers have density at least 1/6, from Polymath8b and GKKL); Prop. 6.24 (classical facts).

**Analysis, heuristic or numerical only** (Wang labels these himself):
- Remark 6.17 (LWW).
- The tail of Remark 6.16 (the Hoeffding version).
- Remark 6.3, which argues that putting the pair condition into f, g is "circular".
- Remark 6.22: weighted ℓ², where Wang says "we have no theorem".
- Remarks 7.2 and 7.3, and Remarks 7.5–7.8. In v1.1 the absolute-value barrier is numerical.
- Table 4 (the census).

**Computer checks.** Nothing is formally verified (no Lean). Python scripts reproduce the numerics (App. C). The two inequalities behind Thm E were checked on a grid (Table 5, p. 41), and the 4290 cases of Remark 7.2 were checked exhaustively. All proofs were "drafted and checked within the same AI-assisted process", none by a human specialist (D.6, p. 46). The work was done with Claude.

## 2. Overlap with our paper (labels as in main.tex; PDF pages of main.pdf)
- **No "Proved here" result of ours appears in Wang.** I went through every labelled item: Rem. 2.x/Prop. tao-weight(-logc), Prop. 3.1/Cor. 3.4 (the window form), §3.4–3.5, §4 (ceilings, k = 2, 3), Props. 5.1–5.3, Prop. 6.2, Prop. 6.4, Props. 6.5ff (Siegel), Prop. 7.x (Gowers, lt22, gm).
- **Independent and complementary.** Thms A and E, Cor. 6.11 and Prop. 6.19 are rigorous, class-restricted counterparts of statements that we only quote or state heuristically:
  - §2.3 (p. 3): Tao's remark that the method has no "bearing as yet on twin prime-type sums";
  - §7.1 (p. 19): "every step applies to one real, bounded, multiplicative function".
  - Nothing in our paper implies or contradicts them.
- **Overlap in substance with Prop. 5.3 (prop:bomb-twin, p. 14, "possibly folklore").**
  - Wang §2.3 (p. 8, last paragraph) defines δ_x(a) through the same split Λ₂ = Λ log + Λ∗Λ and attributes it to Tao's 2016 notes.
  - Wang's Prop. 3.7 and Thm B (pp. 10–11) are a sharper version on EH + GEH: exact, with Λ₂♭, log-averaged.
  - Ours needs only EH plus Bombieri's theorem for Λ(n+2).
  - The two are consistent. Wang's version implies ours under his stronger hypotheses.
- **Consistent with §3 (Prop. 3.1(a), Cor. 3.4, p. 6).** Wang's mod-3 counterfeit (Remark 7.2, p. 31) is a fair pattern weight whose target graph is bipartite (the residue classes 1 and 2 mod 3). So it is an instance of our criterion, and it agrees with our statement that a single pair in {0,2,6} is blocked. Wang's density-1/6 sharpness is not in our paper.
- **Possible staleness in our §7.3 (p. 20, main.tex ll. 1458–1459) and Rem. 7.5 (l. 1555).** We quote MRT17 p. 5 to the effect that "PNT in most intervals [X, X+X^{1/6−ε}]" is "not known". Wang (Remark 7.3, last bullet, p. 32) states that Guth–Maynard lowers this floor from 1/6 to 2/15. This matches my recollection of Guth–Maynard (PNT for almost all intervals of length x^{2/15+ε}), but I did not open Guth–Maynard. Moderate confidence. Worth a dated erratum check before acting.
- **Citation status.** The existing citation (§6.4, p. 18) is accurate for v1.1 and v1.3 alike: Remark 6.17 states no consequence for Λ at the shifted point. Nothing in our paper *requires* a further citation.

## 3. Wang's Remark 6.17 versus notes/lww-check-report.md
**Agreement** (report §4 "Parity map"; paper §6.4):
- the Type II step via μ(ah) = (−1)^K μ(h);
- Cauchy–Schwarz in h discards μ;
- the ranges 1/10 < a_i < 1/5;
- the mechanism needs K large and fixed, so it is void at roughness x^η, consistent with our K = 0 remark and the minimal-K card (K > 1123 honest constants, 4401 as printed).

**Differences** (no contradiction):
- Wang omits the coprimality condition (a,h) = 1. Our Session 49 audit added it.
- Wang says he has "not verified their proof". Our report is an AI line-by-line check that found no error in LWW.
- Wang's reach figures are not covered by our check and are unverified by us: c < 1/5 as written, c < 1/4 "within the framework" (from the §4.3 moments R ≍ L^{1/2}).
- Wang does not mention our conditional P⁺(p+2) consequence.

## 4. Possible errors or gaps in Wang (none fatal; flagged line by line)
1. **Stale statements** (high confidence, textual). Figure 1 (p. 4, roadmap.tex) still marks entropy decrement "not covered, open", and Remark 6.9(3) (p. 23) defers to "an analysis of its iteration". Both predate Thm E.
2. **Overreach in the summary of Thm A** (medium-high confidence). Thm A in §1 (p. 5) ends: "In particular, no such certificate can establish limsup ρ > −1". Thm 6.6 bounds the resolution of the *z-rough-indicator R-pair* correlation. ρ is Λ₂♭-weighted and log-averaged, and includes the one-sided terms (Remark 3.10). The sentence after Def. 6.1 (p. 22) identifies the two quantities ("cannot exclude ρ₃ = −1") without proof. The bridge (Thm C, on EH + GEH) is informal.
3. **Scope rests on a definition and an assumption** (medium confidence). The strength of Thm A comes from two definitional choices: normalising the full ‖A‖‖f‖‖g‖ by the R-capacity only, and (A4). Membership of HR21 and Pil23 in the class assumes that their exceptional sets meet at most half of 𝒦 (Remark 6.2, p. 21). The exclusion of pair-supported f (Remark 6.3) is heuristic.
4. **Minor gap in Lemma 6.13** (high confidence, easily fixed). The construction requires θ ≤ σ/(2 ln 2), but the "Consequently θ ≤ Cε²σ" is stated without this restriction. It is fixed by using min(θ, σ/(2 ln 2)) when ε is small.
5. **Notation slips.** In Thm 6.15, c₁ is undefined and C' is reused (C' was already used in Lemma 6.5(iii)).
6. **Thm 2.3/Lemma 4.4.** These use Bombieri's theorem with an x-dependent C = C_x and quote it from Tao's notes, unchecked against Bom76 (Wang says so on p. 9). Low concern.

## 5. Recommendation
**Next minor version (1.1.x/1.2):** one sentence in §2.3 after the Tao quote, or in §7.1, plus an update to the bibitem's read list. Suggested wording:
> Wang [Wan26, Thm 6.6, Cor. 6.11, Thm 6.15] (unrefereed, AI-assisted) proves limitation theorems for explicitly defined classes of dilation–spectral and entropy-decrement arguments on z-rough supports (reach exp(O(√log x)) and (log x)^{O(ε⁴)}); these concern method classes, not twin primes.

Optional additions:
- In Prop. 5.3, note "the same split appears in [Wan26, §2.3, Thm 3.9], attributed there to Tao's 2016 notes (not opened)".
- Separately, check Guth–Maynard against our §7.3 sentence ("not known").

No other action is needed.

**Open mechanisms Wang states clearly** (§9, p. 35; Remark 6.22):
- entropy arguments outside Def. 6.12;
- non-expansion parity input that supplies *phase* information for Σ a_m b_n λ(mn+2);
- weighted-ℓ² certificates, where Wang has no theorem;
- the MRT spacing step between 8/33 and 3/13.

**Bounded attempt for us** (low cost, reuses our LWW cards): check Wang's Remark 6.17 reach claims (c < 1/5 as written, c < 1/4 within the framework) against our cards. None of these items would bear on twin primes.
