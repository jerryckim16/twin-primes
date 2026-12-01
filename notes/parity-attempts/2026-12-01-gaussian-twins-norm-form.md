# Route card E: Gaussian twins and the norm-form Type II mechanism (2026-12-01, Session 71, helper agent)

Bounded attempt. The twin prime conjecture stays OPEN. Nothing here breaks parity for twins (rational or Gaussian).
Labels: Computed / Proved here / Literature / Claimed / Open / Heuristic, as in the project rules.

**Classification: located (no-go for a fixed shift).** For "Gaussian twins" (α and α+2 both Gaussian primes; note
that Holben–Jordan 1968 use "Gaussian twins" for the shift 1+i, to which everything below applies verbatim), the
norm-form Type II mechanism does not supply the needed bilinear input. Cauchy–Schwarz has two standard placements
(other routes are not examined; see audit A3). One placement gives back a Gaussian binary linear equation in primes,
a twin-type correlation. The other has fibres of bounded size, so it has nothing to cancel. The success criterion is
**not** met. A side result, variant V1 (p ≡ 3 mod 4 prime and (p+2)+mi a Gaussian prime), has a right-order lower
bound ≍ X. It follows from Lam–Schindler–Xiao (LSX) Thm 1.1 (Proved here relative to it and Siegel–Walfisz). But in
V1 the difference between the two primes is 2+mi, which varies with m. So V1 averages over the shift, is not a
fixed-shift twin, and its rational analogue is not parity-blocked. **First unresolved
implication** (Open): a bound o(·) for Σ_{Nδ1,Nδ2~N} v_{δ1} v̄_{δ2} Σ_{Nβ~M} Λ_K(βδ1+2) Λ_K(βδ2+2), with K = Q(i)
and arbitrary bounded v, in the ranges x^ε ≤ M ≤ x^{1/2}. A necessary special case (not an equivalent form) is the
parity-twisted one with v = λ_K. This is a correlation of Gaussian primes along two forms βδ1+2 and βδ2+2 that are K-linearly dependent
(δ2(βδ1+2) − δ1(βδ2+2) = 2(δ2−δ1)). That makes it the exact Z[i]-analogue of Σ_n Λ(an+2)Λ(bn+2), the rational
twin-type (B) input of card 2026-11-14.

## Audit (fresh context, 1 Dec 2026)
Adversarial referee, fresh context. Re-downloaded LSX, AW, M, HBL (v3), L and T into /tmp/claude-0/aud71-gt/.
SHA-256 values match the card for LSX, AW, M, L and T; HBL v1 was not re-fetched. Every Literature line below was
checked against the text. Ran the script at x = 10⁴, 10⁵, 10⁶, 4·10⁶; the counts for the old shifts are unchanged.
**Classification stands: located (no-go for a fixed shift),** with the dichotomy weakened to "the two standard
placements" (A3). The success criterion is **not** met, not even in a degenerate form (A4). Nothing here is
progress on twins, rational or Gaussian.

