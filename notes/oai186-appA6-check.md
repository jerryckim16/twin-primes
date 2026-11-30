# Rung 186: [8] App. A.6 (Lemmas A.8, A.9): the prime minorant on densely divisible moduli, and the length window (x^{1/2}, x^{1/2+2ω+ε0})

2026-11-30, Session 68, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed exactly (script below); **[Cl]** claimed in a source, proof not checked here; **[O]** open.
Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM (formulation difference).

## What is checked

The item named "next" by `notes/oai186-appA4-check.md`, together with finding 6 / TERSE 3 of
`notes/oai186-distinputs-check.md`:

1. [8] Prop 2.22's proof (p. 13) and App. A.6 (pp. 37-38): Lemma A.8 (localized coefficients, Siegel-Walfisz,
   boundary majorants) and Lemma A.9 (Buchstab decomposition of P − b1 − b2), with footnotes 2-4 (p. 13).
2. The length window: smooth factors of length N ∈ (x^{1/2}, x^{1/2+2ω+ε0}), which Lemma 2.20 (stops at x^{1/2})
   and (2.18) (starts above x^{θ+ε0}) do not reach.
3. Comparison with Stadlmann [19] Lemma 18 (I)-(III), Lemma 19, §4.4, Lemmas 20-22, §4.8, and with Baker-Irving [2]
   Lemmas 4-5 (which [19] Lemma 18(I) invokes).

Not re-proved (named where they enter): the classical Siegel-Walfisz theorem for primes; Rankin's bound and
divisor-moment bounds; Shiu (Lemma A.1); the Heath-Brown identity and Polymath's §3 subdivision; the distribution
inputs Lemma 2.20 (A.5 = [2] Lemma 3 + Lemma A.3), Props 2.16/2.17/2.18, (2.18) Type 0 (all [Cl], see earlier cards);
the numerical integrals of [19] Lemmas 21-22 (mass 3·10^{-7} and 10^{-5}).

## Sources

Each PDF fetched with curl on 30 Nov 2026 into its own new empty directory under `/tmp/claude-0/appA6/`, read with
`pdftotext -layout`; pages with formulas rendered with `pdftoppm -r 150` and read as images.

- [8] OpenAI, "Improved short gaps between primes",
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf, 39 pp.
  SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (same as earlier cards).
  Pages used: p. 6 (Def 2.9 = (2.4), Prop 2.10), p. 10 (Props 2.16-2.18), p. 11 (Lemma 2.20, (2.18), (2.19)-(2.21)),
  p. 12 ((2.22), Props 2.21, 2.22, (2.24)), p. 13 (proof of Prop 2.22, footnotes 2-4), p. 37 (A.6, Lemma A.8),
  p. 38 (end of A.8, Lemma A.9). Rendered as images: pp. 12, 13, 37, 38.
- [19] J. Stadlmann, arXiv:2309.00425v3, 43 pp. Fetched from https://arxiv.org/pdf/2309.00425v3.
  SHA-256 `d356514b423fbd799642e53ed92cad434b084da3630f444a2cc90c084e9ea399` (same as earlier cards).
  Pages used: p. 34 (§4.1, Lemma 18(I)), p. 35 (Lemma 18(II),(III) and proof, Lemma 19 and proof), p. 36
  (Lemma 19 partitions, §4.4 (4.2)-(4.5), Lemma 20), p. 37 (set B, proof of Lemma 20, Lemma 21), p. 38 (proof of
  Lemma 21, Lemma 22, start of its proof), p. 39 (end of proof of Lemma 22, §4.8). Rendered: pp. 34-39.
- [2] R.C. Baker, A.J. Irving, arXiv:1505.01815v1. Fetched from https://arxiv.org/pdf/1505.01815v1.
  SHA-256 `eafa5de75e20a226bb151fce3463de2248c05d2d455410717f1371adb0a5ef9e` (same as the A.4 card).
  Pages used (text layer): p. 6 (Lemma 4), p. 7 (Lemma 5 and proof, Lemma 6, the SW remark), pp. 11-12 (Lemma 7
  proof via Baker-Weingartner Lemma 14).
