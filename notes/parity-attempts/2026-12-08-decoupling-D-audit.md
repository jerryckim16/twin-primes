# Audit of `2026-12-08-decoupling-D.md` (Theorem D, decoupling inequality for 𝒱_k) (2026-12-08, fresh-context referee)

Scope: every statement of the card (Reduction R, Lemmas N, Q, T, L1 as used, Theorem D and its two cases), its reliance
on `2026-12-07-p4-at-tau.md` (L1) and `2026-12-05-divisor-characterisation.md` (P4 (b)–(d), plus its audit), and the
script `code/parity/decoupling_D_check.py`. Time box about 1 h. The twin prime conjecture is OPEN; nothing here or in
the card bears on it.

## Verdict: **holds with repairs** (all repairs minor and presentational; 0 errors)
**0 errors / 3 gaps / 2 overstatements / 3 slips / 3 style.**
Theorem D and its corollary (every M ∈ 𝒱_k that is ≤ 0 at the non-twins of [3, x] has Σ M ≤ 0 for x ≥ N₀(k)) are
correct as proved. No step needs a parity-sensitive input. The classification "proved" can stay.

## Script rerun
`/usr/bin/python3 -I code/parity/decoupling_D_check.py`: **33 PASS, 0 FAIL**, 146 s wall (another job was running at
the same time). Every PASS/FAIL line is identical to the committed `.out` apart from timings. The PASS count is
1 (S0) + 16 (A1) + 6 (B1–B2) + 1 (C1) + 3 (C2) + 2 (D1–D2) + 4 controls = 33, as the card says. The LP certificates
(C1, C2) are sound: the support is found in floats, then `exact_solve` solves the 34 × |S| system in Fractions,
checks it is consistent and checks that every weight is ≥ 0. The constant feature forces Σw = X, which is the hull
form of L1. See G3, O1, O2, S1 and St2 for what some PASS lines do *not* show.

## Checked, no change needed
- **Reduction R.** n^aσ^bφ^cσ(n+2)^dφ(n+2)^e = N^{…}t^{a+b+c}(t+2/N)^{d+e}f₁^b…f₄^e. The t-degree is ≤ 5k and the
  degree in each fᵢ is ≤ k, so dim W₁ = 6·16 = 96. Coefficients depending on N are allowed. ✓
- **Lemma N, normalisation.** P4 (d) gives M(p) ≤ (Λ/(δ₁y))N_y with N_y = Σ_{non-twin n∈(y,2y]}|M|. With y = N/2,
  N_y ≤ |𝒩|·E|R| = (1−ρ)X·E|R|, which gives (2Λ(1−ρ)X/(δ₁N))E|R| ≤ (2Λ/δ₁)E|R|. P4 uses only Σ|ℓᵢ|, so the bound is
  two-sided. P4's tensor space (t-degree ≤ 5k, degree ≤ k in each of u₁, v₁, u₂, v₂) is W_k after the affine change
  f ↔ u and t_P4 = 2t, and P4's K contains the card's K. Every cluster element is even, hence a non-twin. Lemma N is
  exactly what P4 (b)–(d) gives, with the same normalisation. ✓
  ‖R‖ ≤ C₁ sup_K|R| holds by equivalence of norms on a finite-dimensional space (K has non-empty interior). ✓
- **Lemma Q (k = 1).** The density of {D | n, E | n+2} is 1/[D, E] = (D, E)/(DE) ≤ 2/(DE) when (D, E) | 2. The CRT
  cases (q ∤ DE: δ_q = δ₁/q; q | D: δ_q = δ₁; q | E: δ_q = 0) are right. The q-free part of S is S/F_q, so the
  restricted sum is S² − S²/F_q². Also 1 − F_q^{−2} ≤ 2(F_q − 1) ≤ 8/q². S = ζ(2)²ζ(3)/ζ(4) = (5/2)ζ(3) ≈ 3.0051,
  which matches Info A. The O(1)-per-class error costs O((log N)⁴/N), and the twin correction is o(1). ✓
- **Lemma T.** τ(qm) = 2τ(m) − τ(m/q) (checked on m = q^j r). The sum 2D(N/q) − D(N/q²) gives
  (2/q − 1/q²)N log N + O_q(N). The shifted sum over q ∤ d gives (N/q)(1 − 1/q)log N, since q | n rules out q | n+2.
  Centring costs Eτ·Eh_q = O(log N·(ρ + 1/N)). The B1 gap at q = 11 (0.387) matches
  −2(log q/q)(1 − 1/q) + (2γ − 1)(1/q − 1/q²) ≈ −0.38. ✓
