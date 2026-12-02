# Route card H: approximants of growing level for Λ (Λ_R), and whether the residual can have rigid additive twists (2026-12-02, helper agent)

Bounded attempt. The twin prime conjecture stays OPEN. Nothing here breaks parity or proves anything about twin
primes. Labels: Computed / Proved here / Literature / Claimed / Open / Heuristic, as in the project rules. Audited
2026-12-02 (notes/parity-attempts/2026-12-02-growing-level-audit.md); changes are marked [corrected in audit] and
listed at the end.

**Classification: located.** This is a no-go for the natural class 𝒟(D) of divisor-sum approximants
A(n) = Σ_{d|n, d≤D} a_d, with level D ≤ X^{1−ε} and coefficients of polynomial size:
- at every fixed modulus q ≥ 3 the residual Λ − A has the same additive-twist variance as Λ, up to O(X^{−B}), so it
  is not rigid (H4, relative to card F's P3);
- at level R, the cross term of any A ∈ 𝒟(R) is *identical* for the sieve sequence Λ(n+2) and for an explicit
  twin-free fake supported, among R-rough n, on n = p₁p₂ (H6, x^{1/3} < R < x^{1/2}). This is exact and
  unconditional but cheap: level-R data cannot see how mass is spread over the R-rough integers. It is a trivial
  Selberg-type fake, not Selberg's example, which needs level x^{1−ε} (paper §2.1). [corrected in audit]

The decomposition of Σ Λ(n)Λ(n+2) via Λ_R leaves Σ E_R(n)E_R(n+2), and "this is o(N)" is equivalent to HL(2). That
equivalence is a formal identity (H2), not a deep statement. The results are elementary bookkeeping plus
literature, and possibly folklore (not searched). **Twins untouched.**

Summary:
1. Proved here (elementary). Λ_R(n) = log R on every R-rough n, and Λ_R(n) = Λ(n) for 2 ≤ n ≤ R. So Λ_R cannot tell
   a prime p > R from p₁p₂ with p_i > R, and Λ_R = Λ on [2, x] once R ≥ x (H1). Computed (exact).
2. Literature + Proved here. For N^ε ≤ R ≤ N^{1/2−ε}, Goldston–Yıldırım give every term except Σ E_R E_R(+2). So
   HL(2) ⟺ Σ_{n≤N} E_R(n)E_R(n+2) = o(N). EH extends the mixed terms to R ≤ N^{1−ε} but not the pure term (H2).
3. Proved here, relative to the PNT and Graham's estimate as quoted by GY: ‖E_R‖² = N log(N/R) + O(N). Computed:
   ‖E_R‖² ≈ N(log(N/R) − 1.607). Cauchy–Schwarz therefore loses a factor log N for every R ≤ N^{1−ε} (H3).
4. Proved here (Poisson summation; elementary). Every A ∈ 𝒟(D) with qD ≤ X^{1−ε} and polynomially bounded
   coefficients is rigid at modulus q: its twist at a/q does not depend on a with (a, q) = 1, up to O(X^{−B}) [corrected in audit]. For Λ_R, the a-independent value reproduces the major-arc main
   term μ(q)/φ(q)·Xŵ(0) (via GY Lemma 2.1). Hence √Var_a of the twists of Λ − A equals √Var_a of the twists of Λ up
   to O(X^{−B}). Growing R changes only the principal-character part (H4).
5. Proved here, modulo a standard Voronoi bound that was not re-read: the same holds for automorphic approximants of
   conductor M with Mq² ≤ X^{1−ε} (H5). In general, a residual that is rigid at q forces A to reproduce Ψ_w(X, χ)
   to square-root accuracy, i.e. A must "contain the zeros of L(s, χ)" (Proved here, formal).
6. Proved here (exact; Computed). The parity fake: Σ g(n)Λ_R(n) = Σ Λ(n+2)Λ_R(n) exactly, while Σ g(n)Λ(n) =
   0.0006x against 1.3128x at x = 10⁶ (H6). All twin information lives in the residual pairing Σ a_n E_R(n).
7. Proved here (Parseval) + Heuristic. Even the suggested success criterion, (i) plus (ii), would not suffice. Rigid
   twists at q ≤ R control only major arcs; the minor arcs contribute up to ‖E_R‖² ≍ N log(N/R) (H7).

**First unresolved implication (Open).** Is there a family A_X satisfying both of the following?
- (a) Σ_n A_X(n)χ(n)w(n/X) = Ψ_w(X, χ) + O(X^{1/2−η}) for every χ mod q and every fixed q ≥ 3. This is necessary
  for a rigid residual, and it forces "level" ≥ X^{1−o(1)} in the sense of H4/H5.
- (b) Σ_{n≤X} A_X(n)A_X(n+2) can be evaluated.

Inside the Λ_R family, (a) fails for R ≤ X^{1−ε}/q (H4) and holds for R ≥ 2X + 2, where A = Λ on the range and
(b) is the twin problem. For X^{1−o(1)} ≤ R < 2X it is not settled here: then E_R(n) = Σ_{d|n, d>R} μ(d)log(R/d)
is a sum over complementary divisors e = n/d < n/R, and (a) would need χ-twisted sums of μ at scale X/e to be
O(X^{1/2−η}). That is expected to be false but is not proved here (Open here). [corrected in audit]
(b) is given by the sources read only for R ≤ X^{1/2−ε}; [GY] p. 4 mentions an unpublished O(R^{2−δ}) error term,
which would reach slightly beyond X^{1/2} [corrected in audit]. For X^{1/2} < R < X even the pure divisor-sum correlation
Σ Λ_R(n)Λ_R(n+2) is not covered by the sources read (Open; not searched). Proving (b) there would still say nothing
about twins (H6, H7).

## Question
Card F (2026-12-02-shifted-convolutions.md, scope paragraph after P2 and audit item 6) excluded approximants of
growing level such as Λ_R(n) = Σ_{d|n, d≤R} μ(d) log(R/d), R = X^θ. Its P3 showed that Λ and Λ − A, for fixed
finite-rank automorphic A, have non-rigid additive twists. Here:
- Can a growing-level approximant A_R make Σ Λ(n)Λ(n+2) computable up to a residual whose additive twists are rigid,
  so that a spectral or Voronoi mechanism could act on it?
- If not, where exactly does it fail?
- How does the failure relate to the parity barrier?

## Criteria (fixed before work)
- **SUCCESS:** an explicit growing-level A_R with (i) Σ A_R(n)A_R(n+2) and the cross terms computable, and (ii) the
  residual Λ − A_R rigid at every modulus q ≤ R. "Rigid" means Var_a Σ_n (Λ − A_R)(n)e(an/q)w(n/X) = O(X^{1−η}) for
  some η > 0, as in card F. (Note added after the work: by H7 this would not even suffice for twins.)
- **NO-GO:** a proof that (ii) fails for every A_R in a natural class, or that (ii) would itself need a twin-type or
  zero-type input.

## Sources read
PDFs were fetched from arxiv.org/pdf into the scratch directory
/tmp/claude-0/-home-user-twin-primes/44b588ed-d0d8-5fd7-bab5-ae19b5092537/scratchpad/lit/. They were read with
pdftotext and are not committed.

- **[GY]** D. A. Goldston, C. Y. Yıldırım, *Higher correlations of divisor sums related to primes I: triple
  correlations*, arXiv:math/0111212v1, SHA-256 a2a867d18cbdfb31ef5765b9fa8900f0c746d70568e332eecb1c3cabd22df5f5.
  - p. 1: (1.1), the definition of Λ_R.
  - p. 2: "We can not compute correlations which contain a factor Λ(n)Λ(n+k), k ≠ 0, without knowledge about prime
    twins"; mixed correlations "can only be calculated for shorter divisor sums than the pure correlations"; EH
    "eliminate[s] this latter problem".
  - p. 4: Thm 1.1. For k ≤ 3, max|j_i| ≪ R^ε and R ≫ N^ε: S_k = (C_k(a)S(j) + o(1))N(log R)^{k−r} + O(R^k), with
    C₂(2) = C₂(1,1) = 1. Also on p. 4: O(R²) was improved to O(R^{2−δ}) for k = 2 ("unpublished"), and Graham removed
    O(R²) for S₂(N, (0), (2)).
  - p. 6: "provided n + j > R and n + j ≠ p^m for some m ≥ 2 and p < R, Λ_R(n+j)^a Λ(n+j) = (log R)^a Λ(n+j)".
  - p. 7: (1.30), the level ϑ (BV gives ϑ = 1/2; EH is ϑ = 1). Thm 1.3. Thm 1.4: for 2 ≤ k ≤ 3, max|j_i| ≪ R^ε and
    N^ε ≪ R ≪ N^{ϑ/(k−1)−ε}, S̃_k = (S(j) + o(1))N(log R)^{k−r}. For k = 2 this gives Σ Λ_R(n+j₁)Λ(n+j₂) ~ S(j)N
    for R ≪ N^{ϑ−ε}.
  - p. 8: the Bombieri–Davenport positivity (1.33).
  - p. 13: Lemma 2.1, Σ_{d≤R, (d,k)=1} μ(d)φ_j(d)^{−1} log(R/d) = S_{j+1}(k) + O(e^{−c₁√log R}), with S₁(k) = k/φ(k)
    and S₂ the twin singular series.
  - p. 26: Thm 5.1. S₂(0) = N log R + O(N) + O(R²), and S₂(k) = S(k)N + O(…) + O(R²); "Graham [13] has proved (5.3)
    for 1 ≤ R ≤ N with the error term O(R²) removed".
- **[GPY]** D. A. Goldston, J. Pintz, C. Y. Yıldırım, *Primes in tuples I*, arXiv:math/0508185v1, SHA-256
  37e839fe1b23f237d7ef01234cbe65a2ec470617ff10b423ffb2fb28e7418567.
  - pp. 1–3: (1.3)–(1.4), the level of distribution.
  - p. 3: Question 2, "Is ϑ = 1/2 a true barrier …" (Soundararajan's notes are quoted there). Question 4: "Assuming
    the Elliott-Halberstam conjecture, can the twin prime conjecture be proved using the current approximations?"
  - p. 5: (2.5)–(2.7), and footnote 2: "Asymptotic results for the number of primes in tuples, unlike the existence
    result in Theorem 1, are beyond the reach of our method."
  - p. 7: Prop. 1, pure correlations for R ≪ N^{1/2}(log N)^{−4M}.
  - pp. 7–8: Prop. 2, mixed correlations with θ(n + h₀) for R ≪ N^{1/4}(log N)^{−B(M)}, or R ≪ N^{ϑ/2−ε} at level ϑ.
- **Project:** papers/parity-barrier/main.tex (v1.1 frozen): §2.1 (Selberg's example, FI98 pp. 1044–1045), §2.2
  with Remark rem:meta, Prop. prop:B-parity, and the paragraph after Prop. prop:bomb-twin (the twin analogue
  Λ(n+2)(1 + λ(n)), "Open"). Card F (P2, P3, audit items 2, 3, 6, 9).
- **Downloaded, not read, not used:**
  - GY III, arXiv:math/0209102v1, SHA-256 6be1422119bf78f43ea265da70bc73ce6b952ca07560f80b5105d96a81eca66f.
  - GY II, arXiv:math/0412366v1, SHA-256 edbe0a686cab8d386d20781b0aff362edca99c8688aa713e31cf5bcf74c72443.
- **Not opened:**
  - S. Graham, *An asymptotic estimate related to Selberg's sieve*, J. Number Theory 10 (1978) 83–94. Not on arXiv;
    only as quoted in [GY] pp. 4, 26.
  - Bombieri–Davenport 1966: only via [GY] p. 8.
  - Soundararajan's notes: only via [GPY] p. 3.
  - The PNT in progressions, the explicit formula and the Voronoi/approximate functional equation for GL(2): standard,
    not re-read; flagged where used.
- The search for GY I was one arXiv title search (arxiv.org/search). There were no access failures.

## Findings

**H1 (Proved here, elementary; Computed exact, §A1). Pointwise structure of Λ_R.**
- (a) If every prime factor of n exceeds R (n R-rough, n = 1 included), then the only divisor d ≤ R is d = 1, so
  Λ_R(n) = log R.
- (b) If 2 ≤ n ≤ R, every divisor is ≤ R, so Λ_R(n) = Σ_{d|n} μ(d) log(R/d) = Λ(n).
- (c) Λ_R(p^k) = log min(p, R).
- Hence E_R := Λ − Λ_R satisfies:
  - E_R(p^k) = log⁺(p/R);
  - E_R(n) = −Λ_R(n) when n is not a prime power, in particular −log R on R-rough composites;
  - E_R ≡ 0 on [2, x] once R ≥ x.
- Parity reading: Λ_R gives the same value log R to a prime p > R and to p₁p₂ with p_i > R (λ = −1 against λ = +1).
  This is the pointwise form of the blindness used in H6.
- §A1 checks (a) and (b) symbolically: Λ_R(n) = c(n) log R − log Q(n), with c ∈ Z and Q ∈ Q exact, for all
  n ≤ 30004 at R = 30000^{0.4}.

**H2 (Literature [GY] Thms 1.1, 1.4 + Proved here; a formal identity). The decomposition.** For any R,

  Σ_{n≤N} Λ(n)Λ(n+2) = Σ Λ_RΛ_R(+2) + Σ Λ_R E_R(+2) + Σ E_R Λ_R(+2) + Σ E_R E_R(+2)   (exact; §A2 in exact rationals).

- **Pure term.** [GY] Thm 1.1 with k = 2, j = (0, 2), a = (1, 1) gives Σ Λ_R(n)Λ_R(n+2) = (2C₂ + o(1))N + O(R²) for
  R ≫ N^ε. This is an asymptotic for R ≤ N^{1/2−ε}. EH plays no role, since the sum involves no primes.
- **Cross terms.** Σ Λ_R E_R(+2) = Σ Λ_R(n)Λ(n+2) − Σ Λ_RΛ_R(+2), and the mixed sums Σ Λ_R(n)Λ(n+2) (j = (0, 2)) and
  Σ Λ(n)Λ_R(n+2) (j = (2, 0)) are (2C₂ + o(1))N by [GY] Thm 1.4 for N^ε ≪ R ≪ N^{ϑ−ε}. BV gives ϑ = 1/2
  unconditionally; ϑ = 1 needs EH.
- Hence, for N^ε ≤ R ≤ N^{1/2−ε}, unconditionally:

    Σ_{n≤N} E_R(n)E_R(n+2) = Σ_{n≤N} Λ(n)Λ(n+2) − (2C₂ + o(1))N,   so HL(2) ⟺ Σ E_R E_R(+2) = o(N).

- This is a tautology of the same kind as card F's P2 (the A-terms are known). It is recorded only to fix the
  ranges. Under EH the cross terms extend to R ≤ N^{1−ε}, but the pure term does not by these sources: [GY] p. 4
  mentions only an unpublished O(R^{2−δ}).
- Computed (§B): Σ Λ_RΛ_R(+2) = x·T_R(2) + O(R²), with |difference| ≤ 57 for θ ≤ 0.4 (x = 10⁶, 10⁷). Here
  T_R(2) = Σ_{d,e≤R, (d,e)|2} μ(d)μ(e) log(R/d) log(R/e)/[d,e]. At R = x^{0.6} the difference is −705 (x = 10⁶) and
  2426 ≈ 2.4·10⁻⁴x (x = 10⁷), not ≤ 120 as first stated; there R² > x, so O(R²) is vacuous. This proves nothing
  beyond x^{1/2}. [corrected in audit]
- Support split (exact, §A2): the twin part of Σ E_R E_R(+2) is Σ_{p, p+2 prime, p > R} log(p/R) log((p+2)/R). The
  residual sum is a weighted twin count minus prime/composite and composite/composite pieces (0.365x against
  −0.385x at x = 2·10⁴). The twin problem is visibly unchanged.

**H3 (Proved here, relative to the PNT, [GY] p. 6, and Graham's (5.3) as quoted in [GY] p. 26; Computed). Size of
the residual.** For N^ε ≤ R ≤ N:

  ‖E_R‖² = Σ Λ² − 2 Σ ΛΛ_R + Σ Λ_R² = (N log N − N) − 2(N log R + O(N)) + (N log R + O(N)) + o(N) = N log(N/R) + O(N).

The middle sum is ΣΛΛ_R = log R·(ψ(N) − ψ(R)) + Σ_{p≤R} log²p + O(√N log²N), by H1(c). Here ψ(N) − N = o(N/log N).

Computed (§B, θ ≤ 0.4): ‖E_R‖²/N = log(N/R) − 1 + c_R to within 0.011, with c_R := T_R(0) − log R →
approximately −0.607 (−0.6034, −0.6066, −0.6068 at R = 10³, 10⁴, 2·10⁴). The limit's closed form was not derived.
This form rests on Σ Λ_R² = N·T_R(0) + O(R²), so it is meaningful only for R ≤ N^{1/2−ε}. It cannot hold up to
R = N, where it would be negative; at θ = 0.8, x = 10⁶ it gives 1.156 against 1.302 observed. [corrected in audit]

So Cauchy–Schwarz gives |Σ E_R E_R(+2)| ≤ ‖E_R‖² ≍ (1 − θ)N log N for R = N^θ, θ < 1. It is never o(N) for R ≤ N^{1−ε}. For
R ≥ N + 2, E_R vanishes on [2, N + 2] (H1(b)) and Σ_{n≤N} E_R(n)E_R(n+2) = 0 [corrected in audit]. Observed: |Σ E_R E_R(+2)| ≤ 0.018‖E_R‖² for θ ∈ {0.2, 0.3, 0.4}. Unlike the Bombieri–Davenport
setting ([GY] (1.33), p. 8), a fixed shift has no positivity to exploit.

**H4 (Proved here, Poisson summation; uses card F's P3). Divisor-sum approximants are rigid, so their residuals
inherit Λ's non-rigidity.**

Let w ∈ C_c^∞(1, 2), and let A(n) = Σ_{d|n, d≤D} a_d with |a_d| ≤ X^C (a_d may depend on X). Then

  S_A(a/q) := Σ_n A(n)w(n/X)e(an/q) = Σ_{d≤D} a_d Σ_m e(adm/q) w(dm/X).

By Poisson, Σ_m e(βm)w(dm/X) = (X/d) Σ_k ŵ((k − β)X/d).
- Take (a, q) = 1. Then β = ad/q is an integer iff q | d [corrected in audit]. For (a, q) > 1 the twist does depend on a (audit
  check at q = 30), but Var_a runs over reduced a only.
- If q | d, this is (X/d)ŵ(0) + O(X^{−B}) when X/d ≥ X^ε.
- If q ∤ d, then |k − β| ≥ 1/q for all k, and the sum is O_B((X/d)(dq/X)^B) = O(X^{−B}) once dq ≤ X^{1−ε}.

Hence, for qD ≤ X^{1−ε},

  S_A(a/q) = Xŵ(0) Σ_{d≤D, q|d} a_d/d + O_B(X^{−B}),   independent of a with (a, q) = 1.

So A is rigid at q. For the residual E = Λ − A, Minkowski's inequality gives
|√Var_a S_E(a/q) − √Var_a S_Λ(a/q)| = O(X^{−B}). By card F's P3 (completed in its audit for every q ≥ 3),
Var_a S_Λ(a/q) ≠ O(X^{1−η}) for every fixed q ≥ 3 and η > 0. Therefore:

- **(ii) fails for every family A_X ∈ 𝒟(X^{1−ε}) with polynomially bounded coefficients, at every fixed q ≥ 3.** This
  includes Λ_R for every R ≤ X^{1−2ε}, Selberg weights (Σ_{d|n, d≤D} λ_d)² (level D², so D² ≤ X^{1−ε} [corrected in audit]), and
  any other sieve weight of level ≤ X^{1−ε}.
  The no-go criterion is met for this class.
- Uniformly in q: for qD ≤ X^{1−ε}, rigidity of E at q is *equivalent* to rigidity of Λ at q. Proving
  non-rigidity of Λ uniformly in growing q (a lower bound for (q/φ(q)²)Σ_χ |Ψ_w(X, χ)|² per q) is not done here
  (Open here). It is not needed for the no-go, which uses one fixed q.
- **Major arcs.** For A = Λ_R and q ≤ R, Σ_{d≤R, q|d} μ(d) log(R/d)/d = (μ(q)/q) Σ_{m≤R/q, (m,q)=1} μ(m)/m ·
  log((R/q)/m). By [GY] Lemma 2.1 (j = 0, k = q, log q ≪ log(R/q)) this is μ(q)/φ(q) + O(e^{−c√log(R/q)}). So
  Λ_R reproduces the Ramanujan-sum main term μ(q)/φ(q)·Xŵ(0) of Λ (the latter by the PNT in progressions, standard,
  not re-read). For q > R, Λ_R has no main term at a/q.
- **What growing R changes:** only the principal-character (mean) part. The non-principal character parts of E_R
  are those of Λ up to O(X^{−B}) while qR ≤ X^{1−ε} [corrected in audit].
- Computed (§C, X = 10⁶): Var_a(Λ_R)/Var_a(Λ) < 10⁻⁸ and |Var_a(E_R)/Var_a(Λ) − 1| < 10⁻³ whenever qR ≤ X^{0.8}. The
  mean of Λ_R equals Xŵ(0)G_R(q) to within 10⁻⁶·Xŵ(0) (absolute, not relative) [corrected in audit]. G_R(q)φ(q)/μ(q) − 1 → 0 for
  q ∈ {3, 5, 7, 30, 210}: at q = 210 it is −0.64, −0.21, −0.050, −9.9·10⁻³, −1.7·10⁻³ at R = 10³, …, 10⁷. The
  script now tests decay by a factor ≥ 10 from R = 10³ to 10⁶ rather than an absolute 10⁻² threshold [corrected in audit].
- Leakage control: once qR > 3X, Λ_R's own twists are no longer negligible (Var ratio 0.04–0.12 at qR/X ≈ 3–10).
  Var_a(E_R) then drops to 0.78–0.89 of Var_a(Λ): Λ_R begins to capture a fraction of Λ's minor-arc variance
  (Computed; Heuristic reading: the small-prime sieve structure). It does not make E_R rigid.
- Var_a(E_R), summed over the 53 primes q ∈ [100, 400], grows like X^{0.99} (X = 2.5·10⁵ → 10⁶, θ = 0.4). The
  random ±1 control gives X^{1.01}. This is consistent with the predicted exponent 1. A two-point finite-X exponent
  cannot certify non-rigidity, since an exponent 1 − η is rigid [corrected in audit].

**H5 (Proved here, formal; plus a conditional extension). What a rigid residual would need.**
- (Formal.) Card F's P3 step 1 gives Var_a S_E(a/q) ≥ (q/φ(q)²)|Σ_n E(n)χ(n)w(n/X)|² for primitive χ mod q (with the
  imprimitive variant of its audit for q ≡ 2 mod 4). So rigidity of E = Λ − A_X at q implies
  Σ A_X(n)χ(n)w(n/X) = Ψ_w(X, χ) + O(X^{1/2−η/2}).
- By the explicit formula (standard, not re-read), Ψ_w(X, χ) = −Σ_ρ w̃(ρ)X^ρ + O(log X). A_X must therefore encode
  the zeros of L(s, χ) to square-root accuracy.
- Λ_R with R ≥ 2X + 2 does this trivially (H1(b)); no divisor-sum A of level ≤ X^{1−ε} can (H4).
- (Conditional extension.) Let A = Σ_j c_jλ_{φ_j}, with automorphic coefficients of conductor ≤ M, polynomially many
  terms and polynomially bounded c_j. The smooth χ-twisted sum of λ_φ is O(X^{−B}) when the conductor of φ ⊗ χ
  (≤ Mq²) is ≤ X^{1−ε}, by the approximate functional equation / Voronoi (standard, NOT re-read here; Claimed as
  standard). The conclusion of H4 then holds for Mq² ≤ X^{1−ε}. This is for cusp forms. Eisenstein components such as
  τ have a polar term, but its value at a/q depends only on q (Estermann; not re-read), so it is a-independent [corrected in audit].
- An approximant built from automorphic data of level ≤ R ≤ X^{1−ε} with a rigid residual at small q would contradict
  this. So "growing automorphic level" does not help unless the level reaches X.

**H6 (Proved here, exact and unconditional at level R; Computed §A3). The parity fake for the approximant route.**
This is a cheap Selberg-type fake at the level the Λ_R route actually uses. It is much weaker than the project's
Selberg example (paper §2.1, FI98 pp. 1044–1045) and the twin analogue Λ(n+2)(1 + λ(n)) after Prop. prop:bomb-twin,
which concern level x^{1−ε} [corrected in audit].

Let a_n ≥ 0 be supported on [1, x], let 𝒮 be the set of R-rough n ∈ (1, x], and suppose Σ_{𝒮 composite} a_n > 0.
Put g = a off 𝒮, g = c·a on 𝒮-composites, and g = 0 on primes in 𝒮, with c = Σ_𝒮 a_n / Σ_{𝒮 comp} a_n. Then:
- (i) A_d(g) := Σ_{d|n} g(n) = A_d(a) for every d ≤ R. No 1 < d ≤ R divides an element of 𝒮, and c fixes d = 1.
- (ii) Σ g(n)A(n) = Σ a_n A(n) for every A ∈ 𝒟(R), since A is a combination of the 1_{d|n}, d ≤ R. In
  particular this holds for Λ_R.
- (iii) g vanishes on the primes > R.
- (iv) If R > x^{1/3}, every 𝒮-composite is p₁p₂ with p_i > R (λ = +1). On 𝒮, g is Selberg's (1 + λ)/2-type weight.
- If Σ_{𝒮 comp} a_n = 0 but 𝒮 has composites, spread the mass Σ_𝒮 a_n over them instead; (i)–(iii) still hold.
  𝒮 has composites ≤ x only when R < x^{1/2} (audit check: 19971 at R = x^{0.4}, 366 at x^{0.49}, 0 at x^{0.5}). For
  R ≥ x^{1/2} the only R-rough place left in [1, x] is n = 1, and the "fake" just moves the prime mass there. [corrected in audit]
- The fake is a support redistribution: any reweighting on 𝒮 that keeps Σ_𝒮 works. Here c = 10180/2028 ≈ 5.0, not
  Selberg's factor 2. The λ = +1 reading in (iv) is automatic for x^{1/3} < R < x^{1/2}. [corrected in audit]

Take a_n = Λ(n+2) and the half-decomposition Σ a_nΛ(n) = Σ a_nΛ_R(n) + Σ a_n E_R(n):
- The Λ_R part is the same for a and g. It is ≈ 2C₂x by [GY] Thm 1.4 for R ≤ x^{1/2−ε}.
- The twin sums are Σ a_nΛ(n) ≈ HL and Σ g(n)Λ(n) = O(R log x) (twins ≤ R and prime powers p^k ≤ x with
  p ≤ R) [corrected in audit].
- So all twin information sits in the residual pairing Σ a_n E_R(n).
- Computed at x = 10⁶, R = x^{0.4}:
  - exact equality of A_d for all d ≤ 251 (1_P weights, rationals);
  - Σ Λ(n+2)Λ_R(n)/x = 1.3394 for both a and g;
  - Σ Λ(n+2)Λ(n)/x = 1.3128 against 0.0006 for the fake;
  - negative control: moving the same mass onto even n changes A₂.
- Scope: this matches only level-R data and costs nothing. For data of level D ∈ (R, x^{1−ε}], and for the Type I
  data with λ-twists, the matching is the heuristic of paper §2.2 step 4 and Remark rem:meta, and Open after Prop.
  prop:bomb-twin. Not re-proved here. Bilinear (Type II) data are where the paper locates the parity information
  (Prop. prop:B-parity). Approximant routes do not use such data.

**H7 (Proved here: orthogonality [corrected in audit]; Heuristic: reading). Even success would not suffice.** With S_E(α) = Σ_{n≤N+2} E(n)e(nα),

  Σ_{n≤N} E(n)E(n+2) = ∫₀¹ |S_E(α)|² e(−2α) dα   (exactly).

Rigid twists at all q ≤ R control at most the arcs near a/q with q ≤ R. Even that is generous: rigidity concerns
S_E at the points a/q, not on arcs around them, and the variance in a, not the mean; the circle method needs
S_E(a/q + β) for small β [corrected in audit]. The complement is bounded only by
∫|S_E|² = ‖E‖² ≍ N log(N/R) (H3). So (i) + (ii) of the success criterion would leave the minor-arc contribution,
which is the binary (twin) circle-method obstruction (Heuristic; standard picture, no source read for it here). The
criterion was too weak as a success criterion. As a no-go target it is still meaningful, and it is met for 𝒟(X^{1−ε})
(H4).

## Computation (Computed)
`code/parity/growing_level_check.py` uses numpy plus the standard library. It runs under `/usr/bin/python3 -I`
and `python3.13 -I` in about 6–8 s: **58 PASS, 0 FAIL** (59 before the audit; one post-hoc check is now printed only) [corrected in audit]. Output is in `code/parity/growing_level_check.out`.
- **§A (exact).**
  - H1(a), (b), symbolically for n ≤ 30004.
  - The four-term identity in exact rationals (x = 2·10⁴).
  - E_R(p) = log p − log R exactly, and the support split.
  - The H6 fake, with exact equality of every A_d, d ≤ R (Fractions), 0 twins above R, and the negative control.
- **§B (x = 10⁶, 10⁷; θ ∈ {0.2, 0.3, 0.4} checked, θ ∈ {0.5, 0.6, 0.8} printed only).**
  - Pure sum against x·T_R(2), within 3R².
  - Pure sum against 2C₂: printed only (the former "within 2% once R ≥ 500" check admitted one case and was gated
    after seeing the data) [corrected in audit]. Convergence of T_R(2) → 2C₂: 1.4075, 1.3294, 1.3204, 1.3202 at
    R = 10², 10³, 10⁴, 2·10⁴.
  - Mixed sums against M̃_R = Σ_{d≤R odd} μ(d) log(R/d)/φ(d) (→ 2C₂ by [GY] Lemma 2.1, j = 1), within 0.02.
  - Σ Λ_R² against x·T_R(0) + O(R²).
  - ‖E_R‖² against log(x/R) − 1 + c_R.
  - Σ E_R E_R(+2) against Σ ΛΛ(+2) − (2M̃_R − T_R(2))x.
  - Cauchy–Schwarz ratio.
  - Negative control: the shift-1 pure sum is not near 2C₂ (S(1) = 0).
- **§C (X = 10⁶; θ ∈ {0.3, 0.4, 0.5}; q ∈ {3, 4, 5, 7, 12, 30, 101, 210, 1009, 3001, 9973}).** The H4 numbers above.
  Random ±1 control.
- Weak spots:
  - The finite-x checks illustrate; they prove nothing asymptotic.
  - The 2C₂ comparison is only meaningful for large R, because T_R(2) converges slowly; it is printed, not tested.
  - The C1 major-arc check is a scale-free decay test; it replaced an absolute 10⁻² threshold that q = 210 passed
    by 1% [corrected in audit].
  - The §B check of Σ E_R E_R(+2) is implied by the pure and mixed checks via the exact four-term identity; it is
    not independent evidence [corrected in audit].
  - The EH-range numbers (θ ≥ 0.5) test nothing conditional.

## Overlap with existing cards
- **Card F (2026-12-02 shifted convolutions).** H2 is its P2 tautology for the Λ_R family, with ranges from [GY]. H4
  is new to the project (an elementary Poisson computation, probably folklore) [corrected in audit]: it extends P3 from fixed A ∈ 𝒜₀ to all divisor-sum approximants of level ≤ X^{1−ε}, via Poisson rather
  than the Mellin pole argument, with uniformity for qD ≤ X^{1−ε}. H5's conditional extension covers growing
  automorphic level. This answers the divisor-sum (Λ_R) part of F's audit item 6, and conditionally
  the bounded-conductor automorphic part. Dilates 1_{d|n}τ(n/d), r₂ and mixed τ×cusp are not treated explicitly [corrected in audit].
- **2026-11-15 Bombieri level alone / paper Prop. prop:bomb-twin.** Same phenomenon at level x^{1−ε} under EH: the
  level of distribution fixes the sum and not the prime/P₂ split. H6 is the unconditional, exact version at level
  R, specialised to the Λ_R cross term.
- **2026-12-01 f2-structure.** Its fake f*(n) = −λ(n+2) matches fixed-residue Type I data by the PNT for λ. H6's fake
  instead matches all divisor data of level ≤ R exactly and is twin-free.
- **2026-11-18 pair-correlation variance.** GY's moments M_k(N, h, ψ_R) and (1.33) are the approximant side of the
  Goldston–Montgomery picture used there. No duplication.
- **2026-11-21 Linnik ladder, 2026-11-22 level ladder.** The level ladder concerns sieve levels beyond 1/2 for
  β-sieve weights. H2's "pure term beyond N^{1/2}" is a different (divisor-correlation) question and is left Open.

## Files
- `notes/parity-attempts/2026-12-02-growing-level.md` (this card).
- `code/parity/growing_level_check.py`, SHA-256 f8696d4813d5735eefd0be9bc6b69c9cad4a68999531fbd5dbc80302596d6b9a (after audit).
- `code/parity/growing_level_check.out`, SHA-256 70d7a055695ce7e26a798d7112c9fcaa20d76e7c28f0f53ea63e70b045918f47 (after audit).
- `notes/parity-attempts/2026-12-02-growing-level-audit.md` (audit).
- README index not edited (helper instruction).

## Honesty notes
- H1–H7 are elementary and probably folklore. No literature search for prior statements was made.
- H3 uses Graham's theorem only as quoted by [GY]. Graham's paper was not opened, and the constant c_R ≈ −0.607 is
  Computed only.
- H4 relies on card F's P3 (as audited) for the fixed-q Ω-result. Uniform-in-q non-rigidity is not proved.
- H5's automorphic extension uses a standard Voronoi / approximate-functional-equation bound that was not re-read.
- H6 is exact but cheap: it matches only level-R data. The level-x^{1−ε} version is the paper's heuristic and is
  not proved here.
- H7's minor-arc reading is Heuristic.
- No statement here bears on the truth of the twin prime conjecture. Twins untouched.

## Audit corrections (2026-12-02, fresh-context audit)
Full audit: notes/parity-attempts/2026-12-02-growing-level-audit.md (2 errors, 4 gaps, 5 overstatements, 7 slips,
4 style). Classification **located** stands; twins untouched. Changes made above, each marked [corrected in audit]:
1. (error) H2: the claim "|difference| ≤ 120 at R = x^{0.6}, x = 10⁷" was false (2426; −705 at x = 10⁶). Now
   ≤ 57 for θ ≤ 0.4, with the θ = 0.6 values stated and O(R²) noted as vacuous there.
2. (error) H6: the fallback "put mass on the 𝒮-composites" fails for R ≥ x^{1/2}, where there are none.
   Stated, with the degenerate n = 1 version.
3. (gap) First unresolved implication: "(a) holds only when R ≥ 2X + 2" was unproved for X^{1−o(1)} ≤ R < 2X.
   Now: fails for R ≤ X^{1−ε}/q, holds for R ≥ 2X + 2, Open in between.
4. (gap) H3: the c_R form is restricted to R ≤ N^{1/2−ε}. "At R = N only O(N)" replaced by "Σ E_R E_R(+2) = 0
   for R ≥ N + 2".
5. (gap) H7: rigidity is at the points a/q and about the variance, not on arcs. H5: the Eisenstein (polar) case
   is now noted.
6. (overstatement) "Selberg's example at level R" is now "a trivial Selberg-type fake" (c ≈ 5, not 2; the λ = +1
   reading only for x^{1/3} < R < x^{1/2}). "H4 is new" is now "new to the project, probably folklore". "Answers
   F's item 6" is restricted to the divisor-sum part. "(b) known only for R ≤ X^{1/2−ε}" is now "by the sources
   read". C5 no longer claims to certify non-rigidity.
7. (slips) (a, q) = 1 made explicit in H4. Selberg weights have level D². "Exactly" is now "up to O(X^{−B})".
   "Relative accuracy" is now absolute. Σ g(n)Λ(n) = O(R log x). Script comment 61.6 → 61.8.
8. (script) Three post-hoc checks were judged and revised:
   - The finite-R main terms M̃_R and T_R(2) are a priori and legitimate (re-derived and cross-checked
     independently).
   - The "within 2% of 2C₂, R ≥ 500" check (one qualifying case) is now print-only.
   - The C1 absolute 10⁻² threshold (q = 210 passed by 1%) is now a scale-free decay test. R = 10⁷ is added: 1.7·10⁻³
     at q = 210.
   - C5's window [0.8, 1.3], labelled "not rigid", is now |e − 1| ≤ 0.1, labelled as illustration.
   - Re-run: 58 PASS, 0 FAIL; .out regenerated.

