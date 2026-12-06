# Audit of route card R (rough twin pairs, Kloosterman-fraction level), 2026-12-06 (fresh-context adversarial referee)

Audited: `notes/parity-attempts/2026-12-06-rough-twins-kloosterman-level.md` (the card) and
`code/parity/rough_twins_check.py` with its output `code/parity/rough_twins_check.out`. I did not edit either file.
I re-ran the script with `/usr/bin/python3 -I code/parity/rough_twins_check.py` and got **31 PASS, 1 FAIL, 52.6 s**.
The output is identical to the committed `.out` apart from the timing line. All three files are untracked in git, so
there is no history to show that the tolerances were fixed before the first run (finding G6).

Independent audit computations (in the scratchpad, not committed):
- I recomputed the linear-sieve f and F by integrating the delay equations, and I re-optimised the product vector sieve
  over R and over the plain triangle a + b < 1. Results: 0.2017 on a 0.005 grid at (0.435, 0.69), which agrees with the
  card's 0.2022 on its finer grid; 0.18877 on the triangle, attained at the symmetric point.
- I recomputed the largest a + b in R: 1.199 at (0.399, 0.8).
- By hand, I checked V(0.435/c, 0.695/c) at c = 0.2022 with Kao's closed forms. It changes sign there.

Literature: I downloaded every cited PDF again (scratchpad/dl). All nine SHA-256 prefixes match the card: DFI
b56987587a54034e, BC 439665281e775e83, Kao c5c6cd75d0ca769c, Fr a2c1b516c4f0ee5c, FK 8a2dff602af87391, LO
52a580bf73225123 (this is `lemkeoliver.github.io/papers/04-Quadratic.pdf`; the older preprint on the same site has a
different hash and a different title), GT v2 4f8c5a757831ae58, GT v1 f5a6cab68bb74f2b, Li23 665693af46aee2d7. I also
opened Maynard arXiv:2006.07088v1, pp. 2–3, which the card did not reopen. I reproduced both access failures:
- Springer gave HTTP 200 text/html, redirected to `...BF01578070?error=cookies_not_supported&code=...`.
- JSTOR gave HTTP 200 text/html, a challenge page.

**Summary count: 2 errors, 6 gaps, 6 overstatements, 7 slips, 4 style.**

**Classification "located (no-go met: the gain is illusory)": stands, and is in fact stronger than the card says.**
- The card compares the largest hypothetical DHR value inside R, 6/(5β₂) = 0.2813, with 7/24. 7/24 rests on a single
  informal sentence in Lichtman.
- BFI's level 4/7 for well-factorable weights at a fixed residue gives 2/7 = 0.2857 > 0.2813 by the same standard
  argument. That level is published (BFI 1986 Thm 10, stated on Li23 p. 3, which the card read). So the "illusory"
  verdict does not need the 7/12 quotation (finding E1).
- What must change: the unconditional threshold in the first unresolved implication; the endpoint parity statement
  (E2); the novelty statement for R3, which is essentially Bettin–Chandee Corollary 1 (G1); and three absolute claims
  that are only conditional (O1–O3).

Twin primes stay OPEN. The card makes no claim of progress on twin primes or of a way round parity.

## What I checked and found correct
- **Root identity (R0, R2).** For odd squarefree d = d1d2, the root of n ≡ 0 (d1), n ≡ −2 (d2) is ν = d1·t with
  d1t ≡ −2 (d2), so t ≡ −2·d̄1 (mod d2). Then ν/d = t/d2 exactly, so ν/d ≡ −2d̄1/d2 (mod 1) with no error term. For odd
  p, the roots 0 and −2 are distinct and p cannot divide both n and n+2. So the 2^{ω(d)} roots are in bijection with
  the splittings. Correct.
- **R1 identity.** If d1 > x then d1 ∤ n for 1 ≤ n ≤ x. If d2 > x+2 then d2 ∤ n+2. Both counts are 0, so
  r = −x/(d1d2). For d > x+2 both (d,1) and (1,d) qualify, so N_x(d) ≥ 2. The decomposition of Σλ_d r_d is exact.
  The prime example gives −2xΣ_{x<p≤2x}1/p ~ −(2 log 2)x/log x. Correct.