- **Theorem D.** The twin side is right: τ = 2 at both n and n + 2 for every twin n ∈ I (n + 2 may exceed N), and
  z*(p) ∈ K. The large twin mean of τ̃ (2 − Eτ ≈ −log N) is bounded honestly by s(log N + 2), and it costs only a
  factor ρ. The arithmetic checks out:
  - Case 1: E|τ̃| ≤ 2Eτ, and ρ ≤ 1/(4C_W + 1).
  - Case 2: log N ≥ 8 gives 4(log N + 2) ≤ 5 log N. |b| ≥ s/2 gives the (s/2)(1 − 2/q)/q term. The choice
    q ≥ 50C₁C_W(C₂ + 1) makes the R₀ term ≤ s log N/(10q). Then 3/10 − 1/10 = 1/5 > 1/6.
  q depends only on (C₁, C_W, C₂), so only on k, and not on M. Every bound is linear in (R₀, b, c) with constants that
  depend on (k, q). So coefficients depending on x are harmless, and the "o(·)" terms are uniform over M, because they
  multiply ‖R₀‖ or s. Only ρ → 0 is used; the size ρ ≍ 1/log²N is never needed.
- **L1** as quoted matches the P4-at-τ card (audited 7 Dec). ✓
- **Padding?** No. Theorem D does not follow from P4 (σ/φ only) or from Theorem A (polynomials in n plus τ). The mod-4
  tests of Theorem A really do fail here, because σ(n)/n correlates with 4 | n at O(1). The new point is genuine but
  modest: a fixed large prime q separates the τ-signal (≍ (log N)/q) from the σ/φ leakage (≍ 1/q²). Case 2 then
  bounds the σ/φ part by the leakage times the L¹ mass A, which is ≤ 5s log N.
- **Literature (reasoning only, no search).** The ingredients are standard: LP/L¹ duality, Lagrange interpolation on
  positive-density clusters, and correlation with 1_{q|n}. The underlying principle is folklore in spirit: a
  sign-constrained combination from a finite-dimensional class whose values on the complement are "spread out" cannot
  detect a density-zero set. That principle is behind Selberg's and Bombieri's discussions of sieve limits. The
  specific statement is unlikely to be in print. "Possibly folklore, not searched" is the right label.

## Gaps
**G1 (minor). Lemma Q for general k: "identical with k copies of each divisor variable" (proof, first line).**
The k-copy version needs three things the card does not state:
- (i) The local factor F_p^{(k)} = Σ p^{−Σe − max e}, taken over 2k-tuples, satisfies F_p^{(k)} − 1 ≤ c_k p^{−2}.
  True, because every nonzero tuple has Σe + max e ≥ 2.
- (ii) B_q ≤ C₂(k)/q², with C₂(k) = O(c_k S_k²).
- (iii) The twin bound |g| ≤ 16 is the k = 1 value. In general |m| ≤ (4/3)^{2k} at twins, which exceeds 16 for k ≥ 5.

*Fix:* add one sentence giving (i)–(iii), or write the twin bound as "|g| ≤ 4^k".

**G2 (minor). Lemma N's hypotheses (statement and proof).** Lemma N inherits P4's side conditions without stating them:
- y = N/2 ≥ y₀(k), so N₁ = 2y₀(k).
- Cluster disjointness needs q_l, r_s ≤ D and 2η below the node separation. Card P's audit, item 12, notes that
  otherwise a factor of #clusters goes into Λ.
- R is a polynomial in f, while K is written in u. The affine change f₁ = 1 + u₁, f₂ = 1 − v₁ (and the same at n+2)
  preserves the degree in each variable and the tensor type.

*Fix:* state the three points in the proof of Lemma N. None changes the conclusion.

**G3 (computational). D1–D2 do not estimate the minimum of the (D) ratio (Computations, D1–D2).**
The card says that random search "give[s] min E|Z|/(2ρ|E_𝒯Z|) ≈ 38". It does call this an upper bound. But an L¹
minimisation shows that the bound is about six times too high. The method: minimise E|Z| subject to E_𝒯Z = 1 over the
34-dimensional 𝒱₁, by IRLS with features standardised (audit scratch script, not committed). It finds feasible M with
ratio:

