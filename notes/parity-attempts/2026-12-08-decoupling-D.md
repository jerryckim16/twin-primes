# Decoupling inequality (D) for 𝒱₁ = 𝒰₁ + span{τ(n), τ(n+2)} (2026-12-08, Session 89)

Bounded attempt, one session (about 1.5 h), on the parity-queue item stated in the "First unresolved implication"
section of `2026-12-07-p4-at-tau.md`. This is a model problem. The twin prime conjecture is OPEN. Nothing here
proves anything about twins or gets round parity. Labels: Proved here (possibly folklore, not searched) / Computed
(script) / Literature / Heuristic / Open. Script: `code/parity/decoupling_D_check.py`, output
`code/parity/decoupling_D_check.out` (**33 PASS, 0 FAIL, about 110 s wall**, 4 of the PASS lines are controls that fail as required; numpy only, deterministic; scipy is absent, so the LPs use the phase-1 simplex of `p4_tau_check.py`, and every counted LP answer is verified in exact rationals).

## Mechanism
- One more test function. Theorem A of the P4-at-τ card detected τ with the mod-4 tests. Those fail here, because
  σ(n)/n also feels 4 | n. This card uses h_q = 1_{q|n} − 1/q for one fixed large prime q (and h′_q = 1_{q|n+2} − 1/q).
- Multiplying by q moves σ(n)/n, φ(n)/n by a factor 1 ± O(1/q), and is invisible mod every other prime. So h_q
  sees the σ/φ part only at size O(1/q²) (Lemma Q).
- Multiplying by q doubles τ. So h_q sees τ(n) at size (log N)/q, and τ(n+2) only at size (log N)/q² (Lemma T).
- The σ/φ/n part is controlled by P4's clusters, read as a norm bound (Lemma N). A two-case split then gives (D).
- This is the card's suggestion "cofactors with versus without one extra prime factor", with one fixed prime q in
  place of a range (P, 2P].

## Success and no-go criteria (fixed before work)
- **Success:** a complete proof of (D) for 𝒱₁ for N ≥ N₀, or of the weaker conclusion
  Σ_{3≤n≤x} M ≤ o(x/log²x) for every M ∈ 𝒱₁ with M ≤ 0 off the twins; or an explicit counterexample family.
- **No-go:** the proof needs a parity-sensitive input, for example a lower bound for #{p : τ(p+2) small}, or the
  distribution of σ(p+2)/(p+2) along primes beyond Bombieri–Vinogradov-type averages. Then classify "located".

## Classification: **proved** (conditional only on card P's P4 steps (b)–(d), which are Proved there and audited)
(D) holds for 𝒱_k = 𝒰_k + span{τ(n), τ(n+2)}, every fixed k, with an effective but huge N₀(k). By L1 every
M ∈ 𝒱_k with M ≤ 0 at every non-twin 3 ≤ n ≤ x has Σ_{3≤n≤x} M ≤ 0 for x ≥ N₀(k). The no-go criterion is not met.
The inputs are π(y) = o(y), D(y) = y log y + O(y), Σ_{d≤y}1/d = log y + O(1), the Chinese remainder theorem, and P4's
clusters (Mertens and a Markov bound on even n). No input concerns the prime slice.

## Statements with proofs

Notation (as in the P4-at-τ card). N = ⌊x⌋, I = {3, …, N}, X = N − 2. 𝒯 = twins n ∈ I (n, n+2 prime; n + 2 may
exceed N), 𝒩 = I \ 𝒯, ρ = |𝒯|/X. E = average over 𝒩, E_𝒯 over 𝒯, E_I over I. t = n/N.
f₁ = σ(n)/n, f₂ = φ(n)/n, f₃ = σ(n+2)/(n+2), f₄ = φ(n+2)/(n+2); u = (u₁, v₁, u₂, v₂) = (f₁ − 1, 1 − f₂, f₃ − 1, 1 − f₄).
τ̃ = τ(n) − Eτ(n), τ̃₂ = τ(n+2) − Eτ(n+2).

