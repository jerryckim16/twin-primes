# Rung 186: the finite-band realisation of [8] (§4.2.4, Lemma 4.4) and how Thm 4.5 / Prop 4.6 use it

Source [8]: OpenAI, "Improved short gaps between primes", 30 Aug 2026 ("proof due to GPT 6 Astra"),
https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf, fetched 30 Nov 2026 with curl into the
new empty directory `/tmp/claude-0/oai186src/fb_1796031383/`. SHA-256
`456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`, the same as recorded before. Read with
`pdftotext -layout`. Pp. 27-28 were also rendered (pdftoppm) to settle the brackets in (4.22) and (4.25). PDF not committed.
Status of [8]: **Claimed (preprint)**. "p." means a printed page. Equation numbers are [8]'s.

Script: `code/oai186_finite_band_check.py` (`/usr/bin/python3 -I`, `fractions.Fraction` only). Output:
`code/oai186_finite_band_check.out`. **53 checks, 0 failures, of which 10 are negative controls that fail as
required. Runtime about 3.0 s** (four runs: 2.93-3.15 s). The row data (activations ξ_ℓ, levels ω_ℓ) come from
`build()` in our `code/oai186_lemma11_check.py`, which was verified earlier. That module is imported by its path; its
`main()` is not run.

Labels: **[P]** proved here relative to the named inputs; **[L]** a [8] statement taken as input (Claimed, not checked
here unless said); **[R]** a step only sketched in [8], where the missing detail is routine and is supplied here;
**[G]** a gap; **[E]** an error.

**Corrections after the Session 67 audit (findings in the Audit section; applied here rather than in the body):**
(1) GAP in this card's smoothing step: supporting chi_delta in the delta-interior ignores the zero atoms (empty bands
carry positive mass); the repair is [8]'s "one-sided extensions" (extend each band profile one-sidedly across the
zero atom before smoothing), routine. (2) Retaining activations as breakpoints is sufficient, not necessary, for
band => primewise (auditor: 9000 exact cases with a straddling band kept as a block, 0 violations). (3) Step 9 does not
use the breakpoints. (4) [8] does say why bands / smooth profiles are used (p. 26 Fourier subdivisions; p. 2), contrary
to Section 6's remark. (5) The docstring's "16 membership patterns" is 12. (6) Three negative controls are degenerate
(rho* = rho; N = 1 band; the (4.25) control compares two formulas at one point): the (4.25) reading rests on the
rendered page (read by two readers), not on the control. Classification unchanged.

## 1. Statements (quoted briefly)

- **§4.2.4, p. 26.** "Fix the source rows and their positive activations, and put ξ_min := min_ℓ ξ_ℓ > 0. Keep the radial
  shell boundaries fixed, and partition [ξ_min, ζ] into finitely many bands, retaining every activation, cap and
  breakpoint of (4.10) that lies in this interval. In each coordinate, combine the primes in a band into one block. At tier ℓ,
  primes at most R^{ξ_ℓ} form a smooth seed." The remaining block logarithms z_1 <= ... <= z_M define
  (4.18) H^band_{φ,ξ_ℓ} := max_j ( Σ_{v>j} z_v + z_j + φ(z_j) ). "The seed contributes to the radial total and
  smaller-prime prefixes, but is not a witness."
- **Lemma 4.4 (Fixed-band sources), p. 26.** "Replace the prime witnesses and activated maxima in each source predicate by
  the band blocks. The resulting supports are divisor-closed and imply the same dense-divisibility conclusion on that
  row's modulus band."
- **Rest of §4.2.4, pp. 26-27.** This part covers W and (4.19), the collision bound (4.20), null boundaries and inward
  smoothing, dominated convergence, and "choose finitely many bands and inward smooth approximations fine enough to
  preserve [the strict margins]. Let x -> ∞ with these choices fixed."
- **Thm 4.5, p. 27 (rendered).** (4.25) is
  (ρ*/I) Σ_i [ J_{0,i} + ( m0 √J_{+,i} − √(κ_def K_ex E_{0,i}) )_+^2 ] > 1 ⇒ DHL[k,2].
  The proof (p. 28) says: "By Lemma 3.8 and §4.2.4, choose B_0 with profile H_0 = 1_{L0} V_i and C with profile H supported
  on L1 \ L0, up to arbitrarily small fixed approximation errors."
