# Audit of route card S (model-theoretic transfer F_q[T] → Z), 2026-12-06 (fresh-context adversarial referee)

Audited: `notes/parity-attempts/2026-12-06-logic-transfer.md` (the card), `code/parity/logic_transfer_check.py` and
`code/parity/logic_transfer_check.out`. I did not edit any of them.

I re-ran `/usr/bin/python3 -I code/parity/logic_transfer_check.py`. Exit 0, **19 PASS, 1 FAIL (C3), 7.9 s**. The output
matches the committed `.out` line for line except the timing line, which was 6.4 s in the committed file. All three files
were committed together in 291de51 ("pre-audit"), so git cannot confirm that the tolerances were fixed before the
first run. The card says they were, and that A6 was added afterwards.

Literature: I downloaded every arXiv source again into new, empty directories under `/tmp/claude-0/audit-s/` and read
them with pdftotext. Nothing was executed. All five SHA-256 prefixes match the card: SS19 v2 5b762a0888363d2d,
BS v3 aed115a867be7977, De v1 15861442d979fbde, Hr v3 9ee0ce9eceb053f2, Ng v2 b92c92fb01c45221.
- Robinson 1951 (AMS URL) gave HTTP 403 text/html, 28559 bytes. The card says 28560; the page is probably dynamic.
- doi:10.2307/1970573 redirects to a JSTOR landing page (HTTP 200 text/html).
Both access failures are reproduced.

Audit computations (scratchpad only, not committed): exhaustive root-free counts for the C3 triples, and the
3-tuple singular series.

**Summary count: 4 errors, 3 gaps, 5 overstatements, 7 slips, 5 style.**

**Classification "located (no-go met)": it stands only in a narrowed form (O2).**
- The separations are real. τ₂ (Σ₁) separates every ultraproduct U_D from Z, and Σ₁ ⊂ Π₂ ⊂ Π₄ ∋ Φ₂. Ψ₃ separates
  for every q ≥ 3, and Φ₁ separates when D ∋ Q_SS.
- But the card's own no-go criterion ends with "That leaves only fragments too weak to express 'infinitely many'".
  That is false by the card's own residual case: any fragment containing Φ₂ and excluding τ₂, Φ₁ and Ψ₃ is left open.
- The "first unresolved implication" is equivalent to TPC itself, since its antecedent is a theorem for D ∋ Q_SS. It
  is not an intermediate step.

Twin primes stay OPEN. Nothing in the card claims progress on TPC or on parity, and the header says so explicitly.

## What I checked and found correct
- **S0.** Φ_c ⟺ "the twin set is infinite" in Z and in F_q[T]. Product argument; the empty product g = 1 is fine.
  The Z sign analysis also holds: mixed signs need p + p′ = 2.
- **S1(a).** τ_ℓ is existential, true in every F_q[T], false in Z for ℓ = 2. The Łoś step is correct.
- **S1(b).** σ_cl is Π₂ in prenex form (∀x∀y∀z∀w∃u). It is true in K[T] and false in every Z_S via u = (∏S)^k,
  u + 1. Script check A6.
- **S1(c).** Const is definable and Const(U_D) = ∏F_q/D. The sentence with t = T, x = T^q − T is correct. In K[T]
  with K infinite, the t − c are pairwise coprime non-units, since they differ by units. Correct.
- **S2.** Z embeds in U_D when char → ∞ along D: {q : p(q) | n} is a finite union of sets not in D. Π₁ sentences
  then go down to the substructure. Correct.
- **Quantifier counts.** Irr is Π₂ (¬U is Π₁; ∀a∀b(ab = f → U(a) ∨ U(b)) is Π₂). Φ₂ = ∀g∃f(Π₂ ∧ Π₂ ∧ Π₁) is Π₄
  as written. TPC over N is Π₂ with Pr Δ₀. Q_SS contains no q = p and no q = p²: p^{k−2} > 685090 is needed.