- **R3 derivation.**
  - The counting formula x/d − ψ((x−ν)/d) + ψ(−ν/d) is right, given 1 ≤ ν ≤ d.
  - Vaaler at H = MN·x^{δ−1}: the h = 0 term of the majorant costs MN/H = x^{1−δ}. The other majorant terms are
    again Kloosterman-fraction forms with coefficients |α||β|.
  - The phase e(h(x−ν)/d) is e(hx/(d1d2))·e(2h·d̄1/d2), so a = 2h ≤ 2MN·x^{δ−1}, and the factor (1 + a/MN)^{1/2} is ≪ 1.
  - The smooth factor has η ≤ x^δ. DFI's Corollary (p. 25) requires (1.8) for 0 ≤ j, k ≤ 2, and that holds.
  - The exponents follow:
    - DFI Thm 1 gives a + b + max < 2 and a + b + 2·min < 2, with maximum 6/5 at (2/5, 4/5).
    - BC Thm 1 with ‖ν‖ ≍ A^{−1/2} gives (17/20)(a+b) + max/4 < 1 and (7/8)(a+b) + max/8 < 1. The balanced limit is
      40/39 (the second inequality gives 16/15).
    - DFI Thm 2 gives (7/8)(a+b) + (11/48)max < 1, with balanced limit 96/95.
  - All correct, as a sketch.
- **R4.** The identity AB − (A⁻B⁺ + A⁺B⁻ − A⁺B⁺) = (A⁺−A)(B⁺−B) + B⁺(A−A⁻) + A⁺(B−B⁻) holds. Every term is ≥ 0 using
  only A, B ≥ 0. The symmetric threshold 2·log(s−1) > 1 gives s > 1 + √e = 2.64872, and the three symmetric c values
  are right. The optimum 0.2022 is reproduced (see above). The plain triangle gives only 0.18877, so R does add 0.013
  to the product sieve, and the result is still below 1/β₂.
- **R5 arithmetic.**
  - 1/β₂ = 0.23439.
  - 7β₂/24 = 1.2444, β₂/4 = 1.0666, 3β₂/11 = 1.1636.
  - 6/(5β₂) = 0.28126, (96/95)/β₂ = 0.23685, (40/39)/β₂ = 0.24040.
  - BV plus the linear lower-bound sieve: f₁(s) > 0 for s > 2, so z = x^{1/4−ε}. This gives c ≥ 1/4 − ε. Correct and
    standard.
- **R0 and R6 (parity).** For 1/3 < c < 1/2 there are three or four possible types and four sign patterns. 1 − λλ
  vanishes exactly on (p, q) and (q₁q₂, q₃q₄); 1 + λλ vanishes exactly on the mixed types. So neither weight kills the
  target. A target that meets all four (λ(n), λ(n+2)) patterns cannot be killed by a non-negative pattern weight of
  mean 1, so it is not blocked in the class. This is consistent with 2026-11-16-chen-consistency-test.md. The pattern
  counts at c = 0.4 are reproduced.
- **Literature items that say what the card says.**
  - DFI pp. 23–25: (1.2), Thms 1–3, the remark after Thm 1 and the Corollary.
  - BC p. 2: (1.1), Thm 1 (1.2) and Remark 1 (1.3). Remark 1 is on p. 3.
  - Kao p. 6: Thm 2, (11)–(16), f₁ and F₁. Kao p. 7: "α2 = 5.3577... and β2 = 4.2664...", and F₂ on (0, 4].
  - Fr p. 2, Table 1: 4.266 and 4.516.
  - FK: (10) p. 3; (12)–(18) p. 4; (19)–(20), α₁ = β₁ = 2 and α_g > β_g > 2 on p. 5.
  - LO p. 2: Thm 1 and the negative discriminant. LO p. 4: Lemma 2, bilinear remainder. LO p. 5: Lemmas 3 and 4,
    γ₀ = (1−α₀)/(2(1+β₀)), and Cauchy–Schwarz over m.
  - GT v2 pp. 18–19 and v1 p. 15: the 1/10 and 3/11 quotations.
  - Li23 p. 6, footnote 7 ("λ̃^± ... well-factorable") and p. 7 ("at least 7/12 by [28]"); a = −2 in §7.2.
  - Maynard arXiv:1205.4610 is "Almost-prime k-tuples". Kapoor arXiv:1910.02885 is "Almost-Primes Represented by
    Quadratic Polynomials". Both as described.
