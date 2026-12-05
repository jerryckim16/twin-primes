# Audit of route card P (divisor characterisations), 2026-12-05 (fresh-context adversarial referee)

Audited: `notes/parity-attempts/2026-12-05-divisor-characterisation.md` (the card, not edited) and
`code/parity/divisor_characterisation_check.py`. I re-ran the script (`/usr/bin/python3 -I ...`): **37 PASS, 0 FAIL,
about 4 s**, and its output matches the committed `.out` except for the timing lines. Independent check:
`code/parity/divisor_characterisation_audit_check.py` → `code/parity/divisor_characterisation_audit_check.out`
(standard library only, about 23 s, written from scratch). No source was opened in this audit. Where I disagree with the
card about the literature, I rely on the project's own Chen card (`2026-11-16-chen-consistency-test.md`, which quotes
Pintz and the constants of Wu and Lichtman), not on memory.

**Summary count: 4 errors, 4 gaps, 4 overstatements, 7 slips, 3 style.**
**Verdict on P4: correct.** The proof is sound once three local repairs are made (findings 12, 16, and the Markov
constant noted under 12). None of them touches the mechanism. I know of no standard reference for P4. It reads like
folklore in spirit (sign constraint plus interpolation plus density), but I cannot name a source, and none is invented here.

Twin primes stay OPEN. The card claims no progress toward them, with one exception: P5 states an unconditional twin
lower bound (finding 5). The "located" classification is honest. The no-go is proved for 𝒰_k and for the
bounded-coefficient normalised class. τ, σ_a for several a, and LP combinations outside 𝒰_k remain open, and the card says so.

## What I checked and found correct
- **P1.** Both proofs are right line by line, including the equality cases at n = p² and the correction √n − 1 for Δφ.
  A1–A8 pass. G(n) ≥ √n off twins holds also when n is prime and n+2 is composite.
- **P2.** Both tail bounds are correct.
- **P3 (i)–(iii).** The density c_D = ½∏_{3≤p≤D}(1 − 2/p), the Markov bound, 1 − φ/n ≤ σ_{−1} − 1, and the
  twin-point deviation p^{−min(a,1)} are all correct. The Lipschitz constant is valid but generous (finding 21).
- **P4 (a).** σ = n(1+u₁), φ = n(1−v₁), and so on. A monomial n^a σ^b φ^c σ'^d φ'^e equals
  n^{a+b+c}(n+2)^{d+e}(1+u₁)^b(1−v₁)^c(1+u₂)^d(1−v₂)^e. That gives degree ≤ 5k in t and ≤ k in each u, v. ✓.
  The identity M(n) = Q_y(z(n)) holds for **every** n, so evaluating at twins with t = p/y ∈ (0,1] is legitimate:
  this is extrapolation on the compact K, not interpolation. ✓
- **P4 (b).** Centres checked exactly (E3):
  - σ(2^j q)/(2^j q) = (2 − 2^{−j})(1 + 1/q) and 1 − φ/· = ½ + 1/(2q).
  - σ(2·3^i r)/(·) = (3/2)(3/2 − 3^{−i}/2)(1 + 1/r) and 1 − φ/· = 1 − (1 − 1/r)/3.

  The fibred argument is right: fix l, so v is fixed, and k+1 distinct u-values kill p(·, v_l); then k+1 distinct
  v_l kill p(u, ·). A Cartesian product of sets unisolvent for V₁, V₂, V₃ is unisolvent for V₁⊗V₂⊗V₃. ✓
  Openness (det ≠ 0 is continuous) together with compactness of K × {perturbations ≤ η} gives a uniform Λ. ✓
  Note: the left centres have u₁ up to 1.1, so they lie outside [0,1]⁴. This is harmless, because Λ is a sup over K
  only, and K must contain only the twin points.
- **P4 (c).** CRT pattern, p − 2 ≥ 3 classes at 5 ≤ p ≤ D, j ≥ 2 forcing n+2 ≡ 2 mod 4, δ_D ≫_k (log D)^{−2}, and
  u-deviation ≤ 3(σ(m)/m − 1) on both sides (constants 2.1 and 2.7). The Markov count is fine up to D versus D − 1,
  with slack because the cofactor ranges over m ≤ 2y/a with a ≥ 4. Since (log D)^{−2} ≫ 1/(Dη²), δ₁ > 0 exists. ✓
- **P4 (d).** The bound M(p) ≤ Λ Σ|M(n_i)| holds for every choice, and averaging over independent uniform choices
  gives (Λ/(δ₁y)) N_y. ✓