- **S3.** (i) Odd c: one of f, f + c is even, so f ∈ {±2, ±2 − c}. Correct.
  (ii) From SS19 (1.4), for P ∤ h the factor is (1 − |P|^{-1})^{-2}(1 − 2|P|^{-1}) = 1 − (|P| − 1)^{-2} > 0 for
  |P| ≥ 3, and the product converges. Correct. If p | c, Φ_c is Euclid.
  (iii) F₂[T]: T and T + 1 divide f(f + 1), so f ∈ {T, T + 1}. Correct.
- **S4.** Ψ₃ is true for q ≥ 3 (three T + c). In Z, f ∈ {2, −3}, which is two classes. Correct.
- **S5.** For Z_ℓ with ℓ odd, for Z₂, and for F_q[[t]] with q odd, the valuation argument is correct. (Even q: see E1.)
- **Quotes.** SS19 pp. 1–2: Thm 1.1, (1.4)–(1.6), the CHLPT remark. SS19 p. 5: Remark 1.6. BS p. 2: Thm 1.1, the
  first remark, O_{n,r}(q^{n−1/2}). De p. 2: Thm 1.3. Hr p. 1 and p. 8 (proof of Cor. 2.4). Ng p. 2: Thm 1.1 and
  Rem. 1.2(i). Ng p. 5: Thm 2.2. All are verbatim or faithful, apart from L1, E2 and E3.
- **Script numbers.** C1 range 0.560–1.688. C2 range 0.8421–1.0368. π₂(10⁷) = 58980. C3 counts 0, 0, 0, 14.
  All are as the card says. Ad hoc counts 22 at (11,3) and 26 at (13,3): reproduced (for cubics, irreducible =
  root-free).

## Errors

**E1. S5 (and the summary): the claim about F_q[[t]] is false in characteristic 2, and the S5 proof misses the real reason.**
- The card says "So Z_ℓ and F_q[[t]] have **no** f with Irr(f) ∧ Irr(f+2)". The hypothesis v(2) = 0 was stated only
  for q odd, but the conclusion and the summary ("Φ₂ is false in … every F_q[[t]]") are unrestricted.
- For q = 2^k, 2 = 0, so f + 2 = f, and f = t gives Irr(t) ∧ Irr(t + 2).
- Φ₂ is still false there, for a reason that covers every case at once. A DVR has one prime up to associates, so
  g = uniformiser is divisible by every irreducible, and Φ_c fails for **every** c. That holds in every Z_ℓ and every
  F_q[[t]], whatever the parity of q.
- **Fix:** replace the first bullet of S5 with the one-prime argument for all c and all q. Keep the v(2) computation,
  if wanted, as a remark restricted to q odd. Note that D2 tests only q ∈ {3, 5, 9}.

**E2. S1(c): wrong attribution of the definition of "pseudofinite".**
- The card says "infinite, and it satisfies every sentence true in all finite fields (Łoś; this is the definition
  used in Hr)".
- Hr arXiv:1911.01096v3 contains no such definition. A grep for "infinite model", "PAC", "every finite field" and
  "true in all finite" finds nothing relevant. Hr p. 1 only says that the sentences true in every (or almost every)
  finite field are determined by Chebotarev.
- The characterisation is correct: it is Ax's theorem, equivalent to perfect + PAC + one extension of each degree.
  But the card did not read it.
- **Fix:** "pseudofinite in Ax's sense (Ax 1968, not accessed): an infinite field satisfying every sentence true in
  all finite fields; Hr p. 1 describes this theory" (label: As quoted / standard).

**E3. S6: the quantifier order for Bary-Soroker's theorem is ill-formed.**
- The card writes "∀n ∀a ∃C ∀q odd: |π(q,n;a) − q^n/n^r| ≤ Cq^{n−1/2}". But a ∈ F_q[t]^r depends on q, so "∀a" cannot
  precede "∀q".
- BS p. 2 has O_{n,r}, and the first remark says that a need not be fixed in advance, and that even the
  characteristic may vary. In a card about quantifier structure this matters.