- **Script.**
  - The DHR shooting is genuine. β₂ = 4.26645 and α₂ = 5.35775 agree with Kao to 5e-5, at a tolerance of 2e-3.
  - The Kao F₂(3) closed form matches to 1e-6.
  - The fix to the E heuristic is mathematically right. The count runs over odd n only, because even n are never
    rough. The density 2C₂(uω(u))²/log²n is per integer, so the odd-n sum must be doubled.

## Errors
**E1. The unconditional benchmark is 2/7, not 3/11 (first unresolved implication; summary; R5).**
- *Location.* The card says "c > 7/24 (or, unconditionally on Lichtman, > 3/11)". R5 lists 1/4, 3/11 and 7/24 as the
  prime-restricted ladder.
- *What is wrong.*
  - BFI 1986 (Thm 10) gives level 4/7 for well-factorable weights at a fixed residue a. Li23 p. 3 (1.3) states this:
    "up to level ϑ < 4/7". The card read that page.
  - Iwaniec's linear-sieve weights λ̃^± are well-factorable (Li23 footnote 7, already cited by the card). So the same
    argument as for 7/24 gives c* ≥ 2/7 − ε = 0.2857, relative to a published theorem rather than an informal quotation.
  - The repository already records "BFI 4/7 = 0.5714 (well-factorable)" at a = −2 in 2026-11-22-level-ladder.md.
  - Consequences:
    - The "unconditional" threshold in the first unresolved implication is too low; it should be 2/7.
    - R5's illusory-gain comparison can be made unconditional: 6/(5β₂) = 0.2813 < 2/7.
- *Fix.*
  - Insert "c* ≥ 2/7 − ε (BFI Thm 10 as quoted in [Li23] p. 3, with Iwaniec's well-factorable λ̃⁻ as quoted in [Li23]
    fn. 7)" between 3/11 and 7/24.
  - Replace "> 3/11" with "> 2/7".
  - Add to R5 that 0.2813 < 2/7, so the no-go does not depend on the 7/12 quotation.

**E2. The endpoint c = 1/2 is mis-stated, and the defence of the FAIL is wrong (R6; §Computed, FAIL paragraph).**
- *Location.* R6: "At c = 1/2 only (p, q) remains, which is twin primes, and 1 − λλ kills it". §Computed: the FAIL "is
  a defect of the control's design, not of the claim in R6, which uses (n+2)^c or large n".
- *What is wrong.*
  - The card's target is "n(n+2) is n^c-rough". If n is prime and n+2 = q² with q prime, then q = √(n+2) > √n for
    every n. So these pairs pass the strict n^{1/2} threshold for arbitrarily large n, not only for small n. The 113
    exceptions up to 10⁷ (7, 23, 47, …) are the start of an infinite family, conjecturally (q² − 2 prime).
  - "Large n" therefore does not remove them. R6 nowhere uses (n+2)^c.
  - The pattern of (p, q²) is λλ = −1, so 1 − λλ does not kill these pairs. Under the card's own definition, the
    c = 1/2 target meets both λλ = +1 and λλ = −1. The pattern-membership test would call it "not blocked".
  - The conclusion survives only at the level of counts: these pairs number O(√x/log x), which is invisible to any
    sieve lower bound of size x/log²x.
