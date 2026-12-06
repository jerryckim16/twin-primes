# Route card R: rough twin pairs and a Kloosterman-fraction level beyond x (2026-12-06, helper agent)

Bounded attempt (about 2 hours). The twin prime conjecture is OPEN. Nothing here gets round parity or proves anything
about twin primes. Labels: Literature (opened and read; page given) / Proved here (elementary or relative to the cited
inputs; possibly folklore, not searched beyond the two queries below) / Computed (script) / Heuristic / Open.
"As quoted" means a statement read in source X about source Y, where Y was not opened.
Script: `code/parity/rough_twins_check.py` (run with `/usr/bin/python3 -I`), output `code/parity/rough_twins_check.out`:
**31 PASS, 1 FAIL, about 53 s**. 6 lines are negative controls. The FAIL is a badly designed control, explained in
§Computed. The first run had 6 FAILs: 5 came from a factor-2 bug in the heuristic (sum over odd n only). The bug was
fixed and is disclosed in the code. No tolerance was changed.

**Classification: located (no-go met: the gain is illusory).**
- For n(n+2) the 2^{ω(d)} roots mod d are indexed by the splittings d = d1·d2 (d1 | n, d2 | n+2), and
  ν/d ≡ −2·d̄1/d2 (mod 1) **exactly** (R2).
- A level beyond x exists, but only for weights that are bilinear in the splitting, α(d1)β(d2), with (|d1|, |d2|)
  in a region R. Inside R, d1·d2 goes up to x^{6/5} at (x^{2/5}, x^{4/5}) (DFI Thm 1), and only to x^{40/39} for
  balanced d1 ≈ d2 (Bettin–Chandee) (R3). This is proved here relative to DFI 1997 and Bettin–Chandee 2015.
- Weights indexed by d alone, such as the DHR, Selberg or Iwaniec well-factorable weights, cannot use R. The two trivial
  splittings (d, 1) and (1, d) never equidistribute: for d > x+2 their count is 0, against a main term 2x/d (R1).
