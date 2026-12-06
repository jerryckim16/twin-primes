# Route card S: model-theoretic transfer from F_q[T] to Z (2026-12-06, helper agent)

Bounded attempt. The twin prime conjecture (TPC) is OPEN. Nothing here gets round parity or brings TPC closer.
Labels: **Literature** (opened in this session; URL, version, page) / **As quoted** (read in source X about source Y,
Y not opened) / **Proved here** (elementary; possibly folklore, no literature search beyond the arXiv queries below) /
**Computed** (script) / **Heuristic** / **Open**.
Script: `code/parity/logic_transfer_check.py` (`/usr/bin/python3 -I`), output `code/parity/logic_transfer_check.out`:
**19 PASS, 1 FAIL, about 7 s**; 5 lines are labelled negative controls (A4, B2, C4, C6, D3); B4 and the q = 2 rows of C1 also act as controls. The FAIL (C3) is a
wrong expectation of mine, explained in §Computed. Line A6 was added after the first run. No tolerance was changed.

**Classification: located (no-go met for the prenex classes Σ₁/Π₁ and for the twin-shape family; not for arbitrary fragments) [audit O2].** Logic carries sentences between the rings F_q[T] and their ultraproducts.
It does not carry them to Z. Every non-principal ultraproduct of the F_q[T] satisfies an *existential* sentence that
is false in Z (S1). The only fragment shown to transfer is the universal (Π₁) one, and only when the
characteristic → ∞ (S2). The twin statement is a single uniform ring sentence Φ₂ (S3). Inside the "twin-shape" family
Φ_c, Ψ₃ the rings F_q[T] (q ≥ 3) and Z already disagree for elementary local reasons at the prime 2 (S3, S4).
Local transfer (Ax–Kochen–Eršov) is vacuous here: Φ₂ is false in every Z_ℓ and every F_q[[t]] (S5). The first unresolved
implication below is equivalent to TPC itself, not an intermediate step [audit].

**First unresolved implication:** "Φ₂ ∈ Th(F_q[T]) for D-almost all q ⟹ Z ⊨ Φ₂". Here Φ₂ is Π₂ in arithmetic, and
Π₄ in prenex form in the ring language. Every bridge has to pass through a fragment that contains Φ₂ and excludes
τ₂, Φ₁ and Ψ₃. No such fragment is known beyond the trivial {Φ₂}, and transfer of {Φ₂} is TPC itself (Open). Whether TPC is
PA-provably equivalent to a Π₁ sentence … is not known to me (Heuristic/Open). [audit G1: this is the wrong question; the
real requirement is a Π₁ *ring* sentence σ that is Z-equivalent to Φ₂ and true in D-almost all F_q[T]. Open.]

## Criteria (fixed before the work)
- **Success:** a first-order fragment F of the ring language that (i) contains a sentence equivalent in Z to TPC, and
  (ii) satisfies, for some family of F_q[T] or an ultraproduct U of them, "σ ∈ F and U ⊨ σ ⟹ Z ⊨ σ". Alternatively,
  a theorem of AKE type relating Z to F_p[T] for almost all p.
- **No-go:** explicit sentences in every natural fragment that contains the twin sentence which are true in the F_q[T]
  side and false in Z. That leaves only fragments too weak to express "infinitely many".
- **Outcome:** no-go. S1 separates at Σ₁. S3 and S4 separate inside the twin-shape sentences. S2 shows that Π₁ transfers
  and that Φ₂ is not Π₁ as written.

## Mechanism and novelty
- Grep of notes/ for "ultraproduct", "pseudofinite", "Ax–Kochen", "Łoś", "model-theor" found nothing. No earlier card
  uses logic. Card D (2026-12-01-function-field-model.md) maps the *analytic* F_q[T] ingredients (Pellet, large q,
  derivative trick, geometry) to Z. This card does not redo that. It asks only whether the theorems, once proved,
  can be moved by logic. Card 2026-11-21-large-q-pellet.md covers the large-q regime analytically.
- S1–S5 are elementary and almost certainly folklore. The arXiv API queries made on 6 Dec ("Ax-Kochen", "pseudofinite",
  "ultraproducts of finite fields", polynomial-ring undecidability) found no paper that treats twin primes by transfer.