- *Fix.*
  - Define the target with threshold (n+2)^c on n+2, or with min p | n(n+2) > (n+2)^c. Or state R6's endpoint as
    "twin primes up to an O(√x) set (p, q²), which no sieve lower bound of size x/log²x can see".
  - Rewrite the FAIL explanation: the control is right to fail. The claim it tests is false as stated under the n^c
    convention, for all n and not just small n.

## Gaps
**G1. R3 is essentially a published corollary; the novelty sentence is wrong (R3 last bullet; Mechanism).**
- The card says "I found no source that states this for n(n+2)".
- BC p. 4, Corollary 1, which the card did not read (it cites BC pp. 2–3 only), treats exactly this. It is an
  asymptotic for T = ΣΣΣΣ_{m1n2 − m2n1 = Δ} f(m1)g(m2)α_{n1}β_{n2} with arbitrary α and β, smooth f and g, and the
  main term ∫ f((x+Δ)/n2) g(x/n1) dx with (n1,n2) | Δ. It improves "the main result of [DFI95]".
- Take Δ = 2, n1 = d1, n2 = d2, m2 = n/d1, m1 = (n+2)/d2. This is Σ α_{d1}β_{d2} #{n : d1 | n, d2 | n+2} with smooth
  n-weights. Its error term (ηR)^{3/2}‖α‖‖β‖(N1N2)^{7/20}(N1+N2)^{1/4}, with R ≍ 1, gives the first BC inequality of
  region (iii).
- DFI 1997 p. 26 also lists determinant-equation applications ([DFI5]).
- *Fix.* Cite BC Cor. 1 (p. 4) and [DFI95] as quoted there. Change "Proved here … I found no source" to "a sharp-cutoff
  variant of BC Cor. 1 with Δ = 2 (our R3 sketch re-derives it from BC Thm 1 and DFI Thms 1–2)". Keep the DFI Thm 1
  region (ii) as the part that is not in BC Cor. 1, since BC Cor. 1 concerns the balanced case.

**G2. 7/24 rests on one informal sentence, and the repository already knew it (R5, Sources not accessible).**
- Maynard arXiv:2006.07088v1 p. 3, Thm 1.2, which I opened, is stated only for "the well-factorable upper bound sieve
  weights λ⁺ for the linear sieve of level D ≤ x^{7/12−ε}".
- The lower-bound level used for 7/24 rests solely on Li23 p. 7 ("ϑ will always be at least 7/12 by [28]", said of
  λ̃^±). 2026-11-22-level-ladder.md recorded exactly this ("stated for lambda^+").
- *Fix.* Say "Maynard Thm 1.2 is for λ⁺ only (p. 3); the λ⁻ level is Lichtman's remark". Together with E1, demote 7/24
  to a remark and make 2/7 the working benchmark.

**G3. R4's main term and coupling are only sketched.**
- The product main term xV(z)[fF + Ff − FF] needs three things: (i) the coprimality (d1,d2) = 1 removed via a W-trick;
  (ii) Π(1−2/p) compared with Π(1−1/p)²; (iii) uniform asymptotics Σλ^±/d = V(f or F + o(1)) for each factor.
- All are standard, but the result is labelled "Proved here".
- *Fix.* Label the main-term formula "standard, sketch (Brüdern–Fouvry not opened)", or write out the
  Σ_{e>w}μ(e)… step.

**G4. R1's no-go concerns the standard main-term model only.**
- For n ≤ x, a d-indexed weight at level D > x is identical to its restriction to the splittings d1 ≤ x, d2 ≤ x+2. The
  defect x·Σλ_d N_x(d)/d is deterministic.
- So the defect could be moved into a modified, non-multiplicative main term instead of being treated as a remainder.
  The card proves only that the hypothesis "|A_d| = g(d)x + r_d with Σ|r_d| small" fails beyond x. It does not show
  that no sieve with a modified main term can use those weights.
- The "order of the main term" claim is Heuristic and not computed, as the card says.
- *Fix.* State R1 as "the standard level-of-distribution hypothesis fails beyond x for d-indexed weights". Add "whether
  a modified main term helps is not examined" (Open). See also O1.