- **P4 (e).**
  - Twins inside the blocks: ≤ N_i/2 each.
  - Head: ≤ y_{I−1}·min_i(...) ≤ (Λ/δ₁) min N_i ≤ (Λ/(δ₁I)) Σ N_i ≤ ½ Σ N_i, using y_{I−1} ≤ y_i and I ≥ 2Λ/δ₁.
  - Total twin mass ≤ Σ N_i, and the non-twin mass is −Σ N_i. ✓
  - X₀ depends only on k, so it is uniform in the coefficients. ✓
- **P4′.** Primal: max Σ_n Σ λ_i f_i(n) s.t. Σ λ_i f_i ≤ T, λ free. Dual: min Σ μ_n T(n) s.t. μ ≥ 0 and
  Σ_n μ_n f_i(n) = Σ_n f_i(n), with equalities because λ is free. The primal is feasible and bounded with value 0
  (P4), so strong duality gives μ ≥ 0 with Σ μ T = 0, i.e. supported on non-twins. ✓ The directions are right, and
  "exactly" is right, for the sums over 3 ≤ n ≤ x (finding 16).
- **P5.** The identity is right:
  Σ_{(d,e)|h} (d,e)/(d²e²) = Σ_{g|h} g^{−3} · Σ_{(d',e')=1} 1/(d'²e'²) = σ_{−3}(h) ζ(2)²/ζ(4) = (5/2)σ_{−3}(h).
  Hence the main term is (5/6)σ_{−3}(h)x³, and 15/16 for h = 2. Independently (E1) the truncated double sums match
  (5/2)σ_{−3}(h) for h = 1..12 within the tail bound. E2 matches the constant for h = 1, 2, 3, 4, 6, 30 at
  x = 2·10⁵, with |err|/(x² log²x) ≤ 0.31.
- **P6 example.** 5 − τ(n) − τ(n+2) is a valid minorant with sum 5x − 2x log x + O(x). ✓

## Findings

**1. Error. P6, "Chen's method gives r = 2 with order y/log²y".**
- Problem: Chen gives p+2 = P₂ (at most two prime factors), not Ω(p+2) = 2 exactly. The project's own Chen card
  (`2026-11-16-chen-consistency-test.md`) records the comparison: the Chen-type lower bound 1.104 Π(x) (Wu) or
  1.2759 Π(x) (Li, preprint) is below the twin upper bound 3.29956 Π(x) (Lichtman). Hence "Chen does not give either
  half alone". That card also records Pintz: it is not known whether infinitely many p have Ω(p+2) odd.
- Fix: "Chen's theorem gives p+2 ∈ P₂ with ≫ y/log²y (standard, source not opened). It does not give Ω(p+2) = 2
  exactly, because its lower-bound constant is below the twin upper bound (see the Chen card)."

**2. Error. First unresolved implication: "B = 2·3^i r_s-type moduli" on the prime slice.**
- Problem: For p an odd prime, p+2 is odd, so 2·3^i r_s never divides p+2. As written, the hypothesis concerns an
  empty set. Audit E7 shows the count is 0.
- Fix: on the slice τ(n) = 2 use odd moduli B = 3^i r_s with i = 1..k+1. Their centres
  (σ(B)/B − 1, 1 − φ(B)/B) = ((3/2 − 3^{−i}/2)(1+1/r_s) − 1, 1 − (2/3)(1 − 1/r_s)) are still fibred: the second
  coordinate depends on s only. Also say that the whole grid of (k+1)² moduli is needed, not "B".

**3. Error. Same statement: "two distinct r₁, r₂ ≥ 1".**
- Problem: r_ν = 1 means (p+2)/B is prime. The count is then conjecturally ≍ c·y/log²y with a **fixed** c, so
  "≥ K·y/log²y for every K" is false even under Hardy–Littlewood. The statement only makes sense when r_ν ≥ 2, where
  the heuristic has the (log log y)^{r_ν−1} factor.
- Fix: require r₁ ≠ r₂, both ≥ 2.

**4. Error. P5, "moves the sum by ≥ Σ √p(p+3)".**
- Problem: making n+2 = p+2 composite while n = p stays prime changes σ(n)σ(n+2) by ≥ (p+1)√(p+2). That is
  **smaller** than √p(p+3) for every p ≥ 3 (E4). The bound √p(p+3) covers only the case where n becomes composite.
- Fix: "≥ Σ (p+1)√(p+2) ≥ Σ p^{3/2}". The order x^{5/2}/log²x (conditional, see 5) and the B2′ ratio change only
  slightly. The script's "swap" line in B2 should use the same quantity.

