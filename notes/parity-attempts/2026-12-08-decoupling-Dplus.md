# Decoupling (D⁺): adding τ(n)τ(n+2) to the class of Theorem D (2026-12-08, Session 90)

Bounded attempt, one research run, on the "First unresolved implication" of `2026-12-08-decoupling-D.md`. A model
problem. **The twin prime conjecture is OPEN. Nothing here proves anything about twins or gets round parity.**
Labels: Proved here (possibly folklore, not searched) / Computed (script) / Literature / Heuristic / Open.
Script: `code/parity/decoupling_Dplus_check.py`, output `.out` (python3 -I, numpy + scipy/HiGHS; see Computations).

## Target and criteria (fixed before work)
- Card D's open item had two parts: (i) the scalar term d·τ(n)τ(n+2); (ii) variable coefficients,
  𝒰₁ ⊗ span{1, τ(n), τ(n+2)}.
- **Success:** a complete proof of (D) for 𝒱_k⁺ = 𝒰_k + span{τ(n), τ(n+2), τ(n)τ(n+2)} (part (i)); for part (ii), a
  proof or a precisely located missing lemma.
- **No-go:** a step needs a lower bound along primes or a local (exact-value) law for (τ(n), τ(n+2)) jointly; such laws
  for ω(n), ω(n+2) at exact values are Chowla-type (parity-sensitive). Then "located".

