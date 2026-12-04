# Route card L: the Mauduit–Rivat carry-propagation mechanism and shift 2 (2026-12-04, helper agent)

Bounded attempt (about 40 minutes). The twin prime conjecture stays OPEN. Nothing here breaks parity or proves
anything about Σ Λ(n)Λ(n+2), Σ λ(n)λ(n+2) or Σ Λ(n)λ(n+2). Labels: Literature (opened; page given) / Literature
(secondhand; source not opened) / Proved here (elementary, possibly folklore) / Computed / Heuristic / Open.

**Classification: located (no-go met; folklore in substance).** Mauduit–Rivat (MR) need two hypotheses on f: a carry
property and a Fourier property. The carry property forces every shift correlation f(n+k)f̄(n) to be approximable by
2^r-periodic functions, with error O_k(2^{−r}) (Prop. B1, written out for k = 2 [audit]). λ(n)λ(n+2) is at L¹-distance ≥ 1 from every periodic function
of modulus Q with |c| ≤ 1, in logarithmic density (Prop. B2, from Tao's Thm 1.2 [audit]). So λ, and λ(·+2), fail the carry
property, and this is a theorem, not a gap (Cor. B3: two proofs for λ, only Proof 1 for λ(·+2) [audit]). For Thue–Morse t the shift is harmless for exactly that
reason. t(n+2)t(n) is limit-periodic, so Σ Λ(n)t(n+2) reduces to MR twisted by residue classes (Prop. C).
Σ_p t(p)t(p+2) ~ −π(x)/3 (Prop. D), and Σ t(n)t(n+2) = −x/3 + O(log x) (Prop. A). So the MR inputs cannot imply
two-point cancellation. **First unresolved implication:** the Type II estimate (5) of [MR10, Lemme 1] for
g(n) = λ(n+2). [audit] This is an analogue of the bilinear (B) input of card 2026-11-14 (same parity obstruction,
different sum: arbitrary b_n against λ(mn+2), versus γ(n)μ(mn) against Λ(mn+2)); no implication either way is shown.

## Criteria (fixed before reading)
- Success: a property P that MR's digital functions satisfy, that is provable for g = λ(·+2) or Λ(·+2), and that can
  replace the carry property in MR's Type II argument. It must yield Σ Λ(n)λ(n+2) = o(x), or the same for a
  nontrivial model sum.
- No-go: the carry property provably fails for λ, and the step it serves (MR10 §6.2: truncating
  g(m(n+r))ḡ(mn) after van der Corput) needs a λ two-point or Type II estimate that is itself open.
- Cheapest decisive check: does λ have the carry property of [MR15, Def. 1]? (Answer: no; Cor. B3.)

## Sources
- [MR10] Mauduit–Rivat, Ann. of Math. 171 (2010) 1591–1646. Opened (full text,
  https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p04-p.pdf).
  - Thm 1 (p. 1596): Σ_{n≤x} Λ(n)e(α s_q(n)) = O(x^{1−σ_q(α)}) for (q−1)α ∉ Z. There is no β-twist in the statement.
  - §3 (p. 1597): after Cauchy–Schwarz and van der Corput, the differences f(m(n+r)) − f(mn) appear. Quote: "les
    chiffres de m(n+r) et ceux de mn coïncident assez rapidement au delà de la taille de mr, une différence n'étant
    possible que par la propagation d'une retenue". Then f is replaced by a q^λ-periodic truncation, and the discrete
    Fourier transform (L¹ and weighted L² bounds) finishes the argument.
  - Lemme 1 (p. 1598) is the Vaughan reduction to Type II (5) and Type I (6) bounds for an arbitrary g.
  - Lemme 5 (p. 1607) bounds the exceptional (m, n) by counting runs of q−1 digits, using τ(a) ≪ a^ε.
- [MMR14] Martin–Mauduit–Rivat, Acta Arith. 165 (2014) 11–45. Opened (CC-BY PDF, impan.pl product 83070).
  - Thm 1 (p. 16): for f(n) = Σ_k α_k |n|_k in F₀, uniformly in β ∈ R,
    Σ_{n≤x} Λ(n)e(f(n)+βn) ≪ (log x)^4 x^{1−c_q‖(q−1)θ‖²}, where θ = α₁ − α₀.
  - Remarque 1 (p. 15 [audit]): for q = 2, F = F₀. Thue–Morse is α₀ = 0, α₁ = 1/2, θ = 1/2.
- [MR15] Mauduit–Rivat, JEMS 17 (2015) 2595–2642. Opened
  (https://content.ems.press/assets/public/full-texts/serials/jems/17/10/12389/online/10.4171-jems-566.pdf).
  - Def. 1 (p. 2597), the carry property: uniformly in (λ, κ, ρ) with ρ < λ,
    #{0 ≤ ℓ < q^λ : ∃ k₁, k₂ < q^κ with f(ℓq^κ+k₁+k₂)f̄(ℓq^κ+k₁) ≠ f_{κ+ρ}(ℓq^κ+k₁+k₂)f̄_{κ+ρ}(ℓq^κ+k₁)}
    = O(q^{λ−ρ}). Here f_μ is the q^μ-periodic function that agrees with f on [0, q^μ).
  - Def. 2 (p. 2597), the Fourier property F_{γ,c}: |q^{−λ} Σ_{u<q^λ} f(uq^κ)e(−ut)| ≤ q^{−γ(λ)} for κ ≤ cλ and all t.
  - Thm 1 (p. 2598): carry plus F_{γ,c} (c ≥ 10) give Σ Λ(n)f(n)e(ϑn) ≪ (log x)^{c₂}x q^{−γ(…)/20}, uniformly in ϑ.
    It is nontrivial under (9), liminf γ(λ)/log λ > 20c₂(q)/log q, and c₂(2) = 4.
  - p. 2598 states that e(α s_q(n)) has both properties ([MR15]'s ref. [23, Lemmas 16 and 9], which is
    Mauduit–Rivat, "La somme des chiffres des carrés", Acta Math. 203 (2009) 107–148, not [MR10]; secondhand) [audit]. It also says the correlation
    measure of Rudin–Shapiro is Lebesgue (secondhand there, citing Queffélec).
- [Tao] Tao, arXiv:1509.05422v4 (Forum Math. Pi). Opened (PDF).
  - Thm 1.3 (p. 5) and Cor. 1.5 (pp. 5–6): for a₁, a₂ ∈ N and b₁, b₂ ∈ Z with a₁b₂ − a₂b₁ ≠ 0, and g₁ non-pretentious
    (1.8), Σ_{x/ω<n≤x} g₁(a₁n+b₁)g₂(a₂n+b₂)/n = o(log ω). The λ case is Thm 1.2 (p. 2), for 1 ≤ ω(x) ≤ x,
    ω → ∞; p. 6 notes that λ satisfies (1.8) by Vinogradov–Korobov, so Cor. 1.5 implies Thm 1.2 [audit].
  - p. 5: the method relies "in an essential fashion on multiplicativity at small primes" and does "not appear to have
    any bearing as yet on twin prime-type sums".
- [audit] Prior art for Prop. A: [MR10] p. 1594 (Thm A) records Mahler (1927): the Thue–Morse correlations
  (1/N)Σ t(n)t(n+k) converge, nonzero for infinitely many k; Keane identified them with the Fourier coefficients
  of the Riesz product (secondhand). So the constant −1/3 is classical; only the exact finite formula is checked here.
- Not opened: Davenport (1937), Σ_{n≤y} λ(n)e(nt) ≪_A y(log y)^{−A} uniformly in t (Literature, secondhand); the
  Bombieri–Vinogradov theorem for λ (secondhand); Queffélec's book (secondhand, via [MR15]).

Notation: t(n) = (−1)^{s₂(n)}. c(n) is the number of carries when 2 is added to n in base 2, i.e. the number of
trailing 1s of ⌊n/2⌋. Then s₂(n+2) = s₂(n) + 1 − c(n), so **t(n+2)t(n) = −(−1)^{c(n)}** =: w(n). c(n) = j exactly when
n mod 2^{j+2} ∈ {2^{j+1}−2, 2^{j+1}−1}. Hence w(n) depends only on n mod 2^{c(n)+2}.

## (a) Thue–Morse: cancellation against primes without two-point cancellation
**Prop. A (Proved here).** Let A(N) = Σ_{0≤n<N} t(n)t(n+1) and B(x) = Σ_{0≤n<x} t(n)t(n+2). Then
B(2^K) = −(2^K − 4(−1)^K)/3 for K ≥ 1, and |B(x) + x/3| ≤ (4/3)log₂x + 2 for x ≥ 2. So the shift-2 constant is −1/3.
- Proof. t(2m) = t(m) and t(2m+1) = −t(m) give t(2m)t(2m+2) = t(2m+1)t(2m+3) = t(m)t(m+1). Hence B(2N) = 2A(N) and
  B(2N+1) = 2A(N) + t(N)t(N+1).
- Similarly t(2m)t(2m+1) = −1 and t(2m+1)t(2m+2) = −t(m)t(m+1). Hence A(2N) = −N − A(N) and A(2N+1) = A(2N) − 1.
- Put E(N) = A(N) + N/3. Then E(2N) = −E(N), E(2N+1) = −E(N) − 2/3 and E(0) = 0, so |E(N)| ≤ (2/3)(⌊log₂N⌋+1).
- With a_k = A(2^k): a₀ = −1 and a_{k+1} = −2^k − a_k, so a_k = −(2^k + 2(−1)^k)/3. Then B(2^{k+1}) = 2a_k.
- The general bound: with N = ⌊x/2⌋, B(x) + x/3 = 2E(N) + δ, where δ = 0 for x even and
  δ = t(N)t(N+1) + 1/3 ∈ {4/3, −2/3} for x odd. Since ⌊log₂N⌋ + 1 ≤ log₂x, |B(x) + x/3| ≤ (4/3)log₂x + 4/3. ∎ [audit]
- Computed A1–A4: brute force to 2^24 and the exact recursion to 2^60. A5 (wrong constant −1/4) and A6 (flipped sign)
  FAIL as intended.

**Cor. A′ (Proved here; uses Literature).** Let 𝒦 be the class of f: N → U that have
(i) Σ Λ(n)f(n)e(βn) = o(x) uniformly in β,
(ii) the MR Type I/II bounds (5), (6) for g = f,
(iii) the carry property, and
(iv) the Fourier property.
Then t ∈ 𝒦 ([MMR14] Thm 1; [MR10] Prop. 1 (p. 1604) and §8; [MR15] p. 2597), but Σ t(n)t(n+2) ~ −x/3. So no
combination of (i)–(iv) implies Σ f(n)f(n+2) = o(x). The converse fails too: Rudin–Shapiro is in 𝒦 ([MR15] §10 for (i), (iii), (iv); for (ii), MR15 §§6–8 bound
its Type I/II sums in MR15's own form, not literally as [MR10] (5), (6) [audit]) and
Σ_{n<2^23} rs(n)rs(n+2) = 0 (Computed E1). So (i)–(iv) are silent about global shift-2 cancellation. Something else,
such as multiplicativity, has to carry it.
- For λ, Σ_{n≤x} λ(n)λ(n+2) = o(x) is Open (two-point Chowla). Its log-averaged form is [Tao] Thm 1.2 [audit] (Literature),
  proved by entropy decrement and multiplicativity at small primes (p. 4). None of (i)–(iv) is used.
- Computed C1 (record only): Σ_{n≤10⁷} λ(n)λ(n+2) = 1246.

## (b) The carry property fails for λ, λ(·+2) and 1_P(·+2)
**Prop. B1 (Proved here).** Let |f| ≤ 1 have the carry property with constant C, and fix r ≥ 3. Then for every
N = 2^m with m > r:
#{n < N : f(n+2)f̄(n) ≠ c_r(n mod 2^r)} ≤ 4C·N·2^{−r}, where c_r(a) := f_r(a+2)f̄_r(a).
- Proof. Take q = 2, κ = 2, ρ = r − 2 and λ = m − 2 in Def. 1, and write n = 4ℓ + k₁. If n is bad, then ℓ is bad with
  k₂ = 2. There are at most C·2^{λ−ρ} = C·N·2^{−r} bad ℓ [audit], and each covers at most 4 values of n.
- [audit] Def. 1 in [MR15] is for f: N → U, so f(0) must be defined; for λ set λ(0) := 1 (any unimodular value;
  one point changes nothing). For shift k take κ = ⌈log₂(k+1)⌉; the bound becomes 2^κ·C·N·2^{−r} = O_k(C·N·2^{−r}).
- f_r is 2^r-periodic, so c_r is a function of n mod 2^r. ∎
- For t one can take C = 1. If no carry leaves bit κ+ρ−1 then the high parts agree, and a carry can leave it only if
  ℓ ≡ −1 mod 2^ρ. Computed D8 checks this exhaustively for λ = 20, ρ ≤ 10.
- Exact defect for t (Proved here, from the law of c): only the classes a ≡ −1, −2 mod 2^r are undetermined, and in
  each the minority sign has density 1/3. So D_r(t) → 2/(3·2^r). Computed D1–D2 matches the exact finite-N formula.

**Prop. B2 (Proved here, given [Tao] Thm 1.2 [audit]).** Let w_λ(n) = λ(n)λ(n+2), let Q ≥ 1, and let c be Q-periodic with
|c| ≤ 1. Then liminf_X (1/log X) Σ_{n≤X} |w_λ(n) − c(n)|/n ≥ 1.
- Proof. For w = ±1 and |c| ≤ 1, put u = Re(w c̄). Then |w − c|² = 1 − 2u + |c|² ≥ (1−u)², so |w − c| ≥ 1 − w Re c.
- Write n = Qm + a with 1 ≤ a ≤ Q. Since 1/(Qm+a) = 1/(Qm) + O(1/m²), it suffices that
  Σ_{m≤X/Q} λ(Qm+a)λ(Qm+a+2)/m = o(log X) for each a.
- That is [Tao] Thm 1.2 [audit] with a₁ = a₂ = Q, b₁ = a, b₂ = a+2 (a₁b₂ − a₂b₁ = 2Q ≠ 0) and ω(x) = x. Summing over the Q classes
  gives Σ (1 − w Re c)/n = log X + o(log X). ∎

**Cor. B3 (Proved here; two independent proofs).** λ does not have the carry property.
- Proof 1 (given [Tao]). Suppose it did. Prop. B1 extends from N = 2^m to all N with constant 8C. Partial summation then
  gives Σ_{n≤X}|w_λ − c_r|/n ≤ 16C·2^{−r} log X + O_r(1), since |w − c| ≤ 2. For 2^r > 16C this contradicts B2.
- Proof 2 (given Davenport, secondhand, and [MR15] Thm 1). f(u2^κ) = (−1)^κλ(u), so Davenport's bound puts λ in
  F_{γ,c} for every c with γ(λ) = A log₂λ − O_A(1). Taking A > 80 satisfies (9). If λ had the carry property,
  [MR15] Thm 1 would give Σ Λ(n)λ(n) = o(x). But Σ_{n≤x} Λ(n)λ(n) = −θ(x) + O(√x log x) = −x(1+o(1)). ∎
- [audit] Proof 1 applies to λ(·+2), since its shift correlations are λ(n+k+2)λ(n+2) and B2 holds for them with
  shifted classes. Proof 2 does NOT apply: it would need the Fourier property for λ(·+2) (Open, below) and a lower
  bound |Σ Λ(n)λ(n+2)| ≫ x, which is unknown (conjecturally the sum is o(x)).
- Proof 2 shows that for λ the Fourier property holds and **only** the carry property is missing.
- For g = λ(·+2), Def. 2 at κ ≥ 1 asks for sums of λ over u < 2^λ along n = u2^κ + 2 with 2^κ up to 2^{cλ}, c ≥ 10.
  That is λ in progressions whose modulus is about N^{10/11}. Open; Heuristic: beyond GRH-type ranges.
- Computed D3 (r = 4..12, N = 2^23): D_r(λ) ∈ [0.491, 0.499], matching the random control and with no decay in r.
  D9: the literal Def. 1 bad fraction for λ stays above 0.98 for ρ = 1..10. D6 and D10 (claims that λ is digital) FAIL.
- Computed (record): log-averaged class means of w_λ over 10⁴ < n ≤ 10⁷ are at most 0.012 (r = 4) and 0.073 (r = 8).

**1_P(·+2) (Proved here, for Def. 1 formally extended to {0,1}-valued f [audit]).**
- [audit] [MR15] Def. 1 is stated for f: N → U, so 1_P(·+2) is outside MR's class to begin with; the count below
  shows that even the formal extension fails.
- Def. 1 with κ = 0 compares |f(ℓ)|² with |f_ρ(ℓ)|² = 1_P((ℓ mod 2^ρ) + 2). Choose λ = ρ². By Chebyshev, the number of
  bad ℓ is ≥ 2^{λ−ρ}(π(2^ρ) − 2) − π(2^λ + 2) ≫ 2^λ/ρ, not O(2^{λ−ρ}). So 1_P(·+2) fails Def. 1.
- The failure is an artefact of the truncation: sparse sets are not approximated by their own residues.
- (Heuristic [audit]; Λ is unbounded, so this is outside Def. 1.) For sparse targets the property is also aimed the wrong way. The constant predictor 0 has L¹ defect for
  Λ(n)Λ(n+2) exactly equal to (1/x)Σ_{n≤x} Λ(n)Λ(n+2) (trivial). So a "carry-type" approximability of the twin
  correlation would say that twin primes are rare, the opposite of the target.

## (c) The twin analogue for t: why the shift is harmless
**Prop. C (Proved here, given [MMR14] Thm 1).** Σ_{n≤x} Λ(n)t(n+2) ≪ (log x)^5 x^{1−c′/4}, where c′ is MMR14's
c_q at q = 2 (not MR15's c₂(q) = 4) [audit].
- Proof. t(n+2) = w(n)t(n), and w(n) = −(−1)^j on {c(n) = j}, which is the union of two classes mod 2^{j+2}.
- For each class, 1_{n≡a (2^k)} = 2^{−k} Σ_h e(h(n−a)/2^k). By [MMR14] Thm 1 (α₀ = 0, α₁ = 1/2, θ = 1/2,
  ‖(q−1)θ‖² = 1/4, uniform in β), Σ_{n≤x, n≡a (2^k)} Λ(n)t(n) ≪ (log x)^4 x^{1−c′/4}, uniformly in k and a.
- Sum over j ≤ log₂x. ∎
- [MR10] Thm 1 has no β, so it does not cover residue classes as stated. [MMR14] Thm 1 and [MR15] Thm 1 (ϑ-uniform) do.
- Computed B5–B6: the identity and the decomposition hold exactly for p ≤ 10⁷.
- Computed (record; the threshold does not discriminate): Σ_{p≤10⁷} t(p)/π = −0.030 and Σ_{p≤10⁷} t(p+2)/π = −0.011.
  At 10⁵ and 10⁶ the first was −0.063 and −0.061. MR's power saving is tiny and the decay is not visible at this range.

**Prop. D (Proved here, given PNT in APs mod 2^k for fixed k; classical).** Σ_{p≤x} t(p)t(p+2) ~ −π(x)/3.
- Proof. Among odd n, c(n) = j on one class mod 2^{j+2}, of relative density 2^{−j−1}. Truncate at j ≤ J; the tail is
  one odd class mod 2^{J+2}, of prime density 2^{−J−1}. This gives −Σ_j (−1)^j 2^{−j−1} = −1/3 as J → ∞. ∎
- Computed B3: −0.33322 at 10⁷. B7: the law of c(p) is 2^{−j−1}. B4 (claiming o(π)) and B8 (law 2^{−j}) FAIL.
- Primes see the same mean −1/3 as the integers, because w is limit-periodic and primes equidistribute mod 2^k.

**Why the shift is harmless for t, and exactly what fails for λ or Λ.**
- For t, f(n+2) = f(n)·w(n) with w 2-adically limit-periodic. Twisting by w costs only residue classes, which a
  β-uniform MR theorem absorbs. The shift structure is digital.
- For λ, λ(n+2) = λ(n)·w_λ(n), and w_λ is at distance ≥ 1 from every periodic function (B2). The decomposition has
  nothing to sum over.
- Inside MR's Type II argument, the corresponding object is λ(mn+mr+2)λ(mn+2). MR need it periodic in mn mod
  2^{μ+2ρ} for most pairs (m, n). It is instead a two-point correlation of λ along {mn+2} with shift mr, uniform in
  m ≤ x^{β₂} (Heuristic for that uniform version; [Tao] is for fixed coefficients).
- **Prop. E (Literature + secondhand).** [MR10] Lemme 1 (pp. 1598–99) gives Σ_{x/q<n≤x} Λ(n)g(n) ≪ U(log x)², where U
  bounds (5) and (6). So Σ_{n≤x} Λ(n)λ(n+2) = o(x) follows from (5) and (6) for g(n) = λ(n+2) with U = o(x/(log x)²).
  - (6) here is Σ_{M/2<m≤M} max_{x/2m≤t≤x/m} |Σ_{t<n≤x/m} λ(mn+2)| for M ≤ x^{β₁}, β₁ < 1/3 (Lemme 1 with
    its parameter q = 2 [audit]). That is a Bombieri–Vinogradov
    statement for λ in progressions 2 mod m, which is known (secondhand).
  - So **(5) is the sole missing input**: Σ_{M/2<m≤M} |Σ_{x/2m<n≤x/m} b_n λ(mn+2)| = o(x/(log x)²) for
    x^{β₁} ≤ M ≤ x^{β₂}, uniformly in |b_n| ≤ 1 (Open). This is (5) with the supremum over a_m taken.
  - Card 2026-11-14 documents an analogous bilinear input, FI98 (B) for λ(k)Λ(k+2), as out of reach. [audit] It is
    not the same estimate: (B) has the fixed weight γ(n,C)μ(mn) against Λ(mn+2), while (5) has arbitrary b_n
    against λ(mn+2). Both carry the parity obstruction; no implication between them is proved.

## Computation
code/parity/carry_propagation_check.py (`/usr/bin/python3 -I`, numpy 2.5.3, seed fixed; 18 s). Output:
code/parity/carry_propagation_check.out. **22 PASS, 8 FAIL; the 8 FAILs are exactly the [neg] controls**
(A5, A6, B4, B8, D6, D7, D10, E3).
- B1, B2, C1 and C2 are records with loose thresholds, not evidence. Numerics are never proof.
- D3 cannot separate λ from a random sequence. That is the point: λ looks non-digital.
- E2 shows that Rudin–Shapiro's w has class means ±1 mod 16 (and 0 on the carry classes), although its global
  correlation is 0. The carry property forbids class-wise cancellation, not global cancellation.

## Classification and first unresolved implication
**Located (no-go met; folklore in substance).**
- The cheapest check settles the route: λ fails the carry property (B3, two proofs), and for unimodular f [audit] the
  property is incompatible with class-wise two-point cancellation (B1 + B2), which λ has in log density.
- MR's mechanism works for digital f because shift correlations of f are limit-periodic (A, C, D). [audit]
  Limit-periodicity makes the shift-2 constant an average of class values; it does not force it to be nonzero
  (Thue–Morse: −1/3; Rudin–Shapiro: 0, E1).
- No replacement P for the carry property was found that holds for λ(·+2) and still feeds the Fourier step.
- For λ the Fourier step is available (Davenport) and only the carry step is missing. For λ(·+2) both are missing.

**First unresolved implication (Open):** the MR Type II bound (5) for g(n) = λ(n+2), uniform in the coefficients,
for x^{β₁} ≤ M ≤ x^{β₂}. It would give Σ Λ(n)λ(n+2) = o(x) via [MR10] Lemme 1. It is an analogue of the bilinear
(B) input of card 2026-11-14 (not shown equivalent [audit]), so this route adds no new mechanism. [Tao] p. 5 records the same limitation for his own method.
