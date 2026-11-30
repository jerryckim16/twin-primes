# Route card: where the OpenAI ordinary two-point Chowla argument uses multiplicativity of each factor (2026-11-30, Session 68, parity attempt C of the 30 Nov review, helper agent)

**Classification: located (no-go criterion met).** Both proofs in the preprint begin by transferring the
correlation to a dilated sum. That step uses the dilation identity f1(dm) f2(d(m+h)) = f1(d) f2(d) f1(m) f2(m+h)
for BOTH factors at the auxiliary primes (Part I: (2.6)-(2.7), p. 9, and the proof of Lemma 4.1, p. 16; Part II:
Lemma 11.3, p. 48, and Section 12.1, p. 50). Only one later step needs just ONE factor to be multiplicative: the
short-interval exponential-sum input of Matomäki–Radziwiłł–Tao (Lemma 4.4, p. 15; Section 12.4, (12.17), p. 54). The
graph/high-trace estimate uses no multiplicativity at all (Prop. 10.1, pp. 44-45: "no multiplicativity enters its
statement or proof"). So the named ingredient that works for one factor alone (MRT) is the analogue of the P3 input
(a one-function cancellation estimate; not BV, which is what P3 is in LWW) [corrected in audit], not the
parity-sensitive one. The other factor must still satisfy the dilation property (= the S50 property P2 at the
auxiliary primes), and Λ fails that at the first line. First unresolved implication, for Λ in the second slot:
a substitute for the raw-sum transfer of Lemma 11.3 (p. 48) / (2.7) (p. 9) for a target without P2. This is the
analogue of LWW's "P2 ⟹ T₃ small" (S50), not the same step: both need P2, which Λ lacks, but here P2 feeds an exact
transfer identity, while in LWW it feeds the Type II cancellation estimate for T₃ [corrected in audit]. Nothing about
twins. No parity-breaking content.

## Source
- OpenAI, "Ordinary two-point correlations of multiplicative functions", dated September 24, 2026, 87 pp. The
  author line is "OpenAI". The task statement says the paper was produced by an internal OpenAI model.
  **Claimed**: not refereed and not independently verified (Lean scope note below).
- URL: https://raw.githubusercontent.com/openai/math/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf
  (repository github.com/openai/math, Apache-2.0). I read a local copy at /tmp/claude-0/chowla/final.pdf; the
  SHA-256 is `ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a`, checked this session, and the file
  is 819,391 bytes. The PDF was not copied into the repo.
- Lean scope note /tmp/claude-0/chowla/007.md (from the same repository). It says the formalization covers the
  ordinary Liouville affine bound O(X/(log X)^c) and the ordinary binary corrected Elliott statement under uniform
  nonpretentiousness of one factor. The Lean files themselves were not read.
- Read with `pdftotext -layout` (extract in the session scratchpad only). Page numbers below are the printed ones,
  located by the page-number lines of the extract. No formula on the pages I used was garbled badly enough to need
  pdftoppm.
- **Pages read:** 1-9 (abstract, contents, Section 1, Section 2); 10-11 (Lemma 3.1, statement and start of the
  proof); 13-16 (Lemma 4.1, Lemma 4.2, Thm 4.3, Lemma 4.4 and its proof, proof of Lemma 4.1); 18-19 ((4.16),
  Lemma 4.6, start of its proof); 21-23 (Section 5.1, Lemmas 5.2-5.3, (5.2)); 41-43 (Props. 8.3-8.4, Section 8.4);
  43-44 (Section 9); 44-55 (Sections 10-12 in full except the sieve details in the proof of Lemma 12.3, pp. 52-53);
  80-81 (Sections 17.2-17.3); 84 (Prop. 18.4, proof of Cor. 1.3).
- I also searched the full text for "multiplicativ", "λ", "entropy", "bilinear", "Type II", and for the citations
  MRT15, MR16, Tao16, TT19, HR21, Pil26 and Bra10.
- **Not read:** Sections 6-7 and 13-16 (the combinatorics of closed walks), Section 8.1-8.2, Lemma 4.5, the rest of
  Lemma 4.6, and Section 18 beyond Prop. 18.4. None of them was searched beyond the terms listed.
- Optional item (5) of the task, a sanity check of what Lichtman (arXiv:2611.28392, pp. 1-2) attributes to this
  paper, was **not done**: Lichtman's PDF was not reopened this session.

## Question
Apply the S50 P1-P3 template (2026-11-24-lww-mu-vs-lambda.md) to this argument:
1. What are the exact main theorems?
2. What is the architecture of the proof?
3. Where is multiplicativity of each factor used, and does any step need only one factor to be multiplicative?
4. Where does the parity obstruction sit relative to this argument?

**Success criterion** (review §4 C): a named ingredient that works without multiplicativity of one factor, which
could then be tested on Λ(n)Λ(n+2) or μ(n)Λ(n+2).

**No-go criterion:** both factors are used multiplicatively in an essential way (for example, the dilation identity
f(pn) = f(p) f(n) applied to both), giving "located", one line.

## 1. Statements (Literature = read in the source; Claimed, since the source is unrefereed)

- **Theorem 1.1** (p. 3; Literature, Claimed). There is an absolute c > 0 such that, for fixed integers
  a₁, a₂ ≥ 1 and b₁, b₂ ≥ 0 with a₁b₂ − a₂b₁ ≠ 0,
  |Σ_{1≤n≤X} λ(a₁n+b₁)λ(a₂n+b₂)| ≤ C_{a₁,a₂,b₁,b₂} X/(log X)^c for X ≥ 3.
  - This is an **ordinary** average (weight one on each n ≤ X), at every real cutoff, with no excluded scales
    (p. 43).
  - The constant need not be effective. There is no uniformity in coefficients that grow with X (p. 3).
  - The case a₁ = a₂ = 1, b₁ = 0, b₂ = h is "the ordinary two-point Chowla conjecture, with a logarithmic saving"
    (p. 3).
  - It is deduced from **Prop. 2.1** (p. 7): F(X) = X^{-1} Σ_{n≤X, n≡b (l)} λ(n)λ(n+h) ≪_{h,l} (log X)^{-c}, for
    every residue class including nonunit ones. The deduction uses complete multiplicativity, (9.1), p. 43.
- **Theorem 1.2** (p. 4; Literature, Claimed). Let f₁, f₂ : N → D (the closed unit disc) be multiplicative, not
  necessarily completely multiplicative, possibly complex and with |f| < 1 allowed. Suppose at least one of them is
  **uniformly nonpretentious** in the sense of (1.2):
  for every fixed Dirichlet character χ, inf_{|t|≤N} D(f, χ n^{it}; N) → ∞ as N → ∞,
  where D(f, χn^{it}; X)² = Σ_{p≤X} (1 − Re f(p)χ(p)p^{it})/p is (1.1). The prime cutoff and the height bound on t
  are the same N (p. 4).
  - Conclusion: for fixed distinct h₁, h₂ ≥ 0, N^{-1} Σ_{n≤N} f₁(n+h₁) f₂(n+h₂) → 0. This is an ordinary average,
    qualitative, with no rate claimed (p. 4). There is no conjugation; the conjugated version follows because (1.2)
    is preserved under conjugation.
  - The paper says (pp. 4-5 [corrected in audit: the sentence runs onto p. 5], with [MRT15, §1.1 and App. B], not read) that this condition is equivalent to the
    corrected Elliott condition of Matomäki–Radziwiłł–Tao.
- **Corollary 1.3** (p. 4; proof p. 84; Literature, Claimed). The same conclusion for fixed nonproportional affine
  forms f₁(a₁n+b₁) f₂(a₂n+b₂). **Prop. 18.4** (p. 84) gives the version on fixed progressions, including nonunit
  classes.
- The paper also states (p. 4) that λ satisfies (1.2), with a quantitative distance bound in Lemma 18.5 (p. 85; not
  read).
- **What is new versus the literature, as the paper states it** (pp. 4-5; Literature for what the paper says, not
  checked against the cited sources):
  - The logarithmically averaged versions were known: Tao [Tao16]; Helfgott–Radziwiłł [HR21]; Pilatte [Pil26].
  - Ordinary averages were known only outside exceptional sets of scales: Tao–Teräväinen [TT19, Cor. 1.13];
    Klurman–Mangerel–Teräväinen [KMT23]; [TT26].
  - The claim here is the ordinary average at every cutoff.

## 2. Architecture (Literature reading of the source's own outline, pp. 5-6, checked against the sections read)

Both parts share one skeleton: **dilation → centering → graph operator bound.**

| Step | Part I (λ, quantitative) | Part II (general f, qualitative) | External input |
|---|---|---|---|
| D. Dilation / raw transfer | (2.6)-(2.7), p. 9: the term with every divisibility indicator kept, after n = qdm, equals (u(q)/qd) F(T_j/qd), "complete multiplicativity cancels λ(qd)² = 1". The partial terms reduce by n = qd′v to (4.8), p. 16. | Lemma 11.3, p. 48: x = dm and "ordinary multiplicativity gives a_d f₁(dm)f₂(d(m+h)) = \|f₁(d)f₂(d)\|² f₁(m)f₂(m+h)" with a_d = conj(f₁(d)f₂(d)). Lemma 11.2, p. 47 (statement; the quoted sentence is in its proof on p. 48 [corrected in audit]): \|f₁(d)f₂(d)\| ≥ 1/2 on most of the divisor mass ("squarefreeness permits the use of multiplicativity"). Section 12.1, p. 50: x = uz and f₁(uz)f₂(u(z+hw)) = f₁(u)f₂(u)f₁(z)f₂(z+hw). | none |
| C. Centering (replace 1_{p\|n} by 1_{p\|n} − θ/p) | Lemma 4.1 via Lemma 4.4, pp. 15-16: MRT Thm 1.3 (quoted as Thm 4.3, p. 15) applied to F_v, the first factor only; G_v (second factor) is used only through \|G_v\| ≤ (2h+1)D. Plus a rough-number Fourier multiplier, Lemma 4.2 (sup and fourth moment, pp. 13-14). | Prop. 11.4, Section 12, pp. 49-55: MRT Thm 1.7 (quoted as Thm 12.2, p. 51) applied to "whichever" factor is nonpretentious, (12.17) p. 54; the other is used only through \|A_y\| ≤ D₁ or \|B_y\| ≤ D₂. Rough multiplier, Lemma 12.3. Stability of (1.2) under finitely many prime changes, Lemma 12.1, p. 51. | [MRT15] Thms 1.3, 1.7 (not read); fourth-moment strategy after [Pil26, App. C] (not read) |
| B. Finite residue comparison | Lemma 3.1, p. 10: Braverman's bounded independence [Bra10, Cor. 2] plus an almost-to-exact independence correction [AGM03]. Needed because the prime supplies grow with X. | not needed: all graph parameters are fixed before X → ∞ (p. 45), so periodic averages are exact | [Bra10] (not read) |
| G. Graph / high-trace bound | Sections 5-8: prohibited paths (Def. 5.1, p. 21), traces (Thm 5.4), spectral transfer (Prop. 8.3, p. 41). λ enters only as the test vector f_t = √w λ 1_{ω_Q≤400 log L} (Prop. 8.4, p. 41). | Prop. 10.1, p. 45: bound ≪ L₀B^{-1-c*/2} for "all functions F, G : N → D"; p. 44: "no multiplicativity enters its statement or proof". The closing step, Section 17.3, p. 81, is a Cauchy–Schwarz over blocks with u = F√W, v = G√W. | adapts [HR21], [Pil26] (not read) |
| Final | Section 8.4, p. 42: J ≍ log log X disjoint supplies of reciprocal mass ≍ W; gain (C₃/√W)^J against the losses, giving (log X)^{-c}. | (11.12), p. 49: the bias γ is contradicted by B^{-c*/2} + B^{-ε} + BJ exp(−B^{1−ε}) as B → ∞, with B fixed during the long limit. | — |

**Not used anywhere in the pages read:**
- No entropy decrement. The only occurrences of "entropy" are combinatorial counting, pp. 58 and 64.
- No use of Tao's logarithmically averaged argument as a step; [Tao16] is cited as prior work only.
- No Type I/II or Vaughan-type decomposition. The "bilinear estimate" of Section 17.3 is functional-analytic
  (arbitrary F, G), not arithmetic.
- No Bombieri–Vinogradov.
- The "expander" input is of Helfgott–Radziwiłł / Pilatte type (Literature, pp. 5, 21, 45).

## 3. Where multiplicativity of each factor is used (Literature reading; outline, not line-by-line)

- **Factor 1, the nonpretentious one (say f₁):**
  - (D) dilation at the auxiliary primes;
  - (C) MRT short exponential sums, which need f₁ multiplicative at all primes together with (1.2). The twist
    b₁(n) = f₁(n) e(t₁ Σ_{p∈C, p∤u} 1_{p|n}/√v_C) of (12.3), p. 51, is multiplicative because f₁ is;
  - Lemma 11.1 / (11.1), p. 46, which is only the case split on Σ(1−|f(p)|)/p.
- **Factor 2, the other one (f₂):**
  - (D) dilation at the auxiliary primes;
  - Lemma 11.2: |f₂(d)| close to 1 on most of the divisor mass, via (11.1).
  - Nothing else. In (C) it enters only through |f₂| ≤ 1 ((12.17), p. 54; in Part I the bound on G_v, p. 16), and in
    (G) only through |f₂| ≤ 1.
- **Answer to the success test.**
  - Yes, there is a named step that needs only one factor to be multiplicative: the MRT centering step (C).
  - No, it does not help: step (D), which comes before it, uses the dilation identity on **both** factors. Step (D)
    is essential, because it is the only place where the original correlation S(N) enters the argument at all
    (Lemma 11.3 lower-bounds the raw sum R_B by K_D |S(N_j)|; (2.7) gives S₀F(X)). Without it the graph bound
    concerns a sum unrelated to S(N).
  - So the no-go criterion is met.
- **Reading note (Heuristic, not checked).** The proof of Theorem 1.2 appears to use of f₂ only boundedness, the
  dilation identity at the band primes C ∪ Z, and (11.1). Since the bands move to infinity with B, this means the
  dilation property at all sufficiently large primes, which makes f₂ essentially multiplicative up to its
  p₀-smooth part. The relaxation therefore buys little for Part II.
  - In Part I the dilation primes are a fixed window for each X: Q is the primes ≢ 1 (mod 5) up to e^L, and the
    supplies P_i have log p in [L^{1−δ}, L), with L = (log X)^{1/A} (p. 7).
  - A "λ(n)g(n+h)" variant with g bounded and g(pm) = −g(m) for p ∈ P ∪ Q is the exact analogue of LWW's P2
    target class. Whether Part I runs for such g was **not checked**. In particular Prop. 8.4 tests a symmetric
    quadratic form ⟨g_t, Σ A_d g_t⟩ with the same vector at both ends (p. 41), and with two different vectors the
    reverse orientation of each edge has to be handled. **Open.**

## 4. P1-P3 table (S50 template applied to each factor)

| Property | LWW (S50) target μ(n+2) | OpenAI factor 1 (nonpretentious) | OpenAI factor 2 | Λ (as either factor) |
|---|---|---|---|---|
| P1 bounded | used (Cauchy–Schwarz (4.6)) | \|f\| ≤ 1 | \|f\| ≤ 1; this is all that (C) and (G) use | fails as stated (Λ/log X is bounded, but then its mass is concentrated on a density-1/log X set) |
| P2 dilation / sign-multiplicativity at the auxiliary primes | p. 15 and (3.7), p. 13 [corrected in audit] | (D): pp. 9, 16, 47-48, 50 | (D): same places. **Essential.** | **fails**: Λ(pm) = 0 for p ∤ m, m > 1 |
| P3 "Type I" cancellation (OpenAI column: one-factor analogue only, a different estimate [corrected in audit]) | BV with zero main term, level 2/5 | MRT short-interval exponential sums (pp. 15, 51, 54), which need multiplicativity at all primes plus (1.2) | **not needed** | fails heuristically: in intervals of fixed length D (here D ≤ exp(C₀B), fixed as Y → ∞) most intervals contain no prime (D ≪ log Y), so Σ(Λ − 1) ≈ −D on most intervals [corrected in audit] |

- Proved here (elementary): if d > 1 and d(m+h) is not a power of a single prime, then Λ(d(m+h)) = 0. In
  particular Λ(d(m+h)) = 0 whenever ω(d) ≥ 2, and whenever d = p with m + h not a power of p.
- Consequence: with Λ in either slot, the raw sum R_B(X) of (11.7) (respectively the full-divisibility term of
  (2.6)) has only o(X) contribution, from prime powers. The transfer "R_B ≈ K_D S(N)" of Lemma 11.3 therefore carries
  no information: a bias |S(N_j)| ≥ γN_j can never produce the lower bound (11.9). (If S(N) = o(N) the approximate
  relation holds trivially, so "fails whatever S(N) is" was too strong [corrected in audit].)

## 5. Where parity sits relative to this argument (Heuristic unless marked)

- λ(n)λ(n+h) is a correlation of two parity-sensitive multiplicative functions. The method's mechanism is the
  dilation symmetry f₁(dm)f₂(d(m+h)) = f₁(d)f₂(d)·f₁(m)f₂(m+h), which turns one correlation into an average over a
  divisor graph whose edges have displacement hd (p. 5). That symmetry is a property of the PAIR of functions,
  not of the integers n, n+h.
- Λ(n)Λ(n+2) and μ(n)Λ(n+2) do not have it: Λ is not multiplicative, and on multiples of d the factor
  Λ(d·) vanishes (Proved here, §4). So the dilated graph never sees the prime-pair correlation.
- This is the same structural point as S50: the parity-sensitive implication lives in the dilation/sign property P2
  of the target, which Λ fails. The new source moves the "one factor is enough" freedom to the one-function cancellation input (the analogue of
  P3, here short-interval exponential sums rather than BV [corrected in audit]) only.
- Heuristic: a cancellation statement for λ-λ or μ-μ correlations does not by itself give Λ-Λ correlations. Going
  from Λ to λ, for example through a Bombieri asymptotic-sieve or Vaughan-type decomposition, produces bilinear
  sums with a non-dilation-covariant coefficient on at least one side. Our sources on Bombieri's asymptotic sieve
  were not re-read this session, so this stays Heuristic.

## Classification
**located.** Both factors are used multiplicatively in the dilation/raw-transfer step: Part I (2.7), p. 9, and
Lemma 4.1, p. 16; Part II Lemmas 11.2-11.3, pp. 47-48, and Section 12.1, p. 50. Only the MRT centering step (Lemma
4.4, p. 15; (12.17), p. 54) and the graph bound (Prop. 10.1, p. 45) are one-factor or factor-free.

**First unresolved implication** for a Λ test: a replacement for "R_B(X) ≈ K_D S(N)" (Lemma 11.3) when f₂ = Λ lacks
P2. This is the analogue of the S50 location ("P2 ⟹ T₃ small"): the same missing property P2, but used here in an
exact transfer identity rather than a Type II cancellation estimate [corrected in audit]. Not promoted to a Λ card.

**Possible issue:** none spotted in the pages read.

## Distance to twins
The argument's engine is the dilation identity, which needs both factors multiplicative (or sign-covariant) at the
auxiliary primes; Λ(n)Λ(n+2) has neither factor with this property, so the method does not apply to it at all. Heuristic: like LWW
(the K = 0 wall of 2026-11-30-lww-minimal-K.md), it does not reach twins; there is no common measure that would make
"at least as far as LWW" precise [corrected in audit].

## Not checked
- The 87 pages as a whole, the closed-walk combinatorics (Sections 6-7, 13-16), and the MRT, Braverman, HR21 and
  Pil26 inputs.
- The Lean formalization: only the scope note was read.
- Whether Part I runs for λ(n)g(n+h) with g sign-covariant only on P ∪ Q (Open; see the reading note in §3).
- Lichtman's attribution (task item 5).
- No fresh-context audit.

## Audit (fresh-context, Session 68)

**Verdict: the classification survives.** It is "located (no-go)", with minor corrections. The first unresolved step is
unchanged in substance, but it is now called the *analogue* of the S50 location, not the same step. Counts:
0 ERROR, 1 GAP, 3 OVERSTATEMENT, 4 SLIP, 1 STYLE. The body was corrected in place where marked "[corrected in audit]".

**What was checked independently.**
- I fetched the PDF again into an empty directory /tmp/claude-0/audit-chowla/. The SHA-256 matches
  ccb6f339…c70a, and the file is 819,391 bytes, 87 pp.
- Physical page numbers equal printed page numbers.
- Every page and equation reference in §§1-4 and the Classification was checked against `pdftotext -layout`: (1.1), (1.2), Thm 1.1 (p. 3),
  Prop. 2.1 (p. 7), (2.1), (2.6)-(2.7) (p. 9), Thm 4.3 / Lemma 4.4 (p. 15), (4.6), (4.8) and the proof of Lemma 4.1 (p. 16),
  Prop. 8.4 with f_t = √w λ 1_{ω_Q≤400 log L} (p. 41), (9.1)-(9.2) (pp. 43-44), "no excluded scales" (p. 43),
  Prop. 10.1 / (10.8) (p. 45), Lemmas 11.1-11.3, (11.7), (11.12) (pp. 46-49), Section 12.1 (p. 50), (12.3),
  Lemma 12.1, Thm 12.2 = [MRT15, Thm 1.7] (p. 51), Section 12.4 and (12.17) (p. 54), Section 17.3 (p. 81),
  Prop. 18.4 and the proof of Cor. 1.3 (p. 84), and Lemma 18.5 (p. 85).
- All direct quotes are verbatim. The conjugate in a_d = conj(f₁(d)f₂(d)) (Lemma 11.3) was confirmed on a pdftoppm
  render of p. 48.
- The definition of "uniformly nonpretentious" matches (1.1)-(1.2) exactly, with the same N as prime cutoff and t-height.
- **Searches of the full text.**
  - "entropy" occurs only on pp. 58 and 64 (walk-encoding counts).
  - There is no occurrence of Bombieri, Vinogradov (other than the title "Pólya–Vinogradov" in a reference), Vaughan,
    Heath-Brown, "Type I/II", "large sieve" or "level of distribution".
  - "bilinear" occurs only in the heading of Section 17.3.
  - [Tao16] is cited only in Section 1.1 (prior work).
  - So the card's "not used" list is correct for the whole text, not just for the pages read.
- **Statements about Λ.** These are correct: Λ(pm) = 0 for p ∤ m, m > 1, and Λ(d(m+h)) = 0 unless d(m+h) is a power of
  a single prime.

**Findings.**
1. **GAP (§3 "Answer to the success test").** The no-go was argued only from this paper's architecture. A one-factor
   variant can be ruled out in general: no theorem can let the second factor be an arbitrary bounded function, since
   f₂(n) = conj f₁(n−h) gives N^{-1}Σ f₁(n)f₂(n+h) = N^{-1}Σ|f₁(n)|², which is ≫ 1 for f₁ = λ. So any variant
   (including Tao's logarithmic argument, which, from memory and not re-read, also dilates both factors at small
   primes p via f₁(pn)f₂(pn+ph)) must assume *some* structure on the second factor. In this method that structure is
   the dilation covariance f₂(dn) = c_d f₂(n) (P2 with a general constant), and Λ fails it at every prime. Dilating
   only f₁ turns Σ f₁(n)f₂(n+h) into Σ_m f₁(m) f₂(pm+h), which is a bilinear (Type II-like) problem in f₂ and not
   easier. Fix: noted here. This strengthens the no-go; it does not change it.
2. **OVERSTATEMENT (summary, Classification).** The card called the first unresolved step "the same place as" or
   "the S50 location in a new dress" for LWW's "P2 ⟹ T₃ small".
   - In LWW, P2 feeds a Type II cancellation estimate.
   - Here it feeds an exact transfer identity (Lemma 11.3 / (2.7)), and no cancellation is involved.
   - Same missing property, different role. Fixed to "analogue".
3. **OVERSTATEMENT (summary, §5, §4 table).** The card calls MRT the "P3-type" input. LWW's P3 is BV with zero main
   term, whereas MRT is a short-interval exponential-sum estimate. They are analogous only in being one-function
   cancellation inputs. Fixed.
4. **OVERSTATEMENT (Distance to twins).** "At least as far from twins as LWW" has no common measure. Fixed: the method
   does not apply to Λ(n)Λ(n+2) at all, and the comparison with LWW is Heuristic.
5. **SLIP (§4 Consequence).** The card said the transfer "fails at its first line, whatever S(N) is". If S(N) = o(N)
   (expected, e.g., for λ(n)Λ(n+h)), then R_B ≈ K_D S(N) holds trivially. The correct statement is that R_B carries
   no information, so a bias of S(N) can never give (11.9). Fixed.
6. **SLIP (§1).** The MRT-equivalence sentence runs from p. 4 to p. 5. Fixed to pp. 4-5.
7. **SLIP (§2 table, row D).** "Squarefreeness permits the use of multiplicativity" is in the proof of Lemma 11.2 on
   p. 48, not on p. 47. Fixed.
8. **SLIP (§4 table, LWW column).** (3.7) is on p. 13 of LWW (per the S50 card), not on p. 15. Fixed.
9. **STYLE (§4 table, P3 for Λ).** "Σ(Λ−1) has size ≈ D on average" is better put as "≈ −D on most intervals",
   since Λ has mean 1 but D ≪ log Y. Fixed.

**Not re-checked by the audit.** The closed-walk sections (6-7, 13-16), the MRT, Bra10, HR21 and Pil26 sources, the
Lean files, and Lichtman's attribution. The Part I "λ(n)g(n+h)" question in §3 remains Open.