- **Fix:** "∀n ∀r ∃C ∀q odd ∀ distinct a₁,…,a_r ∈ F_q[t] of degree < n".

**E4. §Computed, C3: "(5,4) and (7,3) are small-sample effects" is wrong for (7,3).**
- For n = 3, irreducible means root-free. An exhaustive count finds **no** monic cubic f over F₇ with f, f+2, f+4
  all root-free.
- So the 0 is forced: f must avoid the three values {0, −2, −4} at all seven points of F₇, and no cubic over F₇
  does. This is a deterministic low-degree (n < q) obstruction from the degree-1 primes taken jointly, not sampling
  noise. The 3-tuple singular series predicts about 6.7.
- (5,4) has 10 root-free quartics against a prediction of about 2.9, so "small sample" is plausible there.
- **Fix:** say that (7,3) is an exact obstruction: no cubic over F₇ omits {0, 3, 5} at all seven points (checked
  exhaustively), and the singular series does not see it. Keep (5,4) as "small sample (prediction ≈ 3)".

## Gaps

**G1. S2 Heuristic and the first unresolved implication: "PA-provably equivalent to a Π₁ sentence" is the wrong question.**
- (a) If PA proves or refutes TPC, then TPC is PA-equivalent to 0 = 0 or to 0 = 1, both Π₁. So "not known to me" is
  automatic while TPC is open, and the question says nothing beyond TPC.
- (b) S2's Π₁ means universal ring sentences over U_D. Arithmetic Π₁ over N translates into ring-Π₁ over Z (MRDP plus
  four squares), but that does not make it true in D-almost all F_q[T]. That condition is the one transfer needs,
  and the card never states it.
- (c) The "finite certificate" heuristic is invalid. If such an equivalence existed and TPC were false, the
  refutation of the Π₁ sentence together with the PA proof would be exactly such a certificate. Nothing is ruled out.
- **Fix:** replace the paragraph with: "A transfer via S2 would need a Π₁ ring sentence σ with Z ⊨ σ ↔ Φ₂ (provably)
  and F_q[T] ⊨ σ for D-almost all q. None is known. This is again TPC-hard." Then drop the certificate heuristic.

**G2. S0 does not extend to U_D, and the card never says so.**
- S0's equivalence uses the fact that a nonzero g has finitely many divisors. In U_D this fails: x = [T^q − T]_D
  (S1(c)) has infinitely many divisors.
- So in U_D, Φ_c does not mean "infinitely many". In fact U_D has infinitely many twin pairs: the ψ_n witnesses for
  different n are distinct. Even so, this does not give Φ₂ in U_D.
- S6's sentence "These witnesses have standard degree, so the ψ_n say nothing about Φ₂ in U_D" is right, but this is
  the reason behind it.
- **Fix:** add one sentence to S6 (or S0) stating this.

**G3. Script: the negative controls and PASS criteria are weaker than the header suggests.**
- A4 re-implements the closure test with Python integers. It does not exercise A1's code path (F.add plus the units
  set).
- C4 is a fact about Z. It controls no F_q[T] computation, so it does not control C3.
- D3 tests only the integer valuation v(). D2's F_q[[t]] code has no negative control, and D2 never tests even q
  (E1).
- Several PASS criteria are near-tautological sanity checks:
  - A1's τ_ℓ check follows from units == consts;
  - A2, A3 and B5 (degree-1 polynomials are irreducible) are trivial;
  - C2's tolerance 4/√q is ≥ 0.72 for q ≤ 31, so it accepts any ratio in [0.28, 1.72].
- Only B2, C6 and D3 (for D1) really guard a code path.
- **Fix:** say "3 effective negative controls (B2, C6, D3)". Add a D2 control (for example q = 4, where the test should
  find f = t) and a control for A1 (for example Z/9 viewed as a ring with a non-unit, non-zero constant). Mark A1–A3
  and B5 as code sanity checks. Either tighten C2 or call it illustrative.

