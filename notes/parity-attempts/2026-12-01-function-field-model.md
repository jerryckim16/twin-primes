# Route card D: where parity is breakable over F_q[t], and which ingredient has an analogue over Z (2026-12-01, Session 70, helper agent)


> **Audit (fresh context, 1 Dec 2026).** All six PDFs re-downloaded into an empty dir; all SHA-256s match the table.
> Every page-cited quote was re-read and is verbatim (CCG p. 3 "no known analogue", abstract, Ex. 3.2, Thm 4.8 p. 15;
> SS19 pp. 2-6, Lemma 3.2 pp. 15-16, q > 685090p² = Thm 1.1 p. 2; SS20 p. 3; CR (1.3), (1.5), (2.1); GWX Thms 1.2,
> 1.6, AI statement p. 6, (7.2)-(7.7), Props 7.2-7.3, pp. 38-39 quotes; TT Thm 1.5(i) p. 3). Pellet's sign convention
> (disc = (−1)^{n(n−1)/2} Res(f, f') for monic f, CCG (3.3)) and the line claim (r + s^p)' = r' are correct.
> Corrections (applied in place below):
> - ERROR (Step 7a, (D-Z), map row (ii), Classification): "any Z-analogue needs conductor ≫ length²" does not follow.
>   The GRH/Siegel–Walfisz argument only excludes E ≲ S^{1/2}/m; the window S^{1/2} ≲ E < S² is unaddressed, and
>   (D-Z)'s lower limit S² is a modelling choice. The GRH remark therefore says nothing about (D-Z) as stated.
> - SLIP (script Check 2): CR (1.3) with r = 2 is 4nq^{n−1/2} + 6n²q^{n−1}; the script used 12n². Fixed and rerun
>   (still 16 PASS); the bound/q^n now ranges 6.5-183 (was 9.9-345). The conclusion (vacuous at these q) is unchanged.
> - SLIP (Step 6): 11/12 + 6 log_q 10 < 23/24 needs only q > 10^{144}; it is one of the conditions, not "what forces"
>   q > 10^{200}. SLIP (header): the GRH refutation is Step 7a, not "Step 6".
> - OVERSTATEMENT: "λ = character occurs only on initial segments" → "is only known to"; the 163 example is the
>   classical Rabinowitsch/Heegner fact, not a Siegel zero; Heath-Brown gives twins only conditionally and in a range;
>   GWX p. 38 is about their family (7.13), not "exactly" the C(q,n) sum.
> - GAP: Check 5 searches only Jacobi symbols of odd E ≤ 1499 (no even conductors); GRH uniformity in the modulus left
>   implicit. STYLE: "n (the number of prime factors)"; the char-2 control in Check 1 is trivially satisfied by any
>   non-constant μ and does not test CCG Thm 2.4.
> Verdict: the classification **located** stands (each ingredient's dependence on F_q[t]-only structure is as stated
> in the sources). The first unresolved implication is a fair statement. Nothing here bears on twins over Z; the twin
> prime conjecture is open.

**Classification: located (no-go in the stated sense; literature read in the source plus elementary steps, possibly
folklore).** Every known parity-breaking ingredient over F_q[t] has two parts. The first is Pellet's formula
(μ = ± a quadratic character of the discriminant), which over Z has no known analogue (CCG p. 3, quoted below). The
second is one of three ways to make the discriminant a bounded-complexity function on a large family:
- a large parameter q with Weil/Lang–Weil bounds;
- the additive Frobenius s ↦ s^p, through (r + s^p)' = r';
- a geometric moduli space of polynomials, on which √Disc is a local system with computable cohomology.

None of the three exists over Z. The one structural analogue we can name is "λ coincides with a real character". Over
Z it is only known to occur on initial segments, through complete multiplicativity (the pattern a Siegel zero would
force on a long range; the conductor-163 example below is the classical Rabinowitsch/Heegner fact and involves no
Siegel zero). On generic lines it is refuted under GRH only for conductor E ≲ S^{1/2} (Step 7a).

**First unresolved implication over Z:** a bounded-complexity character (or trace-function) representation of λ on a
family of sets that covers the bilinear range T_D of Λ(n+2) (2026-11-15-ss-step-over-Z.md). Twin primes over Z are
untouched. The twin prime conjecture is open.

What is new against the earlier cards (2026-11-15-ss-step-over-Z.md, 2026-11-21-large-q-pellet.md):
- the fixed-q, q = p route of Gou–Wang–Xu §7 (read for the first time here);
- Conrad–Conrad–Gross: the same char-p mechanism produces parity *bias*;
- the three-way map below;
- exact checks of the line structure, the CCG example and the integer initial-segment phenomenon.

## Question and criteria (from the task)
- **Question:** which precise ingredient makes parity breakable over F_q[t] in each known result, and does it have any
  analogue over Z?
- **Success:** a map "ingredient → where used → exact property of F_q[t] → Z-analogue and why it fails". At least one
  statement must be checked by exact computation, and the map must name a candidate Z-analogue that is not obviously
  equivalent to the twin prime conjecture.
- **No-go:** every ingredient needs a structure with no Z-analogue. Then classify as "located" and give the first
  missing implication.

## Sources read
PDFs were downloaded into new empty directories under /tmp/claude-0/ff/ and read with pdftotext. Nothing from a
download was run. Page numbers are those of the PDF as printed.

| Key | Source | Version, SHA-256 | Read |
|---|---|---|---|
| SS19 | Sawin–Shusterman, "On the Chowla and twin primes conjectures over F_q[T]", https://arxiv.org/pdf/1808.04001 | v2; 5b762a0888363d2d1140bb9831a6d940586208f690b4dda3fa6e712337e0a687 (= notes/sources-sawin-shusterman.md) | pp. 3-6 (intro, Remark 1.5 p. 5), Lemma 3.2 + proof pp. 15-16; rest via the project transcription |
| SS20 | Sawin–Shusterman, "Möbius cancellation on polynomial sequences and the quadratic Bateman-Horn conjecture over function fields", https://arxiv.org/pdf/2008.09905 | v1; f15487f072e92b8c7fa6f35fba1fc30e17add3cdda984e1f5ac74b9ce455a716 | pp. 1-7 (Conj. 1.1, Thm 1.2, §1.2-1.3) |
| CR | Carmon–Rudnick, "The autocorrelation of the Möbius function and Chowla's conjecture for the rational function field", https://arxiv.org/pdf/1205.1599 | v3; 8148dcfa41774a4de2ac331a64db297f0a52ddad5ffbf86c4429fe50be8d4b86 | pp. 1-2: Thm 1.1, (1.5), (2.1) |
| CCG | B. Conrad, K. Conrad, R. Gross, "Prime specialization in genus 0" (Trans. AMS; not on arXiv by API title/author search), https://kconrad.math.uconn.edu/articles/genuszero.pdf | author PDF (HTTP 200, 850916 bytes); 1c0078b6a902e6bab94a84ff852131f348e4e58429efd3a20db8051aa76078ed | pp. 1-7, 15-16: abstract, intro, Thm 2.3, (2.5), resultant property (5), Examples 3.1-3.3, Thm 4.8 + proof |
| GWX | Gou–Wang–Xu, "Landau's problems through ratios of L-functions", https://arxiv.org/pdf/2611.18825 | v1; 7734aac89774b4372a32964b10788a40ca3ded5231dd9c0e040417b12b29a79d | pp. 3-6 (Thms 1.2, 1.6, §1.5 sketch, AI statement); §7 pp. 33-39 (7.1)-(7.20), Props 7.1-7.3 |
| TT | Tao–Teräväinen, "The Hardy–Littlewood–Chowla conjecture in the presence of a Siegel zero", https://arxiv.org/pdf/2109.06291 | v2; d0b968cef35d40a1ab7a9dad9838e6c41046ed20209fcba91e5cec2125308956 | pp. 2-3: Def. 1.4, Thm 1.5 (quoting Heath-Brown 1983) |

- Also downloaded but only the abstract was read: Sawin–Shusterman, arXiv:2512.24080v1, "Short sums of trace functions
  over function fields" (SHA-256 ddc369f2b535bc51616acfa491a070e49024575d08b79c1f31c5b63f85fe13c1). Its abstract says
  "for large enough (but fixed) prime powers q".
- **Not opened:**
  - Heath-Brown, "Prime twins and Siegel zeros" (1983), cited via TT only, as in notes/sources-needed.md.
  - K. Conrad, "Irreducible values of polynomials: a non-analogy" ([Con05] in SS19, the Pellet reference).
  - Bary-Soroker 1206.3930 and Rudnick 1501.01769: they were read in Session 41 and not re-read here.
- **Status of GWX:** this is v1 of a recent preprint, AI-assisted by its own statement (p. 6) and not refereed. Its
  theorems are **[Cl]**. Below we record only what the text says; we have not verified its proof.

## Steps

**1. Pellet [Lit + C].**
- CR (1.5), p. 2: "µ(F) = (−1)^{deg F} χ_2(disc(F))" for q odd.
- CCG Thm 2.3, p. 3 states it for any finite κ-algebra A: µ(A) = (−1)^{dim A} χ(disc A). CCG prove it by the sign of
  Frobenius as a permutation.
- CCG p. 3, verbatim: "(This has no known analogue for the Möbius function on Z.)"
- [C] Checked for **every** monic f of degree ≤ 6 over F_3 (1092 f) and F_5 (19530 f), and of degree ≤ 4 over F_7
  (2800 f), with 0 failures. Here μ is computed by distinct-degree factorisation, independently of discriminants.
- Negative controls, all detected:
  - dropping (−1)^n gives 183, 2605 and 301 failures;
  - using Res(f, f') for disc f gives 510 failures over F_3 and 336 over F_7 (where χ(−1) = −1), and 0 over F_5
    (where χ(−1) = +1);
  - in char 2, where the quadratic character of F_2^× is trivial, 127 of 256 squarefree f of degree ≤ 8 violate the
    formula.

**2. Pellet alone does not break parity at fixed q [P, elementary; folklore in substance].**
- By Pellet, C(q, n) := Σ_{f∈M_n} μ(f)μ(f+1) = Σ_{a∈F_q^n} χ(D(a)D(a + e_0)). Here D is the discriminant, a polynomial of
  degree 2n − 2 in the n coefficients (CR (2.1), p. 2: "an n-dimensional character sum").
- For n fixed and q → ∞, Weil's bound on a one-variable slice suffices (CR §2; card 2026-11-21).
- For q fixed and n → ∞, any Deligne-type bound needs Betti numbers of size o(q^{n/2}), and the naive ones grow with
  the degree. GWX p. 38 make the same point for their own family (7.13): "Applying an affine Betti bound directly to the discriminants in (7.13)
  would not work, because the degrees of the discriminants grow with n_i."
- So Pellet must be combined with one of the three mechanisms below.
- [C] At small q nothing is predicted. CR's bound (1.3) with r = 2 exceeds q^n at every computed (q, n): from 6.5 q^n
  at q = 7, n = 2 to 183 q^n at q = 3, n = 9 (corrected by the audit; the script had 6rn² for 3rn²).
- The actual |C(q,n)|/q^n is small:
  - 0.0017 at (3, 9);
  - 0.0233 at (7, 5);
  - 0.0858 at (5, 6), the largest of the listed values with q^n > 500.
- For q^n ≥ 27, the twin-irreducible counts divided by the conjectural S_q(1)q^n/n^2 range over 0.68-1.56, plus 0 at
  (3,4). No theorem covers these q, so this is illustrative only.

**3. Mechanism (i): large q [Lit; Session 41 card].**
- CR Thm 1.1 (p. 2): |C| ≤ 2rnq^{n−1/2} + 3rn²q^{n−1} for q odd.
- The proof is Pellet plus Weil on the slices {f + t}. Bary-Soroker adds the Galois group S_n × S_n plus Lang–Weil
  (not re-read).
- Needed property of F_q[t]: a second growing parameter q. In it each slice is a curve over F_q whose character sum
  has Weil square-root cancellation, while the degree n (which bounds the number of prime factors) stays bounded.

**4. Mechanism (ii): additive Frobenius, the derivative trick [Lit + P + C].**
- SS19 p. 3, verbatim: "our result relies on special properties of the Möbius function (in positive characteristic).
  Specifically, we observe that for any fixed polynomial r, the function µ(r + s^p) essentially equals χ_{D_r}(s + c_r)
  where χ_{D_r} is a quadratic Dirichlet character and c_r is a shift, both depending only on r".
- SS19 p. 6: "Restricting the Möbius function to any line in this lattice gives a Dirichlet character whose modulus
  varies with the line."
- Formal version: Lemma 3.2, p. 15. Its proof (p. 16) is Pellet (3.7), then Res(a + gM, a' + g'M + gM'), then
  quadratic reciprocity.
- SS19 p. 3 call this "very closely related" to CCG Thm 4.8.
- [P] (the elementary core, possibly folklore; contained in SS19 Lemma 3.2 and in CCG Thm 4.8's proof).
  - Statement: for s monic of fixed degree m with pm > deg r, μ(r + s^p) depends only on s mod r'.
  - Proof: f = r + s^p is monic of degree N = pm, and f' = r'. So
    disc f = ±Res_{N,N−1}(f, r') = ±lead(r')^N ∏_{r'(β)=0} f(β).
    Each f(β) = r(β) + s(β)^p depends only on s mod r'. Then apply Pellet.
- [C] 18 lines (p = 3: deg r' ∈ {1, 3, 4}, m ≤ 6; p = 5: deg r' ≤ 3, m ≤ 4), 754 residue classes: 0 non-constant.
  Negative control (r + s² over F_3 and F_5, r + s over F_3): 838 of 936 classes are non-constant.
- Where it is used: Thm 4.5 (μ in APs at level ~1, k-point Chowla). It feeds Cor 6.1 and the long range of Thm 6.3
  (twins).
- The cost of the trick: the lines have length about conductor^{1/p}. So SS need short character sums below the
  Pólya–Vinogradov range (Thm 2.1 / Cor 2.7, by vanishing cycles + Deligne), with q > p²k²e² etc. In their words
  (Remark 1.5, p. 5): "The relation between Mobius and multiplicative characters is less powerful the larger p is ...
  we need q to be sufficiently large with respect to p." The twins theorem needs q > 685090 p².
- Over Z, the corresponding short-sum input would be Burgess below exponent 1/4. SS19 p. 4: "the exponent 1/4 has not
  yet been improved (even conditionally)."

**5. The same mechanism gives parity *bias* (CCG) [Lit + C].**
- CCG abstract and pp. 1-2: for f ∈ κ[u][T^p] the Bateman–Horn analogue "is not generally true". The obstruction is "a
  new global obstruction which can be measured by an appropriate average of the nonzero Möbius values µ(f(g))".
- CCG Thm 4.8 (p. 15), for odd p: μ(f(g)) is periodic in g, modulo some M ≠ 0, once deg g is large and deg g mod 4 and
  χ(lead g) are fixed. The proof uses "the u-derivative of f(g(u)) is (∂_u f)(g(u))" (p. 15).
- SS20 p. 3 says inseparable F are "a family of polynomials that does not have a counterpart over Z".
- [C] CCG Example 3.2 (p. 6) checks out over F_3: f = T^12 + (u+1)T^6 + u^4 gives
  μ(f(g)) = χ(g(0))² χ(g(1)² + 1) for all 78 g of degree 1-3, with 0 failures (deg f(g) ≤ 36).
  The mean nonzero μ is exactly −1/3 for deg g = 2 and 3 (4 : 8 and 12 : 24).
  Control: the separable T² + u gives means 0, −0.085 and 0 at deg g = 3, 4, 5.
- Reading [P, interpretive]: mechanism (ii) does not cancel anything by itself. It makes μ *structured*.
  - If the resulting character is non-trivial on the family (SS), Chowla follows from character-sum bounds.
  - If it is trivial or periodic in the sampling variable (CCG), parity is *biased*, and the naive prime-value
    asymptotic fails.
  - Either way, parity is "broken" in the sense that μ on the family is no longer sign-blind.

**6. Mechanism (iii): the geometry of the discriminant complement at fixed q, including q = p [Lit, claims Cl].**
- GWX Thm 1.6 (p. 4), Cl: for a fixed odd prime power q > 10^200, Σ_{F∈M_n} Λ(F)Λ(F+h) = q^n S_q(h) + O_q(q^{23n/24}),
  uniformly in 0 ≠ h with deg h < n. The leading-order asymptotics are "only new for q = p, p^2" (p. 4).
- Route (§1.5 p. 5, §7):
  - The SS split, with Sawin's level 5/6 for Λ in squarefree progressions handling the short divisors, (7.2) p. 34.
  - The long divisors are parametrised as affine families C = u + QV and Z = σ(Bu−D)/Q + σBV, with V = V_0 + w and
    deg w < L, where L ≥ n/3 − O(1) ((7.6)-(7.7), p. 35).
  - On such families, "By Pellet's identity the sum in (7.19) is (−1)^r times the trace sum of L on U(F_q)" (p. 39).
    Here L is the quadratic local system √(∏ Disc f_i) on the squarefree locus U.
  - Prop 7.2 (p. 37): H^j(U, L) = 0 for j < ⌊L/2⌋ − 5. The proof deforms f_i' to an independent g_i = f_i' + a_i v
    ("certain derivatives are decoupled from certain polynomials", p. 5). It then uses H_c^*(G_m, χ_2) = 0 on the fibres
    and the Das–Howe sieve to transfer back.
  - Prop 7.3 (p. 38) gives Betti numbers ≤ 10^{L+2r+e+1} (Wan–Zhang), then Deligne. The condition
    11/12 + 6 log_q 10 < 23/24 (p. 39) is one of the conditions forcing q large (it alone needs q > 10^{144};
    (7.3) also needs q ≥ (352e)^4). Thm 1.6 assumes q > 10^{200}.
- No condition relating q to p is needed. The large fixed q absorbs exponential Betti numbers.
- What it needs from F_q[t]: a moduli space (the affine space of coefficients) on which μ is the trace of a rank-one
  ℓ-adic sheaf, with vanishing cohomology in a linear range and with Deligne's weights.
- Contrast inside the same paper: over Z the authors' prime-pair theorem (Thm 1.2, p. 3) assumes RH plus a Ratios
  Conjecture hypothesis RC_Z(ω_Z). That is their own spectral substitute, and it is conditional
  (card 2026-11-30-ratios-route.md).

**7. The candidate Z-analogue: "λ coincides with a real character on a structured set" [P, C, H, O].**
- All three F_q[t] mechanisms produce the same output: on a large family, μ equals a quadratic character of a
  polynomial in the family's parameters.
- The degree-1 version over Z reads: λ(a + ms) = ε χ(s + c) on s ≤ S, for a real character χ of conductor E.
- (a) [P relative to GRH for λ in progressions; standard input, not re-opened; possibly folklore] Generic lines with
  small conductor are impossible.
  - The function s ↦ χ(s + c) is periodic, so Σ_{s≤S} λ(a+ms)χ(s+c) is a combination of sums of λ over n ≤ a + mS in
    classes mod mE.
  - Under GRH each class sum is ≪ (a + mS)^{1/2+ε}. So the correlation is o(S) once a ≤ mS and mE ≤ S^{1/2−2ε}.
  - Unconditionally the same holds for a ≤ mS and mE ≤ (log S)^A, by Siegel–Walfisz.
  - So under GRH any Z-analogue needs E > S^{1/2−o(1)} (for bounded m). The window S^{1/2} ≲ E < S² is NOT excluded
    by this argument (corrected by the audit: the earlier text said "conductor ≫ length²", which does not follow).
    SS have conductor ≈ length^p, p ≥ 3; the lower limit S² in (D-Z) below is a modelling choice, not forced by (a).
  - (Standard but unstated: the GRH bound is uniform in the modulus mE up to x^ε, and non-coprime classes reduce to
    coprime ones by complete multiplicativity of λ.)
- (b) [P, folklore] Initial segments are different. Take E an odd prime > N. Then λ(n) = (n/E) for all n ≤ N iff every
  prime ≤ N is a non-residue mod E, by complete multiplicativity of both sides.
  - [C] The search over all odd E ≤ 1499, all shifts c and ε = ±1 finds exactly one exact match for λ(n), 2 ≤ n ≤ 33:
    E = 163, c = 1, ε = 1.
    (The search covers only Jacobi symbols (·/E) with E odd ≤ 1499, not real characters of even conductor.)
  - [C] λ(n) = (n/163) for all n ≤ 40. The first failure is n = 41. By reciprocity (p/163) = χ_{−163}(p), so this is
    the classical fact that all primes < 41 are inert in Q(√−163) (h(−163) = 1; n² + n + 41 prime for 0 ≤ n ≤ 39),
    re-checked by the audit.
  - For the shifted lines λ(2+3s), λ(1000003+7s), λ(999999+2s), the best agreement is 28-29 of 32. Seeded random
    signs give 27-28 of 32. So these lines show no character structure.
- (c) [Lit] The initial-segment structure is what a Siegel zero would force on a long range (heuristic analogy; the
  E = 163 example is not a Siegel zero). TT Thm 1.5(i) (p. 3) quotes Heath-Brown [11,
  Thm 1]: given a Siegel zero of quality η, E_{n≤x} Λ(n+h_1)Λ(n+h_2) = S + O(1/log log η) for q_χ^{250} ≤ x ≤ q_χ^{300}.
  That world is "λ pretends to be χ". It is the only setting over Z in which a "μ = character" input is known to give
  twin asymptotics, conditionally on Siegel zeros and only for x in that range. It is conjectured not to exist (card 2026-11-16-siegel-world-typeI.md).
- [O/H] **Named candidate (D-Z), "line-Pellet hypothesis":** there are families of APs (or polynomial images)
  {a + ms : s ≤ S} covering the range of T_D, and real characters χ of conductor E ∈ [S², S^A], such that
  Σ_{s≤S} λ(a+ms)χ(s+c) ≫ S on a positive proportion of the family.
  - It is not visibly equivalent to twins: it is a structural statement about λ alone.
  - (a) excludes, under GRH, only E ≲ S^{1/2}/m, i.e. nothing in (D-Z)'s range; the window S^{1/2} ≲ E < S² is also
    not excluded by (a).
  - [H] Counting heuristic: about S^{2A} pairs (E, c) against 2^S sign patterns. So (D-Z) is expected to be false for
    generic lines. The only structured exceptions known to us are the initial-segment ones of (b).
  - Even if true, it would only give cancellation on those lines. Reaching Λ(n+2) would also need the analogues of
    SS19 Thm 4.5 and Cor 6.1 (card 2026-11-15).

## Ingredient map

| Ingredient | Where used | Property of F_q[t] it needs | Z-analogue; why it fails / what it would require |
|---|---|---|---|
| (P) Pellet μ = (−1)^n χ(disc) | CR (2.1); SS19 Lemma 3.2 (3.7); SS20 §1.3; GWX (7.19); CCG (2.5) | F_q[t]/(f) is an étale algebra over a finite field. Frobenius acts on the roots and its sign is χ(disc). q odd (char 2: CCG Thm 2.4 lifts to Witt vectors) | None known (CCG p. 3). Z/nZ has no Frobenius acting on "roots", and an integer has no coefficients: the base-p digits carry (Session 41 exploration, digit_pellet: null). Closest is λ ≈ χ (Step 7), which over Z holds only on initial segments via a small-prime condition, i.e. a Siegel-zero-type world |
| (i) q → ∞, n fixed | CR Thm 1.1; Bary-Soroker | A second parameter q with Weil/Lang–Weil bounds on each slice; all primes have norm ≥ X^{1/n} | Z has no q. The integer shadow is rough numbers in intervals of length X^{1/n} (card 2026-11-21); its parity law already contains Cesàro two-point Chowla, and in the X^{1/3}-rough regime it determines the twin count |
| (ii) (r+s^p)' = r' (additive Frobenius) | SS19 Lemma 3.2 → Thm 4.5 → Cor 6.1 → Thm 6.3; SS20; CCG Thm 4.8 (bias) | s ↦ s^p is additive; F_q[t] is a rank-p lattice over F_q[t^p]; derivatives kill p-th powers | No additive p-th power map on Z, and no derivation. A line analogue needs, under GRH, conductor > length^{1/2−o(1)} (Step 7a; (D-Z) takes ≥ length² by choice) and then sub-Burgess short sums ("not improved even conditionally", SS19 p. 4) |
| (iii) cohomology of √Disc on the squarefree locus | GWX Props 7.2-7.3 (Cl) | Affine space of coefficients as a variety; ℓ-adic local system; Deligne weights; vanishing in a linear range of degrees; q > 10^200 beats Betti growth 10^{O(n)} | No moduli space of integers. The spectral substitute over Z (GWX Thm 1.2) needs RH + a Ratios Conjecture, i.e. it is conditional (card 2026-11-30-ratios-route) |
| (iv) short character sums beyond Pólya–Vinogradov/Burgess | SS19 Thm 2.1/Cor 2.7; SS20 §3; SS 2512.24080 (abstract only) | Vanishing cycles + Deligne; q large to absorb binomial Betti numbers | Burgess exponent 1/4, open even under GRH (SS19 p. 4). This is needed after (ii); it does not break parity by itself |

## Classification
**Located.** The no-go criterion holds: (P) and each of (i)-(iii) needs a structure with no known Z-analogue:
- a Frobenius on the roots (for P);
- a second parameter q (for i);
- an additive p-th power (for ii);
- a variety of "integers" carrying a local system (for iii).

The success criterion is met only in its weak parts: the map, the exact checks, and a named candidate (D-Z) that is
not visibly equivalent to twins. Under GRH the line-character correlation is refuted only for conductor E ≲ S^{1/2}, below (D-Z)'s range.
In (D-Z)'s range E ≥ S² it is open and heuristically false for generic lines.

**First unresolved implication:** a representation of λ, on a family of sets covering T_D (the d > D part of
Λ(n+2) = −Σ_{d|n+2} μ(d) log d), as a bounded-complexity character or trace function. Over F_q[t] this is supplied by
(P) + (ii) (SS19) or by (P) + (iii) (GWX, Cl). Over Z the only known instance is the conjectural Siegel-zero world
(Heath-Brown via TT).

## Distance to twins over Z
Unchanged. Nothing here gives any unconditional statement about Λ(n)Λ(n+2) or λ(n)λ(n+2) over Z. The candidate (D-Z)
is believed false for generic lines. Even if true it would cover only one of the two inputs (SS19 Thm 4.5 analogue)
that SS19's bookkeeping needs.

## Possible folklore / where the literature already says it
- "Pellet has no Z-analogue": CCG p. 3, verbatim. Inseparable F "does not have a counterpart over Z": SS20 p. 3.
- "Char-p special property of μ": SS19 p. 3; its link to CCG Thm 4.8: SS19 p. 3.
- "Short sums beyond Burgess have no Z-analogue": SS19 p. 4.
- "Large-q Chowla via Pellet + Weil": CR. Function-field progress as the exception to "only k+ℓ ≤ 1 known":
  TT p. 2 ("see [26] for some recent progress in the function field case", [26] = SS19).
- λ = Legendre symbol on initial segments, and Siegel zeros as "λ pretends to be χ": classical. Here it is only
  recorded through TT; Heath-Brown 1983 was not opened.
- The three-way split (i)/(ii)/(iii) is our organisation. We did not search whether a survey states it; it is likely
  implicit in the papers above (SS19 Remark 1.6, p. 5, per the project transcription, already contrasts the large-q limit with their fixed-q
  method).

## Computed
code/parity/function_field_check.py (/usr/bin/python3 -I, standard library, about 11 s); output in
code/parity/function_field_check.out. **16 PASS, 0 FAIL** (rerun after the audit's CR-bound fix).
- Check 1 (Pellet, exact, all monic f): 3 positive checks and 7 controls.
- Check 2 (C(q,n) and twin counts): q = 3, n ≤ 9; q = 5, n ≤ 6; q = 7, n ≤ 5.
- Check 3 (line structure, 18 lines, 754 classes) and its control.
- Check 4 (CCG Example 3.2, 78 g).
- Check 5: the integer lines, the 163 witness and λ(n) = (n/163) for n ≤ 40.

All are exact enumerations, except that Check 5's line agreements are illustrative.

## Not checked / not read
- SS19 Thm 4.5's constants, beyond the project transcription.
- Bary-Soroker and Rudnick: not re-read.
- GWX §7: the proofs were not verified (Cl).
- CCG §5 (char 2) and §6 (Conjecture 6.2).
- [Con05] and Heath-Brown 1983: not opened.
- 2512.24080: abstract only.