## Sources
PDFs went into new empty directories under /tmp/claude-0/lt/ and were read with pdftotext. Nothing was executed.
| Key | Source | Version, SHA-256 | Read |
|---|---|---|---|
| SS19 | Sawin–Shusterman, https://arxiv.org/pdf/1808.04001v2 | v2; 5b762a0888363d2d… (= notes/sources-sawin-shusterman.md) | pp. 1–2 (Thm 1.1, (1.4)–(1.6), CHLPT remark), p. 5 (Remarks 1.5, 1.6) |
| BS | Bary-Soroker, *Hardy–Littlewood tuple conjecture over large finite fields*, https://arxiv.org/pdf/1206.3930 | v3; aed115a867be7977… | pp. 1–2 (abstract, Thm 1.1, remarks) |
| De | Denef, *Geometric proofs of theorems of Ax–Kochen and Eršov*, https://arxiv.org/pdf/1601.03607 | v1; 15861442d979fbde… | pp. 1–2 (Thms 1.1–1.3) |
| Hr | Hrushovski, *Ax's theorem with an additive character*, https://arxiv.org/pdf/1911.01096 | v3; 9ee0ce9eceb053f2… | p. 1 (on Ax 1968), p. 8 (Cor. 2.4 proof) |
| Ng | D. Q. N. Nguyen, *Local symbols and a first-order definition of the polynomial ring over an ultra-finite field…*, https://arxiv.org/pdf/2309.02738 | v2; b92c92fb01c45221… | pp. 1–5 (Thm 1.1, Rem. 1.2, §2.1, Thm 2.2 Łoś) |

What was used:
- SS19 p. 2, Thm 1.1: "For an odd prime number p, and a power q of p satisfying q > 685090p², … For any nonzero h ∈
  F_q[T] … #{f : |f| = X, f and f + h are prime} ∼ S_q(h) X/log²_q(X) as X → ∞ through powers of q." Here "primes"
  means monic irreducibles (p. 2).
- SS19 p. 2, as quoted: for h a monomial, "the count above tends to ∞ … (under the weaker assumption q > 105) has been
  proved in [CHLPT15, Theorem 1.3]". CHLPT15 was not opened. I have not checked whether constants count as monomials there.
- SS19 p. 5, Remark 1.6 contrasts their fixed-q regime with the "large finite field limit", where X is fixed and q grows.
- BS p. 2, Thm 1.1: for q odd and distinct a_i of degree < n, π(q, n; a) = q^n/n^r + O_{n,r}(q^{n−1/2}). The first
  remark: "even the characteristic … may vary". p. 2: "q is fixed and n → ∞ … the more difficult case" is *not* treated.
- De p. 2, Thm 1.3 (AKE): "Let φ be an assertion in the language L(Rings) of rings … For all large enough primes p …
  φ is true in Z_p if and only if it is true in F_p[[t]]."
- Hr p. 1: Ax determined the theory of finite fields; "the set of sentences true in every (or in almost every) finite
  field is determined by the Chebotarev density theorem". Hr p. 8: "Ax showed that the theory of pseudo-finite fields is
  decidable".
- Ng p. 5, Thm 2.2 (Łoś): φ(â_s) holds in A_s for D-almost all s iff φ(â) holds in ∏A_s/D. Ng p. 2, Thm 1.1 concerns
  F[t] for F an ultraproduct of the F_q. Remark 1.2 notes the characteristic is 0 when the p_s are D-a.e. distinct. Used only in S1(c).

**Sources not accessed:**
- R. Robinson, *Undecidable rings*, Trans. AMS 70 (1951). https://www.ams.org/journals/tran/1951-070-01/S0002-9947-1951-0041081-9/S0002-9947-1951-0041081-9.pdf
  returned **HTTP 403** (a 28560-byte HTML page, not a PDF). No claim below rests on it.
- Ax, *The elementary theory of finite fields*, Ann. Math. 88 (1968), and Ax–Kochen, Amer. J. Math. 87 (1965):
  https://doi.org/10.2307/1970573 and https://doi.org/10.2307/2373060 resolve to JSTOR landing pages (HTTP 200,
  full text paywalled). Not read. Ax is used only through Hr (above).
- CHLPT15 and Gou–Wang–Xu (cited in card D) were not opened here.