## Overstatements

**O1. S2: "This is the whole positive content of 'transfer', and it is tight".**
- Łoś–Tarski says Π₁ is the class preserved under **all** substructures. Transfer along the one embedding Z ↪ U_D could
  carry more sentences, and nothing rules that out.
- "Tight" is shown only in the sense that Σ₁ (hence Π₂ and above) contains counterexamples.
- **Fix:** "Π₁ is the largest class preserved under all substructures (Łoś–Tarski). For this embedding no larger
  syntactic class is known to transfer, and Σ₁ does not."

**O2. Criteria / Outcome / classification: "no-go met".**
- The criterion's second sentence ("That leaves only fragments too weak to express 'infinitely many'") is contradicted
  by the card's own residual fragment (contains Φ₂, excludes τ₂, Φ₁, Ψ₃). The no-go is met for the prenex classes
  Σ_n (n ≥ 1) and Π_n (n ≥ 2) and for the twin-shape family. It is not met for arbitrary fragments.
- **Fix:** "located (no-go met for the prenex classes and the twin-shape family)". Delete or correct the criterion's
  second sentence. State plainly that the first unresolved implication is equivalent to TPC (its antecedent holds for
  D ∋ Q_SS by SS19 and Łoś), so the route reduces to TPC itself rather than to a weaker statement.

**O3. Summary ("the rings F_q[T] (q ≥ 3) and Z already disagree … (S3, S4)") and S3 Consequence ("In F_q[T], q ≥ 3, every constant shift is admissible").**
- Φ₁ is proved here only for q ∈ Q_SS. For every prime q, every q = p², and every even q it is unknown here: CHLPT
  (q > 105) was not opened, and SS19 needs odd p.
- Local admissibility for q ≥ 3 is true, but "S_q(h) > 0" is the SS19 notation and SS19 proves its asymptotic only
  for odd p.
- Likewise, "Every bridge … excludes … Φ₁" applies only for D ∋ Q_SS.
- **Fix:** "Ψ₃ separates for all q ≥ 3; Φ₁ separates for q ∈ Q_SS (and, as quoted, possibly q > 105)".

**O4. S5: "Σ₁/Δ₀ facts, true and trivially transferable".**
- This contradicts S1 and S2: Σ₁ does **not** transfer from F_q[T] to Z.
- In the ring language, "∃n ¬∃y n(n+2) = ℓy" is Σ₂, not Σ₁.
- **Fix:** "true in Z (and in F_q[T] for the analogous statement), each a single Δ₀ fact over N; no transfer is
  involved".