| # | Class | Location | Finding | Fix (applied) |
|---|---|---|---|---|
| A1 | ERROR | header, S4 V1 | The card says V1 has a "right-order lower bound", but S4 proves only ≫ X/log log X. The right order is X: the LSX main term with λ ≍ log has size ≍ X. The loss comes from the pointwise bound φ(n)/n ≫ 1/log log n. | S4 V1 now proves G₁(X) ≍ X (Proved here relative to LSX Thm 1.1 and Siegel–Walfisz) by averaging φ(p+2)/(p+2) over p. |
| A2 | SLIP | header, S4 V1 | p is a rational prime, so V1 is a pair of Gaussian primes only when p ≡ 3 mod 4. | Restrict λ to ℓ ≡ 1 mod 4. This is allowed in Thm 1.1, and the proof of A1 keeps it. |
| A3 | OVERSTATEMENT | header, S3 | "Cauchy–Schwarz can be placed in two ways" reads as exhaustive. Other routes are not addressed: the circle method on Σ Λ_K(α)Λ_K(α+2) (binary, so minor arcs are uncontrolled), Hecke-character or Fourier expansion of 1_{P_K}(γ+2), dispersion with extra averaging, and putting the norm detector on α+2 instead (which is symmetric). | Changed to "the two standard placements". The NO-GO is stated for these placements only; the other routes are listed as not examined. |
| A4 | OVERSTATEMENT | header | "The success criterion is met only in a degenerate form" is too generous. V1 is not a Gaussian twin variant whose rational analogue is parity-blocked. Its natural rational analogue (p, p+2+m with m free) is trivial. | Reworded: success not met; V1 is a shift-averaged side result. |
| A5 | SLIP | header (first unresolved implication) | "Equivalently it is the parity-twisted form with v = λ_K" is wrong: arbitrary bounded v is strictly stronger. | Changed to "a necessary special case is v = λ_K". |
| A6 | OVERSTATEMENT | S4 T1 | "Equivalent, up to these constants, to twin primes" and "transports the twin weight exactly" are too strong. The two-sided bound uses the windows T(√X/2) and T(√X) and carries an additive O(X(log X)^{-B}). It gives equivalence only at log-power precision. | Restated with that precision. |
| A7 | GAP | S1, Sources | Missed literature. (i) Holben–Jordan, Fibonacci Quart. 6(5) (1968): "Gaussian twin primes" are defined there as differing by (1+i)·unit, with Conjecture A asking for infinitely many. That is shift 1+i, not 2. (ii) Shanks, "A note on Gaussian twin primes", Math. Comp. 14 (1960) 201–203: title only, the AMS page was blocked, content not verified. (iii) Kai arXiv:2306.16983, Green–Tao–Ziegler over number fields: needs pairwise independent linear parts, so it excludes (α, α+2) exactly as GTZ excludes (n, n+2). (iv) Banerjee–Rahaman arXiv:2406.16311: a Chen-type Goldbach result over Z[i] via a weighted sieve and Bombieri–Vinogradov over Z[i] (unrefereed, not opened). | Added to S1 and Sources as **secondary / not opened**. Terminology note added. Script now includes ω = 1+i. |
| A8 | GAP | Computation | The negative control is weak. ω = 1 tests only the trivial 2-adic obstruction (prediction 0, count 4). The singular series was not tested against S := 1. | Script adds ω = 1+i (S(1+i) = S(2) exactly; count ratio 0.992 at 4·10⁶) and a naive ratio with S := 1 (≈ 1.67–2.23, i.e. ≈ S, not 1). |
| A9 | SLIP | S3 (LSX bullets) | The "Q-independent forms after squaring, complexity 0" remark describes placement (b) applied to LSX. LSX does not argue that way: they use placement (a). λ is pulled outside, and the saving comes from μχ on the large fibre {vw − αuz = ℓ} (p. 21, (5.11)–(5.13)). | Marked as an aside, not LSX's argument. |
| A10 | STYLE | Sources [M] | Maynard is the sole author ("They say"). The quoted sentence is verbatim on p. 2. | Fixed. |
| A11 | STYLE | Sources [AW] | Side remark: AW Lemma 10.5 is stated for arbitrary a, q ∈ N. Read literally it fails for q = 4, a ∈ {0, 2}, where μ(n)μ(n+2) = 0. An admissibility hypothesis is presumably intended. This does not affect the card. | Noted. |

Verified unchanged:
- LSX Thm 1.1 as quoted. Its main-term sum runs over (ℓ, m) with gcd(ℓ, γm) = 1, gcd(F, P_F) = 1 and F ≡ a (q); for x²+y² that is the card's Σ'.
- LSX §5 uses |λ| ≤ 1 "for reasons of exposition" (p. 18), and the general case follows by changing A.
- AW Thm A: hypotheses (pairwise linearly independent homogeneous parts), δ_ij ≠ 0 (p. 23), M_1i ≠ 0 (p. 26), and Lemma 10.5 via [Tao16, Cor. 5] (pp. 40–41).
- Other quotes: the HBL "parity barrier" sentence (p. 2), T Thm 1.2, and Vatwani as quoted in L.
- Singular series: (1−2/p)/(1−1/p)² = 1−(p−1)^{-2}; the local factor 2 at (1+i); 8/7 from the inert 3 (ν: 2→1); 4/3 from (1+2i) | 2+4i.
- E1–E4 and the count of 4 for ω = 1.
- Search status: no fixed-shift Gaussian-twin theorem was found, so "Open" stands.