- **Prop 4.6, p. 30.** (4.40) is ρ*<P_O F, B P_O F> − ||P_O F||^2 >= ρ*(J_{λ,H} − β − E_O) − I_H + (1 − ρ*|b_h| C_op) α.
  Then (4.41): "If F is real and P_O F ... satisfies the realization and source hypotheses of Theorem 4.5, then DHL[k,2]
  holds if ρ*(J^- − E_O^+ − d0 β_old^+ − (1 − b_h) β_new^+) > I_H^+."
- **Proof of Thm 1.1, p. 31.** "The finite-band approximation of §4.2.4, with the bands and smoothing fixed before
  x -> ∞, verifies the realization hypotheses of Proposition 4.6."

**Correction to our own note (not edited here).** `notes/sources-186.md` writes the criterion as
(ρ*/I) Σ (√(J_0 + m0 J_+) − √(κ K E_0))_+^2. The printed (4.25) has J_{0,i} outside the square and m0 outside the root, as
quoted above. The proof's η-optimisation and (4.27) confirm the printed form: the identity in (4.27) holds only with m0
outside the root (script [G]). A negative control shows that the two readings differ.

## 2. Lemma 4.4: reconstruction

Notation from (4.4)-(4.5): u_p = log_R p, Y = R^ξ. H_{φ,ξ}(D) = max over p | D, p > Y of (s(D_{>=p}) + φ(u_p)), using the
inclusive tail. M_ξ(D) is the largest witness logarithm.

1. **[P] The band predicate implies the primewise one.** Take a witness p with u_p > ξ_ℓ. Because the bands retain ξ_ℓ as
   a breakpoint, p lies in a block and not in the seed. Let j be the *first* block in the sorted order that contains a prime
   >= p. Then z_j >= u_p. By the choice of j, every earlier block contains only primes < p, and so does the seed (its primes
   are <= Y < p). So Σ_{v>=j} z_v >= s(D_{>=p}). Since φ is nondecreasing,
   s(D_{>=p}) + φ(u_p) <= Σ_{v>=j} z_v + φ(z_j) <= H^band. This works for any order of the blocks, so sorting by value is
   harmless. It is exactly [8]'s display φ(u_p) <= φ(z_j) <= A − s_D + log_R D_{<p}.
   Script [H]: exact randomised tests (1500 configurations) of H_orig <= H_band for φ = u, 3u/2, 2u, φ_D and φ_E of (4.10).
2. **[P] Activated maxima.** M_ξ(D) <= max_j z_j, and φ_E is nondecreasing, so a block cap φ_E(max z) <= C implies the
   opposite-root cap φ_E(M_ξ(D)) <= C of (4.8)-(4.9). The radial total s_D = seed + Σ z_v is unchanged, so the
   alternatives {s_D <= a} are untouched (script [H]).
3. **[P] Divisor-closure.** Write the j-th term of (4.18), counted from the top, as "sum of the m largest z" plus φ of the
   m-th largest z. Both parts are nondecreasing order statistics of the vector z. Deleting a prime lowers one coordinate,
   or sets it to 0. A zero block contributes a term no larger than the term of the smallest nonzero block. So H^band, the
   block maximum and s_D cannot increase. [8] says only "decreases the ordered block logarithms, hence their tail sums";
   the order-statistic argument here is the routine detail behind that. Script [H] tests deletion of every prime in every
   configuration.
4. **[P relative to L] Same dense-divisibility conclusion.** The band support is contained in the primewise support
   (steps 1-2). So whatever Lemma 4.1, Prop 4.2 and Lemma 4.3 conclude on the primewise support also holds on the band
   support. Those three results are [L]: they rest on Prop 2.3, Prop 2.4 and Lemma 2.2 (Sarajian-Weingartner). Their
   proofs are short, and I re-read them in the source and found nothing wrong, but they were not re-derived line by line.
   The rows' hypotheses were verified in `notes/oai186-lemma11-analytic.md`.
