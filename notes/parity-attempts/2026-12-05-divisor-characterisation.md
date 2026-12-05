# Route card P: algebraic characterisations of primality by full-level divisor functions with computable shifted correlations (2026-12-05, helper agent)

Bounded attempt (about 2 hours). The twin prime conjecture stays OPEN. Nothing here gets round parity or proves anything
about twins. Labels: Proved here (elementary; possibly folklore, not searched) / Computed (script) / Literature (opened;
page) / standard, source not opened / Heuristic / Open. **No source was opened in this session**; every classical
result used is marked "standard, source not opened". Script: `code/parity/divisor_characterisation_check.py`, output
`code/parity/divisor_characterisation_check.out` (**37 PASS, 0 FAIL, about 4 s**, re-run after the audit; 9 of the PASS lines are negative
controls that fail as required; deterministic; standard library + numpy). Audited 2026-12-05 by a fresh-context referee
(`2026-12-05-divisor-characterisation-audit.md`): changes are marked [audit] and listed at the end.

**Classification: located (no-go met for the σ/φ classes; first unresolved implication at τ).**
- For polynomials in n, σ(n), φ(n), σ(n+2), φ(n+2) of degree ≤ k in each variable, with **arbitrary real
  coefficients** (they may depend on x), every minorant M ≤ T := 1_P(n)1_P(n+2) on [3, x] has Σ_{3≤n≤x} M(n) ≤ 0 once
  x ≥ X₀(k) (P4) [audit: the sum is over 3 ≤ n ≤ x throughout]. By finite LP duality there is then a fake (existence
  only, not computed [audit]): a nonnegative weight on the non-twin 3 ≤ n ≤ x that reproduces **every** correlation in the class exactly and has no twins (P4′). The error terms do not
  matter; the class fails even with exact correlations.
- For bounded-coefficient polynomials in the normalised functions σ_{−a}(n) (a > 0) and φ(n)/n at n, n+2, any
  minorant has Σ_{3≤n≤x} M ≪ Σ_{twin p≤x} p^{−α} (α = min(A ∪ {1})), which is o(x/log²x) (P3) [audit].
- The obstruction in P4 is **not** precision [audit]: twins contribute ≪ x³/log²x to Σσ(n)σ(n+2) (upper-bound sieve);
  under Hardy–Littlewood they contribute ≍ x³/log²x, far above the O(x² log²x) error (Heuristic/conditional; P5).
  It is the rigidity of polynomials: a polynomial that is ≤ 0 on the non-twins is ≤ 0 with large mass on
  positive-density "clusters" of even n, and the twins (density 0) cannot pay for it.
- The proof breaks when τ(n), τ(n+2) are admitted (even at degree 1, where Ingham/Estermann keep correlations
  computable): the clusters must then pin τ, which pins ω and hence λ, and the needed cluster lower bounds are
  exact-Ω counts on the prime slice that are parity-sensitive (Heuristic, parity principle [audit]; P6). **Twins untouched.**

## Question and criteria (fixed before work)
Can Σ_{n≤x} T(n) be bounded below by Σ M, with M ≤ T pointwise (n ≥ 3), M built from finitely many functions with
computable shifted correlations (polynomials in n, σ(n), φ(n), τ(n), σ_a(n) and the same at n+2; or LP combinations
of such correlations)? σ(n) = Σ_{d|n} d is a divisor sum of full level, outside card H's 𝒟(X^{1−ε}).
- **SUCCESS:** an explicit M ≤ T in that class with Σ M computable and ≫ x/log²x (or > 0 along x → ∞).
- **NO-GO:** for a precisely defined class, every such lower bound is o(x/log²x) or ≤ 0; ideally via an explicit
  fake or a precision argument.
- Otherwise **located**, with the first unresolved implication stated exactly.

## Inputs
- Standard, source not opened: Chebyshev/PNT (π(y) = o(y) is all that is used); Mertens; Dirichlet's divisor problem
  Σ_{n≤x} τ(n) = x log x + O(x); Brun's theorem Σ_{twin p} 1/p < ∞ (used only in a remark); Ingham's and Estermann's
  asymptotics for Σ τ(n)τ(n+h) and Σ σ_a(n)σ_b(n+h); results on Σ τ_k(n)τ(n+h) (Linnik, Motohashi, Drappeau);
  Davenport's continuity of the distribution of σ(n)/n; Chen's theorem; the fundamental lemma of sieve theory;
  [audit] the Brun/Selberg upper bound π₂(x) ≪ x/log²x.
  [audit] Of these, only Chebyshev (π(y) = o(y)), Mertens (c_D, δ_D ≫ (log D)^{−2}) and the twin upper bound
  π₂(x) ≪ x/log²x are used in P1–P5; the rest appear only in P6 and the remarks.