**G5. Overlap with earlier cards is under-reported (Mechanism and novelty).**
- 2026-12-05-hawkins-random-sieve.md, lines 66–67 ([audit] addition), already states the dimension-2 rough-pair result
  "S(x, x^θ) ≫ x/log²x for θ < θ₀ ≈ 1/β₂ ≈ 0.23". The card cites that file only for β₂.
- 2026-11-22-level-ladder.md already lists the fixed-residue levels BV 1/2, BFI 4/7 and Maynard 7/12 (λ⁺ only) at
  a = −2. Those are exactly the inputs of R5.
- *Fix.* Change "No earlier card treats … the rough-twin exponent" to "the dimension-2 value 1/β₂ is stated (standard,
  not opened) in the 2026-12-05 card; the level ladder for a = −2 is in 2026-11-22-level-ladder.md".

**G6. "Tolerances fixed in advance" cannot be verified.**
- The script, the output and the card are untracked. There is no commit of the first run, and no record of its six
  FAILs.
- *Fix.* Commit the first-run output, or quote its six FAIL lines and the pre-fix ratios (≈ 0.47–0.50) in the card.

## Overstatements
**O1. "Weights indexed by d alone … cannot use R" (summary bullet 3) and "Since R1 holds, DHR cannot use that level
at all" (R5).**
- Both are absolute. R1 proves this only for the multiplicative main-term model, and R1 itself adds "unless
  Σλ_d N_x(d)/d cancels" (G4).
- *Fix.* Add "with the standard main term g(d)x".

**O2. "The best product (vector) sieve on R gives c = 0.2022" (summary bullet 4, R4).**
- The optimisation covers one box [1, x^a] × [1, x^b] in R, linear β-sieve weights on each side and the single
  Brüdern–Fouvry inequality.
- It does not cover unions of boxes, Buchstab iterations, weighted or switching variants, or other vector-sieve
  inequalities.
- *Fix.* Say "the single-box linear × linear vector sieve".

**O3. "Even a full triangle of level x^{6/5} would not suffice" (first unresolved implication; R5).**
- This holds only for the DHR limit β₂ = 4.2664. The card itself says in R6 that the optimal dimension-2 sifting
  limit is unknown.
- A dimension-2 sieve with limit β < 4.2 at level 6/5 would beat 2/7, and β < 4.114 would beat 7/24.
- *Fix.* Say "would not suffice with the DHR sieve".

**O4. Novelty ("No earlier card treats the level of n(n+2) beyond x or the rough-twin exponent"; "I found no source
that states this for n(n+2)").** See G1 and G5. *Fix* as there.

**O5. Outcome (b), "holds through the prime-restricted route".**
- Of the prime-restricted values, only 3/11 is a literature statement, and it is as quoted from unpublished notes via
  [GT]. The values 1/4, 2/7 and 7/24 are derivations made here.
- (b) does hold, since 3/11 > 0.2022 and > 1/β₂. But the card should say what it rests on.
- *Fix.* Write "(b) holds via 3/11 (as quoted) and the standard derivations 1/4, 2/7, 7/24".

**O6. R1 contrast with Iwaniec/[LO].**
- The card says "every modulus, prime ones included, has equidistributed roots ([LO] Lemma 4)".
- LO Lemma 4 (p. 5) is an average over m in an interval M < m < M1 with m ≡ µ (d), over all integers rather than
  primes. It says nothing about each modulus, and nothing specific to primes. Equidistribution at prime moduli is DFI
  1995, which the card did not open and treats as Computed only.
- *Fix.* Say "roots of mq equidistribute on average over m ([LO] Lemma 4); at prime moduli, DFI 1995 (not opened;
  Computed here)".

## Slips
- **S1.** "6 lines are negative controls". There are 5 NEG lines: A wrong σ, B box (1, x^{1.2}), C sign flip,
  D unbalanced box, E endpoint.