5. **Negative controls (script [N]).**
   - A band that straddles the activation, with its primes lumped into the seed, breaks step 1. This is why the
     partition must retain every activation.
   - Evaluating φ at the block's least prime instead of z_j breaks step 1.
   - A decreasing φ breaks step 1.
   - "band = primewise" fails when two primes share a band. Lemma 4.4 is a strict inclusion, so there is a real
     approximation loss, and (4.20) controls it.

Remarks.
- **Why breakpoints.** Keeping the breakpoints 2L/3 of φ_D (script [B]: 2 of them, both inside [ξ_min, ζ]) is not needed
  for the implication. It is used only for the null-boundary statement in step 9.
- **Ties.** The half-open convention at a band endpoint equal to ξ_ℓ decides whether a prime with u_p = ξ_ℓ is a witness.
  R^{ξ_ℓ} is a single real number, so at most one prime can sit exactly at an endpoint. It must go to the seed, matching
  "p > Y". This is routine.

## 3. The rest of §4.2.4: reconstruction

6. **[R] W.** P^+(W) <= w0 = log log log x < R^{ξ_min} for large x, so W is Y-smooth and coprime to the roots, and
   Lemma 2.2's second assertion [L] adjoins it. The density statement "R^{ξ_ℓ} = x^{(ρ*/ρ)δ_ℓ} < x^{δ_ℓ}" also needs
   D^(r)(Y) ⊆ D^(r)(Y') for Y <= Y'. [8] does not state this. It follows at once from Def. 2.1 (by induction on r: the
   window U/Y' <= v <= U is wider), so it is routine.
7. **[P] (4.19).** ρ*/ρ = 2624989/2624990 < 1. So ρ*B_ℓ^+ = (1/2 + 2ω_ℓ)ρ*/ρ < 1/2 + 2ω_ℓ, with
   ε_ℓ = (1/2 + 2ω_ℓ)(1 − ρ*/ρ) > 0. The smallest over the 67 retained rows is 1.924e-7. Also ρ*ξ_ℓ < δ_ℓ on every row.
   Negative control: ρ* = ρ gives ε = 0. That the retained rows cover every modulus band is [14, Lem. 1.1], verified
   earlier.
8. **[P] (4.20).** For a Poisson process with intensity du/u, P(at least 2 points in (α, β]) <= λ^2/2, where
   λ = log(β/α). This is the second factorial moment. A union bound over k coordinates gives (k/2) Σ λ_v^2, which is at
   most (k/2)(max λ_v) log(ζ/ξ_min) -> 0. The ν^k-weighted mass carries a factor (e^γ ζ)^k ||F||_∞^2, which is a fixed
   constant.
   - **My error, corrected.** I first assumed e^γ ζ < 1. In fact ζ = ξ0/ρ* = 0.72522, so e^γ ζ ≈ 1.29 and
     (e^γ ζ)^40 < 27950. This constant is still fixed, and the bound still tends to 0.
   - **Explicit numbers (script [D]).** With N equal bands on [ξ_min, ζ], using log(b/a) <= w/a and an integral
     comparison, the bound is 4.3e-5 at N = 10^10, and the weighted mass is < 1/100 at N = 10^13 per unit ||F||_∞^2.
     Logarithmic bands would need about 200 times fewer.
   - Off collisions, each block is a single fragment, and the band and primewise predicates coincide exactly (script [H],
     588 collision-free cases).
9. **[R] Null boundaries.** On each stratum indexed by which bands are empty, the nonzero block sums are sums of a positive
   number of Poisson points with a continuous intensity. So they are absolutely continuous and independent across bands,
   and the seed total has Dickman density. The support conditions are sublevel sets {Σ_{v>=j} z_v + φ(z_j) <= A}, radial
   conditions {s <= a}, and caps {φ_E(max z) <= C}. Each defining function is strictly increasing in some coordinate, so
   its level set is Lebesgue-null. The one exception is φ_D on its plateau, where φ_D(M) = L is constant. There, [8]
   notes, a cap C >= L is vacuous and a cap C < L has the single boundary M = 2C/3.
   - Script [B] confirms C > 0 (so L = 23C/40 < C) and A >= C on every order-three row. So the cap φ_D(M_ξ(E)) <= A has A >= C > L and is vacuous on the
     plateau. The cap φ_E(M) <= C has the boundary given by the level set of the strictly increasing φ_E.
   - The step function F has cells in radial totals and rounded fragment caps, so its boundaries are null too. Routine.
10. **[R] Inward smoothing.** Take a continuous χ_δ with 0 <= χ_δ <= 1, supported in the δ-interior of the band support
    and equal to 1 on its 2δ-interior. Then χ_δ -> 1 a.e. as δ -> 0, because the boundary is null.
    - Supports stay inside the hereditary sets, so the coefficient roots inherit every predicate. This is Lemma 3.8's last
      sentence and divisor-closure (step 3).
    - [8] gives no smoothing widths or margins, so nothing here is finitely checkable.
    - I found no statement of [8] that needs *smooth* (rather than bounded, null-discontinuity) profiles. Lemma 3.8 [L]
      accepts the latter. The smoothing is therefore harmless and possibly unnecessary. Likewise, [8] never says which
      downstream hypothesis forces *block* rather than primewise predicates. Either way, Lemma 4.4 supplies the
      inclusion, so this is not a gap.
11. **[R] Convergence of the forms.** Write G = P_O F, and G~ for its band-and-smoothing realisation.
    - |G~ − G| <= ||F||_∞ times the indicator of (collisions ∪ smoothing layer). Its L^2 norm tends to 0 by step 8 and by
      dominated convergence, since ν^k is finite and the supports are bounded.
    - By (3.21) / Cauchy-Schwarz, ||E_i(G~ − G)||^2 <= S||G~ − G||^2. So the faces converge in L^2.
    - The inner restrictions 1_{L_a^band} χ differ from 1_{L_a} only on a collision or smoothing set, and V_i is bounded
      by e^γ ζ ||F||_∞. So I, J_{0,i}, J_{+,i} and E_{0,i} all converge.
    - [8]'s sentence about the convergence of the "positive Palm and factorial integrals" is not needed on this route. The
      certified loss bounds concern the continuum predicates, and only the realised forms have to converge.
12. **[R] Strict margins.**
    - The source, cap and counting margins are not consumed at all. The band supports are subsets of the original ones
      (Lemma 4.4), and the counting condition 2ρ*S = 0.5485994 < 1 does not involve the bands.
    - The only quantity that moves is the left side of (4.25). It is a continuous function of (I, J_0, J_+, E_0), with
      I > 0 and (·)_+^2 continuous. Its strict inequality > 1 for G (step 15) therefore survives for fine enough bands and
      smoothing.
    - Then x -> ∞ with these choices fixed. This needs no uniformity, as [8] says.

## 4. Thm 4.5 proof and Prop 4.6: how they consume §4.2.4

13. **[P] Thm 4.5 algebra.**
    - (4.22): the printed bracket is PA^2 − [P(2AB0 − B0^2) + 2ϱDC − PC^2 − ηbD^2 − η^{-1}bC^2]. It is an exact identity
      (script [G]).
    - Main terms (Mixed/self-pair [L]: Lemma 3.8, Prop 3.5, Prop 3.11) are J0 + 2m t J_+ − t^2 J_+ (1 + κ/η) − ηK_ex E0,
      with H = t·1_{L1\L0} V_i.
    - The sup over t and η equals (m√J_+ − √(κK_ex E0))_+^2, attained at η* = m√(Jκ/(K_ex E0)) − κ (exact check). It is
      monotone in m_true >= m0 and κ_true <= κ_def.
    - Normalisation: M_x(A^2) = I/ρ*, so positivity is exactly (4.25).
14. **[P] (4.27)-(4.29) and (4.32)-(4.38).**
    - λ = 1/125, a_h = 0.99196016, b_h = −843183/10^9, d0 = 0.00888302. They satisfy d0 > 0, a_h > 0,
      0 < a_h + b_h < 1, −1/1000 < b_h < 0, and d0 + a_h = 1 − b_h.
    - (4.27) is an exact polynomial identity in (√u, √v), and its right side is <= 0 when v >= m0^2 u.
    - (4.29) is a lower form for the summand of (4.25).
    - All 12 consistent membership patterns of (H0, H1, Lold, Lnew) give D >= 0 (4.32), (4.37) and |m_i| <= h_i (4.38).
    - C_op: Σ_{j<=11} 3.69^j/j! = 40.026 > 40 (negative control: 3.68 gives 39.63). Also S < 130/123, and
      (130/123)(40/39)(369/100) = 4 *exactly*, so the bound kS log k/(k−1) < 4 rests on the two strict inequalities.
    - 1 − 4ρ*|b_h| = 2497786653900013/25·10^14, matching the restoration-threshold note.
15. **[P relative to L] Prop 4.6.**
    - The expansion with P_O F = F − e, B = A − D and ||P_O F||^2 = I_H − α is correct.
    - Young's inequality with the cover gives 2Re<e, BF> <= E_O, and (4.34) gives <e, Be> >= −|b_h| C_op α.
    - An exact toy model (3 coordinates, 60 seeds) satisfies (4.40). Negative control: dropping E_O breaks it.
    - So (4.41) and (4.37) give ρ*<G, BG> > ||G||^2 >= 0, and hence G ≠ 0.
    - <G, BG> = Σ_i (d0 J_0 + a_h J_1 + b_h J_full)(G), which by (4.29) is <= Σ_i (summand of (4.25)). So (4.25) holds
      for G strictly. The realisation of steps 11-12 then applies to G.
    - The hypotheses (1)-(4) of Thm 4.5 hold on the band supports by Lemma 4.4 and [14, Lem. 1.1].
16. **[P] Margin used.** Only strict positivity. The 1/50000 in (4.45) is a cushion, as in
    `notes/oai186-restoration-threshold.md`.

## 5. Places that are only sketched in [8], and their status

| [8] phrase (page) | Status |
|---|---|
| "Deleting a prime decreases ... tail sums" (p. 26) | [R] order-statistic monotonicity (step 3) |
| "For large x, all prime divisors of W lie below every activation" (p. 26) | [R] (step 6); Y-monotonicity of D^(r) unstated, routine from Def 2.1 |
| "(4.20) -> 0 ... second Poisson factorial moment" (p. 27) | [P] (step 8), explicit N in script |
| "boundaries are null ... inward approximations" (p. 27) | [R] (steps 9-10) |
| "Dominated convergence and (3.21) give convergence" (p. 27) | [R] (step 11) |
| "Palm and factorial integrals also converge" (p. 27) | not needed on this route (step 11) |
| "fine enough to preserve them" (p. 27); "arbitrarily small fixed approximation errors" (p. 28) | [R] continuity of (4.25) (step 12) |
| "verifies the realization hypotheses of Proposition 4.6" (p. 31) | [R] steps 11-12 applied to G = P_O F |

## 6. Classification

**Proved relative to stated inputs. No gap located, and no error in [8] found.** The inputs, all still Claimed or
unchecked, are:
- Lemma 3.8 (harmonic limits for bounded profiles with null discontinuity sets, and the exact-face pairing (3.23)),
  Props 3.4, 3.5 and 3.11, and Lemma 4.1, Prop 4.2 and Lemma 4.3 (the last three re-read in the source, not re-derived);
- the distribution estimates of §2 and App. A;
- [14, Lem. 2.5], whose integrals have not been independently reproduced. [14, Lem. 1.1] was verified earlier.

Everything this card checks is a sufficient condition. It does not verify DHL[40, 2], it does not change the project's
bound, and 186 stays not adopted. The twin prime conjecture remains open.

Errors found: two, both mine and corrected. Our `notes/sources-186.md` misreads (4.25) (§1 above; to fix in a separate
edit). My first draft of the script assumed e^γ ζ < 1 (step 8).

**First unresolved implication:** [8] Lemma 3.8. This is the step from the weak harmonic convergence (3.22) to the
quadratic-form limits for bounded, null-discontinuity profiles and exact discrete faces, with coefficient roots in
hereditary supports. Through Props 3.5 and 3.11, it turns the realised band/smoothed profiles into the main terms used
in Thm 4.5. §4.2.4 relies on it without re-proving it, and this run did not check it.

## Audit (fresh-context, Session 67)

**Verdict: the classification survives. It is proved relative to the stated inputs, only strict positivity is
consumed, and the first unresolved step is [8] Lemma 3.8. There are no ERRORs. There is 1 GAP, in this card's own
inward-smoothing fill-in, not in [8], and it is routine to repair. There are 3 OVERSTATEMENTs, 5 SLIPs and
4 STYLE points.**

Method. The source was fetched again with curl into the new empty directory `/tmp/claude-0/oai186audit/`. Its SHA-256 is
`456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`, which matches. I read it with `pdftotext -layout`. I
rendered p. 27 with `pdftoppm -r 150 -f 27 -l 27 -png` and looked at the image, and also looked at a 300 dpi crop. I
re-ran the script under `/usr/bin/python3 -I` (2.98 s) and under `python3.13 -I` (2.58 s). Both runs exit 0, and apart
from the runtime line their output is identical to `code/oai186_finite_band_check.out`. The script imports only
`fractions`. python-flint is installed but not used.

**(4.25), settled from the rendered image.** The printed criterion is
(ρ*/I) Σ_{i=1}^k [ J_{0,i} + ( m0 √J_{+,i} − √(κ_def K_ex E_{0,i}) )_+^2 ] > 1. The square brackets enclose
J_{0,i} + (…)_+^2. J_{0,i} sits outside the square, and m0 multiplies √J_{+,i} outside the root. The card's §1 reading is
correct, and the line in `notes/sources-186.md` (√(J_0 + m0 J_+) − …) is a misreading.

(4.27) and (4.29) need the printed form. With u = J_+ and v = κ_def K_ex E_0, the lower form
J_0 + a_h J_+ + b_h E_0 bounds the printed summand from below. It does **not** bound the misread summand. For example,
take J_0 = 1, J_+ = 0 and v = 10^-6. Then the misread summand is 0.998001, which is less than the lower form 0.999876.
The proof's η-supremum on p. 28 likewise yields J_0 + (m√J_+ − √(κK_ex E_0))_+^2. Quotes and page references in §1
were checked against the text: §4.2.4 and Lemma 4.4 on p. 26, (4.20) on p. 27, Thm 4.5 on p. 27 and its proof on p. 28,
Prop 4.6 on p. 30, and Thm 1.1's proof on p. 31. All of them match.

Checked and correct:
- Lemma 4.4 step 1. The proof works with blocks in any order, including the value order of (4.18). It reproduces [8]'s
  display.
- Step 3, divisor-closure. The order-statistic argument holds, and so does padding with zero blocks, given φ(0) = 0 and
  φ nondecreasing.
- Step 8, collisions. The model is [8]'s own: ν_ζ = e^γ ζ L(Π_ζ), where Π_ζ is a Poisson process with intensity du/u
  (p. 20). P(N ≥ 2) ≤ λ²/2, the factor (e^γ ζ)^k < 27950 holds, and so do the N = 10^10 and N = 10^13 figures. The
  "about 200× fewer" estimate for logarithmic bands is right (about 216×).
- (3.21) and Lemma 3.8's last sentence ("coefficient roots retain every hereditary support and prime cap") say what
  step 11 uses.
- The η-optimisation gives η* = m√(Jκ/(K_ex E_0)) − κ.
- The normalisation gives M_x(A²) = I/ρ*.
- The chain Prop 4.6 → (4.29) → (4.25) for G = P_O F, and (4.33) with C_op = 4.
- The 12 membership patterns.
- The toy model for (4.40) is a real test, and dropping E_O breaks it for a real reason.

Findings:

1. **GAP (card's step 10 fill-in; routine).** "Take a continuous χ_δ … supported in the δ-interior of the band
   support" does not handle the zero atoms that [8] flags explicitly ("Each band law has an atom at zero …";
   "One-sided smooth extensions retain the zero atoms", p. 27). Read literally in band coordinates, the δ-interior
   excludes every stratum with an empty band. Those strata carry positive ν^k-mass, so χ_δ → 1 a.e. fails there.
   Repair: take interiors relative to each zero-band stratum, which is the same as using one-sided extensions in each
   band coordinate, as [8] does. The [R] label stands once this is repaired. This is not a gap in [8].
2. **OVERSTATEMENT (§2 step 5, first control).** "This is why the partition must retain every activation" goes too
   far. If a band straddling ξ_ℓ is *kept as a block* rather than lumped into the seed, step 1 still holds: earlier
   blocks and the seed still contain only primes < p. An independent exact test confirms this: 9000 cases, 0
   violations (scratch script; not committed). Retaining activations is what makes the band and primewise predicates
   agree exactly off collisions, and what keeps "the seed is not a witness" consistent. It is not needed for the
   inclusion. The control tests only the seed-lumping variant.
3. **OVERSTATEMENT (§2 remark "Why breakpoints").** The card says the 2L/3 breakpoints are used "only for the
   null-boundary statement in step 9". Step 9 never uses them: Σ_{v≥j} z_v + φ_D(z_j) is strictly increasing in the
   largest block whether or not 2L/3 is a band endpoint. The card also never says why [8] retains the *caps* as
   breakpoints. That is harmless, but the claim made is unsupported.
4. **OVERSTATEMENT (§3 step 10, last bullet).** "[8] never says which downstream hypothesis forces *block* rather
   than primewise predicates", and "no statement … needs *smooth* profiles", are both too strong. p. 26 says "the
   source estimates therefore apply at each fixed band resolution, with the fixed Fourier subdivisions …". p. 2 says
   "the coefficients come from fixed smooth profile functions after finite-band approximation of their dependence on
   prime fragments". The conclusion (Lemma 4.4 gives the inclusion either way) is unaffected.
5. **SLIP (§3 step 6).** The card justifies D^(r)(Y) ⊆ D^(r)(Y') by "the window U/Y' ≤ v ≤ U is wider". That omits
   the enlarged range Y m < U ≤ Y' m. There one takes v = m and u = 1, using D^(r) ⊆ D^(k) and induction. Still
   routine.
6. **SLIP (§4 step 15, last bullet).** Hypotheses (1)-(4) of Thm 4.5 do not follow "by Lemma 4.4 and [14, Lem. 1.1]"
   alone. Thm 1.1's proof (p. 31) also uses Cor 2.19, Prop 2.22, §4.2.3, Prop 2.14/presieving, the cap (3.27), and
   Prop 3.11 with r_c and K_ex. These fall under §6's "distribution estimates of §2 and App. A", but the sentence
   over-attributes.
7. **SLIP (§1 correction paragraph).** "The identity in (4.27) holds only with m0 outside the root" puts the point in
   the wrong place. (4.27) is printed with m0√u whatever the reading of (4.25). The decisive fact is that (4.29) is a
   lower bound for the printed summand and not for the misread one (counterexample above). The conclusion is right.
8. **SLIP (§3 step 9).** "Each defining function is strictly increasing in some coordinate" is false on the stratum
   with no blocks above ξ_ℓ, where H^band ≡ 0 and φ_E(max z) ≡ 0. The statement is harmless, because a predicate that
   is constant on a stratum has no discontinuity inside it, but the claim as written is wrong.
9. **SLIP (script docstring).** "[I] … exhaustive over the 16 membership patterns" is wrong: the loop skips the 4
   patterns with H0 ∧ ¬H1 and evaluates 12, as the card itself says.
10. **STYLE (negative controls).** 7 of the 10 are real tests: log 40 at 3.68, λ = 1/2000, the straddle, φ at the
    least prime, decreasing φ, band ≠ primewise on collisions, and dropping E_O. 3 are degenerate:
    - "ρ* = ρ" computes (1 − ρ/ρ) = 0 identically and tests no row data;
    - "N = 1 band" only shows that a crude bound is large;
    - the (4.25) "misreading" control evaluates two different formulas at one point, so it shows only that they
      differ, not which one is printed.
    The counterexample in item 7 would be a genuine control.
11. **STYLE (step 8 / script [D]).** The N-equal-band figures ignore the roughly 70 retained activations and
    breakpoints. Adding them only refines the partition, and (a+b)² ≥ a² + b², so the bound still holds. The card
    should say so.
12. **STYLE (§6 "first unresolved").** Lemma 3.8 is the first unverified step *in Thm 4.5's proof order*. Lemmas
    4.1, 4.2, 4.3, Lemma 2.2 and Props 2.3/2.4, which Lemma 4.4 consumes, were only re-read. The card says so in step 4,
    but the headline should carry the same qualifier. Also, [G] checks the "exact polynomial identity" (4.27) on 300
    rational samples rather than symbolically. That is adequate, but it is evidence, not a proof.

Honesty check. The card claims no bound and does not adopt 186. It says DHL[40,2] is not verified and that the twin
prime conjecture remains open. This is correct and should stay.