**5. Overstatement (the most important). P5 and the classification bullet: "twins contribute ≍ x³/log²x to
Σσ(n)σ(n+2), far above the O(x² log²x) error"; also "≍ x^{5/2}/log²x".**
- Problem: the lower half of ≍ is a quantitative twin prime theorem. Unconditionally only ≪ is known (upper-bound
  sieve). It is not even known that the twin part is unbounded. As written, the card asserts an open result as a fact.
- Fix: "twins contribute ≪ x³/log²x (Brun–Selberg upper bound; standard, source not opened). If Hardy–Littlewood
  holds, they contribute ≍ x³/log²x, which exceeds the error term. Therefore an 'error-term no-go' is unavailable for
  this class (Heuristic/conditional)." Keep the 12.6 factor at 10⁶ as Computed.

**6. Overstatement. P5, "So σ-correlations *do* see twins at their precision".**
- Problem: Σσσ is a single number, and the twin part is mixed with a non-twin part of size x³ that is not known to
  the needed accuracy. P4′ itself exhibits a twin-free weight that reproduces this correlation **exactly**. "See" is
  too strong.
- Fix: "The error term is smaller than the conjectured twin contribution, so a no-go must use something other than
  precision. P4/P4′ show that the sign constraint suffices."

**7. Overstatement. Classification bullet, "there is then an explicit kind of fake".**
- Problem: μ comes from LP duality (existence) and is not computed. The card admits this in P4′ and in the weak spots.
- Fix: "there is then a fake (existence by LP duality; not computed)".

**8. Overstatement / label. P6, "That is a parity-sensitive lower bound" and "the no-go itself stalls at a parity-type
input", stated flatly inside an Open section.**
- Problem: this is a parity-principle judgement, not a theorem.
- Fix: label it "Heuristic (parity principle)". Support it with the Pintz quote and the constants in the project's
  Chen card. For r₁, r₂ of opposite parity, one of the two counts is a Ω-parity-odd count of exactly the unknown kind.

**9. Gap. P3, the bullet "If M ≤ T is assumed only on [3, x] ... still o(x/log²x)".**
- Problem: the term L·π₂(x)·ε_{D(x)} is o(x/log²x) only if π₂(x) ≪ x/log²x (upper-bound sieve), or if
  ε_D = o(1/log x). The second option would need D ≥ (log x)^{1/a+}, which conflicts with the CRT error O(Q_D) ≤ x,
  roughly D ≤ log x, when a < 1. The upper bound π₂(x) ≪ x/log²x is not listed among the inputs; Brun is listed only
  as Σ1/p < ∞ "in a remark".
- Fix: add "Brun/Selberg upper bound π₂(x) ≪ x/log²x (standard, source not opened)" to the inputs, and cite it here
  and in P5.

**10. Gap. P6 implication, "(together with P4's argument on the slice τ(n) = 2, and its analogue for composite n)".**
- Problem: all twins lie in the prime slice. There M = P(n, n+1, n−1, σ(n+2), φ(n+2), 2, τ(n+2)) is a polynomial in
  (t, u₂, v₂, τ(n+2)), and M ≤ 0 at non-twin primes already bounds M(twin) by the prime-slice non-twin mass. The block
  summation goes through with N_i restricted to primes, because the non-twin composites contribute ≤ 0 anyway. So the
  "analogue for composite n" seems unnecessary. If it is necessary, the card does not say why, and the implication is
  then not a single statement.
- Fix: drop it, or state the composite-slice hypothesis explicitly as a second open input.

**11. Gap. P6, "products with normalised σ/φ-polynomials reduce to it by convergent convolution".**
- Problem: 𝒰_k ⊕ τ contains τ(n)·σ(n+2)^b·n^a with **unnormalised** σ. These reduce to τ(n)τ(n+2)·(σ(n+2)/(n+2))^b
  times polynomials in n. Their asymptotics need Ingham/Estermann with congruence conditions, uniformly in the
  modulus, with partial summation. This is plausible but is more than "convergent convolution". Also, "τ_k–τ_l" is
  imprecise for τ²: τ² is not τ_k.
- Fix: say exactly which sums are needed, and label them "expected, standard methods, not checked". Rephrase the
  higher-degree remark as "Σ τ(n)^a τ(n+2)^b for a, b ≥ 2 is a binary additive problem of τ₃τ₃ type and beyond,
  which is open".