- [15] Polymath 8a, arXiv:1402.0811v3. Fetched from https://arxiv.org/pdf/1402.0811v3. SHA-256
  `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (same as earlier cards). Page used: pp. 19-20
  (Lemma 3.4 and proof of (iii): if β is SW then α⋆β is SW).
- [3] R.C. Baker, A. Weingartner, "A ternary Diophantine inequality over primes", Acta Arith. 162 (2014) (as listed
  in [8] p. 39 and [19] ref. [1]). **Not opened.** The arXiv API queries
  `search_query=au:Weingartner AND ti:Diophantine` and `au:"Baker R" AND au:Weingartner` returned no entries (HTTP 200,
  empty feed). A publisher attempt via `https://doi.org/10.4064/aa162-2-3` (a DOI string I constructed, not taken
  from any source) redirected to journals.impan.pl and returned **HTTP 502 Bad Gateway**. Nothing below relies on
  its content: the decomposition [8] attributes to it is re-derived and checked (step 7).

Script: `code/oai186_appA6_check.py`, run with `python3.13 -I`. Output: `code/oai186_appA6_check.out`.
**88 checks, 0 failures, 16 of them negative controls** (each required to fail the claim it negates). Runtime 45 s. [corrected in audit: was 84 / 14 / 43 s; one tautological check removed, five audit checks added]
All arithmetic exact (`Fraction`, integers); random points use a fixed seed. Random sampling (sections D, E, F) is
evidence, not proof; the proofs are the [P] arguments in the step table.

## Source statements used (all [Lit])

- **[8] Prop 2.22 proof (p. 13).** τ ∈ (0, 10^{-10}] chosen after the strict margins. "Lemma 2.20 handles smooth
  factors of length at least x^{c*−τ} and at most x^{1/2} ... Proposition 2.16 or 2.18, with σ = σm + τ, handles the
  bilinear range from x^{a*−τ} to x^{b*+τ}. The localized coefficients ... satisfy Siegel-Walfisz ... by Lemma A.8,
  so the two factors may be interchanged. Smooth factors longer than x^{b*+τ} are covered by (2.18), since
  1/2 + 2ω < b*."
- **[8] fn 4.** "The nonsmooth factor in [2, Lem. 5], invoked by [19, Lem. 18(I)], must satisfy Siegel-Walfisz ...
  The corresponding hypothesis is explicit in [19, proof of Lem. 20, property (3)]."
- **[2] Lemma 5 (p. 7).** f = α⋆ψ, MN ≍ x, "**α satisfies the Siegel-Walfisz theorem**", N ≥ x^{199/600+119η/240},
  ψ smooth. Proof in three cases: N ≥ x^{3/5−η} Type 0; x^{2/5+η} ≤ N ≤ x^{3/5−η} by Lemma 4 (which assumes both
  α and β SW, p. 6); N ≤ x^{2/5+η} by Lemma 3.
- **[19] Lemma 18(I) (p. 34).** "α is coefficient sequence at scale M and β is a smooth coefficient sequence ...
  γ(x) ≥ 0.33856 − δ." **No SW hypothesis on α.** (II) explicitly requires both SW (p. 35).
- **[19] Lemma 19 (p. 35).** Six sifted functions θ1-θ6; proof via Baker-Weingartner Lemma 14 with α = a, β = λ,
  M = x^{1−c}, R < x^a, S < x^ζ, "after verifying that the sequences ... have the Siegel-Walfisz property"; the
  partitions I, J listed on p. 36.
- **[19] §4.4 (p. 36).** 1_P(n) = ψ(n, (3x)^{1/2}) and (4.2)-(4.5); the second sum of (4.2) runs over
  0.40481 ≤ α1 < 0.5.
