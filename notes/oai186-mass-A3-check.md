# Rung 186: [8] Lemma A.3 against Polymath Cor 4.16, and a recomputation of Stadlmann's two mass integrals (κ_true)

2026-11-30, Session 68, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed exactly or with rigorous interval (ball) arithmetic (script below); **[C-num]** floating-point
cross-check only; **[Cl]** claimed in a source, proof not checked here; **[O]** open.
Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

## What is checked

The "next" items of `notes/oai186-appA6-check.md`:

1. [8] Lemma A.3 (masked reciprocal phases, p. 32) and its application paragraph (p. 33), against the source it
   cites, [15] "Prop. 4.12 and proof of Cor. 4.16" and [15] Lem. 2.10(i). Checked: hypotheses, the densely
   divisible class, the two bounds (A.4) and (A.5), the factorisation exponents, and the ranges in the applications.
2. Stadlmann [19]'s two mass integrals. Lemma 21 (p. 38) is claimed ≤ 3·10^{-7}. Lemma 22 (p. 39) is claimed
   ≤ 10^{-5}. §4.8 (p. 39) gives their sum as ≤ 0.0000103. [8] Prop 2.21 (p. 12) uses κ_true = κ1 + κ2 ≤ 1/50000.
   Both integrals were recomputed with rigorous error control, and the printed limits were checked against the
   regions as the lemmas state them.

Not re-proved: [15] Prop 4.12 itself (Weil/Deligne, the q-van der Corput argument); [15] Lemma 4.8 (complete sums);
the masked modifications in the body of [8]'s proof beyond the local facts checked in A4; the prime-number-theorem
step that turns Σ_n Γ2(n) into the integrals ([19] "standard techniques"; [P]-sketch below).

## Sources

Each PDF was fetched with curl on 30 Nov 2026 into its own new empty directory under `/tmp/claude-0/massA3/`. Each
was read with `pdftotext -layout`. Pages with formulas were rendered with `pdftoppm -r 150` and read as images.

- [8] OpenAI, "Improved short gaps between primes",
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf.
  SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (same as earlier cards).
  Pages used: p. 10 (Props 2.16-2.18, Lemma 2.20, (2.11), (2.14), (2.17)); pp. 11-12 ((2.19)-(2.22), Prop 2.21);
  p. 32 (A.2, Lemma A.3 and proof); p. 33 (application paragraph); p. 36 (larger γ in A.4); p. 37 (A.5).
  Rendered as images: pp. 32, 33.