**12. Gap (minor). P4(c), "Distinct clusters are disjoint".**
- Problem: this holds only if each q_l and r_s is ≤ D. Otherwise D-roughness of m does not exclude q_{l'} | m.
  It also needs the t-windows (and the u-windows) separated by more than 2η.
- Fix: add "q_l, r_s ≤ D and 2η < minimal node separation". Alternatively note that overlaps cost at most a factor
  equal to the number of clusters, which can be absorbed into Λ. (Markov constant, minor: write D − 1 for D, or note
  the slack from a ≥ 4.)

**13. Slip. P3/C1, "first violation is a non-twin near (2K)²".**
- Problem: 1 − K·G(n)/n > 0 with G ≈ √(n+2) at n+2 = q² needs n > K√n, i.e. n > K². The data agree: 167 for K = 10,
  1367 for 30, 10607 for 100, 97967 for 300, all just above K² (E5). The script prints "(2K)^2" as well.
- Fix: replace (2K)² with K² in both places.

**14. Slip. P3, "A non-twin with n, n+2 free of primes ≤ 97 has normalised vector within 0.0098 of 𝟏".**
- Problem: as a universal statement this is false. Among 97-rough non-twins ≤ 2·10⁵ the maximum deviation is 0.0188,
  at n = 11411 (E6).
- Fix: "The first such non-twin (n = 10607, prime, n+2 = 103²) has ...".

**15. Slip. P6, "Such clusters have size ≍ y(log log y)^c/log²y, which is the twin order, not y".**
- Problem: (log log y)^c/log² y is larger than the twin order by (log log y)^c. That factor is exactly what the
  implication later relies on. Also, "≍" here is a conjecture, not a fact.
- Fix: "conjecturally of size y(log log y)^c/log²y: the twin order up to (log log)^c, far below y".

**16. Slip. Classification bullet, P3, and P4′: Σ_{n≤x}.**
- Problem: P4 proves Σ_{3≤n≤x}. M(1) and M(2) are unconstrained, so Σ_{n≤x} M can be positive. In P4′ the dual
  equalities must be over 3 ≤ n ≤ x.
- Fix: write Σ_{3≤n≤x} throughout.

**17. Slip. Numerics, "D3: all 16 clusters for k = 1".**
- Problem: P4's clusters for k = 1 number (5k+1)(k+1)⁴ = 96. D3 checks only the 16 u-patterns without t-windows.
  D3 also uses r ∈ {11, 13}, while D1 uses r ∈ {13, 17}.
- Fix: say "16 u-patterns (no t-subdivision)", and use the same q, r sets in D1 and D3, or note the difference.

**18. Slip. P3/C1.**
- Problem: M_K = 1 − K·G(n)/n is not in P3's class. G(n)/n contains 1/n and (n+2)/n terms, so it is not a
  polynomial in w(n), w(n+2).
- Fix: call it "an illustration in the spirit of P3", or use 1 − K(σ_{−1}(n) + σ_{−1}(n+2) − 2), which is in the class.

**19. Slip. P3, "coefficients ≥ x^{α−o(1)}, i.e. it must resolve Δσ at scale √n".**
- Problem: for α = 1 the necessary size is x^{1−o(1)}. Resolution 1/x in u means Δσ at scale 1, not √n. Also, this
  size is necessary but not sufficient: 1 − K(u₁+u₂) with K ≈ √x is a valid minorant with negative sum.
- Fix: drop the "i.e." clause, or state the scales correctly and add "necessary, not sufficient".

**20. Style. Inputs, "None is needed for P1–P5".**
- Problem: P3 and P4 use Chebyshev (π(y) = o(y)) and Mertens (c_D, δ_D ≫ (log D)^{−2}). P3 and P5 use the twin
  upper bound (finding 9).
- Fix: "Of these, only Chebyshev, Mertens and the twin upper-bound sieve are used in P1–P5. The rest are used only in
  P6 and the remarks."

**21. Style. P3, L = 2r·C·k·2^k.**
- Problem: the Lipschitz constant C·k·2^{k−1} suffices in ‖·‖_∞, because the per-monomial bound already sums over
  coordinates. This is harmless.
- Fix: optional; state L = Ck2^{k−1}, or say that the constant is not optimised.

**22. Style. P4(b), "Lagrange functions satisfy sup_K Σ|ℓ_i| ≤ Λ".**
- Problem: it is worth saying explicitly that the nodes themselves need not lie in K (the left u-centres reach 1.1)
  and that K is used only for the twin points.
- Fix: one clause.

## Remarks
- **P4's scope** is stated correctly: per-variable degree ≤ k, arbitrary x-dependent coefficients, uniform X₀(k).
  The mechanism is a density argument and does not involve λ. The card's statement that the obstruction is "not
  parity" is fair for this class.
- **Labels.** Mostly correct. Fix the "≍" in finding 5 and add the Heuristic tag in finding 8. "Proved here,
  elementary, folklore" in P1 should read "possibly folklore, not searched", as in the label legend.
- **Card script.** Deterministic and reproducible. Its PASS lines check what they claim, with these caveats: the
  "(2K)^2" label (finding 13), the swap quantity (finding 4), and D3's cluster count (finding 17).