## Question
1. What does the literature prove about Gaussian twins and nearby variants?
2. Does the norm-form bilinear structure (FI98, HB01, HB–Li, LSX, Maynard, GS) supply the Type II input for
   Gaussian twins, or is that input again a twin-type correlation?
3. Which feature lets these papers break parity, and is any of it available for n, n+2?

Not repeated from earlier cards:
- Session 34 (2026-11-19, GS) noted in one line (its item 2) that two outer norm detectors have no known product
  form.
- This card adds the following: the exact Cauchy–Schwarz location; the role of the coordinate weight in LSX (read
  in the source); the Achenjang–Woo independence hypothesis; variant V1; the transfer T1; and the computation.

## Criteria (fixed before work)
- **SUCCESS:** a proved or literature-established lower bound of the right order for a Gaussian-twin variant whose
  rational analogue is parity-blocked, with the mechanism identified.
- **NO-GO:** the required Type II input is itself a Gaussian-twin-type correlation, i.e. the norm-form trick does not
  apply to a shift.

## Sources read (PDFs in /tmp/claude-0/s71-par/dl/, not committed; pdftotext; nothing executed)
- [LSX] P. C.-H. Lam, D. Schindler, S. Y. Xiao, *On prime values of binary quadratic forms with a thin variable*,
  arXiv:1809.10755v1, SHA-256 f02ae4a3…dfd3f9 (JLMS 102 (2020) 749–772 per Xiao's reference list; not checked).
  - Read: pp. 1–4 (Thm 1.1, Cor 1.2, identity (2.2)) and §5 pp. 18–22 ((5.1)–(5.13)).
  - Thm 1.1 (p. 2) gives Σ λ(ℓ)Λ(F(ℓ,m)) = H_{F,q} Σ' λ(ℓ) + O(X(log X)^{-B}) for any |λ(ℓ)| ≤ C log^A ℓ.
  - In §5 (p. 21) λ is taken out by Cauchy–Schwarz using only |λ(ℓ)| ≤ 1. The saving comes from the coefficient
    α = μχ on one Gaussian factor, summed over the fibre {vw − αuz = ℓ} of a single integer-valued bilinear form.
- [HBL] D. R. Heath-Brown, X. Li, *Prime values of a²+p⁴*, arXiv:1504.00531v1, SHA-256 98a78870…9e9ad2.
  Read pp. 1–2: Thm 1 (asymptotic for primes a²+p⁴), and the quoted sentence "The bilinear sums estimate is the
  ingredient which allows us to overcome the parity barrier" (p. 2).
- [X] S. Y. Xiao, *Prime values of f(a,b²) and f(a,p²)*, arXiv:2111.04136v1, SHA-256 1a9b2970…9f9892. Read pp. 1–2.
- [M] J. Maynard, *Primes represented by incomplete norm forms*, arXiv:1507.05080v2, SHA-256 bb906971…6d689f.
  Read pp. 1–2. He says (p. 2): "A key feature in the proofs are the fact these polynomials are closely related to norm
  forms".
- [AW] N. Achenjang, K. Woo, *Prime values of linear forms and a quadratic form*, arXiv:2611.16062v1 (11 Nov 2026),
  SHA-256 d3cada38…f57704. **Claimed** (recent preprint). Read pp. 1–5, 23, 26, 40–41.
  - Thm A (p. 3): L_1,…,L_k and N_{K/Q}(T1(x)+T2(y)α) are simultaneously prime, with an asymptotic, provided the
    homogeneous parts of the L_i are pairwise linearly independent.
  - That hypothesis is used as δ_ij ≠ 0 (p. 23) and M_1i ≠ 0 (p. 26).
  - It excludes (x, x+2) by construction.
  - Lemma 10.5 (p. 40) needs μ(n)μ(n+2) = −1 infinitely often in residue classes and takes it from Tao16
    (log-Elliott). That is a sign pattern, not twins. (Audit A11: as literally stated for all a, q it fails for
    q = 4, a ∈ {0, 2}; irrelevant here.)
- [T] T. Tao, *The Gaussian primes contain arbitrarily shaped constellations*, arXiv:math/0501314v4, SHA-256
  4da1d263…afbff. Read pp. 1–2: Thm 1.2, constellations a + r v_j with the scale r free.
- [L] P. C.-H. Lam, *A generalization of Bombieri–Vinogradov…*, arXiv:1812.08823v1, SHA-256 a6a91066…fb773d6f9. Read p. 1, which quotes Vatwani's
  theorem: infinitely many primes a²+b² and a²+(b+h)² with 0 < |h| ≤ 246. (Vatwani's paper itself was not opened, so
  this is **secondary**.)
- [LS] Lam, slides *Simultaneous prime values of two binary forms*,
  https://maine-quebec.mat.ulaval.ca/CNTA_XV_website/docs/lam.pdf, SHA-256 e492adb8…a41de.
  - The slides pose "Question 2: F, G two irreducible binary forms … both prime?" as open.
  - They frame twins as "x and x+2y prime" (a second variable).
  - Fouvry–Iwaniec 1997 is quoted there and in LSX p. 1. It is not opened here: **secondary**.
- [GS] Green–Sawhney arXiv:2410.04189v3: only as read in card 2026-11-19 (p. 2 remark "x and y−1 prime").
- Added by audit (A7), **secondary / not opened** unless stated:
  - Holben–Jordan, *The twin prime problem and Goldbach's conjecture in the Gaussian integers*, Fibonacci Quart. 6(5)
    (1968). This is the established use of "Gaussian twin primes": difference (1+i)·unit. Conjecture A: there are
    infinitely many. (Seen via search snippets only.)
  - D. Shanks, *A note on Gaussian twin primes*, Math. Comp. 14 (1960) 201–203. Title only; the AMS page was blocked
    and the content was not verified.
  - W. Kai, *Linear patterns of prime elements in number fields*, arXiv:2306.16983 (abstract only). GTZ over number
    fields for degree-1 polynomials with pairwise linearly independent linear parts. It excludes (α, α+2).
  - Banerjee–Rahaman, arXiv:2406.16311 (abstract only). Even Gaussian integers are p + P₂ (a Chen-type Goldbach
    result over Z[i]). No twin-type (α, α+2 ∈ P₂) analogue was found.
- Seen but not used:
  - Carella arXiv:1809.02821v3 [math.GM]. Its §11 "Twin primes in the Gaussian ring" concerns n±i, i.e. Landau's
    n²+1, and the claim is unrefereed and not relied on.
  - Friedlander–Iwaniec arXiv:1811.05507 and Giannitsi et al. arXiv:2309.14249: only the title pages were
    downloaded; not read.
- Searches (WebSearch, 6 queries) found no unconditional result on two binary quadratic forms simultaneously prime,
  and no Gaussian-twin asymptotic or constant. Absence is "not found", not "does not exist".

## Steps
**S1. What is known (Literature).**
- One norm detector plus coordinate conditions:
  - FI98: a²+b⁴.
  - HBL: a²+p⁴, two prime conditions.
  - FoI97 / LSX: F(ℓ,m) and ℓ prime.
  - GS: p²+nq², three prime conditions.
  - AW (Claimed): k independent linear forms plus one norm.
  - M: incomplete norm forms, with exactly one norm detector.
- Shift-averaged Gaussian patterns: T (free scale r), and Vatwani as quoted in L (bounded |h| ≤ 246,
  Maynard–Tao type, parity-consistent).
- Fixed-shift Gaussian twins α, α+2 (and the Holben–Jordan shift 1+i): no result found; **Open** (Holben–Jordan
  1968 Conjecture A; not found in the search). Kai's number-field GTZ excludes this pattern (infinite complexity).
- Two quadratic detectors at once: posed as open in LS.

**S2. Elementary structure of the Gaussian twin problem (Proved here; folklore; all checked by script).**
- (E1) On Re α = −1, α+2 = −ᾱ. So α is prime ⇔ α+2 is prime, and the Gaussian twins on that line are exactly the
  b with b²+1 prime (Landau's problem).
- (E2) There is no twin pair on the real axis. Real Gaussian primes are ±q with q ≡ 3 mod 4; a > 0 forces
  a+2 ≡ 1 mod 4; a+2 < 0 forces |a| ≡ 1 mod 4; and a = −1 is a unit.
- (E3) On Re α = 0, twins ⇔ |b| is a prime ≡ 3 mod 4 and b²+4 is prime.
- These lines carry O(√x) of the ≍ x/log²x pairs, so the 2-D problem contains Landau's problem as a negligible
  slice: no implication either way.
- (E4) The shift 2 = −i(1+i)² is a square of the ramified prime. Every odd shift ω (ω ≢ 0 mod 1+i) has a local
  obstruction at (1+i), so there are finitely many pairs; this is the negative control.
- Gaussian twins have density in a 2-D lattice, so the problem is **not sparse**. It is the exact Z[i]-analogue of
  the dense rational twin problem, and FI-style sparsity plays no role.

**S3. Where Cauchy–Schwarz goes (Proved here, elementary; folklore in substance).**
- Harman/FI over Z[i] detecting α prime in A = {α : α+2 ∈ P_K} needs Type II sums
  B = Σ_{Nβ~M} Σ_{Nδ~N} u_β v_δ 1_{P_K}(βδ+2).
- In LSX/FI the coefficient attached to the product is g(L(βδ)), with L a Z-valued linear functional (Re).
  - Fixing ℓ = L(βδ) leaves a fibre that is a line of ≍ MN/√X points, where μ cancels (LSX (5.11)).
  - After squaring, the two values Re(βδ1), Re(βδ2) are Q-independent linear forms in β (determinant
    ±Im(δ̄1δ2) ≠ 0 off a thin set). So g needs no structure (complexity 0).
  - (Audit A9: this independence remark describes placement (b) applied to LSX. It is an aside. LSX itself uses
    placement (a): λ is pulled outside, and μχ cancels on the large fibre, pp. 21–22, (5.11)–(5.13).)
- For Gaussian twins the coefficient depends on the full product γ = βδ ∈ Z[i]. There are two standard placements.
  This list is not exhaustive (audit A3). Not examined here: the circle method on Σ Λ_K(α)Λ_K(α+2), which is
  binary, so its minor arcs are uncontrolled; Hecke/Fourier expansion of 1_{P_K}(γ+2); and dispersion with extra
  averaging. Heuristically, the main-term contribution of each of these again contains the twin correlation.
  - (a) Keep the weight outside (LSX style). The fibre {βδ = γ} is a divisor set of size ≤ τ_K(γ), and
    D = Σ_γ |Σ_{δ|γ} v_δ|² has no fibre to cancel on. It gives only the trivial bound ≍ MN up to log powers
    (Heuristic: we did not prove a lower bound for D).
  - (b) Keep the weight inside. Cauchy–Schwarz over β gives
    Σ_{δ1,δ2} v v̄ Σ_β Λ_K(βδ1+2)Λ_K(βδ2+2), the first unresolved implication stated above.
    - The two forms are K-proportional in their homogeneous parts: the analogue of AW's excluded case and of
      rational (x, x+2).
    - With u = v = λ_K the sum B becomes a Gaussian "λ_K on shifted Gaussian primes" correlation.
- NO-GO criterion met for the two standard placements.

**S4. Coordinate weights are carried, never produced (Proved here relative to LSX Thm 1.1 as stated; LSX's proof not
re-checked).**
- **T1.** Take λ(ℓ) = Λ(ℓ)Λ(ℓ+2) (≤ log², allowed) and F = x²+y², q = 1. Write T(Y) = Σ_{ℓ≤Y} Λ(ℓ)Λ(ℓ+2).
  - For ℓ > C_F, the m-count in the main term (conditions (ℓ,m) = 1 and (ℓ²+m², P_F) = 1) is
    c(ℓ mod P_F)·2√(X−ℓ²) + O(P_F + √X/ℓ), with c ≥ ∏_{p|P_F} p^{-1} > 0 (take m ≡ 0 mod P_F; (m, ℓ) = 1 then costs O(√X/ℓ)).
  - So G(X) := Σ Λ(ℓ)Λ(ℓ+2)Λ(ℓ²+m²) satisfies
    c₁√X·T(√X/2) − O(X(log X)^{-B}) ≤ G(X) ≤ c₂√X·T(√X) + O(X(log X)^{-B}).
  - Hence, at log-power precision, twin primes in the real coordinate of Gaussian primes are equivalent to twin
    primes. For any C < B − 1, T(Y) ≫ Y(log Y)^{-C} for all large Y implies G(X) ≫ X(log X)^{-C}, and the converse
    holds with the window √X/2 vs √X. (Audit A6: not "up to constants", because of the additive error.) The
    norm-form machinery transports the twin weight and contributes nothing to it, just as LSX
    §5 discards λ via |λ| ≤ 1. This sharpens card 2026-11-19 item 4: GS could not carry the weight at their
    precision; LSX can.
- **V1.** Take λ(ℓ) = Λ(ℓ−2)·1_{ℓ≡1 (4)}, which is bounded by log and so allowed.
  - This counts p ≡ 3 mod 4 prime, hence a Gaussian prime, with (p+2)+mi a Gaussian prime.
  - It gives G₁(X) ≍ X unconditionally (Proved here relative to LSX Thm 1.1 and Siegel–Walfisz; audit A1 replaced
    the earlier ≫ X/log log X, which is not the right order).
  - Proof.
    - Let Q = 4P_F. Restrict p to a class b mod Q with b ≡ 3 (4) and (b(b+2), P_F) = 1, and take p ≤ √X/2.
      Restrict m to m ≡ 0 (P_F) and (m, p+2) = 1.
    - The m-count is ≥ √3·√X·P_F^{-1}·φ(p+2)/(p+2) − O(2^{ω(p+2)}). The error terms total O(X^{1/2+ε}).
    - Write φ(n)/n = Σ_{d|n, d≤D} μ(d)/d + O(τ(n)/D) with D = (log X)^3. Divisors d sharing a prime with P_F do not
      occur, because (b+2, P_F) = 1. Siegel–Walfisz mod dQ then gives
      Σ_{p≤Y, p≡b (Q)} log p·φ(p+2)/(p+2) = (c'/φ(Q))·Y + O(Y/log Y),
      with c' = Π_{p∤Q}(1 − 1/(p(p−1))) > 0. The tail is ≤ log Y·Σ_{n≤Y+2} τ(n)/D ≪ Y/log Y.
    - Hence G₁(X) ≫ X. The upper bound G₁ ≪ X is trivial. ∎
  - The asymptotic needs the full main term of LSX (all m classes mod P_F), which was not worked out here. AW Thm A
    with L₁ = x and T1(x) = x+2 gives it directly (Claimed).
  - For fixed m₀ ≠ 0, the 1-D analogue (p and (p+2)²+m₀² both prime) is Open and parity-blocked (Heuristic,
    standard sieve heuristics).
  - Within V1 the slice m = 0 is the twin pairs with p+2 ≡ 3 mod 4. It is not counted, since Λ(F) needs a prime
    norm, and it is negligible anyway.
  - V1 succeeds because the difference 2+mi averages over m: the shift-average mechanism of card 2026-11-17 in
    disguise. LS frames twins the same way ("x and x+2y").

**S5. Answer to (3).**
- What breaks parity in FI/HB/HBL/LSX/GS/AW/M is exactly one prime detector placed on a norm form (Type II from
  N(βδ) = N(β)N(δ)).
- Every other condition sits on Q-linear functionals of a variable of dimension ≥ 2. These are handled by the
  following, never by a second bilinear structure:
  - level of distribution (FI, HBL);
  - discarding the weight via |λ| ≤ 1 (LSX);
  - Gowers norms with pairwise-independent linear forms (GS, AW).
- Sparsity is a separate difficulty (FI's harmonic analysis on squares), not the parity-breaking feature.
- For n, n+2 there is no second degree of freedom. The available placements are:
  - two norm detectors: S3(b), a twin-type correlation;
  - a coordinate pair (x, x+2) with dependent homogeneous parts: excluded by AW's hypothesis, infinite complexity;
  - a twin weight on one coordinate: T1, carried and not produced.

## Computation (Computed counts; Heuristic prediction)
- Script: code/parity/gaussian_twins_check.py (`/usr/bin/python3 -I`, 37 s after the audit additions). Output in
  code/parity/gaussian_twins_check.out.
- Prediction (Heuristic, derived here):
  - pred(ω) = S(ω)(4/π)² Σ_{Nα≤x} 1/(log Nα · log N(α+ω)), with S(ω) = Π_P (1−ν_P/NP)/(1−1/NP)².
  - For ω = 2: S = 2·Π_{p≡1(4)}(1−(p−1)^{-2})²·Π_{q≡3(4)}(1−(q²−1)^{-2}) ≈ 1.676591 (primes ≤ 10⁶).
  - The exact ratios S(6)/S(2) = 8/7 and S(2+4i)/S(2) = 4/3 are reproduced.
- Counts of ordered pairs with N(α) ≤ x, against prediction:

| x | ω=2 | ratio | ω=6 | ratio | ω=2+4i | ratio | ω=1 (control) |
|---|---|---|---|---|---|---|---|
| 10⁴ | 1364 | 0.998 | 1507 | 0.967 | 1737 | 0.954 | 4 |
| 10⁵ | 7922 | 0.983 | 9181 | 0.997 | 10667 | 0.993 | 4 |
| 10⁶ | 52984 | 0.994 | 60731 | 0.997 | 70752 | 0.995 | 4 |
| 4·10⁶ | 173312 | 1.004 | 196549 | 0.996 | 230017 | 0.999 | 4 |

- At x = 4·10⁶ the ratio count(6)/count(2) is 1.134 (prediction 1.143) and count(2+4i)/count(2) is 1.327
  (prediction 1.333).
- count(2i) = count(2) exactly, by rotation.
- Audit additions (A8):
  - ω = 1+i, the Holben–Jordan shift, has S(1+i) = S(2) exactly. Counts: 1336, 8096, 52918, 171926, with ratios to
    prediction 0.977, 1.005, 0.992, 0.996. count(1+i)/count(2) = 0.992 at 4·10⁶.
  - With S := 1 the naive ratios are ≈ 1.67 (ω = 2), 1.91 (ω = 6) and 2.23 (ω = 2+4i), i.e. ≈ S. So the singular
    series is needed, and the agreement in the table is not automatic.
- ω = 1 (a weak control: it tests only the trivial 2-adic obstruction) gives the 4 pairs (1±i, 2±i) and (−2±i, −1±i), in each of which one member is an associate of 1+i. The
  count is constant in x, as E4 predicts.
- (E1) holds for all |b| ≤ √x: 418 line twins = 418 values b²+1 prime at x = 4·10⁶. (E2) gives 0 pairs. (E3) gives
  62 = 62.
- The lines Re α ∈ {−1, 0} carry 0.28% of the pairs at x = 4·10⁶.
- This is a consistency check of the heuristic constant only and bears on nothing proved above.

## Distance to twin primes
None closed: every Gaussian variant with a proof either averages the difference over a second variable (V1, T,
Vatwani) or carries a rational twin weight without producing it (T1). The fixed-shift Gaussian twin problem needs
the same Type II correlation that rational twins need.

## Not checked
- LSX's and AW's proofs, beyond the pages listed.
- FoI97, Vatwani and Heath-Brown x³+2y³ in the primary source.
- A Z[i] statement of the parity barrier (Selberg's example with λ_K) in print: not searched. Here it is
  Heuristic/standard.
- Whether a Gaussian Chen theorem (α prime, α+2 ∈ P₂) is in print: the audit's quick search found only the Goldbach
  version (Banerjee–Rahaman, not opened). The twin version is expected from BV over Z[i].
- The V1 asymptotic from LSX (≍ X is now proved, A1).
- Shanks 1960 and Holben–Jordan 1968 in the primary source.
- A lower bound for D in S3(a).
- Audited once (fresh context, 1 Dec 2026; block at top).