| N | ρ | ratio found |
|---|---|---|
| 10⁴ | 0.0205 | 1.87 |
| 10⁵ | 0.0122 | 3.71 |
| 10⁶ | 0.00817 | 6.00 |

So the true minimum at 10⁶ is ≤ 6.0, not ≈ 38. The ratio grows with N, which is consistent with Theorem D. At
N = 10⁴ it is already close to 1, so (D) is not comfortably satisfied at small N.

*Fix:* replace D2's random walk with an LP or IRLS L¹ minimisation, and report its value as the computed upper bound.
Say that the minimum is ≤ 6.0 at 10⁶ and grows with N.

## Overstatements
**O1. A1 "below the proof's bound B_q (16 PASS)… B_q is about 40 times larger" (Computations, A1).**
The PASS condition is `worst <= B_q + 0.002`. The slack exceeds B_q itself at q = 211 (B_q = 1.63·10⁻³). Without the
slack every case still passes. The ratio B_q/max is 43.5 at q = 5 and 17.6 at q = 211, not "about 40".

*Fix:* drop the slack, or say that it is there. Write "18 to 44 times larger".

**O2. "The observed maximum is about (1.7 to 4.2)/q²" (Computations, A1).**
This is read as the 1/q² scale of Lemma Q, but the growth with q is a finite-N twin-removal effect. The limit for
m = f₁f₃ is about E_I[f₁f₃](1 − 2/q)/q², which is ≈ 2.81(1 − 2/q)/q² and stays below 2.81/q². Averaging over 𝒩
instead of I adds about ρ·|E_𝒯 m h_q| ≈ ρ/q, because h_q = −1/q at twins. So q²·max picks up about ρq, which is ≈ 1.7
at q = 211 and N = 10⁶. The audit checked this numerically: q²E[f₁f₃h_q] is 2.37 at q = 11 and 5.23 at q = 401
(N = 4·10⁶). This term is inside Lemma Q's o(1), and it is harmless in Theorem D, since it is ≤ ρ‖R₀‖/q. But the
large-q numbers do not show the 1/q² scale.

*Fix:* add "for large q the observed excess over ≈ 2.8/q² is the ρ/q twin-removal term".

## Slips
**S1. C1 (Computations).** The card claims an exact certificate "for every scanned N ≥ 78". The PASS line asserts only
"every scanned N ≥ 100". N ∈ [67, 70] ∪ [78, 99] count as certified only through the Info list, which is in fact
complete ("neither: []").

*Fix:* change the check to N ≥ 78, or quote the PASS line's actual claim.

**S2. Theorem D, twin side: "z*(p) = (p/N, 1/p, 1/p, 1/(p+2), 1/(p+2)) ∈ K".** These are u-coordinates, while R₀ was
written as a function of (t, f).

*Fix:* write R₀(t, f(p)) with f(p) = (1 + 1/p, 1 − 1/p, …), which corresponds to u = z*(p) ∈ K.

**S3. Labels.** Lemma N is labelled "Proved here from card P", but "What was not checked" says it "was not re-derived
line by line". Both are defensible: Lemma N is a short derivation from P4 (b)–(d), and P4 itself is not re-derived.

*Fix:* write "Proved here, from P4 (b)–(d) (taken from card P and its audit, not re-derived)".

## Style
- **St1.** Lemma Q could state S = ζ(2)²ζ(3)/ζ(4) = (5/2)ζ(3) ≈ 3.0051 in closed form. Its bound
  F_p − 1 ≤ 4/p² is crude, since F_p − 1 = 2p⁻² + O(p⁻³), but it is valid.
- **St2.** Control E1 counts as passing for any result other than 'le0', including '?', which is a numerical failure.
  It should require 'gt0~'. It is also tautological: M = T is ≤ 0 off the twins and has Σ = π₂ > 0. E3 is a weak
  control. Relabel E1 and E3 as sanity checks, or add a perturbed-certificate control.
- **St3.** Lemma T would be more useful stated with its error as O_q(1) + O(ρ log N), the form B1 actually tests,
  rather than o(log N). The "Mechanism" bullets ("invisible mod every other prime") are informal and should be marked
  Heuristic.

## Twins
Untouched. Theorem D only removes the class 𝒱_k (σ/φ polynomials plus linear τ-terms) as a source of positive twin
minorants, for density reasons. The twin prime conjecture remains open.