**O5. Unlabelled heuristics inside "Proved here" sections.**
- S3 Consequence, last sentence ("would have to tell Φ₁ from Φ₂ through Z's 2-adic data, which the F_q[T] side does
  not contain").
- First unresolved implication ("Every bridge has to pass through a fragment …"). This covers only first-order
  fragment transfer. It does not cover analytic dictionaries such as card D.
- **Fix:** label both Heuristic, and write "every first-order transfer bridge".

## Slips

- **L1. Sources, BS quote, word order reversed.** The card has "q is fixed and n → ∞ … the more difficult case"; the
  source (p. 2) reads "The straightforward analog of the classical setting, and the more difficult case, is when q is
  fixed and n → ∞." Quote it in order.
- **L2. S5, "S1(a) with ℓ < p separates them for every p".** For p = 2 there is no prime ℓ < 2. Use "τ_ℓ for any prime
  ℓ (τ₂ works for every p, since 2 is 0 or a unit)".
- **L3. S6, SS19 Thm 6.3.** Thm 6.3 (p. 30) is for a ∈ M_ℓ, i.e. **monic** a of degree ℓ < d. The card writes
  "∀a (deg a < d)" and says it implies Φ_c. For constant shifts, Thm 6.3 covers only c = 1 (M₀ = {1}); other c need
  Thm 1.1. Also, p. 30 (Thm 6.3) and p. 29 ((6.10), cited in the script docstring) are missing from the Sources "Read"
  column. Fix the formula and the table.
- **L4. Sources, Ng.** The card says "Used only in S1(c)", but S6 also cites Ng Thm 2.2. Update.
- **L5. S1(a), "This also covers ultrapowers of a single F_q[T]".** These are not U_D under the card's definition
  (each q occurs once). Say "Separately, ultrapowers of one F_q[T] are ≡ F_q[T] and satisfy τ_ℓ."
- **L6. §Computed C3, ad hoc predictions 7.8, 77.2, 22.7, 24.9, 115.6, 40.3.** No normalisation is given and they are
  not in the script. The standard ∏_P(1 − 3/|P|)(1 − 1/|P|)^{-3} · q^n/n³ gives 7.3, 71.4, 21.2, 24.8, 115.2, 40.2.
  State the formula, or put the run in the script.
- **L7. S3(ii), "∼ S_q(h) X/log²X".** The source has log_q²(X). Trivial, but this is a quotation.

## Style

- **St1. Notation clash.** Z_S (S-integers, S1(b)) against Z_ℓ (ℓ-adics, S5), and S is also the card letter. Write
  Z[1/S] for the S-integers.
- **St2. Unversioned URLs.** The Sources table gives arXiv URLs without a version (1206.3930, 1601.03607, 1911.01096,
  2309.02738) while claiming v3/v1/v3/v2. Use versioned `/pdf/…vN` links.
- **St3. S2's "tight" list.** "Π₁ fails in the other direction" (A5, F₅[T]) concerns the converse and does not bear on
  tightness; move it. The A5 label "holds on constants of F_7" is irrelevant to any claim. Optionally note that the
  Π₁ transfer needs no ultraproduct: an integer counterexample to a quantifier-free φ survives reduction mod every
  large p.
- **St4. S5, "The global objects Z and F_p[T] share no such invariants".** Rhetorical: both are PIDs with finite
  residue fields. Say "share no residue-field/value-group data of the kind AKE uses".
- **St5. S6, "The regime is q fixed and degree → ∞ (SS19 Remark 1.6)".** Remark 1.6 is stated "in the notation of
  Theorem 1.3" (Chowla). Cite Thm 1.1 ("X → ∞ through powers of q") for the regime.

## Fix list (short)
1. E1: one-prime-in-a-DVR argument for all c and q; restrict the v(2) argument to odd q.
2. E2: attribute the definition of pseudofinite to Ax (not accessed), not Hr.
3. E3: BS as ∀n∀r∃C∀q odd∀a.
4. E4: (7,3) is an exact low-degree obstruction (no cubic over F₇ omits {0,3,5}), not small sample.
5. G1: replace the PA-Π₁ heuristic with the correct requirement (a Π₁ ring σ, Z-equivalent to Φ₂, true in D-a.a. F_q[T]); drop the certificate argument.
6. G2: state that S0 fails in U_D (x = T^q − T has infinitely many divisors).
7. G3: "3 effective negative controls"; add controls for D2 (q even) and A1; mark the tautological checks; tighten or relabel C2.
8. O1: Łoś–Tarski wording for "whole positive content".
9. O2: narrow "no-go met" to the prenex classes and the twin-shape family; fix the criterion's second sentence; say the first unresolved implication is equivalent to TPC.
10. O3: Φ₁ separation only for q ∈ Q_SS; Ψ₃ for all q ≥ 3.
11. O4: "trivially transferable" → "true; no transfer involved"; the ring form is Σ₂.
12. O5: label the S3 Consequence and "every bridge" as Heuristic; restrict to first-order bridges.
13. L1–L7: BS word order; ℓ ≠ p (not ℓ < p); Thm 6.3 monic a and missing pages; Ng usage; ultrapower wording; C3 prediction formula; log_q.
14. St1–St5: Z[1/S]; versioned URLs; move the A5 bullet; soften "no such invariants"; cite Thm 1.1 for the regime.