**Reduction R (Proved here, trivial).** Let W_k be the real polynomials in (t, f₁, f₂, f₃, f₄) of degree ≤ 5k in t
and ≤ k in each fᵢ (dim W₁ = 6·16 = 96). Every Q ∈ 𝒰_k satisfies Q(n) = R(n/N, f(n)) for all n ≥ 1, for some R ∈ W_k
(coefficients depending on N). *Proof.* n^a σ^b φ^c σ(n+2)^d φ(n+2)^e = N^{a+b+c+d+e} t^{a+b+c}(t + 2/N)^{d+e}
f₁^b f₂^c f₃^d f₄^e. ∎ So it suffices to prove (D) for M = R(t, f) + bτ(n) + cτ(n+2), R ∈ W_k. ‖R‖ denotes the sum of
the absolute values of R's coefficients in the monomial basis t^a ∏ fᵢ^{eᵢ}.

**Lemma N (Proved here from card P, P4 (b)–(d); audited there).** There are C_W(k) and N₁(k) such that for N ≥ N₁ and
every R ∈ W_k: sup_K |R| ≤ C_W · E|R(t, f(n))|, where K = {t ∈ [0,1], u ∈ [0,1]⁴}. Also ‖R‖ ≤ C₁(k) sup_K |R|.
*Proof.* Take P4's block (y, 2y] with y = N/2, so t_P4 = n/y = 2t, and R is a polynomial of P4's tensor type in
(t_P4, u). P4 (b)–(c) give disjoint clusters C_i ⊂ 𝒩 ∩ (y, 2y], |C_i| ≥ δ₁y, such that any choice nᵢ ∈ Cᵢ is a
unisolvent node set with Lagrange bound sup_K Σ|ℓᵢ| ≤ Λ (P4's K = [0,2] × [0,1]⁴ in (t_P4, u) contains our K). So
|R(z)| ≤ Λ Σᵢ |R(nᵢ)| for z ∈ K and every choice. Averaging each nᵢ over Cᵢ gives
|R(z)| ≤ (Λ/(δ₁y)) Σ_{n∈𝒩} |R(n)| ≤ (2ΛX/(δ₁N))·E|R| ≤ (2Λ/δ₁)E|R|. The second claim is equivalence of norms on the
finite-dimensional W_k (K has non-empty interior). ∎
P4 uses only the absolute value of the Lagrange identity, so the two-sided form is the same argument.

**Lemma Q (Proved here).** Let q ≥ 5 be prime. There are B_q ≤ C₂(k)/q² and N₂(k, q) such that for N ≥ N₂ and every
R ∈ W_k: |E[R h_q]| ≤ (B_q + q^{−2})‖R‖, and the same for h′_q. Computed A1 (k = 1, N = 10⁶, q = 5..211).
*Proof (k = 1; general k identical with k copies of each divisor variable).* It suffices to treat a monomial
m = t^a ∏_{i∈S} fᵢ. Expand f₁ = Σ_{d|n} 1/d, f₂ = Σ_{d|n} μ(d)/d, and the same at n + 2. Then
∏_{i∈S} fᵢ(n) = Σ w(d)·1[D | n]·1[E | n+2], with |w(d)| ≤ 1/(d₁d₂d₃d₄), D = [d₁, d₂], E = [d₃, d₄] (unused dᵢ = 1).
- The set {n : D | n, E | n+2} is empty unless (D, E) | 2, and then it is one class mod [D, E]. Its density is
  δ₁(D, E) ≤ (D, E)/(DE) ≤ 2/(DE). With the extra condition q | n the density is δ_q(D, E).
- Σ_{n∈I} t^a over one class mod L equals N/(L(a+1)) + O(1). Summing the O(1) over dᵢ ≤ N + 2 costs
  O((log N)⁴/N) in the average. The tail of the absolutely convergent main sum (see below) is o(1).
- So E_I[m 1_{q|n}] − E_I[m]/q = (a+1)^{−1} Σ w(d)(δ_q − δ₁/q) + o(1).
- CRT: if q ∤ DE then δ_q = δ₁/q exactly. If q | D then δ_q = δ₁. If q | E then δ_q = 0 (q is odd and cannot divide
  both n and n+2). In all cases |δ_q − δ₁/q| ≤ δ₁ ≤ 2/(DE), and only tuples with q | DE contribute.
- Let S = Σ_{d₁,d₂} 1/(d₁d₂[d₁, d₂]) = ∏_p F_p, F_p = Σ_{e₁,e₂≥0} p^{−e₁−e₂−max(e₁,e₂)}. The number of pairs with
  max(e₁, e₂) = j is 2j + 1, so F_p − 1 ≤ Σ_{j≥1}(2j+1)p^{−2j} ≤ 4/p² for p ≥ 5, and S < ∞ (S ≈ 3.005, Info A).
  The sum restricted to q | D or q | E is ≤ 2(S² − S²/F_q²) = 2S²(1 − F_q^{−2}) =: B_q ≤ 16S²/q².
- Twins: E differs from E_I by ≤ (ρ/(1−ρ))(|E_I g| + |E_𝒯 g|). For g = m h_q, |g| ≤ 16 at twins, and
  E_I|m| ≤ 2S² + o(1) by the same expansion. So the change is o(1). ∎

**Lemma T (Proved here; Computed B1–B2).** For fixed prime q ≥ 5, as N → ∞:
E[τ̃ h_q] = (log N/q)(1 − 1/q) + o(log N) and E[τ̃₂ h_q] = −log N/q² + o(log N); symmetrically
E[τ̃₂ h′_q] = (log N/q)(1 − 1/q) + o(log N) and E[τ̃ h′_q] = −log N/q² + o(log N).
*Proof.* Use D(y) = Σ_{n≤y} τ(n) = Σ_{d≤y}⌊y/d⌋ = y log y + O(y) and Σ_{d≤y} 1/d = log y + O(1) (elementary).
- τ(qm) = 2τ(m) − τ(m/q), with τ(m/q) := 0 if q ∤ m (check on m = q^j r). So
  Σ_{n≤N, q|n} τ(n) = 2D(N/q) − D(N/q²) = (2/q − 1/q²) N log N + O_q(N). Subtract (1/q) D(N) = (1/q) N log N + O(N).
- Σ_{n≤N, q|n} τ(n+2) = Σ_{d≤N+2, q∤d} (N/(qd) + O(1)) = (N/q)(1 − 1/q) log N + O_q(N), since q | n forbids q | n+2.
  Subtract (1/q) Σ τ(n+2) = (1/q) N log N + O(N).
- Removing n = 1, 2 and the twins (τ = 2 there) changes the averages by O(ρ log N) = o(log N). Centring costs
  |Eτ|·|E h_q| = O(log N·(ρ + 1/N)) = o(log N). ∎

**L1 (from the P4-at-τ card, Proved there).** If M ≤ 0 on 𝒩, then Σ_I M ≤ X(−½E|Z| + ρ|E_𝒯Z|), Z = M − EM. So (D)
implies Σ_I M ≤ 0.

**Theorem D (Proved here, given Lemma N; possibly folklore, not searched).** For each k there is N₀(k) such that
for N ≥ N₀, every Q ∈ 𝒰_k and all real b, c, with M = Q + bτ(n) + cτ(n+2) and Z = M − EM:
E|Z| ≥ 2ρ|E_𝒯 Z|. Consequently every M ∈ 𝒱_k with M ≤ 0 at every non-twin 3 ≤ n ≤ x (in particular every
M ≤ 1_P(n)1_P(n+2) there) has Σ_{3≤n≤x} M ≤ 0 for x ≥ N₀(k).
*Proof.* By R, Q = R(t, f) with R ∈ W_k. Write Z = R₀ + bτ̃ + cτ̃₂ with R₀ = R − ER ∈ W_k. Put A = E|R₀| and
s = |b| + |c|. If A = s = 0 then Z = 0. For N large, Eτ(n), Eτ(n+2) ≤ log N + 2 (from D(y) and ρ → 0).
- *Twin side.* At a twin p, z*(p) = (p/N, 1/p, 1/p, 1/(p+2), 1/(p+2)) ∈ K and τ = 2. By Lemma N,
  |E_𝒯 Z| ≤ sup_K|R₀| + |b||2 − Eτ| + |c||2 − Eτ₂| ≤ C_W A + s(log N + 2).
- *Case 1: A ≥ 4s(log N + 2).* E|τ̃| ≤ 2Eτ, so E|Z| ≥ A − 2s(log N + 2) ≥ A/2. And 2ρ|E_𝒯Z| ≤ 2ρ(C_W + ¼)A ≤ A/2
  once ρ ≤ 1/(4C_W + 1).
- *Case 2: A < 4s(log N + 2) ≤ 5s log N.* Fix once and for all a prime q ≥ 5 with
  q ≥ 50·C₁C_W(C₂ + 1). Say |b| ≥ |c| (else use h′_q). Since |h_q| ≤ 1,
  E|Z| ≥ |E[Zh_q]| ≥ |b|(log N/q)(1 − 1/q) − |c| log N/q² − (B_q + q^{−2})‖R₀‖ − o(s log N)   (Lemmas T, Q)
       ≥ (s/2)(1 − 2/q)(log N)/q − (C₂ + 1)q^{−2}·C₁C_W·5s log N − o(s log N)   (Lemma N)
       ≥ (3/10 − 1/10)(s log N)/q − o(s log N) ≥ s log N/(6q).
  And 2ρ|E_𝒯Z| ≤ 2ρ(5C_W + 2)s log N ≤ s log N/(6q) once ρ is small.
- N₀ collects N₁, N₂(k, q), "log N ≥ 8", and the finitely many "ρ small" and "o(·) small" conditions, all at the
  fixed q. ∎

*Why no parity-sensitive input enters (Remark, informal reading of the proof).* Every test (h_q, h′_q, P4's
clusters) is a positive-density set defined by congruences and a Markov bound. The twin side is bounded crudely by a
sup over K and by τ = 2. The prime slice is never counted from below.

## Computations (Computed; `code/parity/decoupling_D_check.out`)
Run: `OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 /usr/bin/python3 -I code/parity/decoupling_D_check.py > code/parity/decoupling_D_check.out`.
Runtime about 110 s wall (108 s by the script's own clock; memory not measured). N ≤ 10⁶ throughout.
- **S0.** Sieve sanity (σ, φ, τ, primes to 10⁶ + 3).
- **A1 (Lemma Q).** At N = 10⁶, for q ∈ {5, 7, 11, 13, 29, 53, 101, 211} and both h_q, h′_q: the maximum of
  |E[m h_q]| over the 96 W₁-monomials is below the proof's bound B_q (16 PASS). The observed maximum is about
  (1.7 to 4.2)/q², always at m = f₁f₃ = σ(n)σ(n+2)/(n(n+2)). B_q is about 40 times larger: crude but valid.
- **B1–B2 (Lemma T).** At N = 10⁴, 10⁵, 10⁶ and q = 5..101: the h_q test sees τ(n) at (log N/q)(1 − 1/q) up to
  (2 log q + 5)/q + 2ρ log N, and τ(n+2) only at −log N/q² + O(1), |O(1)| ≤ 2 (6 PASS). Example, N = 10⁶, q = 11:
  0.755 against the main term 1.142 (the gap is the −2 log q/q term), cross term −0.086.
- **C1 (L1 hull, exact).** For the 34 features of 𝒱₁ (32 multilinear monomials, τ(n), τ(n+2)), the full sum over I is
  an exact nonnegative rational combination of non-twin feature vectors for every scanned N ≥ 78 (all N in [40, 400],
  and N in [410, 3000] in steps of 10). For N ∈ [40, 66] ∪ [71, 77] the float LP value is positive (not certified;
  Info). So "Σ M ≤ 0 for every M ∈ 𝒱₁ that is ≤ 0 on non-twins" holds at each certified N.
- **C2.** The same exact certificate at N = 10⁴, 10⁵, 10⁶, each with 34 non-twin support points (e.g. at 10⁶:
  n = 5038, 95428, 150961, …). The certificates use primes such as 150961 (τ = 2). The asymptotic proof does not need
  this.
- **D1–D2 (direct probe of (D)).** At N = 10⁶ (ρ = 0.00817), 400 random M ∈ 𝒱₁ in four families (generic,
  τ-heavy, tiny Q, b = −c), and a 1500-step random local search, give min E|Z|/(2ρ|E_𝒯Z|) ≈ 38. This is an upper
  bound for the true minimum, not a computation of it. [audit G3] It is about six times too high: an L¹ minimisation over
  𝒱₁ (audit scratch script, not committed) finds ratio 6.0 at N = 10⁶, 3.7 at 10⁵, 1.87 at 10⁴ — still above 1 and
  growing with N, consistent with Theorem D.
- **Controls (must fail; all do).** E1: with the twin indicator as a 35th feature (N = 100, 1000) the LP finds no hull
  certificate (float LP value > 0; this positive value is not certified exactly). E2: Lemma Q with q^{−2} replaced by q^{−3} fails at q = 101 (3.4·10⁻⁴ against 9.7·10⁻⁷).
  E3: "h_q sees τ(n+2) as strongly as τ(n)" fails at q = 11.

## What was not checked
- C_W, C₁, C₂, Λ, δ₁ and hence q and N₀ are not computed. N₀ is astronomically large (P4's Λ ≈ 2·10⁶ at
  unperturbed centres, k = 1). Nothing asymptotic is visible at N ≤ 10⁶; the numerics only illustrate.
- Lemma N is taken from card P (P4 (b)–(d)) and its audit; it was not re-derived line by line here.
- Lemma Q was checked numerically only for k = 1, and the bound B_q is crude (about 40 times the observed size).
- No literature search. "Possibly folklore."
- [audit] Audited in fresh context (`2026-12-08-decoupling-D-audit.md`): holds with repairs; 0 errors, 3 gaps, 2 overstatements, 3 slips, 3 style. Repairs below.

## First unresolved implication (Open)
(D) for products of τ with the σ/φ class: 𝒰₁ ⊗ span{1, τ(n), τ(n+2)}, and the term τ(n)τ(n+2). For
M = R + τ(n)S + τ(n+2)S′ (R, S, S′ ∈ W₁), the twin value is R + 2S + 2S′ at z*(p). The natural test is
(cluster indicator) × h_q. It needs Σ τ(n) over n in a P4 cluster with q | n versus q ∤ n, that is, divisor sums
over D-rough cofactors in a residue pattern, uniformly enough to beat the L¹ mass of S. This is a positive-density
divisor-sum question (Heuristic: no parity input expected), but it is not proved here.

## Distance to twins
None gained. Theorem D shows that adding linear τ-terms to the σ/φ polynomial class cannot give a positive lower
bound for Σ 1_P(n)1_P(n+2), for density reasons alone. It removes one candidate class; it is not progress on twins.
The twin prime conjecture remains open.

## Audit corrections [audit] (applied by the main session, Session 89)
Audit: `2026-12-08-decoupling-D-audit.md` (fresh context; verdict **holds with repairs**, 0 errors). Every step of
Theorem D was checked; q depends on k only; Lemma N is what card P's P4 (b)–(d) gives, with the same normalisation; no
parity-sensitive input. Not padding, but a modest extension of Theorem A and P4; "possibly folklore" stands.
- G1 (Lemma Q, general k): the k-copy proof needs (i) F_p^{(k)} − 1 ≤ c_k p⁻² (every nonzero tuple has Σe + max e ≥ 2),
  (ii) B_q ≤ C₂(k)/q² with C₂(k) = O(c_k S_k²), (iii) the twin bound |g| ≤ 16 is the k = 1 value; in general
  |m| ≤ (4/3)^{2k} at twins. The o(1) conclusion is unchanged.
- G2 (Lemma N): it inherits P4's side conditions: y = N/2 ≥ y₀(k) (so N₁ = 2y₀(k)); cluster disjointness (q_l, r_s ≤ D
  and 2η below the node separation, card P audit item 12); the affine change f₁ = 1 + u₁, f₂ = 1 − v₁ (and at n + 2)
  keeps the degree in each variable.
- G3: see D1–D2 above (minimum ratio about 6.0 at 10⁶, not 38).
- O1/O2: the A1 check adds a 0.002 slack; B_q is 18–44 times the observed value (not "about 40"); the growth of q²·max
  with q at N = 10⁶ is a finite-N twin-removal term of size about ρ/q, not Lemma Q's main term.
- Slip (main session): in Case 2 the factor is (s/(2q))(1 − 3/q), not (1 − 2/q); with q ≥ 50 the bound s log N/(6q) still
  follows.
- Style: S = ζ(2)²ζ(3)/ζ(4) = (5/2)ζ(3) ≈ 3.0051; controls E1, E3 are sanity checks rather than strong negative
  controls; Lemma T's error is O_q(1) + O(ρ log N); the "Mechanism" bullets are Heuristic.