## Notation
- L = {+, −, ·, 0, 1}. U(x) := ∃y xy = 1. Const(x) := x = 0 ∨ U(x).
- Irr(f) := f ≠ 0 ∧ ¬U(f) ∧ ∀a∀b (ab = f → U(a) ∨ U(b)). For a closed term c = 1+…+1 (or its negative):
  - Φ_c := ∀g (g ≠ 0 → ∃f (Irr(f) ∧ Irr(f + c) ∧ ¬∃h fh = g));
  - Ψ₃ := ∃f₁f₂f₃ (⋀ᵢ Irr(fᵢ) ∧ Irr(fᵢ + 1) ∧ ⋀_{i<j} ¬∃u (U(u) ∧ fᵢ = u fⱼ));
  - τ_ℓ := ℓ = 0 ∨ ∃y ℓy = 1 (ℓ prime);
  - σ_cl := ∀x∀y (Const(x) ∧ Const(y) → Const(x + y)).
- Q_SS := {q = p^k : p odd, q > 685090p²}. Note that Q_SS contains no prime q = p and no q = p² (it needs p^{k−2} > 685090).
- D is a non-principal ultrafilter on an infinite set of prime powers, and U_D := ∏F_q[T]/D. Since each q occurs once,
  q → ∞ along D. "char → ∞ along D" means {q : p | q} ∉ D for every prime p.

## Results

**S0 (Proved here). Φ_c means "infinitely many".** Let R be Z or F_q[T]: finitely many units, and a nonzero g has
finitely many divisors. Then R ⊨ Φ_c iff the set {f : Irr(f) ∧ Irr(f+c)} is not covered by the divisors of one g ≠ 0,
and this is the same as "the set is infinite".
- If it is finite, let g be its product.
- Conversely, an infinite set meets each associate class finitely often (there are finitely many units), so it is not
  covered by the divisors of g.
- In Z, Irr(f) ⟺ f = ±prime. So Z ⊨ Φ₂ ⟺ TPC: the witnesses are the pairs (p, p+2) and (−p−2, −p), and mixed signs
  would need p + p′ = 2.

**S1 (Proved here; folklore). No ultraproduct of the F_q[T] is elementarily equivalent to Z, already at Σ₁.**
- (a) τ_ℓ is existential. It holds in every F_q[T]: ℓ·1 is 0 or a nonzero constant, hence a unit. It fails in Z
  (2y = 1 has no integer solution). By Łoś, U_D ⊨ τ_ℓ for every D and every ℓ. [audit L5: ultrapowers of a single F_q[T] are not U_D as defined in Notation
  (each q occurs once); the conclusion for them follows directly since they are ≡ F_q[T].] So U_D ≢ Z, and Z is not a model of
  T_∃ := {existential sentences true in all F_q[T]}. If D contains {q : p | q}, the quantifier-free sentence p·1 = 0
  separates as well. This also covers ultrapowers of a single F_q[T], the fixed-q (SS) regime, since they are ≡ F_q[T].
- (b) σ_cl (Π₂ in prenex form) holds in K[T] for every field K, because Const = K. It is false in every Z_S, S a finite
  set of primes. Let P = ∏S (P = 1 if S = ∅) and u = P^k. Then u is a unit, and u + 1 > 1 is prime to S, so it is not a unit.
  Hence U_D ≢ ∏Z_{S_s}/E for any ultrafilter E and any finite S_s. Inverting finitely many primes does not close the gap.
- (c) The constants of U_D form a definable field K_D = ∏F_q/D. It is pseudofinite: infinite, and it satisfies every
  sentence true in all finite fields (Łoś; the definition is Ax 1968 (not accessed); Hr does not define it [audit E2]). K_D has characteristic 0 if char → ∞
  along D (as in Ng Rem. 1.2). Even then U_D ≢ K[T] for every infinite field K. The sentence
  ∃t∃x (¬Const(t) ∧ x ≠ 0 ∧ ∀c (Const(c) → ∃y x = (t − c)y)) holds in every F_q[T] (t = T, x = T^q − T), hence in U_D.
  It fails in K[T]: the t − c (c ∈ K) are infinitely many pairwise coprime non-units, and x ≠ 0 has finitely many
  prime factors. So the large-q limit is
  neither Z nor a polynomial ring over a field of characteristic 0.
- Computed: A1–A4, A6.