## Classification
- Part (i): **proved** (given card P's P4 (b)–(d) through Lemma N, as Theorem D). No parity-sensitive input.
- Part (ii): **located** (first unresolved lemma below; Heuristic: elementary, but not proved here).

## New lemmas (Proved here; elementary; Lemma TT is a re-proof of Ingham's 1927 asymptotic with congruence conditions added [audit])
Notation as card D. X(n) = τ(n)τ(n+2), L = log N, h_q = 1_{q|n} − 1/q, h′_q = 1_{q|n+2} − 1/q; q ≠ q′ odd primes ≥ 5.
C₀ = 9/π² (Ingham's constant (6/π²)σ₋₁(2); Literature: Ingham 1927, not reopened here; not needed, since Lemma TT
re-proves the asymptotic).

**Lemma TT.** Let w be a finite linear combination of indicators {q | n} ∩ {q′ | n+2} (any one of the two conditions
may be absent). Then Σ_{n≤N} X(n)w(n) = H(w)·N L² + O_w(N L), where H is linear in w and
H(1) = C₀, H(1_{q|n}) = C₀R_q, H(1_{q|n}1_{q′|n+2}) = C₀R_qR_{q′}, with R_p = (2p−1)/(p(p+1)). Hence
H(h_q) = C₀(q−2)/(q(q+1)) ≤ C₀/q and H(h_qh′_{q′}) = C₀(q−2)(q′−2)/(q(q+1)q′(q′+1)) ≥ C₀/(2qq′) for q, q′ ≥ 11.
*Proof.*
- Hyperbola: τ(m) = 2A(m) + 1_□(m), A(m) = #{d | m : d < √m}. The terms with a square cost ≤ Σ_{j≤√(N+2)} (τ(j²−2) + τ(j²+2)) = o(N) [audit slip: the τ(j²+2) sum added].
- Σ_n w A(n)A(n+2) = Σ_{d,e≤√(N+2)} Σ_{n≤N, d|n, e|n+2, n>d², n+2>e²} w(n). Each inner sum is a sum over an interval
  in finitely many residue classes: (N − max(d², e²−2))⁺·g_w(d,e) + O_w(1), with g_w(d,e) the (signed) density of
  w on {d | n, e | n+2}. The O(1)s cost O(N). Since |g_w(d,e)| ≤ C_w·(d,e)/(de)·1_{(d,e)|2}, the max-terms cost
  Σ_{d,e≤√N} max(d,e)²·C/(de) = O(NL). So the sum is N·Σ_{d,e≤√N} g_w(d,e) + O(NL).
- For an indicator w, γ(d,e) = de·g_w(d,e) is multiplicative in the pair: γ = ∏_p γ_p(p^{v_p(d)}, p^{v_p(e)}). Write
  γ(d,e) = Σ_{a|d, b|e} κ(a,b) (two-variable Möbius inversion, κ multiplicative). For p ∤ 2qq′, κ_p is 1 at (1,1),
  −1 at (p,p), 0 elsewhere. For p ∈ {2, q, q′}, κ_p is finitely supported (computed: at 2, κ = 1, 1, −2 at
  (1,1), (2,2), (4,4); at q with q | n, κ = 1/q, 1 − 1/q, −1/q, −1 + 1/q at (1,1), (q,1), (1,q), (q,q)).
  So Σ|κ(a,b)|(1 + log ab)²/(ab) < ∞.
- Then Σ_{d,e≤Y} γ(d,e)/(de) = Σ_{a,b≤Y} κ(a,b)/(ab)·(log(Y/a) + O(1))(log(Y/b) + O(1)) = H log²Y + O(log Y), with
  H = Σ κ(a,b)/(ab) = ∏_p (1 − 1/p)²·E_p[(v_p(n)+1)(v_p(n+2)+1)·w_p] (the generating-function identity at x = y = 1/p).
- Local means (enumerated exactly, check L1–L2): E_p[(v(n)+1)(v(n+2)+1)] = (p+1)/(p−1) for odd p, 9/2 at p = 2; with
  p | n imposed: (2p−1)/(p(p−1)). So K_p = 1 − p⁻² for p ∤ 2qq′, K_2 = 9/8, H(1) = (9/8)·(6/π²)·(4/3) = 9/π², and
  imposing q | n multiplies by R_q = (2q−1)/(q(q+1)).
- With Y = √N: 4N·H·(L/2)² = H N L². ∎

**Lemma T2 (product test sees τ only at L/(qq′²)).** E_I[τ(n)h_qh′_{q′}] = −(q−1)L/(q²q′²) + O_{q,q′}(1) and
E_I[τ(n+2)h_qh′_{q′}] = −(q′−1)L/(q²q′²) + O_{q,q′}(1).
*Proof.* Σ_{n≤N} τ(n)1_{q|n}1_{q′|n+2} = Σ_{d≤N, q′∤d} N/([d,q]q′) + O(N) = (1/q′)(1 − 1/q′)(2/q − 1/q²)NL + O(N);
with Lemma T's sums for 1_{q|n}, 1_{q′|n+2}, 1 and the four-term expansion of h_qh′_{q′}, the coefficient of L is
−(1/q′²)(1/q)(1 − 1/q). Symmetric for τ(n+2). ∎

**Lemma QQ′ (product test hardly sees W_k).** For R ∈ W_k: |E[R h_qh′_{q′}]| ≤ (B_{q,q′} + o(1))‖R‖ with
B_{q,q′} ≤ C₃(k)/(q²q′²).
*Proof.* As Lemma Q of card D. In the divisor expansion of a monomial, a tuple (D, E) with q ∤ DE contributes 0 (by
CRT the q-condition is independent and h_q averages to 0); likewise for q′. Tuples with q | DE and q′ | DE contribute
≤ (1+1/q)(1+1/q′)·2/(DE) each, and their total weight is ≤ 2S²(F_q² − 1)(F_{q′}² − 1) ≤ 2S²·(9/q²)(9/q′²) for
k = 1 (S = (5/2)ζ(3), F_p as in card D); general k with card D's audit item G1. Twin removal costs o(1). ∎

## Theorem D⁺ (Proved here, given Lemma N; possibly folklore, not searched)
For each k there is N₀(k) such that for N ≥ N₀, every Q ∈ 𝒰_k and all real b, c, d, with
M = Q + bτ(n) + cτ(n+2) + dX(n) and Z = M − EM: E|Z| ≥ 2ρ|E_𝒯Z|. Hence (L1 of the P4-at-τ card) every
M ∈ 𝒱_k⁺ with M ≤ 0 at every non-twin 3 ≤ n ≤ x has Σ_{3≤n≤x} M ≤ 0 for x ≥ N₀(k).

*Proof.* As in Theorem D, Z = R₀ + bτ̃ + cτ̃₂ + dX̃ with R₀ = R − ER ∈ W_k, X̃ = X − EX. Put A = E|R₀|,
s = (|b| + |c|)L, e = |d|L². By Lemma TT (w = 1) and card D, EX ≤ 2L² and Eτ, Eτ₂ ≤ L + 2 for N large.
- *Twin side.* At a twin τ = τ₂ = 2 and X = 4, so |E_𝒯Z| ≤ C_W A + 2s + 2e. It suffices to show E|Z| ≥ c(A + s + e)
  with c > 0 depending only on k; then ρ → 0 finishes.
- *Constants.* κ = 200 (absolute). q₀ as in card D (depends on k). Then q, q′ ≥ 11 distinct primes with
  min(q, q′) ≥ 40κ(1 + C₁C_WC₃)/C₀ (depends on k). Every test w below has |w| ≤ 1 and E|Z| ≥ |E[Zw]|; centring
  costs |EZ-part|·|Ew| = O(ρ)·(A + s + e), absorbed in the o(·) terms.
- *Case E: e ≥ (A + s)/κ.* Test w = h_qh′_{q′}. By Lemmas TT, T2, QQ′ and Lemma N (‖R₀‖ ≤ C₁C_WA):
  |E[Zw]| ≥ e·C₀/(2qq′) − s·L·max(q−1, q′−1)/(Lq²q′²) − C₃C₁C_WA/(q²q′²) − o(A + s + e)
         ≥ (e/(qq′))·(C₀/2 − κ/min(q,q′) − κC₁C_WC₃/(qq′)) − o(e) ≥ C₀e/(4qq′).
- *Case 1: e < (A + s)/κ and A ≥ 4s.* E|Z| ≥ A − E|bτ̃ + cτ̃₂| − |d|E|X̃| ≥ A − 2.1s − 4e ≥ A − 0.53A − 5A/κ ≥ A/3
  (E|τ̃| ≤ 2Eτ, E|X̃| ≤ 2EX ≤ 4L²).
- *Case 2: e < (A + s)/κ and A < 4s.* Card D's Case 2 with the test h_{q₀} gives |E[(R₀ + bτ̃ + cτ̃₂)h_{q₀}]| ≥ s/(6q₀).
  The new term: |d·E[X̃h_{q₀}]| ≤ |d|(C₀L²/q₀ + O(L)) ≤ 1.01C₀e/q₀ ≤ 1.01C₀·5s/(κq₀) ≤ s/(30q₀). So E|Z| ≥ s/(8q₀).
- *Twin removal [audit gap].* Lemmas TT and T2 are stated over all n ≤ N; the theorem averages over non-twins. Removing
  the twins (|w| ≤ 1, X = 4, τ = 2 there, density ρ = O(1/L²)) changes E[Xw] by O(ρ) and E[τw] by O(ρ), and the
  normalisation 1/(1 − ρ) changes them by O(ρL²) = O(1) and O(ρL) = o(1): within the o(L²) and o(L) errors used above.
- *Side conditions [audit slips].* Case 1 uses 2.1s ≥ 2s(1 + 2/L), so N₀ includes log N ≥ 40. When Case 2 uses
  h′_{q₀} (|c| > |b|), it needs H(h′_{q₀}) = C₀(q₀−2)/(q₀(q₀+1)), the same value by the symmetry n ↔ n+2 of Lemma TT.
- In each case E|Z| ≥ c(A + s + e) (using A + s < (1 + κ)e in Case E, s ≤ A/4 and e < 2A/κ in Case 1, A < 4s and
  e < 5s/κ in Case 2). ∎

*Why no parity-sensitive input enters (Remark, informal).* The new tests are again congruence tests; Lemma TT is an
upper-and-lower asymptotic for a divisor correlation in residue classes (no primes counted); the twin side uses only
τ = 2, X = 4 there.

## Computations (Computed; `code/parity/decoupling_Dplus_check.out`)
Run: `OMP_NUM_THREADS=3 python3 -I code/parity/decoupling_Dplus_check.py > code/parity/decoupling_Dplus_check.out`
**38 PASS, 1 FAIL** (A1 at w = h₁₁h′₁₃, explained below), about 160 s wall, about 2.6 GB (τ sieved to 10⁷).
- **L1–L2.** Local means by exact enumeration mod p^K (p = 2, 5, 7, 11, 13) agree with the closed forms.
- **A (Lemma TT), N = 10⁵, 10⁶, 10⁷.** (E[Xw] − H(w)L²)/L is nearly constant in N for all 7 weights (A2, 7 PASS;
  e.g. w = 1: +1.406, +1.424, +1.438), as an O(L) error term predicts. A1 (criterion fixed in advance: relative error
  decreasing and < 0.3 at 10⁷) PASSES for 6 weights and **FAILS for w = h₁₁h′₁₃** (0.509, 0.440, 0.393): there H is
  small (0.0038·L²) [audit slip: was 0.0043] and the secondary term −0.024L is 39 % of it at L = 16. The decrease is as predicted; the 0.3
  threshold was too tight for this weight. Not a counterexample (the error is visibly O(L)); recorded as a FAIL.
- **B (Lemma T2).** The O(1) remainders are within 2/(qq′) at all three N (4 PASS). Scale separation at 10⁷:
  E[Xw] exceeds (L·min(q,q′)/4)·max(|E[τw]|, |E[τ₂w]|) (4 PASS).
- **C (Lemma QQ′), N = 10⁶.** q²q′²·max_m|E[m h_qh′_{q′}]| over the 96 W₁ monomials is 1.1 to 2.8 for
  (q,q′) = (5,7) … (29,53) (5 PASS; the script's bound is cruder than the proof's).
- **D (L¹ probe; float LP, HiGHS interior point, not certified).** min E|Z|/(2ρ|E_𝒯Z|) over 𝒱₁ (34 features:
  t-linear W-type monomials, τ, τ₂) and 𝒱₁⁺ (+X): N = 10⁴: 1.8743 and 1.8739; N = 3·10⁴: 2.6766 and 2.6760 (3 PASS:
  > 1, increasing, adding X does not raise it). The 10⁴ value matches card D's audit (1.87). Adding X lowers the
  minimum only in the 4th digit. Larger N was too slow for a full LP (one variable per n; the first attempt at 10⁵–10⁶
  was stopped). Illustration only; N₀ is astronomically large.
- **Controls (must fail).** E1: "the product test sees X only at L²/(q²q′²)" fails. E2: C₀ = 6/π² (shift factor
  σ₋₁(2) = 3/2 omitted) fails.

## First unresolved implication (part (ii); Open)
For M = R + τ(n)S + τ(n+2)S′ + X·T with S, S′, T ∈ W_k, the proof above needs tests that see the L¹ size of S (not
one linear functional of it). The natural tests are w = φ_ε(S)·h_q with φ_ε a continuous sign. Two lemmas would suffice:
- **(μ) Non-degeneracy of the tilted limit measures.** The limits μ_τ(G) = lim E[τ(n)G(z(n))]/L, and likewise μ_{τ₂},
  μ_X (with L²), exist for continuous G on K, and no nonzero element of W_k vanishes μ-a.e. Heuristic route: inside a
  class n ≡ r (mod ∏_{p≤D} p^{a_p}), τ-weighted Markov bounds show u(n) concentrates near the u-value of the smooth
  part (E[τ 1_{p|n}] ≈ (2/p)Eτ), so μ_τ charges neighbourhoods of P4's nodes.
- **(C) Uniform test asymptotics** for continuous coefficients, by Weierstrass on the compact normalised family
  (the polynomial cases are Lemma TT/T2/QQ′-type divisor sums).
Neither needs a prime count; both are positive-density divisor-sum statements. Not proved here.

## Distance to twins
None gained. Theorem D⁺ removes one more candidate minorant class (now with the product τ(n)τ(n+2)) for density
reasons. It is not progress on twins. The twin prime conjecture remains open.

## Recommendation for the 14 Dec review
The model-problem line (P → P4 at τ → D → D⁺) now yields modest, correct, possibly folklore extensions, each one class
larger. Part (ii) would be one more of the same. Recommendation: close the line after D⁺ (at most one remark-level
mention), unless the review sees a target with a provable statement that says something new about minorant classes.

## Audit [audit]
Fresh-context audit: `2026-12-08-decoupling-Dplus-audit.md`. Verdict **holds with repairs**: 0 errors, 1 gap (twin
removal, written above), 1 overstatement (Lemma TT is Ingham's asymptotic re-proved, now labelled), 4 slips (square
term, log N ≥ 40, symmetric H for h′, the 0.0038; all applied), 2 style (the QQ′ factor (1+1/q)(1+1/q′) is not needed;
D2 "ratio increases with N" is not predicted by the theorem, only an observation). The auditor recomputed κ_p at an
odd prime, at 2 and at q with q | n by exact enumeration, the T2 coefficient (exactly −4/1225 at (5,7)), and every
inequality of the case split. No parity-sensitive input. "Possibly folklore" stands (5-minute search: nothing on this
exact statement).
