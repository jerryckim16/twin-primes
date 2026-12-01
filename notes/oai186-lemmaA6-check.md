# Rung 186: [8] p. 34, Lemma A.6 (gcd average) and its application to [15] §7.3 (Type III off-diagonal)

2026-12-01, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the project's bound.
186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact unless marked float); **[Cl]** claimed in a source, proof not checked
here; **[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

## Audit (fresh context, 1 Dec 2026)

Fresh-context adversarial audit. [8] and [15] re-fetched into the new empty directory `/tmp/claude-0/aud-a6/src/`;
both SHA-256 match. [8] p. 34 re-read as text and as an image (`pdftoppm -r 200`); [15] pp. 89-93 re-read as images
(`-r 110`), p. 7 (Lemma 1.4), p. 8 (Def 2.2, (2.2)) as text. All quotes in "What [8] says" match the pages. Lemma A.6's
proof was re-derived by hand (majorant, one residue class per k | D, termwise bound): complete and correct. The script's
row reduction ((D, c1m − c2n) = (D, m − t) for (c1, D) = 1; W(L + D) = S_D + W(L); induction on L) is correct, so A2
does cover every c1, c2, I, J, L_I, L_J for D ≤ 500. Script re-run: identical output, 49 s. Independent check
(auditor's own code, no row reduction, 2-D prefix sums of the literal values, scale 10^30 enclosures):
30,656,232 rectangles (D ≤ 16, all units c1, c2 ∈ [−D, D), all starts mod D, L_I ≤ 2D + 1, L_J ∈ {1, 2, D, D + 1})
and 4000 random literal double sums (D ≤ 400, |c_i| ≤ 10^6, L_I ≤ 3D): 0 violations; its no-τ control is refuted
as intended. The three changed displays of [15] §7.3 (step 12) are the only ones: a text search finds Cor 6.26 used
in a proof only on p. 91, and every display after the second one on p. 93 is literally unchanged.

| # | Class | Location | Finding | Fix |
|---|---|---|---|---|
| 1 | GAP (card; not [8]) | Step 6 | Lemma A.5 (like [15] Cor 6.26) needs s squarefree. The card derived its hypotheses from (r_i, s) = 1 and r_i ∈ S_I only. | s \| d, where the d of T(b) lie in D_I = S_I ∩ D^(j) ((2.2), p. 8; p. 89), so s ∈ S_I. In T2 the s-sum is read with η′ ≠ 0, which forces this. [15] needs the same for Cor 6.26. Added to step 6 |
| 2 | OVERSTATEMENT | Step 10, B3N | "with (u_i, d) > 1 for both i … it fails". B3N's instance u1 = u2 = d = p has (u1, u2) = p, so it is not of the form d = (r1, r2) at all. A realisable instance with both u_i non-units (r1 = p²q, r2 = pq², non-squarefree) does **not** fail: the ratio is ≤ 0.37 for (p, q) ∈ {(5,7), (7,11), (11,13)}, M ≤ 120. | B3N shows only that Lemma A.6's hypothesis cannot be dropped in the abstract bound. Reworded in step 10 |
| 3 | SLIP | Step 4, Script summary | "Max LHS/RHS over 2 ≤ D ≤ 500: 0.499". That is the maximum over windows L ≤ D. As L_I → ∞, LHS/RHS → S_D/(τ(D)D), which reaches 0.624 (float) at D = 5. | Reworded (illustrative float only; no verdict affected) |
| 4 | SLIP | Next first unresolved implication | [8] (image p. 34) says "Lemmas A.2 and A.3", not "Lemma A.2 and (A.3)". Lemma A.3 (reciprocal phases, p. 32) already has cards (`oai186-mass-A3-check.md`, `oai186-masked-qvdc-check.md`). Prop 2.15 is also invoked; earlier cards list it as **[Cl]**. | Corrected. The conclusion (first unresolved piece: §A.1, Lemmas A.1-A.2) stands |
| 5 | SLIP | Script comment, Part B | "S_I, Def. 2.2, p. 9". The page is p. 8. | Comment corrected |
| 6 | STYLE | Step 11 | Lemma A.6 needs (u_i, d) = 1, i.e. r_i squarefree. It must be applied for fixed (r1, r2) while r_i ∈ S_I is still in force, before [15] p. 92's "relax somewhat the conditions on r1, r2 and s". This is legitimate because the m-bound holds pointwise in (r1, r2). | Added to step 11 |
| 7 | STYLE | A4N | This control is near-trivial (k = 2, I = {0}). It is data-sensitive but carries little information. | Noted only |

Audit counts: 0 ERROR, 1 GAP (card-level, closed from [15] pp. 8, 89), 1 OVERSTATEMENT, 3 SLIP, 2 STYLE. **"No ERROR
and no GAP in [8] p. 34" stands.** The s-squarefree point is inherited unchanged from [15]'s own use of Cor 6.26.

## What is checked

The "next first unresolved implication" of `notes/oai186-hyperkloosterman-check.md`: the rest of [8] §A.3 (p. 34), i.e.
1. Lemma A.6 and its proof;
2. its application Σ_{m1,m2≍M}(d, m1u1³ − m2u2³)^{1/2} ≪ x^{o(1)}(M² + M√d), the identity G = (d,Δ)^{1/2}(s,T)^{1/2}
   for a_i = A m̄_i, and the s-sum Σ_{s≤K}(T,s)^{1/2} ≤ Kτ(|T|);
3. whether [15] §7.3 (pp. 90-93) goes through with [8]'s G (Lemma A.5) in place of [15] Cor 6.26's printed factor:
   which displays change, and whether the final Type III bound is unchanged.

Not re-proved (all **[Cl]** or taken from earlier cards): [8] Lemma A.5 (checked in the hyper-Kloosterman card, relative
to Deligne/Katz/Weil **[Cl]**); [15] §§7.1-7.2 (the reduction to T(b), Lemma 7.3, (7.19)), Lemma 7.5 and Remark 6.10,
read but not re-derived; the divisor bound τ(n) ≤ n^{o(1)} ([15] (1.2), p. 6, **[Cl]**: cited there to [40, Thm 2.11]).

## Sources

- [8] OpenAI, "Improved short gaps between primes", fetched with curl on 1 Dec 2026 from
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf into the new empty directory
  `/tmp/claude-0/a6/src.LBFn/`. SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`
  (matches). P. 34 read with `pdftotext -layout` **and as an image** (`pdftoppm -r 140`); p. 33 (Lemma A.5) and p. 12
  (Prop 2.17's use) as text. The text layer drops the bar and cube in "A := ab1b2b3 b̄³" (image is clear).
- [15] D.H.J. Polymath, arXiv:1402.0811v3, from https://arxiv.org/pdf/1402.0811v3 into the same directory. SHA-256
  `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (matches). Read **as images** (`pdftoppm -r 110`):
  pp. 89-93 (end of §7.2, (7.19), Lemma 7.3; all of §7.3, Lemma 7.4 and its proof, Lemma 7.5). As text: p. 5 (notation
  X ⋖ Y means X ≤ x^{o(1)}Y), p. 6 ((1.2)), pp. 7-8 (Lemma 1.4 and proof), p. 8 (Def. 2.2: S_I = squarefree products of primes in I),
  p. 80 (Cor 6.26 statement), pp. 84-85 (§7.1 heuristic). A text search of the whole file finds Cor 6.26 used in a
  proof only on p. 91 (§7.3); pp. 59-60 and 84-85 mention it in remarks/heuristics.

Script: `code/oai186_lemmaA6_check.py`, run with `/usr/bin/python3 -I` (standard library only). Output:
`code/oai186_lemmaA6_check.out`. **15 checks, 0 failures, 7 negative controls (all data-sensitive). Runtime 48 s.**
Every inequality between sums of square roots is decided in integers: √g is enclosed in [lo, up]/2^50 with
lo = isqrt(g·2^100), and a bound PASSes only if upper(LHS) ≤ lower(RHS); a control PASSes only if lower(LHS) >
upper(RHS). No verdict depends on a float; the printed "max ratio" figures are floats and only illustrative.

## What [8] says (p. 34, [Lit], image read)

1. **Lemma A.6.** "Let D ≥ 1 and c1, c2 ≥ 0 be integers with (c1, D) = 1, and let I, J be integer intervals of
   cardinalities L_I, L_J. Then Σ_{m∈I}Σ_{n∈J}(D, c1m − c2n)^{1/2} ≤ τ(D)(L_I L_J + L_J√D)." *Proof:* "For each n and
   k | D, (c1, k) = 1 gives at most L_I/k + 1 solutions of c1m ≡ c2n (mod k). Thus Σ_{m,n}(D, c1m − c2n)^{1/2} ≤
   L_J Σ_{k|D}√k(L_I/k + 1) ≤ τ(D)(L_I L_J + L_J√D)."
2. **Application.** "In [15, §7.3, pp. 90–93], a_i = A m̄_i for the unit A := ab1b2b3 b̄³. Keeping the original unit
   conditions, put Δ := m1u1³ − m2u2³, T := m1r1³ − m2r2³ = d³Δ. Modulo d and s, cancelling A m̄1m̄2 gives
   G = (d,Δ)^{1/2}(s,T)^{1/2}. The integer diagonal remains T = 0; off it, T is independent of s and
   Σ_{1≤s≤K}(T,s)^{1/2} ≤ Kτ(|T|). Since (u_i, d) = 1, Lemma A.6 gives Σ_{m1,m2≍M}(d, m1u1³ − m2u2³)^{1/2} ≪
   x^{o(1)}(M² + M√d). After cancellation, omit the unit and off-diagonal restrictions in this nonnegative average and
   apply the divisor sums of [15, Lem. 7.4]. The replacement s′ = sd occurs only in the correlation estimate, leaving
   the scale S and dense divisor unchanged. Together with Proposition 2.15 and Lemmas A.2 and A.3, these estimates give
   the application of [15, §7]."

What [15] says ([Lit], images pp. 89-93): p. 90, after Cauchy-Schwarz, |T2| ≤ Σ_s s Σ_{r1,r2}Σ_{m1,m2}|α(m1)α(m2)||U|
with U = Σ_{ℓ:(ℓ,r1r2s)=1} ψ_{H_b}(ℓ) Kl3(aℓb1b2b3/(b³m1); r1s) conj Kl3(aℓb1b2b3/(b³m2); r2s), under (bℓ, r_is) =
(r_i, s) = (m_i, br_is) = 1, r_i ∈ S_I. P. 91: diagonal m1r1³ = m2r2³ gives (7.22) T′2 ⋖ H_bMQS/b (Deligne, Rem 6.10).
Off the diagonal, "by Corollary 6.26", U ⋖ (H_b/([r1,r2]s) + 1)(s[r1,r2])^{1/2}(r1, r2, m2 − m1)^{1/2}(m1r1³ − m2r2³,
s)^{1/2}. Lemma 7.4: T″2 ⋖ (M²Q²/b²)(H_b b^{1/2}Q^{-1/2}(bS/Q)^{1/2} + Q^{1/2}b^{-1/2}(x^δQ/S)^{1/2}). P. 93, proof of
Lemma 7.4: the s-sum is ⋖ Q/(br1) "by Lemma 1.4", "and similarly, we get Σ_{m1,m2≍M}(r1, r2, m1 − m2)^{1/2} ⋖ M² +
M(r1,r2)^{1/2}"; then r = (r1,r2), r_i = rt_i, and summation over r, t1, t2.

## Step table

| # | Step | Reconstruction | Status |
|---|---|---|---|
| 1 | Majorant | (D,x)^{1/2} ≤ Σ_{k\|(D,x)}√k (the term k = (D,x) alone). Not written in [8] [C: A3] | [P + C]; finding 1 |
| 2 | Counting | For k \| D, (c1,k) = 1: c1m ≡ c2n (k) ⟺ m ≡ c̄1c2n (k), one class; an interval of L_I integers meets it ≤ ⌈L_I/k⌉ ≤ L_I/k + 1 times. Exact, 11.4M cases with k \| D ≤ 60 [C: A3]. Without "+1" it fails (k > L_I) [C: A4N, NEG] | [P + C] |
| 3 | Final inequality | Σ_m(D,·)^{1/2} ≤ Σ_{k\|D}√k(L_I/k + 1) = L_IΣk^{-1/2} + Σ√k ≤ τ(D)(L_I + √D), termwise (k^{-1/2} ≤ 1, √k ≤ √D); sum over n ∈ J gives the factor L_J | [P]; finding 1 |
| 4 | Lemma A.6 exhaustively | Reduction [P]: for (c1,D) = 1, (D, c1m − c2n) = (D, m − t) with t ≡ c̄1c2n (D), so each n-row is a window sum of f(m) = (D,m)^{1/2}; W(L+D) = S_D + W(L). Checking W(L) ≤ τ(D)(L + √D) for L ≤ D and S_D ≤ τ(D)D therefore proves the lemma for **every** c1, c2 ∈ Z (incl. c2 < 0, c2 = 0, (c2,D) > 1), I, J, L_I, L_J, for each D ≤ 500 (squarefree or not). Exact, 41.8M windows [C: A2]. Independently, the literal double sum without the reduction: 3.44M cases, D ≤ 12 and D ∈ {16, 18}, all c1 units, c2 ∈ [−D, D), all start points [C: A1]. Max W(L)/(τ(D)(L + √D)) over windows L ≤ D, 2 ≤ D ≤ 500: 0.499 (float); as L_I → ∞ the ratio tends to S_D/(τ(D)D), max 0.624 at D = 5 [corrected in audit: said "max LHS/RHS 0.499"] | [P + C] |
| 5 | Hypotheses are needed | Without (c1,D) = 1 (even with (c1,c2,D) = 1): D = 5, c1 = 0, c2 = 1, I = [0,30), J = {0}: 67.08 > 64.47 [C: A1N, NEG]. Without τ(D): D = 6, L_I = 4, L_J = 1: 6.596 > 6.449 [C: A2N, NEG]; max W(L)/(L + √D) = 2.49 for D ≤ 500 (D = 420). Without the L_J√D term: D = 5, I = J = {0} [C: A3N, NEG] | [C]; finding 2 |
| 6 | a_i = A m̄_i | [15] p. 90: the Kl3 argument is aℓb1b2b3/(b³m_i) at modulus r_is, h = ℓ, so a_i ≡ A m̄_i (mod r_is) with A = ab1b2b3 b̄³. A is a unit mod r1r2s: (ab1b2b3, r1r2s) = 1 [Lit p. 91] and (b, r_is) = 1 from (bℓ, r_is) = 1 [Lit p. 90]; m_i is a unit from (m_i, br_is) = 1 [Lit p. 90]. [15]'s (r_i,s) = 1, r_i ∈ S_I (squarefree, Def 2.2 p. 8) and s squarefree (s \| d with d ∈ D_I ⊂ S_I, (2.2) p. 8 and p. 89; in T2 via η′ ≠ 0) [added in audit] give [8] Lemma A.5's hypotheses with q = s[r1,r2] and H = H_b | [Lit + P]; finding 4 |
| 7 | G = (d,Δ)^{1/2}(s,T)^{1/2} | Modulo d: a2u1³ − a1u2³ ≡ A m̄1m̄2(m1u1³ − m2u2³); modulo s likewise with r_i; A m̄1m̄2 is a unit. T = d³Δ. Exact, 2.28M cases (squarefree s, r1, r2 ≤ 30) [C: B1]. With A not a unit mod d it fails [C: B1N, NEG]. Off the diagonal, (d,Δ) exceeds [15]'s printed (r1,r2,m1−m2) in 28668 of these cases, e.g. (r1,r2,m1,m2) = (3,6,1,5) [C: B1b, info] | [P + C] |
| 8 | Diagonal | T = 0 ⟺ Δ = 0 ⟺ m1r1³ = m2r2³: the same set as [15]'s diagonal, bounded by Deligne as in [15] (7.22). Unchanged | [P] |
| 9 | s-sum | T ≠ 0 does not depend on s; Σ_{s≤K}(T,s)^{1/2} ≤ Σ_{k\|T}√k·K/k ≤ Kτ(\|T\|). This is [15] Lemma 1.4 [Lit p. 7] with (T,s)^{1/2} ≤ (T,s), which [15] p. 93 uses at the same place. Exact for \|T\| ≤ 2000, K ≤ 300 [C: B2]; without τ it fails (T = K = 2) [C: B2N, NEG]. τ(\|T\|) ⋖ 1 as \|T\| ≪ x^{O(1)} ([15] (1.2) [Cl]) | [P + C] |
| 10 | m-sum | Lemma A.6 with D = d, c_i = u_i³, I = J = the m-range: (u1³, d) = 1 because r1 = du1 is squarefree. Linear in m_i: the cubes sit on the fixed u_i, so **no fibre count of the cube map is needed**. Gives ≤ τ(d)((M+1)² + (M+1)√d) ⋖ M² + M√d. Exact, 30429 cases (squarefree d ≤ 105, u_i ≤ 15, M ≤ 30) [C: B3]; B3N's instance u1 = u2 = d = p, which is not of the form d = (r1,r2), fails [C: B3N, NEG]: this shows only that Lemma A.6's hypothesis is needed in the abstract bound; a realisable non-squarefree instance with both u_i non-units (r1 = p²q, r2 = pq²) does not fail [corrected in audit]. [15]'s own m-sum is Lemma A.6 with c1 = c2 = 1 [C: B4] | [P + C]; finding 3 |
| 11 | Order of operations | For each off-diagonal (r1,r2,m1,m2), bound the s-sum by step 9; the remaining weight (d,Δ)^{1/2} ≥ 0 does not depend on s; drop the unit and T ≠ 0 conditions (nonnegative terms) and apply step 10 for fixed (r1,r2), while r_i ∈ S_I is still in force, i.e. before [15] p. 92's relaxation of the r-conditions (the bound is pointwise in (r1,r2)) [added in audit]. Exactly [15] p. 93's order with one factor replaced | [P] |
| 12 | Which displays of [15] change | (a) p. 91, the U-bound "by Corollary 6.26": source becomes [8] Lemma A.5 and (r1,r2,m2−m1)^{1/2} becomes (d,Δ)^{1/2}; the factor (H_b/([r1,r2]s) + 1)(s[r1,r2])^{1/2}(…, s)^{1/2} is the same, up to x^ε ⋖ 1. (b) p. 93, first display: the same factor inside the m-sum. (c) p. 93, second display: Σ(d,Δ)^{1/2} ⋖ M² + M d^{1/2} via Lemma A.6, instead of "similarly". With d = (r1,r2) = [15]'s r, every later display is literally unchanged: the third display of p. 93 (r = (r1,r2), r_i = rt_i, so [15]'s t_i are [8]'s u_i), Lemma 7.4's statement, T2, the choice of S, \|T(b)\|², Σ′2, E1-E3 and the σ-condition σ > 28ϖ/9 + 2δ/9 + 1/18 (p. 92) | [Lit + P] |
| 13 | Scale S, dense divisor | The factorisation d_[15] = rs with y^{-1}S ≤ s ≤ S (p. 90) is not touched; s′ = s·(r1,r2) exists only inside Lemma A.5's proof. [8]'s sentence is correct | [P] |
| 14 | Final Type III bound | All §7.3 estimates are stated with ⋖ (≤ x^{o(1)}) [Lit p. 5, pp. 90-93]; the new losses τ(d), τ(\|T\|) are x^{o(1)}, and Lemma A.5's x^ε (every ε > 0) has the same form as Cor 6.26's own (s[r1,r2])^ε [Lit p. 80], which [15] already writes as ⋖ on p. 91. Hence Lemma 7.4 and [15]'s Type III conclusion (Theorem 7.1 ⇒ Thm 2.8(v) = [8] Prop 2.17) are unchanged, relative to Lemma A.5 and [15] §§7.1-7.2 | [P] relative to [Cl] inputs |

## Findings

**No ERROR and no GAP in [8] p. 34 (Lemma A.6 and the application paragraph).**

1. **TERSE ([8] Lemma A.6, proof).** The step Σ_{m,n}(D, c1m − c2n)^{1/2} ≤ L_JΣ_{k|D}√k(L_I/k + 1) uses the
   unstated majorant (D,x)^{1/2} ≤ Σ_{k|(D,x)}√k, and the last "≤" is the termwise bound L_Ik^{-1/2} + √k ≤ L_I + √D.
   Both are one-liners (steps 1, 3).
2. **FORM ([8] Lemma A.6, hypotheses).** "c1, c2 ≥ 0" is not used: the proof and the exhaustive check (step 4) cover all
   c1, c2 ∈ Z with (c1,D) = 1. The condition (c1,D) = 1 is genuinely needed in this asymmetric form; (c1,c2,D) = 1 is not
   enough [C: A1N]. (By symmetry, (c2,D) = 1 gives the same bound with L_I and L_J swapped.) τ(D) cannot be dropped
   [C: A2N]; it is x^{o(1)} in the application.
3. **FORM (application, notation).** [8]'s d = (r1,r2) is [15]'s r on p. 93, while [15] p. 90 uses d for the modulus
   d = rs. [8]'s K in "Σ_{1≤s≤K}" is the length of [15]'s range s ≍ Q/(br1), unrelated to [8]'s K elsewhere. A reader
   translating must map the letters; nothing is wrong.
4. **TERSE (application, "keeping the original unit conditions").** The cancellation of A m̄1m̄2 needs A and m_i to be
   units mod d and s. This holds by [15]'s summation conditions (step 6), and fails otherwise [C: B1N]. [8] does not
   say where the conditions come from.
5. **FORM (relation to [15]).** [8]'s replacement is substantive: off the diagonal, the correct factor (d,Δ) can exceed
   [15]'s printed (r1,r2,m1−m2) [C: B1b], in line with the project's known Lemma 6.25 defect
   (`notes/drafts/2026-11-14-note-to-polymath8a-lemma-6-25.md`, whose "Effect" paragraph states the same m-sum bound
   τ(g)M(M + g^{1/2})). Steps 10-14 confirm that note's claim for [15] §7.3: the end result of §7.3 is unchanged.
   [15]'s only other mentions of Cor 6.26 are heuristic (§7.1, pp. 84-85) or remarks (pp. 59-60).

## Classification

**Proved relative to named inputs.** Lemma A.6 is true as stated (in fact for all c1, c2 ∈ Z with (c1,D) = 1), with a
complete elementary proof [P], verified exhaustively for every D ≤ 500 [C: A2] and literally for small D [C: A1]. Its
application to Σ(d, m1u1³ − m2u2³)^{1/2} holds with constant τ(d) [P + C: B3]. [15] §7.3 goes through with [8]'s G:
three displays change (step 12), and Lemma 7.4 and the Type III conclusion are unchanged, **relative to** [8] Lemma A.5
(hyper-Kloosterman card; Deligne/Katz/Weil **[Cl]**) and [15] §§7.1-7.2, Lemma 7.5 (**[Cl]**, read, not re-derived).

Counts: 14 steps. 5 findings: 0 ERROR, 0 GAP, 2 TERSE, 3 FORM, 0 MISPRINT.
Script: 15 checks (14 exact verdicts + 1 info), 7 negative controls (all data-sensitive), 0 failures, 48 s.

**Next first unresolved implication.** With this card, [8] §A.3 is checked through p. 34, and §§A.4-A.6 have earlier
cards (`oai186-appA4-check.md`, `oai186-appA6-check.md`). The paragraph's closing sentence also invokes Proposition 2.15 and Lemmas A.2 and A.3 [corrected in audit: said "Lemma A.2 and
(A.3)"]. Lemma A.3 has cards (`oai186-mass-A3-check.md`, `oai186-masked-qvdc-check.md`); Prop 2.15 and Lemma A.2 (zero
frequency, [8] p. 31) are still **[Cl]** in every earlier card (`notes/drafts/186-check.md` §4).
In page order, the first unresolved piece is therefore [8] §A.1, p. 31: Lemma A.1 (via Shiu [18]) and Lemma A.2 with
(A.2)-(A.3), checked against [15] §5.3 and [19]'s appendix. Separately, [15] §§7.1-7.2 (reduction to T(b), Lemma 7.3)
are used unchanged and have not been re-derived by the project.

## Script summary

`code/oai186_lemmaA6_check.py` (15 checks; ids A1-A3, A1N-A4N, B1, B1b, B1N, B2, B2N, B3, B3N, B4). All verdicts are
exact integer comparisons with certified enclosures of square roots. B1b is an information line (that [15]'s and
[8]'s factors differ), **not** counted as a control. Floats appear only in the printed max ratios: A1 0.750 (D = 1),
A2 0.499 (2 ≤ D ≤ 500, windows L ≤ D; the limit L_I → ∞ gives up to 0.624 at D = 5), W/(L + √D) 2.49, B3 1.000 relative to τ(d)(M² + M√d). Ranges: A2 D ≤ 500 (all parameters,
via the [P] reduction); A1 D ≤ 12 and 16, 18 (literal); A3 k | D ≤ 60; B1 s, r_i ≤ 30; B2 |T| ≤ 2000, K ≤ 300;
B3 d ≤ 105, u_i ≤ 15, M ≤ 30. Runtime 48 s on one core.