- **[19] Lemma 20 (pp. 36-37).** Γ0 = Σ_{n=p1p2p3}, set B with properties (1)-(4) (k ≤ 40; (2) N_i ≥ x^{0.1} ⇒
  smooth; (3) sub-convolutions of length ≥ x^δ are SW; (4) the three-group condition with tolerance δ/10), and the
  case analysis (µ2+µ3 ≥ b+δ ⇒ Type III; ≤ a−δ ⇒ contradiction via 0.45144 > 0.40481 and 1 − 4λ = 0.23848 < ζ − δ).
- **[19] Lemma 22 (pp. 38-39).** Γ = Υ1 + Υ2; Υ1 rewritten with α3+α4 < 0.40481; then
  "Υ1 = Σ ψ(n1, (2x/(p2p3p4))^{1/2}) = Σ ψ(n1, x^λ) − Σ_{0.19038 ≤ α5 < (1−α2−α3−α4)/2} ψ(n6, p5)"; Υ3 with
  0.19038 ≤ α5 ≤ α6; Υ3* ≤ Γ2.
- **[8] Lemma A.8, A.9 (pp. 37-38)** as transcribed in the step table.

## Step table

| # | Step | Check | Status |
|---|---|---|---|
| 1 | τ: (2.24) with the three upper bounds decreased by τ, at the example ω = 253/20000, δ ∈ {10^{-7}, 9·10^{-7}}, τ = 10^{-10} | holds [C: B]. [corrected in audit] Also (2.14) at σ = σm + τ, the hypothesis of Prop 2.18 used on the interchanged pair: holds, third inequality binding with margin 2·10^{-5} − 20δ − 2τ (1.8e-5 and 2.0e-6 at the two δ) [C: B]; NEG at δ = 10^{-6} [C] | [C] |
| 2 | Lemma 2.20 covers smooth N ∈ [x^{c−τ}, x^{1/2}]: with σ := 1/2 − c + τ, (2.17) 4σ+28ω+8δ < 1 ⟺ 1/4+7ω+2δ+τ < c | identity and margin 3.9e-5 at the example [C: B]. Lemma 2.20 needs no SW on α [Lit p. 11] | [C]; Lemma 2.20 [Cl] |
| 3 | Type II on [x^{a−τ}, x^{1/2}]: Prop 2.16 / 2.18 at σ = σm + τ with the smooth factor as the SW factor β | smooth sequences are SW ([15] Lem 3.4(iii) proof, Poisson) [Lit] | [Lit]; Props [Cl] |
| 4 | **The window.** Smooth N ∈ (x^{1/2}, x^{b+τ}]: interchange, so the cofactor (length x/N ∈ [x^{a−τ}, x^{1/2})) is the β of Prop 2.16/2.18 and must be SW | the window (x^{1/2}, x^{θ+ε0}) with θ = 1/2+2ω, ε0 = (b−θ)/2 lies in [x^{1/2}, x^{b+τ}], and its cofactor lengths lie in [x^{a−τ}, x^{1/2}] [C: B]. NEG: without the interchange the union leaves the gap (0.5, 0.560245) [C] | [P + C], relative to Lemma A.8 |
| 5 | (2.18) for N ≥ x^{θ+ε0}; θ + ε0 ≤ b + τ since 1/2 + 2ω < b | [C: B] | [C]; (2.18) [Cl] |
| 6 | Coverage: [c−τ, 1/2] ∪ [a−τ, 1/2] ∪ [1/2, b+τ] ∪ [θ+ε0, 1] ⊇ [c−τ, 1] | exact, at the example and at 2853/2853 random (ω,δ) satisfying (2.24)−τ [C: B]. NEG: without Lemma 2.20 the range [c−τ, a−τ) is uncovered. Same three-case structure as [2] Lemma 5 (ranges checked at η = 0.0138825) [Lit + C] | [C] |
| 7 | Lemma A.8, Baker-Weingartner decomposition. ψ(v,z) = Σ_{d\|v, P⁺(d)<z} µ(d); rsd ≤ M0 ⇒ free factor ≥ x/M0 = x^c (Type I, step 6); otherwise greedy first crossing d0 = hd with rh/P⁻(h) < H ≤ rh < Hz = x^b, P⁺(d) < P⁻(h); then rh and sdk ∈ (x^a, 2x^b] | Möbius identity exhaustive for v ≤ 3000 (NEG with P⁺(d) ≤ z) [C: C]. First crossing: exhaustive integer model (z = 50, H = 2000, M0 = 60000, 15 (r,s) pairs with r ∈ {1, 53, 1313, 1009, 1999}, 84167 cases; [corrected in audit: was "12 (r,s) pairs, 49403 cases", in fact 9 pairs since 59·61 > H is filtered; r = 1009, 1999 added because 1313 = 13·101 is not a product of primes ≥ z]): existence (rd0 > H because s < M0/H), uniqueness among **all** divisor splits, equality with the greedy split, H ≤ rh < Hz [C: C]. NEG: without P⁺(d) < P⁻(h), 82868 cases have more than one split. a + ξ = b, 1 − b = a, M0/H = x^ζ [C: A] | [P + C]; [3] not opened |
| 8 | The six sifted functions: a partition with Σ_I α < a (r < H) and Σ_J α < ζ (s < M0/H) | [19] p. 36 partitions verified on random points of each region, (6) per [8] fn 3 [C: D]; [P]: (3) α2 < a/2 < ζ; (5) α1+α2 < a, α3 < α2 < a/2; (6) α3+α4 < a, α2 < ζ. NEG: printed (6) empty; grouping I={2,3}, J={4} fails on (6) | [P + C] |
| 9 | Lemma A.8, SW (2.4) for the localized coefficients | re-derived [P]: drop P⁺(n) ≤ Y = e^{√L} (Rankin: N e^{−ε√L} for N ≥ x^ε) and p² \| n, p > Y (N/Y); n = pm with p > Y the largest prime; given m every region/ordering/first-crossing constraint is a half-line in log p, so p ranges over an interval; µ(pm) = −µ(m); for q ≤ L^B use the prime SW theorem at endpoints T ≥ Y, valid since (log T)^{2B} ≥ L^B; for q > L^B the trivial divisor-in-progressions bound (re-derived: fix the largest of j factors) with q/φ(q) ≤ τ(q) gives (2.4) with C_SW = 1 once B ≥ A + C0 + j; auxiliary coprimality costs ≤ τ(r0)N/Y. Convolution closure: [15] Lemma 3.4(iii) proof [Lit pp. 19-20] | [P] relative to the classical SW theorem, Rankin and divisor moments |
| 10 | Lemma A.8, boxes and boundary majorant: ratio-(1+h) boxes, h = L^{−D}, singleton prime bins up to Z = L^E; ‖g‖₁ ≪ xL^{C1}(hL + Z^{-1} + M0^{-1/j}); \|∆(e)\| ≤ \|∆(g)\| + 2‖g‖₁/φ(q) for \|e\| ≤ g; D, E chosen first, then the Type I/II saving | [P]: the inequality for \|e\| ≤ g is immediate; Σ_{ℓ>Z} ℓ^{-1}(h + 1/ℓ) ≪ hL + 1/Z; the M0^{-1/j} term is the short-interval divisor count; Σ_{q≤Q} 1/φ(q) ≪ log 2Q. The order of choices is correct | [P]; Lemma A.1 [Cl] |
| 11 | Lemma A.9: P ≡ T3 + T5 − T4 from [19] (4.2)-(4.5) | (4.2)-(4.5) read [Lit p. 36] (iterated Buchstab; not re-derived term by term). Initial semiprimes p1 ∈ [x^a, (3x)^{1/2}) by widened Type II (finding 4). [added in audit] The first Buchstab step on [x, 2x], x = 10^4: exact with p1 < (3x)^{1/2}; NEG with p1 < x^{1/2}: 93 failures, all n = p1p2 with x^{1/2} ≤ p1 ≤ p2 [C: G] | [Lit + C] |
| 12 | T3 ≡ 0: [19] Lemma 20 argument with τ for 10^{-10} | gaps 1 − c − 3a/2 = 0.054225 and ζ − (1 − 4ξ) = 0.01815 exact [C: A]; [19]'s versions (0.45144 > a, b − 0.19 − a = 0.00038, 4ζ > 1) [C: A]. 4000 random Γ0 configurations split into 1-4 pieces each are Type I (1924), II (2028) or III (48) [C: E]. NEG: without Type III, (1/3,1/3,1/3) is uncovered; with Type II shrunk to [a+0.02, b−0.02], 27 configurations are uncovered | [P (the [19] argument, re-read) + C] |
| 13 | Prime → Λ/log at scale N ∈ [x^ζ, x^a]: cost x^{o(1)}(xN^{−1/2} + QN^{1/2}) | count of prime powers p^k ≍ N, k ≥ 2 in a class [P]; exponents 0.871685 and 0.732405 < 1 at Q = x^{0.53} [C: H]. NEG for N up to x^{0.95} | [P + C] |
| 14 | T5 ≡ b1: [19] Lemma 21 split | α3 < ζ automatic; α2+α3+α4 ≥ 3ξ > a so Γ1 is Type II; n5 prime since (4/3)b + 2ξ > 1 [C: A]; b1 = Γ2 is (2.20) verbatim [Lit] | [P + C] |
| 15 | T4 ≡ −U3, footnote 2 | complementary cutoff: with Σα = log_x n ∈ [1, 1 + log_x 2), {α1+α2 > b} \ {α3+α4 < a} ⊆ {p3p4 ∈ [x^a, 2x^a)} and the other difference is empty [P + C: G]. Reversal: P(n1) = ψ(n1, Z) − 1[n1 = p5p6, Z ≤ p5 ≤ p6] for Z ≤ n1 < Z³, exhaustive for Z = 7, 11, 13 [C: G]; n1 > x^c and n1 ≤ 2x^{1−3ξ} put it in that range (6ξ > 1) [C: A]. NEG: [19]'s printed cutoff α5 < (1−α2−α3−α4)/2 fails on 352 boundary integers in the model; with the (2x/(p2p3p4))^{1/2} cutoff of [19]'s preceding line it is exact (finding 3) | [P + C] |
| 16 | U3 ≡ b2 | b2 in (2.21) form is [19] Lemma 22's form under p2 ↔ p4 (28936 points) and is a subfamily of U3; U3 \ b2 has a central subset sum except where α3 = α4 (4446 points of U3 \ b2, with Σα ∈ [1, 1.001)) [C: F]. [P]: no central subset ⇒ all pair sums < a (pairs ≤ 2u < b) ⇒ α_i < a − ξ < u, and the triple α3+α4+α5 = Σ − α2 − α6 > 1 − a = b, so every b2 condition holds except α4 > α3. NEG: 18 non-central diagonal points exist, so the p3 = p4 exception is genuine | [P + C] |
| 17 | Diagonals D_{k,P}, k = 4, 5: Σ_q \|∆\| ≪ x^{o(1)}(x/P + QP), x^ξ ≪ P ≪ x^{(1−(k−2)ξ)/2} | count: m ≤ 2x/p² in one class mod q gives x/(p²q) + 1, summed over p ≍ P and q ≤ Q [P]; worst exponents 0.83962 (k=4), 0.80962 (k=5) [C: H]. NEG: without the upper limit on P, QP = x^{1.03} | [P + C] |
| 18 | Prime squares: O((√x + Q)L^{O(1)}) | ≤ 2^{ω(q)} square roots mod squarefree q [P]; exponents < 1 [C: H] | [P + C] |
| 19 | Regions and mass unchanged | b1, b2 are [19] Prop 2 / §4.8 verbatim (previous card); 3·10^{-7} + 10^{-5} = 1.03·10^{-5} ≤ 2·10^{-5} [C: A]. The two integrals themselves are [19]'s and were not recomputed | [Lit + C]; integrals [Cl] |

