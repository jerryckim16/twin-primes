# Rung 186: line-by-line check of the dense-divisibility chain of [8] (Lemma 2.2, Props 2.3/2.4, [17, Prop 1] / [17, Thm 2], Lemmas 4.1/4.3, Prop 4.2) for the actual moduli W[D, E]

2026-11-30, Session 68, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed exactly (script below); **[Cl]** claimed in [8], or cited by [8] from a source not opened here;
**[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT.

## What is checked

This card takes the first unresolved step named by `notes/oai186-prop35-check.md` (step 12 and "Next first
unresolved implication"). That step is the membership W[D, E] ∈ D^(r)(x^δ) for the actual mixed and self-pair moduli,
which (3.11) needs before any distribution estimate can be applied. The card checks:

- Def 2.1 and the elementary facts about it that the chain uses;
- Lemma 2.2: both assertions, and the order-one insertion in its last sentence;
- Prop 2.3 (order three) and Prop 2.4 (orders one and two), including the order-two insertion step that [8]
  attributes to "[17, Prop. 1]";
- the source of Lemma 2.2's first assertion, [17, Thm 2], which was opened and re-derived;
- how §4 uses the chain: Lemma 4.1, Prop 4.2 with (4.10), Lemma 4.3 with (4.16)/(4.17), adjoining W, and the step
  from Y = R^ξ to x^δ.

Not checked here:
- The distribution estimates themselves (Cor 2.19, Prop 2.22, Prop 2.12(iii), App. A; [15], [19]).
- Whether [15]'s own dense-divisibility class is the class of [8] Def 2.1 (the interface item; see Next).
  [corrected in audit: resolved for Def 2.1 itself. [15] = arXiv:1402.0811v3, Def 2.1 (PDF p. 8), is verbatim [8]
  Def 2.1 (every allocation j + k = i − 1), i.e. the starred class. See Audit, finding 2.]
- The per-row numerics (guards, budgets, coverage; [14, Lem 1.1]). These were verified exactly in
  `notes/oai186-lemma11-analytic.md` (rows 9, 10, 18) and are only cited here.
- The band replacement (Lemma 4.4), which is in `notes/oai186-finite-band.md` steps 1-4.

## Sources

- [8] OpenAI, "Improved short gaps between primes", 30 Aug 2026,
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf.
  - Fetched 30 Nov 2026 with curl into the new empty directory `/tmp/claude-0/densediv/`.
  - SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`. This is identical to the SHA in
    `notes/oai186-prop35-check.md`, `notes/oai186-lemma38-check.md` and `notes/oai186-finite-band.md`.
  - Read with `pdftotext -layout`. Printed pp. 4, 5, 24, 25 and 26 were rendered with `pdftoppm -r 150` and read as
    images. Every formula quoted below from those pages comes from the images.
  - Pages used:
    - Def 2.1, the elementary properties, Lemma 2.2 with its proof, Prop 2.3 with (2.1): p. 4.
    - Proof of Prop 2.3, Prop 2.4 with (2.2) and its proof (including the order-two insertion step): p. 5.
    - The small-divisor remark: p. 6, top.
    - (4.1)-(4.5), Lemma 4.1: p. 24. Rest of the proof of Lemma 4.1, (4.6)-(4.10), Prop 4.2, (4.12)-(4.13),
      Lemma 4.3: p. 25.
    - (4.14)-(4.19), Lemma 4.4, adjoining W: p. 26. W := ∏_{p ≤ w0} p with w0 = log log log x: p. 2 (text layer).
    - Bibliography [15], [17], [19]: PDF page 39 (text layer).
- [17] G. Sarajian and A. Weingartner, "An extension of smooth numbers: multiple dense divisibility".
  - [8] cites the journal version, J. Number Theory 280 (2026), 278-317.
  - That version was **not opened**. Crossref gives DOI 10.1016/j.jnt.2025.08.013. `https://doi.org/10.1016/j.jnt.2025.08.013`
    returned HTTP 200 from `https://linkinghub.elsevier.com/retrieve/pii/S0022314X25002458`, but the page is an HTML
    meta-refresh redirect page with no article text. No full text was obtained.
  - **Opened instead: arXiv:2504.02699v2** (24 Sep 2025, 33 pp.).
    - Found through the arXiv API (title search). Fetched with curl from https://arxiv.org/pdf/2504.02699v2 into the
      new empty directory `/tmp/claude-0/densediv/sw/`.
    - SHA-256 `fe3b5a83aa71d40eba7518582ea0a1c394b7e24f3ed66494a2ee8d27d4a63a7e`.
    - Read with pdftotext. pp. 3 and 7 were rendered at 150 dpi and read as images.
  - Pages used:
    - §1.1, the definitions of D_{i,y} and the starred D*_{i,y}, with the examples: pp. 1-2.
    - §1.2: B_θ, Lemma 1 (Tenenbaum), **Prop 1**, **Thm 2**: p. 3.
    - §2: Lemma 2 and the proof of Thm 2: pp. 7-8.
  - The three items [8] cites ("[17, §1.1]" starred class, "[17, Thm. 2]" lower inclusion, "[17, Prop. 1]")
    have exactly these numbers and this content in arXiv v2. That the journal numbering agrees is assumed, not checked.
- Not opened: [15] Polymath 8a (Def 2.1, Lem 2.10, Thm 2.8) [corrected in audit: Def 2.1 and the statement of
  Lem 2.10 were read by the audit in arXiv:1402.0811v3; see Audit]; [19] Stadlmann; [14] the companion (row numerics, cited
  through `notes/oai186-lemma11-analytic.md`). Everything [8] takes from them is **[Cl]**.

Script: `code/oai186_dense_div_check.py`, run with `python3.13 -I code/oai186_dense_div_check.py`. Output:
`code/oai186_dense_div_check.out`.

- **52 checks, 0 failures**, of which **14 are negative controls** that fail as required. Runtime 42 s on one core
  (run under `nice`).
- All arithmetic is exact (int and `Fraction`). Real powers R^x with rational x are compared after raising both
  sides to the denominator.
- Membership in D^(r)(Y) is decided in two independent ways, which agree on 14 400 cases:
  - by brute force over divisors (chain criterion: the admissible v form a Y-dense chain from 1 to m);
  - by a literal sweep of U over all window endpoints in Def 2.1.
- The checks are finite: exhaustive over small integers, or seeded random. They test each implication as stated,
  and the inequalities used inside the proofs. They do not replace the proofs, which are re-derived below.

## Step table

Notation as in [8]:
- D_{<p} = ∏_{q|D, q<p} q, and D_{≥p} = D/D_{<p}.
- "Singly/doubly/triply dense" means D^(1)/D^(2)/D^(3)(Y).
- In the code, B_θ is S-W's prime-chain class: p_{j+1} ≤ θ(p_1⋯p_j) for all j.

| # | Step (restated) | Re-derivation / check | Status |
|---|---|---|---|
| 1 | **Def 2.1** (p. 4): m ∈ D^(r)(Y) iff, for all j + k = r − 1 and all 1 ≤ U ≤ Ym, m = uv with U/Y ≤ v ≤ U, u ∈ D^(j), v ∈ D^(k). [8] says this is S-W's starred class D*_{r,Y}. | S-W's D*_{i,y} (arXiv p. 2): for each j, {d \| n : d ∈ D*_j, n/d ∈ D*_{i−1−j}} is y-dense and contains 1 and n. The windows [v, Yv] cover [1, Ym] iff the admissible v contain 1 and m with consecutive ratios ≤ Y, so the two definitions are the same. [C]: chain criterion = literal U-sweep. S-W's lists up to 32 at y = 2 are reproduced for i = 1..5. 8424 ∈ D_{3,2} \ D*_{3,2} and 65520 ∈ D_{4,2} \ D*_{4,2}, as S-W state. D* = D for r ≤ 2 holds on m ≤ 3000. Control: the starred and unstarred classes differ at order 3 [NEG A]. | [Lit] + [P] + [C] |
| 2 | Nesting D^(r+1)(Y) ⊆ D^(r)(Y) (p. 4); monotonicity D^(r)(Y) ⊆ D^(r)(Y′) for Y ≤ Y′ (used in §4.2.4; not displayed in [8], but contained in the cited [15, Lem 2.10(0)] [corrected in audit]). | Nesting, by induction on r: for j + k = r − 1, use the allocation (j+1, k) of order r + 1, then D^(j+1) ⊆ D^(j). Monotonicity, by induction on r: for U ≤ Ym, the Y-factorisation also works for Y′ (U/Y′ ≤ U/Y ≤ v, and its factors of orders j, k < r lie in the Y′-classes by the induction hypothesis [made explicit in audit]). For Ym < U ≤ Y′m, take v = m, u = 1 (1 lies in every class); this is valid because m ∈ D^(r)(Y) ⊆ D^(k)(Y) ⊆ D^(k)(Y′). [C] for m ≤ 2000, r ≤ 3, five values of Y. Every Y-smooth m is in D^(r)(Y) for r ≤ 4 [C]. | [P] + [C] |
| 3 | The p. 4 "elementary properties" (divisor/multiple with an adjusted Y; lcm of singly dense integers), from [15, Lem 2.10]. | Not used anywhere in the chain below. Finite check only [C]. The lcm claim, for squarefree integers, also follows from Tenenbaum's criterion. Control: a divisor does not keep the same Y (6 ∈ D^(1)(2), 3 ∉) [NEG A]. | [Cl] ([15] not opened) [corrected in audit: statements [Lit] in [15] Lem 2.10(0)-(iii), arXiv:1402.0811v3 PDF p. 12; proofs not audited. Lem 2.10(0) also contains the monotonicity in Y used in step 15(d), so this citation is not wholly unused]; finite [C] |
| 4 | **Lemma 2.2, first assertion**: for squarefree Q, if p^r ≤ YQ_{<p} for every p \| Q with p > Y, then Q ∈ D^(r)(Y). [8]: "the lower inclusion in [17, Thm. 2]". | [17] Thm 2 (p. 3): S_y ⊆ B_{θl} ⊆ D*_{i,y} ⊆ D_{i,y} ⊆ B_{θu}, with θ_l(n) = max(y, (yn)^{1/i}). B_{θl} is exactly [8]'s hypothesis (p_{j+1} ≤ y or p_{j+1}^i ≤ y p_1⋯p_j), with y ≥ 2 as in [8]. The S-W proof was read (pp. 7-8, Lemma 2 by induction on Ω(n), then Thm 2(ii) by induction on i) and re-derived line by line. Case R ≤ my/p^v: p goes into d_v, and p^v ≤ y d_v. Case R > my/p^v: R′ = R/p ≥ 1 because p^i > my is excluded; p goes into d_w, and p^w ≤ y d_w because p^i ≤ ym. Both cases are correct. [C]: exhaustive over squarefree Q ≤ 30000, r ≤ 4, Y ∈ {2, 3, 5, 10} (6782 hypothesis cases). The upper inclusion holds as well. Controls: exponent r − 1 fails (Q = 6, r = 2, Y = 2); the converse fails (210 ∈ D^(3)(5), but 7³ > 5·30) [NEG B]. | [Lit] + [P] + [C] |
| 5 | **Lemma 2.2, second assertion**: if Q ∈ D^(r)(Y) and W is squarefree, Y-smooth and coprime to Q, then WQ ∈ D^(r)(Y). Its proof adjoins one prime p ≤ Y, p ∤ N at a time. | Induction on r over all N. For U ≤ YN, factor N at U and adjoin p to u (the order j < r instance of the statement). For U ≥ p, factor at U/p and adjoin p to v. The ranges cover [1, YNp] because p ≤ Y ≤ YN. [C]: N ≤ 4000, r ≤ 3, Y ∈ {2, 3, 7, 23/2}, 17 554 cases. Adjoining W = ∏_{p≤w0} p with w0 < Y: 78 cases. Control: a prime Y < p ≤ YN cannot always be adjoined at order 2 (N = 2, p = 3, Y = 2) [NEG C]. Remark [P, C]: if W contained every prime ≤ Y, the only Q > 0 coprime to W in D^(1)(Y) would be Q = 1. In [8], w0 = log log log x ≪ R^ξ, so this degenerate case does not occur. | [P] + [C] |
| 6 | **Order-one insertion** (last sentence of Lemma 2.2's proof): if N ∈ D^(1), p ∤ N and p ≤ YN, then Np ∈ D^(1). | At order 1, both factors are in D^(0) = ℤ_{>0}. The two windows U ≤ YN and U ≥ p overlap because p ≤ YN. [C]: 84 581 cases. Control: p > YN fails [NEG C]. | [P] + [C] |
| 7 | **Prop 2.3**: suppose Y ≥ 2, AB ≤ XY, and f, g are nondecreasing with fg = t³. If (2.1) holds and Q = [D, E] > X, then Q ∈ D^(3)(Y). (2.1) is inherited by d \| D, e \| E. | Fix p \| D with p > Y. Then f(p)D_{≥p} ≤ A. Either the least q \| E with q ≥ p gives g(p)E_{≥p} ≤ g(q)E_{≥q} ≤ B (g nondecreasing, q > Y), or E_{≥p} = 1 and the cross cap g(p) ≤ B applies. Hence p³D_{≥p}E_{≥p} ≤ XY. Since Q_{≥p} \| D_{≥p}E_{≥p}, p³ ≤ XY/Q_{≥p} = (X/Q)YQ_{<p} < YQ_{<p}. Then step 4 with r = 3 applies; Q is squarefree as the lcm of squarefree integers. No coprimality of D and E is used. [C]: 9000 random instances with four (f, g) families and shared primes, 516 non-vacuous: membership, the per-prime display, and the divisor claim. Control: without the cross caps, D = 3, E = 7, Y = 3 fails [NEG E]. | [P] + [C] |
| 8 | **Order-two insertion step** (Prop 2.4 proof, "stated in [17, Prop. 1]"): if N ∈ D^(2), d \| N is singly dense, p > P⁺(N) and p ≤ Y min{d, N/d}, then Np ∈ D^(2). | [17] Prop 1 (p. 3) reads "D_{2,y} = D*_{2,y} = B_θ with θ(n) = y max_{d\|n, d∈D_{1,y}} min(n/d, d)". It is introduced with "**We state the following result without proof**". The step follows from it, but [17] gives no proof, so the support is [8]'s own argument, re-derived here. Only the (0,1) orientation of N is used. (a) U ≤ YN: a singly dense divisor of N. (b) U ≥ p²: v at target U/p, with Yv ≥ U/p ≥ p, so pv is singly dense by step 6. (c) YN < U < p²: pd, since p²/Y ≤ pd ≤ YN (p ≤ Yd and p ≤ YN/d) and pd is singly dense by step 6. The other orientation is the complement at target YNp/U. [C]: 6245 cases (N ≤ 2000, Y = 2, 3, 5), and the three-range construction with its complement executed at every critical U. S-W Prop 1 itself holds on m ≤ 2500, y = 2, 3 [C, finite]. Control: max in place of min fails [NEG D]. | [P] + [C]; [17, Prop 1] is [Lit] as a statement only |
| 9 | **Prop 2.4(i)**: assume Y ≥ 2, D ≤ D0, E ≤ E0, Q > X, (2.2), and E0² ≤ XY. Then Q ∈ D^(1)(Y). | Q ≤ DE0 gives D > X/E0. (2.2) then gives pD_{≥p} ≤ XY/E0 < YD, so p < YD_{<p}. By step 4 with r = 1 (Tenenbaum, [17] Lemma 1), D and every prefix D_{<p} are singly dense. Every prime of E is ≤ E0 ≤ XY/E0 < YD, and step 6 adjoins them. [C]: 838 non-vacuous instances. Control: dropping E0² ≤ XY fails [NEG F]. | [P] + [C] |
| 10 | **Prop 2.4(ii)**: assume in addition pE_{≥p} ≤ XY/D0, D0² ≤ XYE0 and E0² ≤ XYD0. Then Q ∈ D^(2)(Y). | Insert the primes of Q in increasing order, starting from the Y-smooth part. For p \| D with p > Y, set N = Q_{<p}, d = D_{<p}; then p < Yd. If E has a prime ≥ p: p ≤ XY/(D0E_{≥p}) < YQ/(DE_{≥p}) ≤ YN/d. The middle inequality is XD < QD0; the last is Q_{≥p} ≤ D_{≥p}E_{≥p}. Otherwise Q_{≥p} = D_{≥p}, so N/d = Q/D > X/D0, and p ≤ √(XY/E0) ≤ XY/D0 < YN/d, using D_{≥p} ≥ p and D0² ≤ XYE0. Primes of E only are handled symmetrically, using E0² ≤ XYD0. Step 8 then applies. [C]: 302 non-vacuous instances. The two inequalities p < Yd and p ≤ YN/d were traced at every inserted prime. Control: dropping D0² ≤ XYE0 fails (D = 29785, E = 1, Y = 5) [NEG F]. | [P] + [C] |
| 11 | p. 6 remark: the conditions are inherited by d \| D, e \| E; if D ≤ X/E0 or E ≤ X/D0, then [D, E] ≤ X. | [D, E] ≤ DE ≤ (X/E0)E0. Inheritance holds because d_{≥p} ≤ D_{≥p}, and the conditions without a tail are unchanged. | [P] |
| 12 | **Lemma 4.1** (p. 24): assume s_D ≤ S, s_E ≤ T, a = B − T, b = B − S, and Q > R^B. (i) If B + ξ ≥ 2T and the D-predicate holds, Q ∈ D^(1)(R^ξ). (ii) If B + ξ ≥ max(2S − T, 2T − S) and both predicates hold, Q ∈ D^(2)(R^ξ). | Q ≤ DR^T gives s_D > a, and likewise s_E > b, so the H-alternatives hold. H_{2,ξ}(D) = max_{p>Y} log_R(pD_{≥p}) by (4.5) (inclusive tail), so H_{2,ξ}(D) ≤ a + ξ is (2.2) with X = R^B, D0 = R^S, E0 = R^T. The guards are E0² ≤ XY, D0² ≤ XYE0 and E0² ≤ XYD0, exactly. For 1 ≤ Y < 2: the least prime p of D satisfies p > Y, so H_{2,ξ}(D) ≥ s_D + u_p > s_D + ξ > a + ξ, a contradiction; hence D = 1. In (i), E² ≤ E0² ≤ XY < EY gives E < Y < 2. [C], in exponent form with R = 2, ξ ∈ {1, 2, 3}: (i) 254 and (ii) 28 non-vacuous instances. For ξ ∈ {0, 1/4, 1/2, 3/4} the hypotheses force Q = 1; 2473 draws with Q > 1 were all excluded. Control: without the guard of (ii), the conclusion fails [NEG G]. | [P] + [C] |
| 13 | **Prop 4.2** (p. 25) with (4.6)-(4.10): A + C ≤ B + ξ, φ_D + φ_E = 3u, D ∈ O_φ, E ∈ I_φ, Q > R^B ⇒ Q ∈ D^(3)(R^ξ). | Take f = R^{φ_D∘log_R} and g = R^{φ_E∘log_R}. These are nondecreasing, ≥ 1, and fg = t³. H_{φ_D,ξ}(D) ≤ A is f(p)D_{≥p} ≤ R^A. The opposite-root cap φ_E(M_ξ(D)) ≤ C gives the cross cap g(p) ≤ R^C at every witness, by monotonicity. Caps R^A·R^C ≤ R^B·Y, so Prop 2.3 applies (step 7). For 1 ≤ Y < 2, the per-prime display at the least prime gives p³ < Y, a contradiction. (4.10): φ_D = min(3u/2, L), φ_E = max(3u/2, 3u − L), both ≥ 0, nondecreasing and 0 at 0 [C]. [C]: 120 non-vacuous instances. Controls: A + C > B + ξ fails, and dropping the opposite-root conditions fails (D = 23, E = 1) [NEG G]. | [P] + [C] |
| 14 | **Lemma 4.3** and its use (pp. 25-26). | This is Lemma 4.1(ii) with S = T: then a = b = c and the guard is B + ξ ≥ T ⇔ c + ξ ≥ 0 [C]. 86 non-vacuous instances [C]. (4.16) holds exactly: 1/2 + 2ω_s − 2ρT1 = 55122259/13124945000, and c_s + ξ_s = 1.0501 > 0 [C]. R^{B_BV} = x^{ρ*/(2ρ)} < x^{1/2} [C]. "Row 12 implies S(B_BV, T1, ξ_s)": b_{n,12} < c_s, and ξ_s > ξ_{n,12} gives fewer witnesses. The (4.17) numbers were verified in `notes/oai186-lemma11-analytic.md` row 18 and are not recomputed here. | [P] + [C]; (4.17) [C, earlier card] |
| 15 | **Actual moduli W[D, E]**: (3.11) needs W[D, E] ∈ D^(r)(x^δ) for every compatible pair of coefficient roots, mixed or inner self-pair, in each row band. | (a) The coefficients λ_d(y) vanish unless d divides some supported r, so D = ∏d_j is a divisor of a supported product. All source predicates are divisor-closed (p. 25 and (4.5); `notes/oai186-finite-band.md` step 3), so D and E satisfy the row predicates. The roots are squarefree. (b) Mixed pair: outer s_D ≤ S, inner s_E ≤ T0 or T1. A row with lower edge B gives Q = [D, E] ∈ D^(r)(R^ξ) by Lemma 4.1 (r = 1, 2) or Prop 4.2 (r = 3). D and E may share primes (same coordinate), which steps 7, 10 and 12 allow. Inner self-pair: Lemma 4.3 above R^{B_BV}, and BV below. The row guards and budgets (B + ξ = S + T_ν + e; A + C = B + ξ) were verified exactly in `notes/oai186-lemma11-analytic.md` rows 9-10. (c) W = ∏_{p≤w0} p is squarefree, P⁺(W) ≤ w0 < R^{ξ_min} for large x, and the roots are coprime to W ([Lit] p. 26), so step 5 gives W[D, E] ∈ D^(r)(R^ξ). (d) R^ξ = x^{(ρ*/ρ)δ} < x^δ ((4.19)), so step 2 gives W[D, E] ∈ D^(r)(x^δ). (e) The size bound W[D, E] ≤ x^{ρ*B⁺ + o(1)} < x^{1/2 + 2ω − ε} comes from (4.19) and `notes/oai186-finite-band.md` step 7. The band version (Lemma 4.4) only shrinks the supports. | [P] relative to the row numerics (verified exactly, earlier cards) |

## Findings

**No ERROR. No GAP. No MISPRINT** in pp. 4-6 or 24-26 as rendered. Every inequality of the proofs of Lemma 2.2,
Props 2.3/2.4, the order-two insertion step, Lemmas 4.1/4.3 and Prop 4.2 was re-derived and holds as printed.

1. **TERSE (citation of [17, Prop. 1]).** [8] says the order-two insertion step is "stated in [17, Prop. 1]". In
   arXiv v2, Prop 1 is the characterisation D_{2,y} = D*_{2,y} = B_θ, which S-W explicitly state **without proof**.
   The wording "stated in" is accurate, and [8] supplies its own complete proof (step 8), so nothing rests on the
   unproved Prop 1. A reader should not take "[17, Prop. 1]" as a proved source.
2. **TERSE (monotonicity in Y).** Passing from D^(r)(R^ξ) to D^(r)(x^δ) uses D^(r)(Y) ⊆ D^(r)(Y′) for Y ≤ Y′. [8] does
   not display this, and does not invoke it at p. 26 [corrected in audit: the original "[8] never states this" was too
   strong; [8] p. 4 cites [15, Lem 2.10(0)-(iii)], and Lem 2.10(0) states exactly this monotonicity]. It is also proved
   here by induction (step 2) and checked [C].
3. **TERSE (implicit uses in Prop 2.4).** Two facts in the proof are left implicit:
   - "D and each of its initial prime products are singly dense" is step 4 with r = 1 (Tenenbaum = [17, Lemma 1]).
   - "order-one insertion" is the last sentence of Lemma 2.2's proof.

   The proof of (ii) also only says the case of primes of E alone is "interchanging". That case uses the third
   condition E0² ≤ XYD0, which is checked here (step 10).
4. **TERSE (notation in §4.2.1).**
   - Lemma 4.1 and Prop 4.2 use B, S, T without introducing B. S and T are generic here, but they shadow the S and T0/T1 of (4.1).
   - η_D and η_E in (4.6) are free parameters; only A + C ≤ B + ξ matters.
   - The proof of Prop 4.2 calls its caps R^A, R^C. These correspond to Prop 2.3's A, B, where that B is a cap, not
     the level exponent.
   - S, T ≥ 0 (needed for D0, E0 ≥ 1 in Prop 2.4) is automatic, since s_D ≥ 0.
5. **Formulation difference (not an error).**
   - [8] Def 2.1 is S-W's *starred* (strong) class D*_{r,Y}. For r = 3 it is strictly smaller than S-W's D_{3,Y}:
     8424 is in D_{3,2} but not in D*_{3,2} [C].
   - S-W (p. 2) say that Polymath uses the starred definition [Lit in S-W].
   - Whether [15, Def 2.1] and [15, Thm 2.8] use exactly this class is **[Cl]** here ([15] not opened). It is the
     interface item for the next card. [corrected in audit: [15, Def 2.1] is [Lit] identical to [8] Def 2.1, so the
     difference is harmless: [8] proves membership in exactly [15]'s class, and D* ⊆ D in any case. 8424 is not
     squarefree; no squarefree m ≤ 30000 lies in D_{r,y} \ D*_{r,y} for r = 3, 4 and y = 2, 3, 5 [C, audit]. What remains
     for the next card is the use of the class in [15]'s Claim 2.3 / Thm 2.8 (q ∈ S_I ∩ D^(i)(x^δ), a coprime to P_I).]
6. **Source version.** The journal version of [17] could not be opened (the DOI resolves to an Elsevier redirect
   page with no text, as recorded above). arXiv v2 was used. All three cited items match it.

Our formulation compared with [8]:
- Membership is decided by the chain criterion (step 1) instead of the U-quantifier. The two are equivalent, and the
  code checks this.
- Lemma 4.1 and Prop 4.2 are tested in exponent form with R = 2 and exact rational exponents, instead of R = x^{ρ*}.
  The implications are scale-free in R > 1, but only R = 2 was tested.

## Classification

**The dense-divisibility chain is proved here, elementary, with no error or gap.** The chain runs: Def 2.1 → Lemma 2.2
(both assertions, with [17, Thm 2] read and re-derived) → Props 2.3/2.4 (with the order-two insertion step) →
Lemmas 4.1/4.3, Prop 4.2 → W[D, E] ∈ D^(r)(x^δ) for the actual mixed and inner self-pair moduli. It holds relative to
the per-row numerics ([14, Lem 1.1]), which were verified exactly in `notes/oai186-lemma11-analytic.md`, and the band
reduction in `notes/oai186-finite-band.md`. The p. 4 properties cited from [15, Lem 2.10] are not used in the chain
and are only finitely checked.

Effect on the Prop 3.5 card, step 12: the item "membership W[D, E] ∈ D^(r)(x^δ) ... only re-read" is now **[P]**.
**(3.11) for the actual moduli remains Open in this project.** It still depends on the distribution estimates
(Cor 2.19, Prop 2.22, Prop 2.12(iii), App. A; [15], [19]), which are [Cl].

Counts: 15 steps. 6 findings (4 TERSE, 1 formulation difference, 1 source-version note); no ERROR, GAP or MISPRINT.
52 checks, 14 negative controls, 0 failures, 42 s.

**Next first unresolved implication (in Thm 4.5's proof order):** the distribution inputs for these moduli.
1. Check that [8]'s Cor 2.19 / Prop 2.12(iii) (pp. 8-11) correctly instantiate [15, Thm 2.8], and Prop 2.22
   (pp. 12-13) correctly instantiates [19, Prop. 1, §2.1.1] / App. A.4. This covers:
   - the class D^(r)(x^δ) (interface item 5: open arXiv:1402.0811v3 Def 2.1 and Thm 2.8) [corrected in audit: Def 2.1
     done, identical to [8] Def 2.1; remaining: S_I, the residue condition and the Type I/II/III classes of Thm 2.8];
   - the (ω, δ, σ) admissibility inequalities;
   - the uniform-residue form E_r of (2.5).
2. Then the App. A.4 triple-dense adaptation, which rests on [19] (arXiv:2309.00425v3).

## Audit (fresh-context, Session 68)

**Verdict: the classification survives.** The chain Def 2.1 → Lemma 2.2 → Props 2.3/2.4 → Lemmas 4.1/4.3, Prop 4.2 →
W[D, E] ∈ D^(r)(x^δ) is correct as printed. No ERROR, no GAP, no MISPRINT found. (3.11) stays **Open**; [8] stays
**Claimed (preprint)**; 186 stays not adopted.

Reproduction.
- Sources re-fetched into the new empty directory `/tmp/claude-0/audit-dd/`. [8]: SHA-256 `456f05e0…0b930`. S-W
  arXiv:2504.02699v2: `fe3b5a83…a63a7e`. Both match the card. Read with `pdftotext -layout` (pp. 4-6 and 24-26 of [8];
  pp. 1-3 and 7-8 of S-W).
- Also opened: [15] = Polymath 8a, arXiv:1402.0811v3 (`/tmp/claude-0/audit-dd/pm/`, SHA-256
  `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c`). Def 2.1 is on PDF p. 8, Claim 2.3 on pp. 8-9,
  Thm 2.8 on p. 11 and Lem 2.10 on p. 12. Statements read; proofs not audited.
- `python3.13 -I code/oai186_dense_div_check.py`: 52 checks, 0 failures, 14 NEG. Output identical to the `.out` file
  except the runtime line (40.2 s against 42.2 s). The script was not changed, so the `.out` file was not regenerated.
- Mutation test. Seven mutated copies were run in the scratchpad (not kept). Each one was detected:
  - Y-dense ratio `<=` changed to `<`: 22 failures.
  - Lemma 2.2 exponent r changed to r − 1: [B] fails.
  - Guard E0² ≤ XYD0 dropped from Prop 2.4(ii): F(ii) and its trace fail.
  - Monotonicity direction reversed: [A] fails.
  - Adjoining p ≤ 2Y allowed: [C] fails.
  - Insertion slack Y min changed to 2Y min: both [D] checks fail.
  - Starred class restricted to the single allocation j = 0: only the two 8424/65520 checks fail (see finding 3).

Attack points.
- **Monotonicity proof (step 2).** It is correct. In the range Ym < U ≤ Y′m, v = m and u = 1 works:
  - U/Y′ ≤ m ≤ U holds because Y ≥ 1;
  - m ∈ D^(k)(Y′) by nesting and the induction on r.

  For U ≤ Ym, the old factorisation still works, with its factors moved to the Y′-classes by induction.
  [15, Lem 2.10(0)] states the same result as "immediate from the definition", and the remark after its proof uses
  the same v = m device.
- **Insertion steps.** All three were re-derived independently, inequality by inequality:
  - order one (Lemma 2.2, last sentence);
  - adjoining p ≤ Y (Lemma 2.2, second assertion);
  - order two (Prop 2.4).

  For order two, the three ranges U ≤ YN, U ≥ p² and YN < U < p² cover [1, YNp]. In the third range,
  p²/Y ≤ pd ≤ YN uses exactly p ≤ Yd and p ≤ YN/d. The complement at the target YNp/U gives the (1,0) orientation.

  The applications in Prop 2.4(ii) were also re-derived:
  - X/D0 < Q/D;
  - Q_{≥p} ≤ D_{≥p}E_{≥p};
  - √(XY/E0) ≤ XY/D0 ⇔ D0² ≤ XYE0.

  S-W Lemma 2 (both cases, including R′ ≥ 1 and p^w ≤ y d_w from p^i ≤ ym) and Thm 2(ii) were re-read; they give
  B_{θl} ⊆ D*, the starred class. Adjoining W at p. 26 needs only P⁺(W) ≤ w0 < R^{ξ_min} and Y ≥ 2, and both hold for
  large x.
- **Starred and unstarred classes.** The difference is harmless, and there is no mismatch.
  - [15] Def 2.1 is word for word [8] Def 2.1: every allocation j + k = i − 1, with n = qr and y⁻¹R ≤ r ≤ R. So
    [8]'s class is [15]'s class, which is S-W's starred D*.
  - Every membership proof in [8] ends in D*: Lemma 2.2 through S-W's lower inclusion into D*, and the insertion
    steps through all allocations.
  - Since D* ⊆ D, nothing would break even if a downstream source used the larger class.
  - The S-W separating examples (8424, 65520) are not squarefree. An audit search found no squarefree
    m ≤ 30000 in D_{r,y} \ D*_{r,y} for r = 3, 4 and y = 2, 3, 5.

  The remaining interface is outside this card, and the Next item already names it: [15] Claim 2.3 sums over
  q ∈ S_I ∩ D^(i)(x^δ) with a coprime to P_I, and Thm 2.8 uses the Type I/II/III classes.

Findings (audit).
1. **OVERSTATEMENT (minor; corrected in place).** TERSE 2 and step 2 said that [8] "never states" monotonicity in Y.
   [8] p. 4 cites [15, Lem 2.10(0)-(iii)], and Lem 2.10(0) contains it. [8] neither displays it nor invokes it at
   p. 26, so the item stays TERSE with the wording corrected. Step 3's "not used anywhere in the chain" is accurate
   for the divisor, multiple and lcm properties, but the same citation contains the monotonicity used in step 15(d).
   This was noted in step 3.
2. **STYLE (resolution; corrected in place).** Finding 5 and "Not checked" left [15, Def 2.1] as [Cl]. It is now
   [Lit] and identical to [8] Def 2.1. The "formulation difference" concerns S-W's naming only, not a gap between
   [8] and [15].
3. **STYLE (test sensitivity).** The finite checks of steps 4-14 do not distinguish D* from D. With membership
   restricted to one allocation, every check in [B]-[G] still passes. This matches the squarefree search above: in
   the tested range the two classes coincide on squarefree integers. The starred content of steps 4-14 therefore
   rests on the proofs ([P]) and not on [C]. The card's labels are already [P] + [C], so no status changes.
4. **STYLE.** The monotonicity proof in step 2 did not say that 1 lies in every class, or that the Y-factors pass to
   Y′ by induction. Both are now made explicit.

Counts (audit): 0 ERROR, 0 GAP, 1 OVERSTATEMENT, 0 SLIP, 3 STYLE. The card's own counts stand: 4 TERSE (TERSE 2
reworded), 1 formulation difference (now known to be harmless against [15, Def 2.1]), 1 source-version note.