- Project: the Chen card `2026-11-16-chen-consistency-test.md` (constants of Wu, Li, Lichtman; Pintz's remark), used in
  P6 [audit].
- Finite-dimensional LP strong duality (standard, source not opened) in P4′.
- Project: card H (`2026-12-02-growing-level.md`, H1, H4, H6), card F (`2026-12-02-shifted-convolutions.md`, P2, P3),
  `papers/parity-barrier/main.tex` §2.1 (Selberg's example), §§ on Bombieri's asymptotic sieve and averaging over the shift.

Notation. Δσ(n) = σ(n) − n − 1, Δφ(n) = n − 1 − φ(n), G(n) = Δσ(n) + Δσ(n+2), T(n) = 1_P(n)1_P(n+2).
u(n) = (σ(n)/n − 1, 1 − φ(n)/n). "m is D-rough": m has no prime factor ≤ D.

## The argument

**P1 (Proved here, elementary, possibly folklore, not searched [audit]; Computed A1–A8, n ≤ 10⁶).** For n ≥ 2: Δσ(n) ≥ 0 and Δφ(n) ≥ 0, each with
equality iff n is prime; τ(n) = 2 iff n is prime. For composite n: Δσ(n) ≥ √n and Δφ(n) ≥ √n − 1, with equality in
both exactly when n = p². Hence, for n ≥ 3, G(n) = 0 iff T(n) = 1, and otherwise G(n) ≥ √n.
*Proof.* Let p be the least prime factor of composite n, so n/p ≥ √n. The divisors 1, n/p, n are distinct, so
σ(n) ≥ n + 1 + n/p. The n/p multiples of p in [1, n] are not coprime to n, so φ(n) ≤ n − n/p. Equality forces
n/p = √n and no other divisor (resp. no other non-coprime residue), i.e. n = p². ∎
*Correction to the brief:* "n − 1 − φ(n) ≥ √n" is false at every prime square (n = 4: 4 − 1 − 2 = 1 < 2). The correct
bound is √n − 1 (control A5 fails as required; 168 counterexamples ≤ 10⁶, all prime squares).

**P2 (Proved here, trivial). Normalised full-level functions are level-D functions up to a pointwise error.** For
a > 0 and D ≥ 1: 0 ≤ σ_{−a}(n) − Σ_{d|n, d≤D} d^{−a} ≤ τ(n)D^{−a}, and |φ(n)/n − Σ_{d|n, d≤D} μ(d)/d| ≤ τ(n)/D.
So "full level" is illusory after normalising: σ(n)/n lies within τ(n)/D of an element of card H's 𝒟(D), and on
D-rough n it equals 1 + O(τ(n)/D) for primes and for composites alike (the pointwise blindness of H1). The
unnormalised σ(n) = n·σ_{−1}(n) multiplies the tail by n. That is what lets it see primality (P1), and P4 shows what
this costs.

**P3 (Proved here, elementary). Bounded-coefficient normalised class.** Let A ⊂ (0, ∞) be finite,
w(n) = ((σ_{−a}(n))_{a∈A}, φ(n)/n) ∈ R^r, and M(n) = P(w(n), w(n+2)), with P of total degree ≤ k and sum of absolute
coefficients ≤ C. If M(n) ≤ 0 at every non-twin n ≥ 3, then for every twin p:

  M(p) ≤ L·p^{−α},  L = 2r·C·k·2^{k} (valid, not optimised; C·k·2^{k−1} suffices [audit]),  α = min(A ∪ {1}),
  hence  Σ_{3≤n≤x} M(n) ≤ L Σ_{twin p≤x} p^{−α}.

That is ≤ L(log log x + O(1)) if α = 1 (Mertens; O(L) by Brun), and ≪ L x^{1−α}/log x if α < 1. Both are
o(x/log²x) for bounded C. *Proof.*
- (i) *Comparators.* Fix D. Count n ≤ Y with n, n+2 both D-rough. By CRT this is c_D·Y + O_D(1), with
  c_D = ½∏_{3≤p≤D}(1 − 2/p) > 0. At most π(Y) = o(Y) of them are twins.
- (ii) *Markov.* Every divisor d > 1 of a D-rough n has d > D, so
  Σ_{n≤Y} Σ_{d|n, D<d} d^{−a} ≤ Y Σ_{d>D} d^{−1−a} ≪ Y D^{−a}/a. Also 1 − φ(n)/n ≤ σ_{−1}(n) − 1.
  Since c_D ≫ (log D)^{−2} and D^{−a}(log D)² → 0, for D large and Y ≥ Y(D) some non-twin n_D has
  ‖(w(n_D), w(n_D+2)) − 𝟏‖_∞ ≤ ε_D → 0.
- (iii) *Conclusion.* M(n_D) ≤ 0 and P is Lipschitz on [0, 2]^{2r} with constant L in ‖·‖_∞, so P(𝟏) ≤ 0. At a
  twin, ‖(w(p), w(p+2)) − 𝟏‖_∞ ≤ p^{−α}, hence M(p) ≤ P(𝟏) + L p^{−α}. Off twins M ≤ 0. ∎
- If M ≤ T is assumed only on [3, x], take Y = x and D = D(x) → ∞ slowly. The bound becomes
  L(Σ p^{−α} + π₂(x)ε_{D(x)}), still o(x/log²x) using π₂(x) ≪ x/log²x (Brun/Selberg upper bound; standard, source
  not opened) [audit].
- Computed (C1–C3), an illustration in the spirit of P3 (M_K is not itself in P3's class, since G(n)/n contains 1/n
  terms [audit]): M_K = 1 − K·G(n)/n is not a minorant for K = 10, 30, 100, 300. Its first violation is a non-twin
  just above K² [audit: was (2K)²], e.g. n = 10607 (prime) with n + 2 = 103², and n = 97967 (prime) with n + 2 = 313². The
  first non-twin with n, n+2 free of primes ≤ 97 (n = 10607) has normalised vector within 0.0098 of 𝟏 [audit: not all
  such n; the maximum up to 2·10⁵ is 0.0188, at n = 11411]. So bounded coefficients cannot separate primes from rough
  composites. A successful M must have coefficients ≥ x^{α−o(1)}. That is necessary, not sufficient: 1 − K(u₁+u₂)
  with K ≈ √x is a valid minorant with negative sum [audit].

**P4 (Proved here; main lemma). The σ/φ class with arbitrary coefficients.** Let 𝒰_k be the set of
M(n) = P(n, σ(n), φ(n), σ(n+2), φ(n+2)), with P real of degree ≤ k in each variable and arbitrary (x-dependent)
coefficients. There is X₀(k) such that for x ≥ X₀(k): if M ∈ 𝒰_k and M(n) ≤ 0 at every non-twin 3 ≤ n ≤ x
(in particular if M ≤ T there), then Σ_{3≤n≤x} M(n) ≤ 0 (M(1), M(2) are unconstrained [audit]).
*Proof.*
- (a) *Variables.* Put u₁ = σ(n)/n − 1, v₁ = 1 − φ(n)/n, and u₂, v₂ the same at n+2. In a block n = ty, t ∈ (1, 2],
  we have M(n) = Q_y(t, u₁, v₁, u₂, v₂), with degree ≤ 5k in t and ≤ k in each of u₁, v₁, u₂, v₂. A twin p ≤ 2y
  sits at z*(p) = (p/y, 1/p, 1/p, 1/(p+2), 1/(p+2)), inside the box K = [0, 2] × [0, 1]⁴.
- (b) *Fibred nodes.* For j = 2..k+2 and distinct primes q₀..q_k ≥ 5, the left centre is
  c(j, l) = (σ(2^j q_l)/(2^j q_l) − 1, 1 − φ(2^j q_l)/(2^j q_l)) = ((2 − 2^{−j})(1 + 1/q_l) − 1, ½ + 1/(2q_l)).
  The second coordinate depends on l only; for fixed l, the first takes k+1 distinct values. So a polynomial of
  degree ≤ k in each variable vanishing on these (k+1)² points vanishes: fix l, use the univariate case in u, then
  use it again in v. Right centres use 2·3^i r_s (i = 1..k+1, distinct primes r_s ≥ 5, disjoint from the q_l), with
  1 − φ/· = 1 − (1 − 1/r_s)/3 depending on s only. Take a product with 5k+1 interior t-points. This node set is
  unisolvent for the tensor space in (a). Computed D1: exact rational rank 16/16 (k = 1) and 81/81 (k = 2) for
  (u₁, v₁, u₂, v₂). Control D2: with one q and one r the rank drops to 4/16 and 9/81. Unisolvence is an open
  condition. So there are η(k) > 0 and Λ(k) such that, for nodes moved by ≤ η, the Lagrange functions satisfy
  sup_K Σ|ℓ_i| ≤ Λ. (At the unperturbed centres, evaluated at u = 0: Σ|ℓ_i| ≈ 2.0·10⁶ for k = 1 and 4.7·10¹² for
  k = 2. Info, D1.) The nodes need not lie in K (left u-centres reach 1.1); K only has to contain the twin points
  [audit].
- (c) *Clusters.* C(a, j, l, i, s) is the set of n ∈ (y, 2y] with |n/y − t_a| ≤ η, n = 2^j q_l m,
  n + 2 = 2·3^i r_s m′, m and m′ D-rough, and every coordinate of u within η of its centre.
  - The pattern is a nonempty union of residue classes mod a modulus Q_D. For each prime 5 ≤ p ≤ D outside
    {q_l, r_s} there are p − 2 ≥ 3 admissible classes; at 2, 3, q_l, r_s the valuations are prescribed, and n + 2 ≡ 2
    mod 4 is automatic for j ≥ 2. Its density is δ_D ≫_k (log D)^{−2}.
  - The u-deviation is ≤ 3(σ(m)/m − 1) on the left, and similarly on the right. By the Markov bound of P3(ii), at most
    12y/(Dη) pattern elements fail. So |C| ≥ δ_Dηy − O(Q_D) − 12y/(Dη) ≥ δ₁y for D = D(k) large and y ≥ y₀(k).
  - All cluster elements are even, so they are non-twins. Distinct clusters are disjoint, provided q_l, r_s ≤ D and
    2η is smaller than the minimal separation of the t-points and of the u-centres [audit]. In the Markov count, D may
    need to be replaced by D − 1; the slack from cofactors m ≤ 2y/4 covers this [audit].
- (d) *Lagrange.* Pick one n from each cluster. For every twin p ≤ 2y,
  M(p) = Q_y(z*(p)) = Σ ℓ_i(z*) M(n_i) ≤ Λ Σ_i |M(n_i)|. Averaging over the choices gives
  M(p) ≤ (Λ/(δ₁y))·N_y, where N_y := Σ_{non-twin n∈(y,2y]} |M(n)|.
- (e) *Summation.* Use blocks B_i = (y_i, 2y_i], y_i = x/2^{i+1}, i < I := ⌈2Λ/δ₁⌉, and assume y_{I−1} ≥ y₀ (this
  defines X₀).
  - Twins inside B_i contribute ≤ π(2y_i)·ΛN_i/(δ₁y_i) ≤ N_i/2 once π(2y) ≤ δ₁y/(2Λ).
  - Twins in the head [3, y_{I−1}] lie ≤ 2y_i for every i (extrapolation in t ∈ (0, 1], inside K). So they contribute
    ≤ y_{I−1}·min_i ΛN_i/(δ₁y_i) ≤ (Λ/δ₁)·min_i N_i ≤ (Λ/(δ₁I))·Σ_i N_i ≤ ½ Σ_i N_i.
  - Non-twins contribute ≤ −Σ N_i (plus the head's non-positive terms). Hence Σ_{3≤n≤x} M ≤ 0. ∎
- *Remarks.* X₀(k) is effective in principle but astronomically large, because Λ is huge. Computed D4: five explicit
  minorants in 𝒰_k have negative sums at 10⁶; e.g. M = 1 − G/2 has positive mass 8169 (exactly the twins) against
  negative mass 3.2·10¹¹. Computed D3: at x = 10⁶ all 16 u-patterns for k = 1 (no t-subdivision; P4 uses 96
  clusters [audit]; q ∈ {5, 7}, r ∈ {13, 17} as in D1) are nonempty (sizes 6–67), but they are far below Λ × (3604 twins in the block). The asymptotic proof is not visible numerically at this height.

**P4′ (Proved here, from P4 + LP duality). An exact twin-free fake.** Let f₁..f_N span 𝒰_k on [3, x], x ≥ X₀(k).
The LP "maximise Σ_n Σλ_i f_i(n) subject to Σλ_i f_i(n) ≤ T(n) for 3 ≤ n ≤ x" is feasible (λ = 0) and has optimum 0
by P4. By strong duality, there is μ ≥ 0 on [3, x] with Σ_{3≤n≤x} μ_n f_i(n) = Σ_{3≤n≤x} f_i(n) for every i [audit], and
Σ_n μ_n T(n) = 0. So a nonnegative reweighting of the non-twins matches **every** correlation of the class exactly.
This is the fake asked for in the no-go criterion; it is shown to exist only [audit]. It is a density fake, not Selberg's λ-fake (paper §2.1). μ is
not computed here (no LP solver in the environment).

**P5 (Proved here, elementary; Ingham-type, source not opened; Computed B1–B4). Precision is not the obstruction.**
- Σ_{n≤x} σ(n)σ(n+h) = (5/6)σ_{−3}(h)x³ + O_h(x² log²x).
  *Proof.* Write σ(n)σ(n+h) = n(n+h)Σ_{d|n, e|n+h} 1/(de). The n with d | n, e | n+h form one progression mod [d, e]
  if (d, e) | h, and none otherwise. Summing n(n+h) over it gives x³/(3[d, e]) + O(x²). Moreover
  Σ_{(d,e)|h} 1/(de[d, e]) = σ_{−3}(h)ζ(2)²/ζ(4) = (5/2)σ_{−3}(h), the tails are O(1/x), and Σ_{d,e≤2x} 1/(de) ≪ log²x. ∎
- Computed: for h = 2 the error is ≈ +5x² (x = 10⁴, 10⁵, 10⁶), well inside x² log²x. Control B3: the constant 1 in
  place of 15/16 fails. The normalised version is (45/16)x + O(log²x) (B4).
- [audit] Twins contribute Σ_{twin p≤x} (p+1)(p+3) ≪ x³/log²x (Brun/Selberg upper bound; standard, source not
  opened). Only the upper bound is unconditional; ≍ x³/log²x holds under Hardy–Littlewood (Heuristic). Computed: 0.26%
  of the sum at 10⁶, 12.6 times x² log²x (B2).
- [audit] Any model replacing a twin pair by a non-twin at the same n moves σ(n)σ(n+2) by ≥ (p+1)√(p+2) (making
  n+2 composite; P1), not √p(p+3), which was too large. The total is ≥ Σ p^{3/2}, ≪ x^{5/2}/log²x unconditionally and
  ≍ under HL (Heuristic). It is still below x² log²x at 10⁶ (ratio 0.0153, unchanged to 3 digits; B2′).
- [audit] So the error term is smaller than the conjectured twin contribution, and a "twin contribution below the
  error term" no-go is unavailable (conditional/Heuristic). A no-go must use something else, and P4/P4′ show that the
  sign constraint suffices: P4′'s μ reproduces Σσσ(+2) exactly with no twins, so this single number does not "see"
  twins.

**P6 (Open; partly Heuristic). τ: where P4's proof breaks.**
- Adding τ(n), τ(n+2) at degree ≤ 1 each is expected to keep the class computable [audit]. τ(n)τ(n+2) is
  Ingham/Estermann. Terms such as τ(n)σ(n+2)^b n^a reduce to τ(n)τ(n+2)(σ(n+2)/(n+2))^b times polynomials in n,
  which needs Ingham/Estermann with congruence conditions uniformly in the modulus plus partial summation (expected by
  standard methods; not checked). Σ τ(n)^a τ(n+2)^b with a, b ≥ 2 is a binary additive problem of τ₃τ₃ type and
  beyond, which is open (standard, source not opened).
- Example (Proved here, using Dirichlet): M = 5 − τ(n) − τ(n+2) is a valid minorant (n ≥ 3), with
  Σ M = 5x − 2x log x + O(x) < 0. Computed D4: positive mass 8169, negative mass 2.3·10⁷.
- In general, the Lagrange step in τ needs nodes with **pinned** τ.
  - Inside a cluster, τ(n) = τ(2^j q_l)·τ(m) with m D-rough, and the mean of τ(m) is unbounded. Pinning τ(m) to a
    bounded value pins ω(m) for squarefree m, hence pins λ(m). Such clusters are conjecturally of size
    y(log log y)^c/log²y: the twin order up to (log log y)^c, far below y [audit].
  - All twins lie in the prime slice τ(n) = 2. There M is a polynomial in (t, u₂, v₂, τ(n+2)), linear in τ(n+2),
    and M ≤ 0 at non-twin primes already bounds M(twin). The block summation goes through with N_i restricted to
    primes, since composites contribute ≤ 0. So two pinned values of ω((n+2)/B) suffice, and no composite-slice
    input is needed [audit].

**First unresolved implication (Open; not searched) [audit].** For every k, the whole grid of odd moduli
B = 3^i r_s (i = 1..k+1, distinct primes 5 ≤ r_s ≤ D; centres ((3/2 − 3^{−i}/2)(1+1/r_s) − 1, 1 − (2/3)(1 − 1/r_s)),
still fibred) and two distinct r₁, r₂ ≥ 2 satisfy, for every K and all y ≥ y₀(k, K),

  #{p ∈ (y, 2y] prime : (p+2)/B is a squarefree D-rough integer with exactly r_ν prime factors, in a prescribed
  η-cluster of u} ≥ K·π₂-type bound y/log²y   (ν = 1, 2).

With P4's argument on the prime slice τ(n) = 2, this would give "Σ_{3≤n≤x} M ≤ 0 for x large" for 𝒰_k ⊕ τ.
(r = 1 is excluded: then (p+2)/B is prime and the count is conjecturally c·y/log²y with a fixed c, so "≥ K·y/log²y
for every K" fails even under HL [audit].) Heuristically (Hardy–Littlewood plus the Erdős–Kac-type count) the left side is
≍ y(log log y)^{r_ν−1}/log²y, so it exceeds any fixed K·y/log²y eventually, and P4 should extend (Heuristic). But a
lower bound for primes p with Ω(p+2) **exactly** r fixes λ(p)λ(p+2) = (−1)^{r+1}. For r₁, r₂ of opposite parity, one
of the two counts is an Ω-odd count of exactly the unknown kind: by the project's Chen card, Pintz notes it is not
known whether infinitely many p have Ω(p+2) odd. [audit] Chen's theorem gives p+2 ∈ P₂ (at most two prime factors)
with ≫ y/log²y (standard, source not opened). Its lower constant (1.104 Π(x), Wu) is below the twin upper bound
(3.29956 Π(x), Lichtman), as quoted in the Chen card, so neither half (p+2 prime, or Ω(p+2) = 2) follows. So, by
the parity principle (Heuristic [audit]), for the τ-extended class the no-go itself stalls at a parity-type input. The class is not shown to succeed either: P6 gives no positive minorant.

## Numerics (Computed; `code/parity/divisor_characterisation_check.out`)
- A (n ≤ 10⁶): P1 equalities and inequalities. Equality sets are exactly the primes and the prime squares (168).
  G = 0 ⟺ twin (8169 twins with n ≤ 10⁶). Controls A5 (the brief's φ-bound) and A6 (σ-bound with 2√n) fail as
  required.
- B: P5 at x = 10⁴, 10⁵, 10⁶. Twin share and swap scale are printed. Control B3 fails as required at all three x.
- C: P3 mechanism (violations of 1 − KG/n; a rough comparator). Control C3 fails as required.
- D: exact unisolvence (k = 1, 2) and degenerate controls; cluster counts (k = 1, D = 23, η = 0.1); five valid 𝒰_k
  minorants plus the τ example, all with negative sums. [audit] B2 swap uses (p+1)√(p+2); C1 prints K²; D3 counts
  16 u-patterns, not the 96 clusters, with the same q, r as D1. Control D5: the non-polynomial feature 1_{G=0} = T makes
  "Σ M ≤ 0" fail, as it must (Σ = 8169).
- Weak spots:
  - Finite-x numbers illustrate and prove nothing asymptotic.
  - Λ(k) is computed only at unperturbed centres and without the t-grid.
  - No LP was solved (no scipy), so μ in P4′ is not exhibited.

## Relation to cards F, H and the parity paper
- **Card H.** P2 places normalised full-level σ_{−a}, φ/n pointwise within τ(n)D^{−a} of 𝒟(D), so H1's blindness
  (prime ≈ rough composite) applies to them up to a tiny error. P3 is the minorant version. The unnormalised σ escapes
  𝒟(X^{1−ε}) only by amplifying a √n-scale difference, and P4 shows that amplification cannot be made sign-safe at
  positive total mass.
- **Card F.** σ_a are Eisenstein coefficients, so Σσ_a(n)σ_b(n+2) is the Eisenstein instance of F's spectral shifted
  convolutions (standard, source not opened). P5 is its elementary main term. Unlike F's P2 tautology, P4 does not
  pass through Λ at all: it is a pointwise-plus-density obstruction.
- **Parity paper.** P4′'s μ plays the role of Selberg's fake (§2.1) for this class, but it is driven by the density
  of twins being 0, not by λ. Parity reappears only in P6, where the extension to τ needs exact-Ω lower bounds of the
  kind blocked by the parity barrier (cf. the sections on Bombieri's asymptotic sieve and on averaging over the shift).
  Not covered here: polynomials in σ_a with several a (P4's fibred grid would need more independent coordinates:
  Open, cheap), r₂(n), and non-polynomial (threshold) features.

## Summary
The elementary characterisations (σ(n) = n + 1, φ(n) = n − 1, τ(n) = 2 iff n prime) do make primality a polynomial
condition in full-level divisor functions, and their shifted correlations are computable with errors well below the
conjectured twin contribution (P5; only ≪ is unconditional [audit]). That is exactly why this route looked different from card H. But a lower bound needs a
minorant, and for σ, φ (any bounded degree, any coefficients) every minorant has non-positive total over 3 ≤ n ≤ x once x is large.
The reason is that a polynomial positive at the twin points and ≤ 0 elsewhere must be ≤ 0 with large mass on
positive-density clusters of even n, while the twins have density 0 (P4). By LP duality a nonnegative twin-free
reweighting (existence only) reproduces all of the class's correlations exactly (P4′). With bounded coefficients in normalised
variables the twin values themselves are forced to O(p^{−α}) (P3). The no-go is met for these classes, by a density
argument rather than parity. Admitting τ breaks the proof at what is, by the parity principle (Heuristic), a parity-type input: lower bounds
for primes p with (p+2)/B having exactly r ≥ 2 rough prime factors, beating any multiple of the twin count (P6). That is the first unresolved implication. Twins
untouched.

## Audit (2026-12-05; 4 errors / 4 gaps / 4 overstatements / 7 slips / 3 style; all applied)
- E1 Chen statement in P6 → P₂ = at most two factors; Wu 1.104 below Lichtman 3.29956 (via Chen card); neither half follows.
- E2 moduli 2·3^i r_s on the prime slice (empty set) → odd grid B = 3^i r_s, fibred centres stated.
- E3 r ≥ 1 → r₁ ≠ r₂, both ≥ 2; r = 1 excluded with reason.
- E4 swap bound √p(p+3) → (p+1)√(p+2); script B2/B2′ re-run, ratio 0.0153 unchanged.
- G9 P3 [3, x] bullet → π₂(x) ≪ x/log²x added to inputs and cited.
- G10 composite-slice analogue → dropped; prime-slice argument explained.
- G11 τ computability → precise sums named, "expected, not checked"; τ²-type moments called open.
- G12 cluster disjointness → q_l, r_s ≤ D and 2η < node separation; Markov D − 1 slack noted.
- O5 "≍ x³/log²x" → ≪ unconditional, ≍ under HL (Heuristic), in the classification, P5 and the summary.
- O6 "σ-correlations see twins" → softened in light of P4′.
- O7 "explicit fake" → existence only.
- O8 parity-sensitivity → labelled Heuristic (parity principle), supported by Pintz's remark in the Chen card.
- S13 (2K)² → K² (card and script). S14 0.0098 → first such n only (max 0.0188). S15 cluster size → conjectural, up
  to (log log)^c. S16 Σ_{n≤x} → Σ_{3≤n≤x}. S17 D3 → 16 u-patterns, same q, r as D1 (re-run: sizes 6–67). S18 M_K →
  illustration, not in P3's class. S19 "resolve Δσ at scale √n" → "necessary, not sufficient", with example.
- St20 inputs sentence → lists Chebyshev, Mertens, twin upper bound. St21 Lipschitz constant noted not optimised.
  St22 nodes outside K noted. Also P1 label → "possibly folklore, not searched".
- Script after the audit: 37 PASS, 0 FAIL (same count; three labels/quantities changed, .out regenerated).

