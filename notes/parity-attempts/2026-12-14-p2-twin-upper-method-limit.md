# P2: the method limit of the twin upper-bound sieve (parity queue P2, run 1 of at most 2)

Session 108 (11:34 AM CT research run, Mon 14 Dec 2026). Queue item P2 of the 14 Dec review (§4).
Classification: **located / no-go (review criterion "the class cannot be fixed precisely" met; only the parity floor 2
is provable).** The stop rule of the review is triggered: the parity share pauses until an outside input appears.

The twin prime conjecture is open. An upper bound for π₂(x) says nothing about whether twins are infinite.

## Task and criteria (from the review)
- Task: fix an inequality class containing every input of Lichtman's Prop. 7.1 method at θ = 0 (Pascadi), and bound
  from below the constant C in π₂(x) ≤ (C + o(1)) Π₂(x) that any argument in the class can give.
- Success: a stated class and a certified C_min ≥ 3.0 with a proof.
- No-go: only the trivial parity floor (about 2) is provable in one run, or the class cannot be fixed precisely.

## 1. Prior-work search (scope recorded)
- Searched: two web searches (Ford–Maynard; "limit of sieve methods / twin upper bound / switching"); full-text grep of
  Ford–Maynard v1 for "twin", "Chen", "Lichtman", "well-factor", "Brun", "Titchmarsh", "linear sieve".
- *Opera de Cribro* (Friedlander–Iwaniec, AMS 2010) was NOT opened: a book with no open copy (sources-needed entry
  added, low priority).
- **Found (Literature, opened): K. Ford, J. Maynard, "On the theory of prime-producing sieves", arXiv:2407.14368v1
  (19 Jul 2024; 107 pp.). PDF fetched from arxiv.org (not committed); read pp. 1-9, 12-17, 34-38, 69-71.**
  - They define C⁺(γ, θ, ν) (p. 2; Def. 4.8, p. 13). It is the best constant with Σ_p a_p ≤ (C⁺ + o(1)) Σ_p b_p, for every
    non-negative (a_n) on (x/2, x] whose difference w = a − b satisfies:
    - Type I (I) for m ≤ x^γ, with divisor-bounded absolute values and a max over intervals;
    - Type II (II) for m in ((x/2)^θ, x^{θ+ν}], with arbitrary divisor-bounded ξ_m, κ_n.
  - This is exactly a "method limit" in the sense the review asks for, for the Type I/II class.
  - Their tools: sieve bounds (Thm 7.3), constructions (Thm 6.3), and LP duality between them (Thm 7.4,
    complementary slackness).
  - Selberg's example (p. 2): a_n = 1 + λ(n), b_n = 1 satisfies (I) for every γ < 1. Hence with ν = 0 one has
    C⁻ = 0, and, by the same example with a_n = 1 − λ(n), C⁺ ≥ 2.
  - Thm 2.4 (p. 6): at γ = 1/2, θ = 0, 1/3 ≤ ν < 1/2, C⁺(P_ε) = 1 + O(ε). Type II for m up to x^{1/3}, with only
    BV-level Type I, would already give an asymptotic upper bound.
  - The paper does not treat twin primes, shifted primes, well-factorable Type I, or switching.

## 2. Mapping Lichtman's inputs into the FM class (proved here by inspection; reading of our own pilot notes)
The sequence is a_n = (normalised) 1_P(n − 2) on n ≤ x, and the primes counted are n. The inputs used by Lichtman
(2021, 2023) and by Pascadi at θ = 0:

| input | FM form? | comment |
|---|---|---|
| BV for primes in APs, general coefficients, level 1/2 | yes: (I) with γ = 1/2 | |
| well-factorable levels θ(t) > 1/2 (BFI/Maynard I, Pascadi Thm 5.4) | **no** | Type I information restricted to structured coefficients; not implied by (I) at γ = 1/2, not of form (II) |
| Chen-type switching (the I_n four-prime terms) | **no** | one-sided bounds on Σ a_n over n with a given factorisation type, obtained from a sieve on the switched sequence p₁p₂p₃p₄ − 2; uses that n − 2 is prime, so it is information about a pair sequence, not about (a_n) alone |
| Type II for p + 2 = mℓ | not used (ν = 0) | none of the three uses a bilinear estimate over factorisations n = mℓ of p + 2 (per our pilot notes; Maynard I's Type II is bilinear in the moduli, i.e. Type I information about (a_n) in FM's sense) |