- The best product (vector) sieve on R gives c = 0.2022. This is below the plain dimension-2 value 1/β₂ = 0.2344 (R4).
- The prime-restricted route already beats every number reachable here. It takes n = p and sifts only p+2, in
  dimension 1. It gives c ≥ 1/4 − ε by Bombieri–Vinogradov, 3/11 (Iwaniec's notes, as quoted) and 7/24 − ε
  (relative to Lichtman's quoted level). Even a hypothetical DHR sieve at the largest level in R (x^{6/5}) gives only
  6/(5β₂) = 0.2813 < 7/24 (R5).
- Parity is not the obstruction for c < 1/2. In the Liouville-pattern class the target is blocked only at c = 1/2 (R6).

**First unresolved implication:** a lower-bound sieve for the pair (n, n+2) whose weights λ(d1, d2) are separable and
supported in R, and which proves that n(n+2) is n^c-rough for some c > 7/24 (or, unconditionally on Lichtman, > 2/7 [audit E1]),
for infinitely many n. No such sieve is known. Its existence is a sieve-optimisation question (Open). Nothing in it
touches parity below c = 1/2.

**[audit] Corrections after the fresh-context audit (6 Dec, `2026-12-06-rough-twins-kloosterman-level-audit.md`: 2 errors,
6 gaps, 6 overstatements, 7 slips, 4 style). They override the text below where it differs.**
- [audit E1] **Benchmark.** Bombieri–Friedlander–Iwaniec 1986 give level 4/7 for well-factorable weights at a fixed
  residue (as stated in Lichtman arXiv:2309.08522v1 p. 3, which this card read). The prime route (n = p, linear sieve on
  p+2) therefore gives c ≥ 2/7 − ε = 0.2857 by the same argument used below for 7/24. The unconditional threshold in the
  first unresolved implication is **> 2/7**, not > 3/11. Since 6/(5β₂) = 0.2813 < 2/7, the no-go no longer depends on the
  7/12 quotation.
- [audit E2] **Endpoint.** With the threshold n^c, the pairs (p, q²) with p prime and p+2 = q² pass the strict n^{1/2} cut
  for every n, since q = √(n+2) > √n; they have λ(n)λ(n+2) = −1 and are not killed by 1 − λλ. So the c = 1/2 target is
  "twin primes plus a set of size O(√x)". Use (n+2)^c to make it exactly twins. The script's one FAIL detects exactly
  this: it is informative, not a badly designed control.
- [audit G1] **Novelty.** Bettin–Chandee (p. 4, Corollary 1: the determinant equation m₁n₂ − m₂n₁ = Δ with arbitrary
  α, β) is essentially R3 with Δ = 2 and smooth n-weights. R3 is therefore a reformulation of that corollary, not a
  new statement; the "found no source" remarks below are withdrawn.
- [audit G2] The λ⁻ level 7/12 behind 7/24 rests on one informal sentence in Lichtman. Maynard's Theorem 1.2
  (arXiv:2006.07088, p. 3, opened by the auditor) covers only the upper-bound weights λ⁺. The level-ladder card had
  already recorded this.
- [audit] **Overstatements, now qualified.**
  - "d-indexed weights cannot use R" holds under the standard multiplicative main term ρ(d)x/d.
  - "Best product sieve" means the single-box linear × linear vector sieve. The auditor recomputes 0.2017 on a coarser
    grid; the plain triangle gives 0.1888.
  - "A level x^{6/5} would not suffice" is shown for the DHR sieve (β₂) only; the optimal dimension-2 sifting limit is
    unknown.
  - The 2026-12-05 Hawkins card already states the 1/β₂ rough-pair exponent (θ₀ ≈ 0.23).
- [audit] **Script.**
  - There are 5 negative controls, not 6: the sign-flip control can never match, so it tests nothing.
  - The part C exactness test and the part B region checks only test the script's own encoding.
  - The fixed-z PASS lines at c = 0.3 and 0.4 are vacuous.
  - The main session checked R1 and R2 independently with its own ad hoc program: 0 mismatches in the exact root
    identity over random coprime (d₁, d₂), and count 0 for all tested prime d in (x+2, x+3000) at x = 10⁵.
- **Classification unchanged: located (no-go met), strengthened by E1.** Nothing here touches parity below c = 1/2 or
  brings twin primes closer.

## Criteria (fixed before the work)
- **Success:** an explicit c larger than the literature's best for integer n, proved here relative to cited and read
  inputs. Alternatively, a precise statement of the best c reachable from a stated level, together with the first
  missing input.
- **No-go:** one of three cases. (a) The level beyond x is not available for the weights the sieve needs. (b) The
  literature already has a larger c. (c) The gain is illusory.
- **Outcome:** (a) holds for d-indexed weights, R1. (c) holds for the product weights that can use the level, R4-R5.
  (b) holds through the prime-restricted route, R5. The second form of success is delivered: R3-R5 and the first
  unresolved implication above.

## Mechanism and novelty
The task asked for one check: whether the factorised structure of n(n+2) turns equidistribution beyond level x into a
DFI bilinear Kloosterman-fraction problem, and whether that beats the dimension-2 sifting limit.

Grep of notes/ for related coverage:
- "Kloosterman fraction" appears only in 2026-11-23-granville-shao-level-half.md (Bettin–Chandee, in another role).
- Rough pairs appear in 2026-11-21-linnik-ladder.md (X^{1/J}-rough, a parity question, no level question).
- β₂ ≈ 4.27 appears in 2026-12-05-hawkins-random-sieve.md as "standard, source not opened". It is now read and
  recomputed: 4.26645.
- Iwaniec's n² + 1 appears in 2026-11-20-almost-prime-tuples.md (a heuristic class remark).
- Primes beyond level 1/2 appear in 2026-11-22-level-ladder.md.

No earlier card treats the level of n(n+2) beyond x or the rough-twin exponent. Two web searches (6 Dec) found no
source that states c* for integer n. Possibly folklore.

## Literature actually read
PDFs are in the scratchpad (not committed). SHA-256 prefixes are given in brackets.
- [DFI] Duke–Friedlander–Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997) 23–43. Copy from
  the author's page math.ucla.edu/~wdduke/preprints/bilinear.pdf, with the Springer header [b56987587a54034e].
  - p. 23, (1.2): the bilinear form B(M,N) = ΣΣ_{(m,n)=1} α_m β_n e(a m̄/n), with m ~ M, n ~ N dyadic. (1.3) is the
    trivial bound 2‖α‖‖β‖(MN)^{1/2}.
  - p. 24, Thm 1 (1.4): B ≪ ‖α‖‖β‖[(M+N)^{1/2} + (1 + a/MN)^{1/2} min(M,N)](MN)^ε. Thm 2 (1.5):
    B ≪ ‖α‖‖β‖(a+MN)^{3/8}(M+N)^{11/48+ε}. Remark: Thm 1 is non-trivial except when M ≈ N or the sizes are wildly
    unbalanced. Thm 3 (1.6).
  - p. 25, Corollary: the same bounds hold for a smooth weight F(m,n) with F^{(j,k)} ≪ η^{j+k}m^{−j}n^{−k}, at the cost
    of a factor η².
- [BC] Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1 [439665281e775e83].
  - p. 2, (1.1): DFI Thm 2 as quoted. Thm 1 (1.2): for ϑ ≠ 0, Σ_{a~A,m~M,n~N} α β ν e(ϑ a m̄/n) ≪ ‖α‖‖β‖‖ν‖
    (1 + |ϑ|A/MN)^{1/2}[(AMN)^{7/20+ε}(M+N)^{1/4} + (AMN)^{3/8+ε}(AN+AM)^{1/8}].
  - Remark 1, (1.3): a smooth perturbation of the phase is allowed, with X added to |ϑ|A in the first factor.
- [Kao] P.-H. Kao, arXiv:1606.03505v1 [c5c6cd75d0ca769c].
  - p. 6, Thm 2 (quoting Diamond–Halberstam Thm 6.1): the DHR system (11)–(16) with σ_κ, α_κ, β_κ, and the closed forms
    of f₁ and F₁.
  - p. 7: "For κ = 2, it is known that α₂ = 5.3577... and β₂ = 4.2664...". Also the closed form of F₂ on (0, 4].
- [Fr] C. S. Franze, arXiv:1012.3809v1 [a2c1b516c4f0ee5c], p. 2, Table 1: DHR β₂ = 4.266 and Λ²Λ⁻ β₂ = 4.516.
- [FK] Franze–Kao, arXiv:1812.11280v1 [8a2dff602af87391].
  - p. 3, (10): BV level τ₁ ≤ 1/2 for {H(p)} with weights 4^{ω(d)}|r(d)|.
  - p. 4, (11)–(18): the sequence A′ = {nH(n)} at integer n has |r(d)| ≤ ρ₁(p)ρ₂(d) and "level τ₂ ≤ 1". With H(n) = n+2
    this is our sequence.
  - p. 5, (19)–(20): the DHR upper and lower bounds (D–H Thm 9.1 as quoted), with remainder 2Σ_{m|P(z), m<y} 4^{ω(m)}|r(m)|.
    Also α₁ = β₁ = 2 and α_g > β_g > 2.
- [LO] Lemke Oliver, *Almost-primes represented by quadratic polynomials* (Acta Arith.; copy lemkeoliver.github.io)
  [52a580bf73225123].
  - pp. 1–2: Thm 1 covers irreducible quadratics only. Iwaniec used the negative discriminant of x² + 1.
  - p. 4, Lemma 2 (Iwaniec): the remainder is bilinear, Σ a_m b_n r(mn).
  - p. 5: Lemma 3 gives level x^{1+γ₀} with γ₀ = (1−α₀)/(2(1+β₀)). Lemma 4 gives equidistribution of Ω/(mq) over m for
    the roots Ω of G mod mq. The proof of Lemma 3 is by Cauchy–Schwarz over m.
- [GT] Green–Tao, arXiv:math/0405581v2 (JTNB) pp. 18–19 [4f8c5a757831ae58], and v1 p. 15 [f5a6cab68bb74f2b]: "Chen
  actually proved … the smallest prime factor of p + 2 can be bounded below by p^{1/10}". In "Iwaniec's unpublished
  notes … γ = 3/11", with p+2 prime or p₁p₂, p₁, p₂ > p^{3/11}.
- [Li23] Lichtman, arXiv:2309.08522v1 [665693af46aee2d7], pp. 6–7 and footnote 7: Iwaniec's modified linear sieve
  weights λ̃^± are well-factorable, and their level "will always be at least 7/12 by [28]" (Maynard). Applied there
  with a = −2.
- Also opened, not used for any claim: Maynard arXiv:1205.4610v1 (pp. 1–3; r₂ = 3 by Chen, no roughness statement);
  Kapoor arXiv:1910.02885v1 (expository essay on Iwaniec 1978; title pages only).

## Results
**R0 (Proved here; checks of the setup).**
- For 1/3 < c < 1/2 and n large, n^c-roughness forces Ω(n), Ω(n+2) ≤ 2, since three factors > n^{1/3} exceed n.
- Ω(n) + Ω(n+2) ∈ {2, 3, 4}, so the target meets both λ(n)λ(n+2) = +1, as (p, q) and (q₁q₂, q₃q₄), and = −1, as
  (p, q₁q₂). Computed: n ≤ 10⁷ at c = 0.4 has 58980, 23011, 22934 and 9057 pairs of types (1,1), (1,2), (2,1), (2,2).
- So 1 − λλ keeps the mixed pairs and 1 + λλ keeps the (p, q) and (q₁q₂, q₃q₄) pairs. **The task's claim is correct**:
  neither Selberg weight kills the target.
- The roots are exact, with no O(1/d) error. For odd squarefree d = d1d2 with (d1,d2) = 1, the root ν ≡ 0 (d1),
  ν ≡ −2 (d2) is ν = d1·t with t ≡ −2d̄1 (mod d2). So ν/d = t/d2 ≡ −2d̄1/d2 (mod 1) exactly. Computed: 2000 random
  pairs ≤ 10⁶ match exactly; the sign-flipped control never matches.

**R1 (Proved here, elementary): the trivial-root defect.**
- Write r(d1,d2) = #{1 ≤ n ≤ x : d1 | n, d2 | n+2} − x/(d1d2) and r_d = Σ_{d1d2=d} r(d1,d2).
- If d1 > x or d2 > x+2, the count is 0. Hence, for any λ supported on odd squarefree d ∈ (x+2, D]:
  Σ λ_d r_d = −x Σ_d λ_d N_x(d)/d + Σ_{d1 ≤ x, d2 ≤ x+2} λ(d1d2) r(d1,d2). Here N_x(d) ≥ 2 is the number of
  splittings with d1 > x or d2 > x+2.
- Example: λ = 1 on the primes in (x+2, 2x] gives Σ r_p = −2xΣ1/p ~ −(2 log 2)x/log x. This is not small against
  x/log²x.
- Computed at x = 10⁵: the count is exactly 0 against a main term of 11668. For n² + 1 over the same primes,
  count/main = 1.0019: the roots of primes equidistribute. That is DFI 1995, Annals, not opened; here it is Computed only.
- Contrast with Iwaniec/[LO]. For an irreducible G, every modulus, prime ones included, has equidistributed roots
  ([LO] Lemma 4). So a weight indexed by d, made well-factorable by size, suffices there.
- For n(n+2) the splitting d = d1·d2 is the root label. It has nothing to do with Iwaniec's factorisation d = ab by
  size. Every d keeps its two trivial splittings, so for d-indexed weights a level beyond x fails unless
  Σ λ_d N_x(d)/d cancels.
- For DHR weights there is no reason to expect that cancellation. The defect is plausibly of the order of the main
  term (Heuristic; not computed).

**R2: answer to (2) on the shape of the root.** Roots of n(n+2) mod d are the Kloosterman fractions −2d̄1/d2, one per
splitting. Only splittings with both d1 and d2 large carry a fraction that equidistributes. Hence the prime case
(d1, d2) ∈ {(p, 1), (1, p)} has no equidistribution, as the task says. Iwaniec's case differs: there the roots of a
prime modulus already equidistribute.

**R3 (Proved here relative to [DFI] Thms 1–2 and the Corollary, and [BC] Thm 1 with Remark 1; a sketch with the standard
steps).** Let α, β be bounded by 1 and supported on odd squarefree d1 ~ M = x^a and d2 ~ N = x^b, with (d1,d2) = 1.
Then Σ α_{d1}β_{d2} r(d1,d2) ≪ x^{1−δ} if (a,b) lies in R. R is the union of four regions:
- (i) a + b < 1 (trivial);
- (ii) max + a + b < 2 and 2·min + a + b < 2 (DFI Thm 1);
- (iii) (17/20)(a+b) + max/4 < 1 and (7/8)(a+b) + max/8 < 1 (BC);
- (iv) (7/8)(a+b) + (11/48)max < 1 (DFI Thm 2).

Steps:
1. Write count = x/d − ψ((x−ν)/d) + ψ(−ν/d) and truncate ψ by Vaaler at H = MN·x^{δ−1}. The truncation and the h = 0
   term cost MN/H = x^{1−δ}.
2. Each frequency h ≤ H is the DFI form with a = 2h. The smooth factor e(hx/(d1d2)) has η ≤ x^δ (DFI p. 25), which
   costs x^{2δ}.
3. ‖α‖‖β‖ ≤ (MN)^{1/2}. Summing (1/h) over h costs log H. In (iii) the worst dyadic A is A = 1.

Consequences:
- The region is downward closed. Its largest point is a + b = 6/5 at (2/5, 4/5). Balanced points reach only 40/39 (BC)
  or 96/95 (DFI Thm 2). Computed: grid maximum 1.1975 at (0.3975, 0.80); balanced maximum 40/39.
- The boxes (1, x^{1+γ}) are not in R, consistently with R1 (negative control).
- Computed: an unweighted balanced box d1, d2 ∈ (10³, 2·10³] with x = 10⁶ gives count/main = 1.0002. The box d1 ≤ 9,
  d2 > x+2 has count 0 against a main term of 20.5.
- **Answer to (2):** a Type I level x^{1+γ} is provable for bilinear weights in the splitting variables. γ = 1/5 needs
  unbalanced (x^{2/5}, x^{4/5}) boxes; γ = 1/39 is available balanced. It is not available for weights indexed by d,
  well-factorable or not (R1).
- I found no source that states this for n(n+2). [LO]'s Lemma 3 route needs [LO] Lemma 4, which fails for reducible G
  in the trivial-root configurations.

**R4 (Proved here relative to the linear sieve f₁, F₁ of [Kao] p. 6 and the vector-sieve inequality; Computed).**
- For A, B ∈ {0,1} with A⁻ ≤ A ≤ A⁺ and B⁻ ≤ B ≤ B⁺, the vector-sieve inequality holds:
  AB − (A⁻B⁺ + A⁺B⁻ − A⁺B⁺) = (A⁺−A)(B⁺−B) + B⁺(A−A⁻) + A⁺(B−B⁻) ≥ 0. This is the Brüdern–Fouvry form; not opened.
- With linear-sieve weights of levels x^a on n and x^b on n+2, the main term is ≍ xV(z)·[f(s₁)F(s₂) + F(s₁)f(s₂) −
  F(s₁)F(s₂)], with s₁ = a/c and s₂ = b/c. The coupling (d1,d2) = 1 is handled by a W-trick presieve (standard, sketch).
- Symmetric case: positivity needs 2f(s) > F(s), that is s > 1 + √e = 2.6487. So c < 0.1888 at level x,
  0.1908 at 96/95 and 0.1936 at 40/39.
- Optimised over every box in R: **c = 0.2022** at (a,b) ≈ (0.435, 0.695) (Computed). This is below 1/β₂ = 0.2344, so
  the level beyond x is lost on the vector sieve's weaker functions.

**R5: answer to (1) on the literature values and the illusory gain.**
- **Integer n, dimension 2.** Sift A′ = {n(n+2): x/2 < n ≤ x}. It has dimension 2 and trivial level x^{1−ε}
  ([FK] (13), (18)). Then [FK] (20) gives S ≫ x/log²x whenever (1−ε)/c > β₂. So c → 1/β₂ = 0.23439 (Proved here from
  [FK]).
  - β₂ = 4.2664 ([Kao] p. 7; [Fr] Table 1, 4.266). Recomputed by shooting on [Kao] (11)–(16):
    β₂ = 4.26645, α₂ = 5.35775, β₁ = 2 (Computed).
  - Level x^θ gives θ/β₂, so the task's "0.234" is right. It is far from the best, as the next two items show.
- **Prime n (a subset of the integer problem).** Here only p+2 is sifted, in dimension 1 with β₁ = 2.
  - BV ([FK] (10)) with [FK] (20) at g = 1 gives p+2 free of primes < p^{1/4−ε} (Proved here; standard). Then
    n(n+2) is n^{1/4−ε}-rough, so **c* ≥ 1/4 − ε for integer n**, beating the dimension-2 route.
  - With Lichtman's quoted level 7/12 for λ̃⁻ ([Li23] p. 7), c* ≥ 7/24 − ε = 0.2917. This is proved here relative to
    that quotation; I did not find it stated as a theorem, and Maynard 2020 [28] was not opened for this.
  - With Ω(p+2) ≤ 2 as well: 1/10 (Chen) and 3/11 (Iwaniec's unpublished notes), both as quoted in [GT].
- **Illusory gain.** To reach 7/24 the dimension-2 sieve would need level x^{7β₂/24} = x^{1.2444}. Even 1/4 needs
  x^{1.0666}, and 3/11 needs x^{1.1636}.
  - The largest point of R is x^{6/5}, so even a hypothetical DHR there gives 0.2813 < 7/24. Since R1 holds, DHR cannot
    use that level at all.
  - The comparison point should be the prime-restricted value, 1/4 by a standard argument, and not 0.234.
- Weighted, switching and vector sieves: the sources read give Ω-results (P₃ for p(p+2), Chen, [Kao], [FK], Maynard)
  and no rough-pair exponent for integer n. Not exhaustive.

**R6: answer to (3), parity (Proved here for the Liouville-pattern class; a corollary of the bipartite criterion,
2026-11-15).**
- For every c < 1/2 the target admits all four sign patterns. The type (q₁q₂, ·) with q₁ ≥ n^c is possible because
  c < 1/2. So no fair or weakly fair pattern weight vanishes on it: it is not blocked.
- At c = 1/2 only (p, q) remains, which is twin primes, and 1 − λλ kills it.
- So parity enters only at the endpoint. Below it, the obstruction is the sieve limit and the level region. In this
  class the rough-twin exponent behaves like DHL_Ω[2; 4] (2026-11-20 card) and not like twins.
- The optimal dimension-2 sifting limit is not known. The 2026-11-22 card records Ford's note that it is known only for
  κ ≤ 1/2 and κ = 1; that note was not reopened here. So Type I information alone is not shown to stop short of 1/2
  (Open).
- Heuristic: the four weights (1 ± λ(n))(1 ± λ(n+2)) carry the same Type I data as 1 (assuming Chowla-type
  cancellation). Each keeps one pattern class, and each class is heuristically non-empty for c < 1/2.

## Computed (summary of code/parity/rough_twins_check.out)
- **A:** β₂, α₂, the F₂(3) closed form, κ = 1 and f₁(3.5) all PASS. Negative control: using σ₁ in the κ = 2 system
  gives 2.72 and not 4.2664 (PASS).
- **B:** the exponents of R3 and R4. Three hypothetical DHR values, explicitly marked as not available: 0.2369
  (96/95), 0.2404 (40/39), 0.2813 (6/5).
- **C:** exact identity (PASS) and its negative control (PASS).
- **D:** R1 and R3 boxes (PASS).
- **E:** n ≤ 10⁷ with n and n+2 both n^c-rough, against the heuristic 2C₂Σ_{n≤x}(uω(u))²/log²n with u = 1/c. The
  heuristic is HL-type: independent ω-densities with the twin singular series.
  - Ratios 0.933, 0.956, 0.972, 0.982, 0.992 at c = 0.25, 0.30, 0.35, 0.40, 0.45, all inside the advance window
    [0.75, 1.33].
  - Fixed z = x^c: S(x,z)/(xV(z)) lies between f₂(1/c) − 0.05 and F₂(1/c) + 0.05 at c = 0.15, 0.2, 0.3, 0.4 (PASS).
    The lower bound is trivial for c > 1/β₂.
- **FAIL (endpoint control).** "c = 1/2 strict leaves only (prime, prime)" fails 113 times. The threshold is n^{1/2}
  and not (n+2)^{1/2}, so n+2 = q² with q > √n passes (n = 7, 23, 47, …; all 113 are of this form, checked). This is a
  defect of the control's design, not of the claim in R6, which uses (n+2)^c or large n.

## First unresolved implication
A lower-bound sieve for the pair (n, n+2) whose weights λ(d1, d2) are separable into finitely many (or Mellin-separated)
products, are supported in the region R of R3, and prove n(n+2) n^c-rough for infinitely many n with c > 7/24 (> 3/11
without the Lichtman input). It would have to exploit the part of R beyond the triangle d1d2 ≤ x, which is
concentrated near (x^{2/5}, x^{4/5}) and its mirror, much better than the product vector sieve does (0.2022).
Whether any sieve does this is Open. R5 shows the room is small: even a full triangle of level x^{6/5} would not
suffice.

## Distance to twin primes
Twin primes are c = 1/2. The best exponent located here is 7/24 (conditional on a quoted level) or 1/4 (standard),
and both come from the prime-restricted route. The Kloosterman level adds nothing usable. Above c = 1/3 the target
would already give "n, n+2 ∈ P₂ with all factors > n^{1/3}". That is a statement stronger than anything known for
integers, and it is not parity-blocked in the class. c = 1/2 is parity-blocked.

## Sources not accessible
- Iwaniec, *Almost-primes represented by quadratic polynomials*, Invent. Math. 47 (1978) 171–188, doi:10.1007/BF01578070.
  - `curl -L https://link.springer.com/content/pdf/10.1007/BF01578070.pdf` returned HTTP 200 text/html. It redirected
    to the article landing page with `?error=cookies_not_supported` (paywall or cookie wall; no PDF).
  - The geodesic.mathdoc.fr mirror item IM_1978__47_142575 has metadata only, with no full-text link.
  - The content was used only as quoted in [LO] pp. 1–5.
- Diamond–Halberstam, *A Higher-Dimensional Sieve Method* (CUP 2008), and Diamond–Halberstam–Richert, JNT 28 (1988)
  306–346. Not attempted beyond two web searches, which found no open copy. Content used only as quoted in [Kao], [FK].
- Duke–Friedlander–Iwaniec, *Equidistribution of roots of a quadratic congruence to prime moduli*, Ann. of Math. 141
  (1995). `curl https://www.jstor.org/stable/2118543` returned a "Client Challenge" page (bot wall). It is used for no
  claim: the n² + 1 contrast in R1 is Computed only.
- Iwaniec's unpublished notes (γ = 3/11): unpublished; as quoted in [GT] only.
- Maynard 2020 (arXiv:2006.07088) was not reopened for this card. The 7/12 level is as quoted in [Li23] p. 7.
- Brüdern–Fouvry (vector sieve): not attempted. The inequality used is proved in R4.