- [15] D.H.J. Polymath, arXiv:1402.0811v3, fetched from https://arxiv.org/pdf/1402.0811v3. SHA-256
  `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (same as earlier cards).
  PDF pages used: p. 8 (Def 2.1), p. 12 (Lemma 2.10), p. 24 (the e_q convention on P¹ and Example 4.1),
  p. 28 (Lemma 4.8), pp. 32-36 (Prop 4.12 (4.18)-(4.21) and proof), pp. 37-38 (Cor 4.16 and proof), p. 53
  (Type II use of Cor 4.16). Rendered as image: p. 37.
- [19] J. Stadlmann, arXiv:2309.00425v3, fetched from https://arxiv.org/pdf/2309.00425v3. SHA-256
  `d356514b423fbd799642e53ed92cad434b084da3630f444a2cc90c084e9ea399` (same as earlier cards).
  Pages used: p. 9 (Prop 2), p. 37 (Lemma 21), p. 38 (proof of Lemma 21, Lemma 22), p. 39 (end of proof of Lemma
  22, §4.8). Rendered as images: pp. 37-39. The text layer garbles Lemma 21's bound ("≤ 7 3x/(10 log x)"); the
  image reads **3x/(10^7 log x)**.

Script: `code/oai186_mass_check.py`, run with `python3.13 -I`. Output: `code/oai186_mass_check.out`.
**44 checks, 0 failures, 11 of them negative controls.** Runtime 6 s. Part A uses exact `Fraction`/integer
arithmetic, except A4a-b, which compare complex exponentials at 1e-9 on exhaustive finite sets. Part B: the
rigorous values come from python-flint 0.9.0 arb/acb at 120 bits. The two cross-checks use float64 and are [C-num].

## Part 1: [8] Lemma A.3 against [15] Cor 4.16

### Source statements (all [Lit])

- **[15] Cor 4.16 (p. 37, image).** N ≥ 1; ψ_N(x) = ψ((x−x0)/N), ψ smooth with compact support, |ψ^{(j)}| ≪
  log^{O(1)} N. d1, d2 squarefree, not necessarily coprime. [d1,d2] is y-densely divisible, d | [d1,d2], a (d) any
  class, and N ≤ [d1,d2]^{O(1)}. Then
  |Σ_{n≡a (d)} ψ_N(n) e_{d1}(c1/(n+l1)) e_{d2}(c2/(n+l2))| ≪ [d1,d2]^ε ( d^{-1/2}N^{1/2}[d1,d2]^{1/6}y^{1/6}
  + d^{-1}·(c1,δ1')/δ1'·(c2,δ2')/δ2'·N ). The variant bound has d^{-1/2}[d1,d2]^{1/2} as its first term. Here
  δi = di/(d1,d2) and δi' = δi/(d,δi).
  Proof: R = y^{1/3}q^{1/3} ≤ yq gives q = rs with y^{-2/3}q^{1/3} ≤ r ≤ y^{1/3}q^{1/3}; then Prop 4.12(ii),
  Lemma 4.8, and for d > 1 the substitution n = n'd + a "with N replaced by N/d" (p. 38).
- **[15] Prop 4.12 (pp. 32-33).** q squarefree, f = P/Q with deg Q^{(p)} = deg Q for p | q and deg P < deg Q,
  N ≪ q^{O(1)}. (4.21) for q = rs: ≪ q^ε(N^{1/2}r^{1/2} + N^{1/2}s^{1/4} + (N/q)|complete sum|).
- **[15] convention (p. 24).** e_q is evaluated on P¹: e_p(c/0) = 0 for c ≢ 0, and 0/(n+l) reduces to 0, giving 1
  (Example 4.1).
- **[15] Def 2.1 (p. 8):** factorisations exist for every 1 ≤ R ≤ yn. **Lemma 2.10(i) (p. 12):** if m | n and n is
  y-densely divisible, then m is y(n/m)-densely divisible.
- **[8] Lemma A.3 (p. 32, image).** E_m(c;t) := 1_{(t,m)=1} e(c t̄/m), E_1 := 1. d1, d2 squarefree, d | q :=
  [d1,d2] singly y-densely divisible, **N ≥ d**, N ≤ q^{C0}, ψ_N smooth at scale N with fixed-order derivatives
  ≤ powers of log(2qN); δi, δi', B := Π(ci,δi')/δi'.
  (A.4) |S| ≪ q^ε(√(N/d)(qy)^{1/6} + (N/d)B); (A.5) |S| ≪ q^ε(√(q/d) + (N/d)B).
  Proof: X = N/d, m = q/d; masks at nonzero-phase primes change ≤ 2 (complete) or ≤ 4 (differenced) terms; zero-phase
  primes are expanded via 1_{v∉Z} = 1 − Σ_{z∈Z} 1_{v≡z}; m is yd-dense by [15] Lem 2.10(i); "choose r as in
  Cor 4.16; then √r, s^{1/4} ≤ (myd)^{1/6} = (qy)^{1/6}".
- **[8] p. 33.** In the applications d = q0 ≪ Q and N/Q ≫ x^{1/2−2σ−2ω−δ−O(ε)}. The margins are
  1/10 + (98/5)ω + 5δ (Type I r=1), 26ω + 7δ (r=2), 7/17 − O(ε) (Type II, which uses 1/2 − 6ω − δ), and
  12ω + 3δ (minorant smooth factor). So N ≥ d, and also N ≤ q³.

### Step table (Part 1)

| # | Step | Check | Status |
|---|---|---|---|
| 1 | (A.4), (A.5) vs Cor 4.16 term by term | √(N/d)(qy)^{1/6} = d^{-1/2}N^{1/2}[d1,d2]^{1/6}y^{1/6}; √(q/d) = d^{-1/2}[d1,d2]^{1/2}; (N/d)B = d^{-1}N·Π(ci,δi')/δi'; δi, δi' are defined identically | [Lit], identical |
| 2 | Densely divisible class | both: q = [d1,d2] singly y-densely divisible, d \| q. [8]'s proof factors m = q/d (yd-dense by Lem 2.10(i)); [15] factors q. A2a: Lem 2.10(i) on 4454 triples (q < 1200 squarefree, y ∈ {2,3,7/2,5,11}, d \| q). A2b: r = the largest divisor of m with r³ ≤ qy (R = (myd)^{1/3} ≤ yd·m is always admissible) gives r³ ≤ qy and s³ ≤ (qy)², i.e. √r, s^{1/4} ≤ (qy)^{1/6}. NEG A2c: m is not always y-dense, so the yd loss is needed | [P + C] |
| 3 | Hypothesis N ≥ d (added by [8]) | [15]'s d > 1 reduction applies Prop 4.12 at length N/d, which needs N/d ≥ 1. The first bound of Cor 4.16 as printed (N ≥ 1 only) fails for N < d: take d = q, a fixed N ≥ 2 (N = 1 makes the hypothesis \|ψ^{(j)}\| ≪ log^{O(1)} N degenerate) [corrected in audit], ψ fixed with ψ(0) = 1, x0 = a, a + li units. Then LHS = 1 while RHS ≪ q^{ε−1/3}y^{1/6} → 0. The variant bound is not contradicted (for N < d, LHS ≤ 1 ≤ RHS) [corrected in audit] for y = q^{o(1)} (e.g. q primorial, y its largest prime: y-smooth ⇒ y-dense, Lem 2.10(iii); 30030 checked) [C: A3 NEG ×3]. With N ≥ d the first term is ≥ 1 | [P + C]; **MISPRINT in [15]**, corrected by [8] |
| 4 | N ≤ q^{C0}; derivative bounds | = [15]'s N ≤ [d1,d2]^{O(1)}. [8] allows log(2qN)^{O(1)} where [15] has log^{O(1)} N. The losses enter only through completion and are absorbed into q^ε since N ≤ q^{C0} | [P]; FORM |
| 5 | Masks (E_m vs [15]'s P¹ convention) | They differ only at poles: [15] gives 1 at a pole of a zero-phase term (0/0 → 0); the mask gives 0. A4a: per prime the two local functions differ in ≤ 2 points (p = 5, 7, 11, 13, all c1, c2, l1, l2). A4b: masked exclusive-prime mean = −1/p (p ∤ c) or (p−1)/p (p \| c), so it is ≤ [15]'s factor (c,p)/p. A4c: for nonzero f, f(X+h) − f(X) is a nonconstant rational function for every h ≢ 0 (p = 5..13, exact polynomial test). NEG A4d: at p = 2 there are 2 exceptions (f = 1/X + 1/(X+1) has period 1), so "outside bounded primes" is needed | [P + C]; the rest of the masked proof [Cl] |
| 6 | Zero-phase expansion | Each term restricts v to a class mod p: scale X/p, modulus m/p, mean factor 1/p ≤ the B-factor at p (which is 1). "Scales below one contribute O(q^ε)" is ≤ the first term since √X(qy)^{1/6} ≥ 1 and √m ≥ 1. 5^{ω(q)} = q^{o(1)} | [P] (sketch-level, TERSE) |
| 7 | Margins at p. 33 | the margins are 1/2 − 2σ − 2ω − δ at the largest σ allowed by (2.11) r=1, r=2 and (2.17): exactly 1/10 + 98ω/5 + 5δ, 26ω + 7δ, 12ω + 3δ (A1a-c). Type II σ → 2ω: 1/2 − 6ω − δ (A1d), and 3/34 − 6ω − δ > 16δ/68 ≥ 0 under 68ω + 14δ < 1, so it is > 7/17 (A1e-f) | [C] |
| 8 | A.5 instance (d,d1,d2) = (q0, rq0q1, q2) | N/q0 ≫ x^{2γ−1/2−2ω−δ}, and 2γ − 1/2 − 2ω − δ − (12ω+3δ) = 2(γ − (1/4+7ω+2δ)) (A1g). The first brace in A.5 has exponent (1+28ω+8δ−4γ)/6, which is < 0 iff γ > 1/4 + 7ω + 2δ (A1h-i) | [C] |

**Conclusion (Part 1).** [8] instantiates [15] Cor 4.16 correctly. Its two bounds are Cor 4.16's two bounds
verbatim, with the same δi, δi' and the same class (singly y-densely divisible lcm). The exponent of the
factorisation step is exact. The application ranges are exact. [8]'s added hypothesis N ≥ d is necessary,
because the printed Cor 4.16 is false for N < d (finding 1). What is not re-proved is the masked rerun of [15]'s
Prop 4.12 argument: [8] gives it as a sketch, and only its local facts are checked here (A4).

## Part 2: Stadlmann's mass integrals

### Definitions used (all [Lit], [19] pp. 37-39, images)

Write a = 0.40481, b = 0.59519, ξ = 0.19038, u = 0.23848, αi = log pi/log x. Exactly b = 1 − a, ξ = 1 − 2a and
u = 1 − 4ξ (B0) [C].

- **Lemma 21 (p. 37), Γ2.** Region ξ ≤ α4 < α3 < α2 < α1 < a, α1 + α2 < a, α2 + α3 + α4 > b, n = p1p2p3p4n5,
  weight ψ(n5, p4). Its mass is printed (p. 38) as x(1+o(1))/log x times
  I21 = ∫_{ξ}^{a} ∫_{ξ}^{min(α1, a−α1)} ∫_{ξ}^{α2} ∫_{max(ξ, b−α2−α3)}^{min(α3, (1−α1−α2−α3)/2)}
  dα / (α1α2α3α4(1 − Σ_{i≤4} αi)).
  Claimed ≤ 3x/(10^7 log x).
- **Lemma 22 (p. 38), Γ2.** Region ξ ≤ α2,…,α6 ≤ u, α2, α4 > α3, α2 + α4 < a, α3 + α4 + α5 > b, α6 ≥ α5,
  n = p2⋯p6. Its mass is printed (p. 39) as x/log x times
  I22 = ∫_{ξ}^{u} ∫_{ξ}^{min(u, α2)} ∫_{max(α3, ξ)}^{min(u, a−α2)} ∫_{max(ξ, b−α3−α4)}^{min(u, (1−α2−α3−α4)/2)}
  dα / (Π_{i=2}^5 αi (1 − Σ_{i=2}^5 αi)).
  Claimed ≤ 0.00001x/log x.
- **§4.8 (p. 39):** Σ(1_P − θ*) ≤ 0.0000103x/log x. **Prop 2 (p. 9):** mass ≥ 1 − 2·10^{-5}.
- **[8] (2.20), (2.21), Prop 2.21 (pp. 11-12):** b1 = [19] Lemma 21's Γ2 region verbatim; b2 = [19] Prop 2's
  form, which is Lemma 22's under p2 ↔ p4. κ_true = κ1 + κ2 ≤ 1/50000 "[19, Prop. 2]".

**No Buchstab function enters.** In Lemma 21, n5 is prime because (4/3)b + 2ξ > 1 (B0'). In Lemma 22 and Prop 2,
n6 is prime because 6ξ > 1, and n4 is prime because b + 3ξ > 1 (B0'') [C, exact]. So both Γ2 are sums over
5-tuples of primes, and both integrands are elementary. The corrected ranges of `notes/oai186-appA6-check.md`
(fn 2: the Buchstab cutoff in Υ1; (4.2): p1 < (3x)^{1/2}) concern exact identities for Υ1 and 1_P. They do not
change either Γ2 region, and they carry mass O(x/log²x) [Lit, that card].

From sum to integral, [P]-sketch relative to the PNT. Σ_n Γ2(n) counts the tuples. For fixed p1..p4 (resp.
p2..p5), the last prime runs over [x/P, 2x/P), and the count is ~ (x/P)/log(x/P) = x/(P (1−Σα) log x). Summing
over primes with Σ_p g(log p/log x)/p → ∫ g(α) dα/α gives the printed integrands. ([19] p. 38 and p. 39:
"standard techniques"; [Cl] there, standard.)

### Method (all [C] unless marked)

1. **Innermost variable in closed form.** ∫_L^U dt/(t(S−t)) = (1/S)[log(t/(S−t))]_L^U, where S = 1 − (sum of the
   other three).
2. **Cylindrical cell decomposition, in exact rationals.** It uses every hyperplane occurring in the printed
   limits, in the switches of the printed min/max, and in the non-emptiness conditions U > L. On each open cell
   every branch and constraint sign is constant, so the integrand is one analytic formula. I21: 1078 cells in the
   box, 7 inside the region. I22: 396 cells, 8 inside.
3. **Rigorous quadrature per cell (mapped to [0,1]³).** Tensor Gauss-Legendre uses arb's rigorous nodes and
   weights (`arb.legendre_p_root`). Truncation bound [P]: if g is analytic inside the Bernstein ellipse E_ρ of
   [−1,1] with |g| ≤ M, then the Chebyshev coefficients satisfy |a_k| ≤ 2Mρ^{-k}. Proof: a_k/2 is the
   z^k-coefficient of G(z) = g((z+z^{-1})/2) on the annulus ρ^{-1} < |z| < ρ; take Cauchy's estimate on |z| = ρ.
   Hence inf_{deg p ≤ 2n−1} ‖g − p‖_∞ ≤ 2Mρ^{1−2n}/(ρ−1). The n-point Gauss rule is exact on such p and has
   positive weights summing to 2, so |I − Q| ≤ 8Mρ^{1−2n}/(ρ−1), i.e. 4Mρ^{1−2n}/(ρ−1) on [0,1]. For the tensor
   rule, I³ − Q³ = Σ_k Q^{⊗(k−1)} ⊗ (I−Q) ⊗ I^{⊗(3−k)}. Both Q and I are positive averages, so
   |I³ − Q³| ≤ Σ_k 4M_kρ^{1−2n}/(ρ−1), where M_k = sup|f| with x_k in E_ρ and the other coordinates in [0,1].
   M_k is computed with acb on a complex box covering E_ρ (real half-axis (ρ+ρ^{-1})/4, imaginary half-axis
   (ρ−ρ^{-1})/4). Analyticity is certified on that box: every log argument and denominator has real part > 0
   (an arb-certain comparison). The logs are taken separately, so log z − log w is the principal log(z/w).
   ρ is chosen from {8, 6, 4, 3, 2, 1.5, 1.25}; ρ = 4 and ρ = 8 were used.
4. **Cross-check 1 [C-num]:** scipy `nquad` (adaptive Gauss-Kronrod, float64) on the same cells.
5. **Cross-check 2 [C-num], independent of steps 1-3.** The regions are taken exactly as stated in the lemma
   statements, as 4-D convex polytopes in (α1..α4) resp. (α2..α5); the last α is 1 − Σ, with all of its
   conditions. Each polytope is built by half-space intersection and Delaunay-triangulated, and a collapsed-coordinate
   (Duffy) tensor Gauss-Legendre rule is applied on each 4-simplex. This uses neither the printed integral limits,
   nor the closed-form inner integral, nor the cell decomposition.
6. **Decomposition check:** the exact rational volume of the union of cells (Simpson's rule is exact here) equals
   the half-space polytope volume (scipy ConvexHull) to 1e-12 relative (B19).

### Computed values

| Integral | Rigorous enclosure (GL n = 12, arb) | Truncation bound | scipy (same cells) | Statement-region simplex method | Source's bound | ≤ bound? |
|---|---|---|---|---|---|---|
| I21 (κ1) | 2.42081102073379·10^{-7} ± 4·10^{-23} | 1.0·10^{-23} | 2.420811020733793e-07 | 2.420811020733796e-07 | 3·10^{-7} | **yes** (0.807 of it) |
| I22 (κ2) | [9.09187712599, 9.09187712808]·10^{-6} | 1.05·10^{-15} | 9.091877127034817e-06 | 9.091877127034956e-06 | 1·10^{-5} | **yes** (0.909 of it) |
| sum (κ_true) | [9.33395822806, 9.33395823015]·10^{-6} | | | | 1.03·10^{-5} ([19] §4.8); 2·10^{-5} ([8]) | **yes**; sum/(1/50000) ≤ 0.466698 |

- GL n = 8 and n = 12 give overlapping enclosures (B1, B2). The scipy value and the statement-region value lie
  inside the enclosure (B3, B4) or agree with its midpoint to 2·10^{-14} relative (B12, B13).
- The Prop-2 / [8] (2.21) form of b2 (α2 + α3 + α5 > b) gives the same value as Lemma 22's form, to 10^{-15}
  (B14). So κ2 is the same object in [8] and [19].
- In the region the printed min/max simplify (B17, B18): for I21 the lower α4-limit is always b − α2 − α3; for
  I22 the α5-limits are always [b − α3 − α4, (1−α2−α3−α4)/2]. These facts are reported, not used: the rigorous
  computation keeps the printed min/max via the decomposition.
- **Negative controls** (each must fail the claim it negates):
  - B9: "I22 ≤ 0.5·10^{-5}" fails. B10: "I21 ≤ 10^{-8}" fails.
  - B11: I22(1+10^{-6}) lies outside the enclosure.
  - B15: dropping α1 + α2 < a in Lemma 21 gives 2.67·10^{-6}.
  - B16: dropping α6 ≥ α5 in Lemma 22 gives 5.46·10^{-5}.
  - B16': b → b + 0.001 in Lemma 22 gives 6.83·10^{-6}, outside the enclosure.
  - A2c, A3 (×3), A4d as in Part 1.

**Conclusion (Part 2).** κ1 = I21 = 2.4208110207·10^{-7} and κ2 = I22 = 9.0918771270·10^{-6} [C, rigorous],
so κ_true = 9.33395823·10^{-6}. Each is below [19]'s stated bound. The sum is below [19]'s 1.03·10^{-5} and below
[8]'s 1/50000, with a factor 2.14 to spare. The printed integral limits agree with the regions stated in the
lemmas (to 2·10^{-14}), so there is no misprint in either integral.

## Findings

**No ERROR and no GAP.**

1. **MISPRINT (in [15] Cor 4.16, p. 37; corrected by [8]).** Cor 4.16 assumes only N ≥ 1. For d > 1 and N < d
   its first bound is false as printed: d = q and a fixed N ≥ 2 give LHS = 1 and RHS ≪ q^{ε−1/3}y^{1/6} [P + C]
   (the variant bound survives, LHS ≤ 1 ≤ RHS; N = 1 replaced by N ≥ 2 because log N = 0 degenerates the
   derivative hypothesis) [corrected in audit]. No standing convention of [15] (§1.3, Def 1.2) supplies N ≥ d. Its proof needs
   N/d ≥ 1, because it applies Prop 4.12 at length N/d. [8] Lemma A.3 adds N ≥ d and verifies it in every
   application (p. 33) [C]. The misprint is expected to be harmless in [15], whose uses (pp. 53-56, d = q0) are in long-sum ranges; this was not re-verified use by use here [corrected in audit: previously asserted without check].
2. **FORM.** [8] factors m = q/d (yd-densely divisible, [15] Lem 2.10(i)) where [15] factors q (y-densely
   divisible). Both give √r, s^{1/4} ≤ (qy)^{1/6} [C]. [8] also states derivative bounds with log(2qN) in place
   of log N; this is harmless since N ≤ q^{C0}.
3. **TERSE ([8] proof of Lemma A.3).** The masked rerun of [15]'s Prop 4.12/Cor 4.16 is a dense sketch. Three
   of its local facts were checked exhaustively for p = 5..13 (A4a-c): the two-point change, the mean −1/p, and
   "translated difference constant iff p | h". The restriction to large primes is needed (p = 2 has exceptions,
   NEG A4d). The full masked argument remains [Cl].
4. **FORM ([19] Lemma 21, p. 38).** The text layer of the bound reads "7 3x/(10 log x)"; the image reads
   3x/(10^7 log x). The computed 2.42·10^{-7} is consistent with the image reading.
5. **Observation (not a defect).** [19]'s bounds are upper bounds with slack: 3·10^{-7} vs 2.42·10^{-7}, and
   10^{-5} vs 0.909·10^{-5}. The true deficit is κ_true = 9.334·10^{-6}. [8] needs only κ_true ≤ 1/50000 =
   2·10^{-5} ([8] §4.3, p. 27, (4.21): κ_def := 1/50000, "κ_true ≤ κ_def" [Lit]). That holds with a factor 2.14.

## Classification

**[8] Lemma A.3 is a correct instantiation of [15] Cor 4.16 at the level of statements, exponents and ranges.
κ_true ≤ 1/50000 is verified by rigorous computation.**

- Lemma A.3: hypotheses, class, bounds, exponent of the r, s choice, and application margins verified
  [Lit + P + C]. The added hypothesis N ≥ d repairs a misprint in [15]. The masked proof body stays **[Cl]**
  (TERSE), relative to [15] Prop 4.12 and Lemma 4.8, which are [Cl] here (Weil).
- [19]'s Lemma 21 and Lemma 22 integrals are **[C] (rigorous)**: κ1 = 2.42081102·10^{-7} ≤ 3·10^{-7} and
  κ2 = 9.09187713·10^{-6} ≤ 10^{-5}, so κ_true ≤ 9.334·10^{-6} < 1/50000. The PNT step from Σ_n Γ2(n) to the
  integral is standard and was sketched here [P-sketch]. The other parts of [19] Lemmas 21/22 (Type II
  disposal of Γ1, Υ2, Υ4) stay [Cl] as in the A6 card.
- With this card, the remaining [Cl] inputs of [8]'s Prop 2.21/2.22 chain are the analytic ones named in the A4
  and A6 cards: [15] Prop 4.12 and Lemma 4.8 (Weil), Deligne/Katz via Lemma A.4, [15] §5 dispersion, Lemma A.1
  (Shiu), the classical Siegel-Walfisz theorem, Heath-Brown, and (2.18).
- (3.11) remains **Open** in this project. 186 stays **not adopted**.

Counts: 8 steps (Part 1) plus 6 method steps (Part 2). 5 findings: 0 ERROR, 0 GAP, 1 MISPRINT (in [15]), 2 FORM,
1 TERSE, 1 observation. Script: 44 checks, 11 negative controls, 0 failures, 6 s.

**Next first unresolved implication.** The masked rerun inside [8] Lemma A.3 is the one piece of A.3 still [Cl]:
the q-van der Corput step of [15] Prop 4.12(ii) with the 1_{v∉Z} expansions at zero-phase primes, and the claim
that the gcd summation "applies unchanged". After that, the remaining analytic inputs are the A.4 ones (Lemma A.4
Deligne/Katz inputs and [15] §5.3 dispersion). Those are literature theorems, not [8]'s new content.

## Audit (fresh-context, Session 68)

**Verdict: PASS with minor corrections. 0 ERROR, 0 GAP, 1 OVERSTATEMENT, 2 SLIP, 2 STYLE.** The classification
survives: [8] Lemma A.3 matches [15] Cor 4.16 (bounds verbatim, with N ≥ d added), and κ_true = 9.334·10^{-6} < 1/50000.

Sources were re-fetched into new empty directories under `/tmp/claude-0/audit-mass/`, and all three SHA-256s match
the ones above. Read with `pdftotext -layout`. Rendered as images: [19] pp. 37-39 and [8] p. 32. The [15] Cor 4.16
statement and proof were read from the text layer (pp. 37-38), along with §1.3/Def 1.2 (pp. 5-6). The script
reproduces `.out`; only the runtime differs.

**Independent recomputation** (my own script, not in repo; it uses neither the card's cells, nor the closed form,
nor arb). The regions were re-derived from the lemma statements. Lemma 21 Γ2: ξ ≤ α4 < α3 < α2 < α1 < a,
α1+α2 < a, α2+α3+α4 > b, and α5 := 1−Σ ≥ α4 (from ψ(n5,p4) and n5 prime). Lemma 22 Γ2: all of α2..α6 in [ξ,u],
α2,α4 > α3, α2+α4 < a, α3+α4+α5 > b, α6 ≥ α5. The two methods:
(i) Plain Monte Carlo, 2·10^8 uniform points in a box asserted to strictly contain the region, with the raw
inequalities as the indicator. Results: I21 = 2.4224(41)·10^{-7}, I22 = 9.0888(23)·10^{-6}, and the Prop-2 form
9.059(33)·10^{-6}. All are within 1σ of the enclosures.
(ii) 4-level nested adaptive `quad` (epsrel 1e-8), all levels numeric, with my own limits (α2 > b/3, α3 > (b−α2)/2,
and an explicit α6 ≤ u). Results: I21 = 2.4208110207·10^{-7} and I22 = 9.0918770823·10^{-6}, which agree with the
enclosures to 2·10^{-11} and 5·10^{-9} relative. Sum 9.333958·10^{-6}, ratio 0.466698 to 1/50000.

**Mutation tests** (copies of the script):
- Shrinking the Lemma 22 α4 upper limit by 10^{-3} makes B13 and B19 FAIL.
- Shifting b by 10^{-4} in the statement-region H21 makes B12 FAIL.
- a → 0.40482 makes B0, B17 and B18 FAIL.
The checks are not vacuous. One caveat: B12/B13 share the constants a, b, ξ, u with the main computation, so they
do not test the transcription of the constants. B0 tests the constants' relations, and the images confirm the
values.

**Buchstab removal: confirmed.**
- Lemma 21: n5 has no prime factor < p4. If it were composite, α1+…+α4+2α4 ≤ 1. But α1 ≥ (α2+α3+α4)/3 gives
  Σ_{≤4} + 2α4 > (4/3)b + 2ξ = 1.174. Also n5 ≠ 1, since Σ_{≤4} < a + a < 1.
- Lemma 22 Γ2 is a sum of 1 over five primes, so no sieve weight enters. In Υ1, n6 is prime because 6ξ > 1, and
  in Γ, n4 is prime because b + 3ξ > 1.
- α6 ≤ u is automatic (Σ_{2..5} ≥ 4ξ = 1−u), so the printed limits omit nothing.

**Polymath counterexample: genuine, but restricted.** [15] states only "N ≥ 1". Its standing conventions (§1.3,
Def 1.2: asymptotic notation, x → ∞, fixed constants) give no N ≥ d. The d > 1 proof step "N replaced by N/d"
silently needs N ≥ d. Checked against arXiv v3 only; the journal version (Res. Math. Sci. 2014) was not checked.

Findings:
1. **SLIP (card step 3, finding 1).** The card said "Cor 4.16 is false". Only the *first* bound fails. The
   variant bound has RHS ≥ q^ε(q/d)^{1/2} ≥ 1 ≥ LHS when N < d. Corrected in place.
2. **SLIP (card step 3, finding 1, script A3).** The counterexample used N = 1, but then the hypothesis
   |ψ^{(j)}| ≪ log^{O(1)} N reads ≪ 0 (degenerate). Any fixed N ≥ 2 works with the same exponents. Corrected in
   the card and in the A3 labels and comments; `.out` regenerated (44 checks, 0 failures).
3. **OVERSTATEMENT (finding 1).** "Harmless in [15], where N ≥ q0 in every use" was asserted without a per-use
   check. [15] uses Cor 4.16 at pp. 53-56 with d = q0. Softened in place.
4. **STYLE (script docstring).** It described cross-check 2 as a "raw midpoint grid"; the code is a Delaunay +
   Duffy Gauss-Legendre rule. Fixed.
5. **STYLE (script A3).** The three "A3 NEG" checks are exponent arithmetic confirming the counterexample. They are
   not negative controls of a check, so the count of 11 negative controls overstates the controls by 3. Not changed.