So in FM's single-sequence class, the inputs reduce to (γ, θ, ν) = (1/2, 0, 0). The constant they would control is the
level-1/2 linear-sieve bound, C = 2/γ = 4 (classical; Literature, standard linear-sieve upper bound F(s) = 2e^γ/s,
s = 2γ). Lichtman's 3.3 and Pascadi's 3.203 come exactly from the two non-FM inputs.

## 3. What is provable cheaply: the floor 2, and it survives every input
- **(a) Single-sequence class, Literature (FM p. 2, Selberg).** a_n = 1 − λ(n) satisfies (I) for every γ < 1. A
  well-factorable Type I estimate at any level < 1 is a special case of (I) at that level, so a_n satisfies it too. It
  doubles the weight on primes. Floor: C ≥ 2.
- **(b) Pair class, including switching (heuristic; standard parity reasoning).**
  - Weight the pairs (m, m + 2) by W = 1 + λ(m)λ(m + 2).
  - Genuine twins have λ(m)λ(m + 2) = +1, so W doubles them.
  - Every input above is a Type I-type sum over the pair sequence; switching is one of these, a sieve on the other
    coordinate. Each such sum is unchanged by W if λ(m)λ(m + 2) has mean o(1) along the progressions and weights used.
    That is a Chowla-type statement in APs, which is open.
  - Consequence: any C proved from these inputs satisfies 2·(twins) ≤ C·Π₂ in the fake world, so C ≥ 2 if Hardy-Littlewood holds.
  - Status: heuristic/conditional, not a theorem. This is the parity floor already used throughout the route cards
    (the "fair weights 1 + cλ(n)λ(n+2)" class).
- **(c) Between 2 and 3.187 (Ibarra's claimed value), nothing is proved.** A floor above 2 would need a construction that
  exploits the bounded level θ(t) < 1, in the style of FM Thm 6.3, for the pair class with switching. FM's framework does
  not cover that class (§2). No such construction was attempted in this run.

## 4. The open question, stated precisely (for an expert; not attempted)
- Q1. What is C⁺(1/2, 0, 0) in FM's normalisation for b_n = 1 on (x/2, x]?
  - It is the Brun–Titchmarsh method limit at level x^{1/2}.
  - Bounds: 2 ≤ C⁺ ≤ 4. The value 4 is the classical sieve; 2 comes from Selberg's example.
  - Selberg's λ-sets show F(s) is sharp only when the level equals the length of the sequence, so they do not decide Q1.
  - FM's ν = 0 machinery (§9, the sets F*_η(γ)) appears to be built for exactly this.
- Q2. The same question for the extended class "FM(1/2, 0, 0) + well-factorable Type I at θ(t) + one-sided switching
  bounds". Its answer would say how far re-tuning Lichtman's method can go. The review's success target, C_min ≥ 3.0,
  would have to be proved there, and no route to a proof in 1-2 runs is visible.

## 5. Outcome against the criteria
- Success (certified C_min ≥ 3.0): **not reached.**
- No-go: **met, on both counts.**
  - The natural precise class (FM's) does not contain the inputs that matter, so it cannot be the class.
  - The extended class is stated (Q2), but no construction for it exists in the literature found.
  - Only the floor 2 is provable: (a) unconditionally for the single-sequence class, (b) conditionally for the pair
    class.
- First unresolved implication: a construction of an admissible fake weight with bounded-level Type I data and
  switching data that gives the twins more than twice their true weight.
- New to the project: FM as the right framework, and the input-by-input mapping of §2. Possibly folklore. Nothing here
  is a new theorem.

## 6. Consequences
- Stop rule (review §4): P1 ended in agreement (S107) and P2 ends located/no-go, so **the parity share pauses until an
  external input appears** (a new paper or claim). The queue is not refilled by surveying mechanisms.
- FM's framework and Q1/Q2 go to the expert list (flags-for-jerry is not needed: this is not a flag-type result).
- For the F8 note / main paper: one sentence at most ("method limits for Type I/II inputs are studied by Ford–Maynard;
  Lichtman's gains come from inputs outside that class"). Paper run's decision.