**S2 (Proved here). What does transfer: Π₁, and only when char → ∞.**
- Suppose char → ∞ along D. Then n ↦ (n·1)_q is an injective ring map Z → U_D, since n·1 ≠ 0 off the set {q : p(q) | n} ∉ D.
- Universal sentences pass to substructures. So every Π₁ sentence true in D-almost all F_q[T] is true in Z.
- This is the whole positive content of "transfer", and it is tight:
  - Σ₁ already fails (τ₂, S1);
  - Π₁ fails in the other direction: ∀x∀y (x² + y² = 0 → x = 0) holds in Z and fails in F_5[T] (Computed A5);
  - with a fixed characteristic in D, even quantifier-free sentences fail.
- A Π₁ ring sentence true in a ring R holds in every subring, while "infinitely many f with …" is not preserved under
  subrings. Φ₂ as written is ∀g∃f∀a∀b∀h∃y (Π₄ prenex over the ring). Over N, TPC is ∀m∃n>m (Pr(n) ∧ Pr(n+2)) with Pr Δ₀,
  i.e. Π₂.
- Heuristic/Open: I know no PA-provable equivalence of TPC with a Π₁ sentence. A false Π₁ sentence is refuted by
  one finite computation, while finitely many twins would leave no finite certificate of that kind.

**S3 (Proved here + Literature). The twin shape itself separates: Φ₁.**
- (i) Z ⊨ ¬Φ_c for every odd c. Since f and f + c differ by an odd number, one of them is ±2. So f ∈ {±2, ±2 − c},
  a finite set, and S0 applies. Computed B1 (c ≤ 9).
- (ii) F_q[T], q ∈ Q_SS, satisfies Φ_c for every c ∈ Z.
  - If p ∤ c, then h = c·1 is a nonzero constant. SS19 Thm 1.1 (p. 2) gives a count ∼ S_q(h) X/log²X. Here S_q(h) > 0,
    because every factor 1 − (|P|−1)^{−2} is positive for |P| ≥ 3 and the product converges. So the count is infinite,
    and S0 applies.
  - If p | c, then Φ_c says that there are infinitely many irreducibles (Euclid).
  - As quoted (SS19 p. 2, CHLPT15 not opened): the same should hold for all q > 105 if constants count as monomials.
- (iii) F₂[T] ⊨ ¬Φ₁, like Z. T(T+1) divides f(f+1) for every f, so f, f+1 irreducible forces f ∈ {T, T+1}. Computed
  B4 (degree ≤ 14).
- **Consequence.** For D ∋ Q_SS, U_D ⊨ Φ₁ ∧ Φ₂, while Z ⊨ ¬Φ₁. The naive dictionary "integer c ↦ constant c" sends the
  admissible shift 2 and the inadmissible shift 1 to the same kind of object, a unit. In F_q[T], q ≥ 3, *every*
  constant shift is admissible (S_q(h) > 0). In Z admissibility depends on c mod 2. A fragment that transfers would have
  to tell Φ₁ from Φ₂ through Z's 2-adic data, which the F_q[T] side does not contain.

**S4 (Proved here). A twin-shape sentence that separates with no analytic input: Ψ₃.**
- Ψ₃ holds in F_q[T] for every q ≥ 3: take f = T + c for three distinct c ∈ F_q. Each f and f + 1 has degree 1, and
  distinct monic polynomials are non-associate (Computed B5, q ≤ 32).
- Ψ₃ fails in Z: f, f+1 both ±prime forces f ∈ {2, −3}, and these are only two associate classes (B3).
- Ψ₃ fails in F₂[T] (S3(iii)).
- The mechanism: F_q[T] has q "primes of size q" that are translates of one another (the constant field). Z has nothing
  like this, which is S1 again in twin dress.

**S5 (Proved here + Literature). Local transfer is vacuous.**
- In a DVR, Irr(f) ⟺ v(f) = 1. If v(2) = 0 (Z_ℓ with ℓ odd; F_q[[t]] with q odd), then v(f) = 1 forces v(f+2) = 0.
  In Z₂, v(f) = 1 gives f + 2 = 2(u+1) with u odd, so v(f+2) ≥ 2.