## Findings

**No ERROR and no GAP.**

1. **TERSE (the window; closes finding 6 of the distinputs card).** Smooth factors of length N ∈ (x^{1/2},
   x^{1/2+2ω+ε0}) are covered by the bilinear estimate with the two factors interchanged. This needs the
   complementary factor (length in [x^{a−τ}, x^{1/2})) to be Siegel-Walfisz, which Lemma A.8 asserts for every
   object that can occur there (localized coefficients, box majorants, Heath-Brown factors, bounded convolutions).
   The exponent bookkeeping is exact [C], and without the interchange there is a real gap (0.5, 0.560245) at the
   example [C, NEG]. This is exactly the structure of [2] Lemma 5, case 2, which uses Lemma 4 with both factors SW
   [Lit]. [8] states the chain in one sentence on p. 13; that is the only reason for "TERSE".
2. **FORM (in [19], made explicit by [8] fn 4).** [19] Lemma 18(I) (p. 34) does not assume that α is SW, while
   [2] Lemma 5, which its proof invokes, does (p. 7) [Lit, both]. [19] supplies SW where it applies (I): property
   (3) of the set B in Lemma 20 (p. 37), and "after verifying ... Siegel-Walfisz" in Lemma 19 (p. 35, no proof). So
   the statement of Lemma 18(I) is missing a hypothesis that [19] asserts at both points of use; [19] proves it at
   neither (Lemma 19: "after verifying"; Lemma 20: (3) is a defining property of B) [corrected in audit: was "[19]'s
   argument is sound in substance"; soundness rests on a proof such as [8] Lemma A.8]. [8] fn 4 says
   exactly this [Lit].
3. **MISPRINT (in [19] p. 38, corrected by [8] fn 2).** In the proof of Lemma 22, the line above uses
   ψ(n1, (2x/(p2p3p4))^{1/2}), but the Buchstab sum is printed over α5 < (1 − α2 − α3 − α4)/2, i.e. p5 <
   (x/(p2p3p4))^{1/2}. With n1 up to 2x/(p2p3p4) the printed identity fails at the boundary [C, NEG: 352 failures
   in the integer model]; with the 2x cutoff it is exact. [19]'s next display (Υ3 with α5 ≤ α6) is the exact
   version. [8]'s replacement P(n1) = ψ(n1, x^ξ) − Σ_{n1=p5p6, x^ξ≤p5≤p6} 1 is correct on n1 > x^c [P + C]. The
   previous card left fn 2 [Cl]; it is now checked.
4. **MISPRINT (boundary, in [19] (4.2), p. 36).** 1_P(n) = ψ(n, (3x)^{1/2}) is expanded with the last sum over
   α1 < 0.5, which omits p1 ∈ [x^{1/2}, (3x)^{1/2}). [8] A.9 ("initial semiprimes up to √3x use the widened Type II
   range") includes them [Lit]. Harmless: p1 ≈ x^{1/2} lies in the Type II range.
5. **TERSE (attribution).** Lemma A.8 cites "[3, proof of Lem. 14, (4.5)-(4.8)]" for the first-crossing split.
   [3] could not be opened (see Sources). The split is re-derived and checked exhaustively on an integer model
   (step 7), and [19] (p. 35) and [2] (p. 11) use the same Baker-Weingartner lemma [Lit], so the citation is not
   load-bearing.
6. **TERSE (A.8 / A.9 sketches).** (a) A.8's SW proof is a dense sketch. Every step was re-derived (step 9) and
   needs only the classical Siegel-Walfisz theorem, Rankin's bound, divisor moments and [15] Lemma 3.4(iii)
   [Lit pp. 19-20]. (b) A.9 bounds D_{k,P} for k = 4 and 5 but does not say where the k = 4 diagonal arises. Only
   the k = 5 diagonal (p3 = p4 in U3) is needed by the argument as written; both bounds hold [C].
7. **FORM.**
   - [19] uses δ = 10^{-10} both as the smoothness exponent of the moduli and as the range tolerance. [8] separates
     them: δ for the density of the moduli and τ ≤ 10^{-10} for the tolerance, with localization errors O(τ/1000)
     in place of δ/10.
   - A.9's first grouping gap 1 − c − 3a/2 uses µ4 ≤ µ3 ≤ a/2. This is sharper than [19]'s bound µ3 ≤ 0.21, which
     gives 0.45144 > a. Both are positive [C].
   - b2 is written in [19] Prop 2's form; [19] Lemma 22 has the p2 ↔ p4 relabelling. As functions of n they are
     identical [C].

## Classification

**A.6 verified at the level of combinatorics and exponent bookkeeping. The length window is covered. Prop 2.22 is
reduced to named analytic inputs.**

- The window (x^{1/2}, x^{1/2+2ω+ε0}) is covered by the interchanged bilinear estimate. This is the same three-range
  structure as [2] Lemma 5. Its only extra input is SW of the cofactor, which Lemma A.8 supplies by a standard
  argument re-derived here [P + C].
- What Lemma A.8 adds beyond the analytic inputs checks out: the Baker-Weingartner first-crossing split, the six
  partitions with footnote 3's corrected region, and the box/majorant bookkeeping [P + C].
- What Lemma A.9 adds also checks out: footnote 2's corrected reversal and complementary cutoff, U3 ≡ b2 up to the
  p3 = p4 diagonal, the diagonal and prime-power savings at level x^{0.53}, and the Lemma 20 grouping gaps [P + C].
- Still [Cl]: Lemma 2.20 (A.5, through Lemma A.3); Props 2.16, 2.17 and 2.18 (A.4); (2.18); the classical
  Siegel-Walfisz theorem; Lemma A.1 (Shiu); the Heath-Brown identity and subdivision; and [19]'s mass integrals.
- (3.11) remains **Open** in this project. 186 stays **not adopted**.

Counts: 19 steps. 7 findings: 0 ERROR, 0 GAP, 3 TERSE, 2 MISPRINT (both in [19], both corrected by [8]), 2 FORM.
Script: 88 checks, 16 negative controls, 0 failures, 45 s [corrected in audit].

**Next first unresolved implication.** [8] Lemma A.3 (masked reciprocal phases) against [15] Prop 4.12 / Cor 4.16.
It is the remaining unchecked step inside Lemma 2.20 (A.5), which is the "Type I" input of Prop 2.22 on
[x^{c−τ}, x^{1/2}], and inside the larger-γ range of A.4. After that: recompute [19]'s two mass integrals
(Lemma 21: ≤ 3·10^{-7}; Lemma 22: ≤ 10^{-5}), which bound κ_true ≤ 1/50000 in Prop 2.21.

## Audit (fresh-context, Session 68)

**Verdict: PASS with corrections. No ERROR. The classification survives: A.6 is verified at the level of
combinatorics and exponent bookkeeping, the window is covered, and Prop 2.22 is reduced to the named [Cl] inputs.**

Method. Fetched [8], [19], [2] into new empty directories under `/tmp/claude-0/audit-a6/`. The SHA-256 values
match those above (456f05e0..., d356514b..., eafa5de7...). Read [8] pp. 9-13 and 37-38, [19] pp. 34-39 and [2] pp. 6-7
with `pdftotext -layout`. Re-ran the original script with `python3.13 -I`. Its output matched the old `.out` except
for the runtime line. Ran 10 mutants of the script. 9 were killed: shortened swap interval, Lemma 2.20 margin
+1e-4, greedy order reversed, fn 2 `<` made strict, fixed cutoff 2X' → 1.5X', central window shrunk, b2 triple
condition dropped, (6) grouping changed, (2.18) start raised. The survivor is in finding 5.

Attack results.
- **Window.** At ω = 253/20000, δ ∈ {1e-7, 9e-7}, τ = 1e-10:
  - Lemma 2.20 covers [x^{c−τ}, x^{1/2}], margin 1e-5 − 2δ − τ in c-units.
  - Prop 2.18 at σm + τ covers [x^{a−τ}, x^{1/2}] for the SW factor. Interchanging the factors gives
    (x^{1/2}, x^{b+τ}] ⊇ (x^{1/2}, x^{θ+ε0}).
  - (2.18) covers [x^{θ+ε0}, x].

  The cofactor of a window factor has length in [x^{a−τ}, x^{1/2}). This is the structure of [2] Lemma 5, case 2:
  Lemma 4 there assumes N ≤ M and both factors SW [Lit p. 6], and case 2 runs to x^{3/5−η}.
- **Misprints confirmed, not misreadings.**
  - [19] p. 38 prints `ψ(n1,(2x/(p2p3p4))^{1/2})` and then the Buchstab sum over α5 < (1−α2−α3−α4)/2 [Lit, text
    layer]. That range omits p5 ∈ [X'^{1/2}, (2X')^{1/2}). The omission has real instances: X' ≥ x^{2ξ} exactly when
    α2+α3+α4 ≤ 1−2ξ, which the Υ1 region allows (e.g. (0.2, 0.19038, 0.19038)).
  - [19] (4.2) runs to α1 < 0.5 although the identity starts from ψ(n,(3x)^{1/2}). An exact witness is now in the
    script: 93 failures at x = 10^4, all of the form n = p1p2 with x^{1/2} ≤ p1 ≤ p2.

  Both misprints affect an exact identity only. They carry mass O(x/log²x), so [19]'s mass bounds are untouched.
- **Integer models are faithful.**
  - fn 2 reversal. In the real setting n1 ∈ (x^c, 2x^{1−3ξ}] ⊂ [x^ξ, x^{3ξ}) since 6ξ > 1. The model checks
    Z ≤ n1 < Z³ exhaustively for Z = 7, 11, 13.
  - [19] cutoff NEG. The model has X' ∈ [Z², Z³/2), which matches the real sub-region above.
  - First crossing. The split depends only on r's size and the prime set of d0.
- **FORM claim (Lemma 18(I)).** Confirmed. (I) has no SW hypothesis [Lit p. 34]; (II) has one [Lit p. 35]; [2]
  Lemma 5 assumes "α satisfies the Siegel-Walfisz theorem" [Lit p. 7].

Findings.
1. **GAP (in this card, not in [8]; closed, holds).** The window is handled by Prop 2.18 at σ = σm + τ, but step 1
   checked only (2.24) − τ. The binding hypothesis is (2.14)c, 64ω + 20δ + 2σ < 1, whose margin is
   2·10^{-5} − 20δ − 2τ: 1.8e-5 at δ = 1e-7 and 2.0e-6 at δ = 9e-7. At [8]'s cap δ = 1e-6 the inequality fails
   (NEG). The card's [B] section now checks this. The same cap appears in `notes/oai186-distinputs-check.md` step 13.
2. **OVERSTATEMENT.** Finding 2 said "[19]'s argument is sound in substance". [19] asserts SW at both points of
   use, but it proves it at neither: Lemma 19 says "after verifying", and in Lemma 20 SW is a defining property (3)
   of B. Reworded in place.
3. **SLIP.** Step 7 said "12 (r,s) pairs, 49403 cases". The actual numbers were 9 pairs, because 59·61 > H is
   filtered out. Also r = 1313 = 13·101 contains 13 < z, so it is not a named-prime product. Added r = 1009 and
   r = 1999; the model now has 15 pairs and 84167 cases, all passing. Corrected in place.
4. **SLIP.** One counted check in [A] was the tautology `2*B*(1/2) == B` ("prime SW at T ≥ Y"). It has been
   removed from the count, and the identity is kept as a comment.
5. **STYLE.** The first-crossing model never exercises the boundary rh = H·P⁻(h): 16 | H and h is squarefree. As a
   result the strict and non-strict versions of `rh/P⁻(h) < H` both pass (the surviving mutant). This is harmless
   because the boundary is a null set at real scale, and the uniqueness proof [P] does not need it.
6. **STYLE.** Finding 4, the (4.2) misprint, had no computational witness, while finding 3 did. A witness has now
   been added (above).

Counts: 0 ERROR, 1 GAP (card-internal, closed), 1 OVERSTATEMENT, 2 SLIP, 2 STYLE. Script after the audit:
88 checks, 16 negative controls, 0 failures, 45 s. `code/oai186_appA6_check.out` has been regenerated. The card's
own findings 1-7 stand as amended. 186 stays **not adopted**.