- **S2.** [DFI] "p. 23, (1.2) … (1.3) is the trivial bound". (1.3) is on p. 24.
- **S3.** [FK] "p. 4, (11)–(18)". (11) is on p. 3. Also, "With H(n) = n+2 this is our sequence" is loose: FK's
  A′ = {nH(n) : x < n ≤ 2x, p | H(n)} carries the extra condition p | H(n).
- **S4.** R6, "The 2026-11-22 card records Ford's note". Ford's note is in 2026-11-22-dimension-ladder.md (line 49);
  the level-ladder card only quotes it. Name the file.
- **S5.** R3 step 3, "In (iii) the worst dyadic A is A = 1". The second BC term is independent of A, so every dyadic
  A contributes equally; only log H is lost. Harmless; reword.
- **S6.** R is open, because a saving x^{−δ} needs strict inequalities. The script's `in_R` uses ≤ and adds `mx <= 1`
  to region (ii), which the card does not state. The grid optimum (0.435, 0.695) lies exactly on 2·min + a + b = 2.
  Values are suprema; say so.
- **S7.** R0: "odd squarefree d = d1d2 with (d1,d2) = 1". Coprimality is automatic for squarefree d.

## Style
- **St1.** The card refers to an unseen task: "answer to (1)/(2)/(3)" (twice for (2)), "as the task says", "The task's
  claim is correct". State the three questions at the top.
- **St2.** Several PASS lines are tautological or check the script's own encoding, not the mathematics. Mark them as
  illustrations:
  - C, "EXACTLY (no O(1/d) error)". ν is built by the same formula, so the Fraction equality is automatic. Only the
    root test ν ≡ 0 (d1), ν ≡ −2 (d2) is substantive. To test exactness, compute ν by brute force or a generic CRT.
  - C, NEG sign flip. It can never match, since 4·d̄1 ≢ 0 mod an odd d2 ≥ 3.
  - C, "roots … are exactly {0, p−2}". This filters [0, p−2] and does not test that there are no other roots.
  - D, "count 0 at p > x+2" and the unbalanced NEG box. Both are 0 by construction.
  - B, "max over R is 6/5", "balanced stops at 40/39" and the NEG box. These test the script's `in_R`, not the
    derivation of R from DFI and BC.
- **St3.** The fixed-z test at c = 0.3 and 0.4 is vacuous. The windows are [−0.05, 2.48] and [−0.05, 4.14] while the
  ratio is ≈ 1. Two of the 31 PASS lines therefore carry no information. Only c = 0.15 and 0.2 have real windows.
- **St4.** The endpoint test is labelled "NEG", but it asserts a positive claim. Relabel it "endpoint check". Per E2,
  its FAIL is informative, not a design defect.

## Overall verdict
The mathematics that carries the classification is correct:
- the exact Kloosterman-fraction form of the roots;
- the trivial-splitting defect for d-indexed weights, under the standard main-term model;
- the DFI and BC region R, with maximum x^{6/5} at (2/5, 4/5) and x^{40/39} balanced;
- the vector-sieve value 0.2022;
- β₂ = 4.2664 and 1/β₂ = 0.2344;
- the prime-restricted c ≥ 1/4 − ε.

The script reproduces exactly, and its β₂ computation is a genuine independent check. Its Kloosterman and region checks
are largely tautological (St2).

The no-go "the gain is illusory" stands, and it should be strengthened: with BFI 4/7 the prime route gives 2/7 − ε,
which beats even the hypothetical DHR value 0.2813 at the top of R. So the verdict needs neither Lichtman's quotation
nor 7/24 (E1).

Required corrections before the card is final:
- E1: the 2/7 benchmark and the threshold in the first unresolved implication;
- E2: the endpoint convention and the FAIL explanation;
- G1/O4: cite BC Corollary 1, the determinant equation, as the published form of R3;
- O1–O3: "cannot use R", "the best product sieve" and "would not suffice" are each conditional.

Nothing in the card or the script claims progress on twin primes or a way round parity.