- So Z_ℓ and F_q[[t]] **with q odd** have no f with Irr(f) ∧ Irr(f+2) (Computed D1, D2; NEG D3). [audit E1: for even q,
  2 = 0 and f = t is a witness.] In every DVR Φ_c is false for every c and every q anyway, for a simpler reason: a DVR has
  one prime up to associates, so take g = the uniformiser in Φ_c.
- AKE (De Thm 1.3, p. 2) transfers L-sentences between Z_p and F_p[[t]] for large p. For Φ₂ it equates two false
  statements. The reason it works locally: Z_p and F_p[[t]] are henselian with the *same* residue field F_p and value
  group Z, and their ultraproducts over p share a char-0 residue field. De pp. 1–2 give only the statement; this explanation of
  the mechanism is the standard one and is Heuristic here.
- The global objects Z and F_p[T] share no such invariants. S1(a) with ℓ < p separates them for every p.
- Twin primes is a global statement. The local data it does involve (admissibility: for each ℓ some n with
  ℓ ∤ n(n+2)) are true elementary facts [audit O4: in ring form they are Σ₂ sentences, and S1 shows Σ₁ does not transfer in general;
  the earlier wording "trivially transferable" is withdrawn]. The step from these local densities (the singular series)
  to the global count is exactly the Hardy–Littlewood conjecture (Open).

**S6 (Proved here + Literature). Logical form of what is proved over F_q[T].**
- SS19 Thm 1.1 / 6.3, for each fixed q ∈ Q_SS: ∃λ>0 ∃C ∀d ∀a (deg a < d): |Σ_{M_d} ΛΛ − S_q(a)q^d| ≤ Cq^{(1−λ)d}.
  Since F_q[T] is computable, this is Σ₂ in arithmetic for each q, and it implies the single ring sentence Φ_c in F_q[T].
  The regime is q fixed and degree → ∞ (SS19 Remark 1.6, p. 5).
- BS Thm 1.1 (large q) [audit E3: corrected quantifier order; the source has O_{n,r}]: ∀n ∀r ∃C ∀q odd ∀a: |π(q,n;a) − q^n/n^r| ≤ Cq^{n−1/2}. With a constant symbol for T, "some monic
  f of degree n has f, f+2 irreducible" is a first-order sentence ψ_n (∃ constants a₀,…,a_{n−1}, then Irr ∧ Irr). For
  each n it holds for q ≥ q₀(n), so U_D ⊨ ψ_n for all standard n.
- These witnesses have standard degree, so the ψ_n say nothing about Φ₂ in U_D. By Łoś, Φ₂ in U_D is decided by
  D-almost all F_q[T], i.e. by the fixed-q theorems.
- Uniformity: Φ_c is the same L-sentence for all q (Proved, S0); no degree or monicity is needed. Expressing "deg f <
  deg g" uniformly in q in L is not claimed.
- Interpretation (Proved, conditional): if F_q[T] interprets (N, +, ·), which Robinson 1951 is usually cited for (not
  accessed), the translated TPC holds in F_q[T] iff TPC holds, by definition of an interpretation. That route is
  circular and carries no function-field information. Ultrapowers Z* ≡ Z (Łoś, Ng Thm 2.2) are equally inert.

## Computed (script)
- 19 PASS, 1 FAIL, about 7 s.
- C1, illustrative only, since no theorem covers these q: for q ≥ 3 and q^n ≥ 2000, the counts of monic degree-n f with
  f, f+h irreducible (h = 1, 2) divided by S_q(1)q^n/n² lie in 0.56–1.69. For q = 2, h = 1 the count is 0.
- C2: the Bary-Soroker ratios at n = 2, 3, q = 17–31 lie in 0.84–1.04.
- C5: π₂(10⁷) = 58980 against 2C₂Li₂ = 58757.7 (ratio 1.0038).
- C6: Z with shift 1 has exactly 1 pair.
- **C3 FAIL (my expectation was wrong; informative).** I expected f, f+2, f+4 all irreducible to occur at
  (q, n) = (3,5), (5,4), (7,3), (7,4). The counts were 0, 0, 0, 14.
  - (3,5) is a genuine local obstruction, exactly like Z mod 3. In F₃ the shifts {0, 2, 4} = {0, 2, 1} cover F₃, so
    some T − a divides one of the three (Proved here).
  - [audit E4] (7,3) is NOT a small-sample effect: an exhaustive count (auditor, and independently the main session)
    finds no monic cubic over F₇ (nor F₅, F₃) with f, f+2, f+4 all root-free; it is a fixed low-degree obstruction
    (singular-series prediction about 6.7). (5,4) is plausibly small-sample (prediction about 2.9).
  - Original text, kept for the record: (5,4) and (7,3) are small-sample effects. An ad hoc run (not in the script) gave positive counts 12, 56, 20, 22,
    198, 26 at (5,5), (7,5), (5,6), (11,3), (11,4), (13,3). The singular-series predictions were 7.8, 77.2, 22.7, 24.9,
    115.6, 40.3 [audit L6: not reproducible; the standard formula gives 7.3, 71.4, 21.2, 24.8, 115.2, 40.2].
  - BS Thm 1.1 says nothing at fixed small q. No claim of the card used C3.

## What would change the verdict
- A fragment F ∋ Φ₂ that excludes τ₂, Φ₁ and Ψ₃ and still has a transfer theorem. It would have to encode Z's local
  data at every prime ℓ. No candidate is known (Open).
- A "global AKE" in which Z is a limit of rings with growing constant fields. S1(b) rules out the S-integer rings Z_S.

## [audit] Corrections from the fresh-context audit (notes/parity-attempts/2026-12-06-logic-transfer-audit.md)
Counts: 4 errors, 3 gaps, 5 overstatements, 7 slips, 5 style. Applied inline where marked [audit]; the rest here.
- E1 (S5, even q), E2 (pseudofinite definition), E3 (BS quantifiers), E4 (C3 at (7,3)): fixed inline. E4 re-checked by
  the main session with its own exhaustive count (0 for q = 3, 5, 7; 22 for q = 11).
- G1 (Π₁ heuristic): replaced by the correct requirement (inline). G2: S0's equivalence "Φ_c ⟺ infinitely many" holds in
  Z and each F_q[T] but FAILS in U_D, where T^q − T has infinitely many divisors (T − c, c in the infinite constant field);
  statements about Φ_c in U_D are made only through Łoś. G3 (script): only B2, C6 and D3 are genuine negative controls
  (A4 tests another code path; C4 controls nothing); D2 has no control and no even q; A1-A3 and B5 are near-tautological;
  C2's tolerance accepts [0.28, 1.72]. The script is illustrative and no classification rests on it.
- O1: S2's "whole positive content … tight" means: Π₁ is the largest class preserved under all substructures
  (Łoś–Tarski); more could transfer along this particular embedding. O2: classification narrowed (inline). O3: Φ₁ separates
  only for q ∈ Q_SS (S3(ii)); Ψ₃ separates for all q ≥ 3. O4: fixed inline. O5: the S3 sentence on "2-adic data" and the
  "Every bridge…" sentence are Heuristic, and the latter concerns first-order bridges only. The criterion sentence "leaves
  only fragments too weak to express infinitely many" is withdrawn (the leftover fragment {Φ₂} contradicts it).
- Slips: L1 BS quote word order; L2 in S5 use ℓ ≠ p (ℓ < p fails for p = 2); L3 SS19 Thm 6.3 is for monic a, so among
  constant shifts it covers only c = 1 (pp. 29-30, (6.10), also read by the auditor); L4 Nguyen also used in S6; L5 inline;
  L6 inline; L7 the source has log_q², not log².
- Style: Z_S should read Z[1/S]; use versioned arXiv URLs (1206.3930v3, 1601.03607v1, 1911.01096v3, 2309.02738v2); A5
  shows the reverse direction, not tightness; "share no such invariants" softened to "do not share these invariants";
  cite SS19 Thm 1.1 (not Remark 1.6) for the fixed-q regime.
- Re-run by the auditor: 19 PASS, 1 FAIL (C3), 7.9 s; output identical to the committed .out except timing. All five
  arXiv SHA-256 prefixes re-verified; Robinson 1951 (HTTP 403) and Ax (JSTOR paywall) failures reproduced.
- Main session: twin-irreducible counts (f, f+1) re-computed with an independent multiplicative-sieve program (not
  committed): exact agreement on all 12 prime-q, h = 1 rows of C1 and on the 10 prime-q BS-regime counts of C2 (q = 25, 27 not re-checked).
- Verdict after audit: located (narrowed as above). Nothing here bears on TPC, which remains open.
