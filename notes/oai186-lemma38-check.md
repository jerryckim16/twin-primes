# Rung 186: line-by-line check of [8] Lemma 3.8 (bounded profiles and exact faces), and how Props 3.4, 3.5, 3.11 use it

2026-11-30, Session 68, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound; 186 stays not adopted; DHL[40,2] is not verified; the twin prime conjecture is open.

Labels: **[Lit]** read in [8] at the page/equation given; **[P]** proved here (relative to the named inputs);
**[C]** computed (script below); **[Cl]** claimed in [8] or cited by [8] from a source not opened here;
**[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT.

## Sources

- [8] OpenAI, "Improved short gaps between primes", 30 Aug 2026,
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf, fetched 30 Nov 2026 with curl into the
  new empty directory `/tmp/claude-0/lemma38/`. SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`,
  identical to the SHA in `notes/oai186-finite-band.md`. Read with `pdftotext -layout`; printed pp. 14, 15, 16, 18, 19,
  20, 23 rendered with `pdftoppm -r 150` and read as images (all formulas quoted below are from the images).
  Pages used: (3.1)-(3.3) pp. 14-15; Lemmas 3.2-3.3 p. 15; Props 3.4-3.5 pp. 16-17; §3.3, Def 3.6, (3.15)-(3.19)
  p. 18; Prop 3.7 and (3.22) pp. 19-20; **Lemma 3.8 p. 20**; Props 3.10-3.11 pp. 21-23; §4.1 p. 24.
- [14] companion `code/third_party/openai186/short_gaps_numerics.pdf` (SHA-256 `79190b2c...c90031`, local copy), §1
  and (1.5), (1.13), p. 1-2 and p. 5, read with pdftotext only (for the cap masks and ζ).
- Not opened: [12] Maynard (Prop 3.4 = [12, Lem 5.1]); [13] Mertens; [1] Arratia-Barbour-Tavaré; [11] Last-Penrose.
  Everything [8] takes from them is **[Cl]**. The measure-theoretic facts used in §3 below (Portmanteau-type
  sandwich, Fubini, dominated convergence) are standard; I give the argument rather than a reference.

Script: `code/oai186_lemma38_check.py`, run `python3.13 -I code/oai186_lemma38_check.py` (mpmath needed).
Output `code/oai186_lemma38_check.out`. **50 checks, 0 failures, of which 12 are negative controls that fail as
required; runtime about 5 s** [corrected in audit: was 49 checks; the audit added a non-vacuity check to [I] and
moved the (3.16) piece comparison to mpmath]. Exact `Fraction` arithmetic for every finite identity; mpmath /
float quadrature only for 1-D integrals, with tolerances stated in the output. Section [E] is an illustrative
finite-R sum and proves nothing.

## 1. Statement (p. 20, rendered)

Lemma 3.8. (a) "The harmonic limits above also hold for fixed bounded profiles of bounded total support whose
discontinuity sets have limiting measure zero, sampled by the same rule." (b) "Their marginals are bounded and have
null discontinuity sets; smoothness is asserted only for the smooth profiles of Definition 3.6." [quote completed
in audit] (c) For fixed finite real combinations z_x, z'_x of sampled d-coordinate arrays and exact
discrete marginals, with corresponding combinations H, H' of profiles and marginals,
⟨z_x, z'_x⟩_{R,d} = ⟨H, H'⟩ + o(1)   (3.23). (d) For an outer profile F of total support S with 2ρ*S < 1,
Σ'_n A_F(n)^2 = 𝒞_x(I(F) + o(1)). (e) Under the hypotheses of Prop 3.5, with a canonical inner profile H,
Σ'_n c_x(n+h_i) A_F(n) B_{H,i}(n) = P_x(μ_c⟨F_i, H⟩ + o(1)). (f) "The coefficient roots retain every hereditary
support and prime cap." The proof is 8 lines (quoted in the table).

Definitions used (images pp. 14-18): B_R = ρ* B_x, B_x = (φ(W)/W) log x; ⟨y,z⟩_{R,m} = B_R^{-m} Σ_{r∈R_m}
y_r z_r / Π φ(r_j) (3.3); (y^(i))_{r_î} = B_R^{-1} Σ_a y_{..a..}/φ(a) (3.7); X_R(r) = (Σ_{p|r, p≤R^{u0}} log_R p;
(log_R p)_{p|r, p>R^{u0}}); dν = ρ_D(t0/u0) dt0 (1/m!) Π du_j/u_j on t0 ≥ 0, u_j ∈ (u0, ζ] (3.15), mass e^γζ;
y[F]_r = F(X_R(r_1),...,X_R(r_d)); 𝒞_x = (x/W)B_R^{-k}, P_x = (x/(φ(W) log x)) B_R^{-(k-1)} = ρ*𝒞_x (3.1).

## 2. Step-by-step table

| # | Step (restated) | Re-derivation / standard input | Status |
|---|---|---|---|
| 1 | Input: (3.22) for smooth profiles (Def 3.6: per count tuple, restriction of a C_c^∞ symmetric function; bounded total support). | Prop 3.7's proof, re-read (p. 19): Laplace transform of the small-cofactor measure via Mertens + Dickman transform; Mertens for Σ(p-1)^{-1}δ_{log_R p} → du/u on (u0,ζ]; repeated large primes O(Σp^{-2}); coprimality across coordinates O(Σ_{p>w0}p^{-2}) since p divides a coordinate with harmonic probability 1/p. I checked the limiting identities: mass e^γζ, (3.16), the factorisation small-cofactor × fragments, piece masses e^γu0 L^m/m! summing to e^γζ, (3.24) on totals ([C], 1e-13 to 1e-9). | [Cl] input (Mertens [13], Dickman/[1] not opened); identities [C] |
| 2 | (a) Extension of (3.22) to bounded F, bounded total support, ν^d-null discontinuity set. Proof says only "the weak harmonic convergence in (3.22) applies to bounded tests with null discontinuity sets". | Work on each count-tuple piece (finitely many, since Σm_j ≤ S/u0) with its closure t0 ∈ [0,S], u_j ∈ [u0,ζ]. Step 1 gives convergence against C_c^∞ symmetric functions, hence (sup-norm density, using that a fixed smooth bump ≥ 1 on the compact set bounds the normalised discrete mass there uniformly) against all continuous compactly supported symmetric ones; the sandwich functions g, h below are symmetrised (averaged over fragment permutations), which keeps g ≤ f ≤ h because f is symmetric [corrected in audit: symmetrisation and the mass bound were omitted]. For bounded f with ν(D_f) = 0 on a compact set, the usc/lsc envelopes f^* ≥ f ≥ f_* agree off D_f, so there are continuous g ≤ f ≤ h with ∫(h−g)dν < ε (monotone limits of continuous functions to the envelopes). Then lim sup / lim inf of the arithmetic sums are squeezed. The closure faces {u_j = u0}, {u_j = ζ}, {t0 = 0} are ν-null; the arithmetic atom a = 1 has mass 1/B_R → 0 (stated in [8]). No total-mass/tightness issue because everything is compactly supported. | [P] relative to step 1 |
| 3 | (b) Marginals F_i = E_iF are bounded and have null discontinuity sets ("Fubini and dominated convergence"). | |F_i| ≤ ν(all)·‖F‖_∞ = e^γζ‖F‖_∞. By Fubini, for ν^{k-1}-a.e. X_î the section of D_F is ν-null; at such X_î, if X_î^(n) → X_î then F(X_î^(n), X) → F(X_î, X) for ν-a.e. X, and dominated convergence (bounded, finite ν) gives F_i(X_î^(n)) → F_i(X_î). So D_{F_i} ⊆ {X_î : ν(section) > 0}, which is null. Total support of F_i ≤ S. Toy check [D]: marginal of an indicator with a hyperplane discontinuity is continuous; control N12: with an atom in ν it jumps. | [P] |
| 4 | Exact-face square: "expand the erased sums first: the retained root is shared, whereas the two erased roots may share primes with each other. Only their intersections with retained roots, and intersections between retained coordinates, are forbidden. Removing these restrictions costs O(Σ_{p>w0}p^{-2})". | ‖y^(i)[F]‖² = B_R^{-(k+1)} Σ_{r_î, a, a'} F(X_î,X)F'(X_î,X')/(φ(a)φ(a')Πφ(r_j)), a, a' coprime to r_î, not to each other (exact identity, checked on a toy model [B]; control N3 shows that forcing gcd(a,a') = 1 changes the finite sum, so the o(1) is genuine). Dropping the a–a' overlap: pairs sharing p cost ≤ ‖F‖‖F'‖ Σ_{p>w0} (p−1)^{-2} × (bounded normalised mass) = o(1). The test G(X_î,X,X') = F(X_î,X)F'(X_î,X') is bounded with D_G ⊆ (D_F × all) ∪ (D_{F'} × all), which is ν^{k+1}-null by Fubini. Apply step 2 in k+1 coordinates: limit ∫ G dν^{k+1} = ⟨F_i, F'_i⟩. This is [14]'s convention "two integrated coordinates are independent copies conditional on the same retained fragment configuration" ([14] p. 2). | [P] relative to step 1; the (k+1)-coordinate use of step 2 and the null-ness of D_G are not said in [8] (TERSE 2) |
| 5 | (c) (3.23) by bilinearity, "without a pointwise limit for the discrete marginal". | Pairings of the three types: sampled–sampled (step 2 on the product GH, D_{GH} ⊆ D_G ∪ D_H), exact face–sampled (expand (3.7): a k-coordinate sum of F(X_î,X)G(X_î), step 2), exact face–exact face (step 4). Bilinear in fixed finite combinations. Also gives the analogue of (3.20), ‖y^(i)[F] − y[F_i]‖² → 0, by expanding. **Constants:** each coordinate carries exactly one B_R^{-1} ((3.3) and (3.7)), the limit measure is ν with mass e^γζ per coordinate, and no further 1/log or harmonic-measure factor appears; the toy model [B] confirms the exact algebra and control N2 shows that (3.7) without its B_R^{-1} breaks the face identity. | [P] relative to step 1 |
| 6 | (d) Σ'A_F² = 𝒞_x(I(F) + o(1)) if 2ρ*S < 1. | Prop 3.4 (3.9) (image p. 16: 𝒞_x, calligraphic, i.e. with B_R^{-k}) applied to y = y[F] (sup ≤ ‖F‖_∞, support Πr_j ≤ R^S since |X_R(r)| = log_R r), then step 2 for ‖y[F]‖² → I(F). For the paper's trial, 2ρ*S = 0.5485994 < 1 [C]. | [P] relative to Prop 3.4 [Cl: [12, Lem 5.1] not opened] |
| 7 | (e) Mixed pairing. | (3.13) gives P_x(μ_c⟨y[F]^(i), y[H]⟩ + o(1)); step 5 (exact face–sampled) gives ⟨F_i, H⟩. Normalisation: 𝒞_x/P_x = 1/ρ* exactly [A], which is the ρ* in (4.25). | [P] relative to Prop 3.5 |
| 8 | (f) "The coefficient roots retain every hereditary support and prime cap" ("Lemmas 3.2–3.3 preserve the support bounds"). | Lemma 3.2: if supp y ⊆ S with S coordinatewise divisor-closed, then supp λ(y) ⊆ S (proof: λ_d ≠ 0 needs some r ∈ supp y with d_j | r_j) [corrected in audit: earlier text said "supp λ(y) is divisor-closed", which is false in general (y_1 = −y_5/4 on {1,5} gives supp λ = {5}); Lemma 3.2 (p. 15) states the containment]. Lemma 3.3: λ^(k)_d(y) with d_i = 1 equals λ^(k-1)_{d_î}(y^(i)), so exact-face coefficients are a subset of the outer coefficients and inherit every outer predicate and cap; supp y^(i) is contained in the projection of the divisor-closed S, which is divisor-closed [corrected in audit: "is the projection of supp y" ignored cancellation]. Linear combinations: unions of divisor-closed sets are divisor-closed. All checked exactly on a toy model [B] (inversion (3.4), heredity, face identity, (3.8) on actual integers n); control N1: a non-hereditary support leaks (λ_{(5,1,1)} = −45/2744 ≠ 0 outside {(35,1,1)}). **What is needed of the profile:** {r : X_R(r) ∈ L} is divisor-closed if [corrected in audit: was "iff"; only this direction is used] L is down-closed under deleting a fragment and decreasing t0. For [14]'s domains H_O, H_0, H_1, H_f this is "caps decrease with the radial cell index" ([8] p. 24); checked from [14] (1.5): caps nonincreasing, ranges contiguous from 0, H_0 ⊆ H_1 ⊆ H_f pointwise, and randomised deletions (1500 draws per domain; non-members skipped; the draw makes fragments exceed the smaller caps and deletions cross shells, and a separate check asserts this) [I] [corrected in audit: the original 400-draw test used fragments ≤ 30000 < every cap, so it never tested the cap condition]; control N11: an increasing cap is not divisor-closed. Prime cap (3.27): ζ = ξ0/ρ* ([8] p. 24), so R^ζ = x^{ξ0} and (3.27) is the ambient cap of R_m itself [C]. Source predicates: divisor-closure was checked in `notes/oai186-finite-band.md` step 3. | [P] + [C] |
| 9 | Prop 3.5 local moments (used by (3.12)-(3.13)). | E_{p,i}U = −a^{-2}, E U² = a^{-1}+a^{-2}−a^{-3}, E U_jU_l = −a^{-2}−2a^{-3} (average over a ≢ −h_i): exact for 7 primes, k = 40 [F]; the sum of absolute errors is O_k(p^{-2}) [F]. Control N6: averaging over all residues gives first moment 0. The residue-class averaging (Prop 2.14, loss [3(k−1)²]^t), Prop 2.11 and the distribution input (3.11) were not checked. | moments [C]; rest [Cl] |
| 10 | Prop 3.10 kernel (used by Prop 3.11). | K_p(S,T) = (1 − |S∪T| + a_p|S∩T|)/a_p^{|S|+|T|} is exactly E_n[Π_{l∈S}U_l Π_{l∈T}U_l] over all residues mod p (6 (p,d) pairs incl. d = 39); Σ|D_p| = (1+d/a_p)(1+1/a_p); Σ|K_p − D_p| = O_k(p^{-2}) [G]. Normalisation (x/W)B_R^{-d}/B_x = P_x for d = k−1 [A]. Control N7. | [C]; CRT counting [Cl] |
| 11 | Prop 3.11 use of Lemma 3.8: C_i = B_{y_x,i} with y_x a fixed combination of sampled arrays and exact faces; "(3.23) gives ‖y_x‖² → ‖H_i‖²". | This is exactly (3.23) (step 5). Radii: ρ*S = 2742997/10^7 < 11/40 and ρ*T1 = 251/1000 < 11/40, and exact faces keep the outer radius (Lemma 3.3) [C]. Numbers: 4499/200000 ≤ z_j < 863/25000 < ξ0 < ξ*, s_j + 2r_c + 2z_j = 1 − 1/5000, c_ex − s_j = 2z_j, (3.33) from du dv/(uv) (25 digits), density increasing, L_21 > log(1+t) (150 digits), and **(3.35) reproduced exactly: 840334010068226419110401/2500000000000000000000000 = 0.336133604... < 17/50**. The exact bin constant is 0.335841158 and the integral (3.34) is 0.335765379 (both ≤ (3.35)). Controls N8 (L_20 is not an upper bound), N9 (left endpoints are not), N10 (no 1/10000 retreat gives s + 2r_c + 2z = 1). Prop 2.23's majorant (2.27) was not checked. | [C] for the numbers; Prop 2.23 [Cl] |

## 3. Answers to the three specific questions

(i) **Do bounded profiles with null discontinuity sets suffice?** Yes, relative to (3.22) for smooth profiles. On
each count-tuple piece the limit measure (3.15) has density ρ_D(t0/u0) ≤ 1 times Π 1/u_j ≤ u0^{-m}: there are no
unbounded or logarithmically singular weights, because fragments below u0 are absorbed into t0 and u0 > 0 is
fixed. The closure faces t0 = 0, u_j = u0, u_j = ζ are ν-null; the only arithmetic boundary atom (a = 1) has mass
1/B_R → 0. Bounded total support makes every test compactly supported, so the sandwich argument of step 2 needs no
tightness. The 1/u singularity of the full Poisson model ν_ζ at u = 0 never enters, provided the profiles factor
through (3.15) (TERSE 3). The "band atoms" (empty bands) of §4.2.4 are not discontinuities: an empty band is a
union of whole pieces/regions in (t0; u) coordinates, and a band sum is continuous except where some u_j crosses a
band endpoint, a null set. The only log weight in this part of the paper is μ₂'s density (3.33), which is
bounded on [2ξ*, a*]; the weights 1/z_j are bounded by 200000/4499.

(ii) **Is (3.23) right with constants?** Yes. The two normalisations (3.3) and (3.7) each carry one B_R^{-1} per
coordinate, the limit measure has mass e^γζ per coordinate, and no 1/log factor is missing. ρ* enters only
through 𝒞_x = P_x/ρ*, exactly [A]. The two erased coordinates of an exact-face square are independent copies in
the limit (step 4), matching [14]'s convention.

(iii) **Are supports and caps preserved by the coefficient roots?** Yes, provided the profile's support is
down-closed in configuration space (deleting a fragment, decreasing the seed total). Lemma 3.2 gives this for
λ(y), Lemma 3.3 for exact faces, and unions handle combinations. [14]'s cap domains satisfy the condition (caps
nonincreasing in the radial index, checked from (1.5)). The prime cap (3.27) equals the ambient cap R^ζ because
ζ = ξ0/ρ*.

## 4. Findings

No ERROR. No GAP in [8]'s argument at the level of Lemma 3.8. TERSE points (all routine to fill; filled above):

1. **TERSE (proof, line 1).** "(3.22) applies to bounded tests with null discontinuity sets" gives no argument. The
   step from C_c^∞ tests to bounded ν-a.e. continuous tests is the standard sandwich/Portmanteau argument (step 2).
   "Limiting measure zero" must be read as ν^d-null. The topology is not specified; the argument works on the
   disjoint union of the count-tuple pieces, the only reading consistent with Def 3.6 ("no compatibility between
   different count tuples").
2. **TERSE (exact-face square).** The (k+1)-coordinate harmonic limit for the product test F(X_î,X)F'(X_î,X'),
   and the fact that its discontinuity set is null (Fubini), are used but not stated (step 4).
3. **TERSE (u0).** §4 never fixes u0, and [14] works with the full Poisson ν_ζ. Sampling y[F]_r = F(X_R(r)) needs
   each profile to depend on fragments below u0 only through their sum. The trial domains depend on totals and on
   fragment caps of at least 35265h ≈ 0.375. The source predicates depend only on fragments above the activations,
   which are at least ξ_min > 0 (`notes/oai186-finite-band.md`). So any fixed 0 < u0 ≤ min(ξ_min, 35265h) works.
   [8] covers this only with "profiles are identified with their pullbacks" (p. 20).
4. **TERSE (last sentence).** "The coefficient roots retain every hereditary support and prime cap" is not proved
   in the lemma beyond "Lemmas 3.2–3.3 preserve the support bounds". The proof is step 8. It needs the
   profile-level down-closure, which [8] asserts for the cap domains on p. 24 and which holds by (1.5).
5. **TERSE / notation (not a misprint of substance).** The face sum is written A_{0i,y} in Lemma 3.3 (p. 15) and
   A^0_{F,i} = A_{0i,y[F]} in Def 3.6 / Prop 3.11 (pp. 18, 23). This is consistent, but the subscript 0 is easy to
   misread (pdftotext renders it "A0i,y").

MISPRINTs: none found in Lemma 3.8, (3.1), (3.3), (3.7), (3.15)-(3.16), (3.32)-(3.35) (all formulas checked on the
rendered pages; (3.35)'s fraction reproduced digit for digit).

Our formulation vs [8]: identical, except that I make explicit (a) the piecewise topology, (b) the requirement on
u0, and (c) the down-closure of profile supports. Lemma 3.8's statement does not need *smooth* profiles; this
confirms the remark in `notes/oai186-finite-band.md` step 10 that inward smoothing is harmless.

Negative controls: 12. Ten exercise real code paths: N1-N3, N6-N12 (N11 uses a hand-made mask). Two are
conceptual: N4 (drop 1/m!) and N5. N5 is the countable sampled-set indicator, which shows that the null-discontinuity
hypothesis cannot be dropped. It is degenerate by design: the test is discontinuous everywhere.

## 5. Classification

**Lemma 3.8: proved relative to stated inputs.** The inputs are (3.22) for smooth profiles (Prop 3.7, re-read,
with its limiting identities computed), Prop 3.4 ([12, Lem 5.1], not opened) and Prop 3.5 (its local moments
computed; residue averaging and (3.11) Claimed). Only standard measure theory is added (steps 2-4). No error, no
gap; five TERSE points.

How it is consumed:
- **Prop 3.5 / Thm 4.5.** Steps 5-7 supply exactly the main terms J_0, the mixed pairing and the self-pairings
  used in Thm 4.5 (`notes/oai186-finite-band.md` step 13).
- **Prop 3.11.** It uses (3.23) once, correctly (step 11). Its finite constant (3.35) is reproduced exactly and is
  < 17/50, with margin 0.0039.

**Next first unresolved implication (in Thm 4.5's proof order):** the remainder of Prop 3.5's proof (pp. 16-17).
This is the reduction of the mixed sums to the coefficient sum M(y,z) via the residue-class averaging of
Prop 2.14 (loss [3(k−1)²]^t), Prop 2.11 and Prop 2.12(ii), together with the claim that (3.11) holds for the
actual moduli W[D,E] of the realised arrays (the §2 distribution families). Next after that, for Prop 3.11:
Prop 2.23's majorant (2.27) (elementary and finite, a quick check) and the CRT counting of Prop 3.10.

## Audit (fresh-context, Session 68)

Auditor: fresh-context agent, 2026-11-30. [8] re-fetched with curl into the new empty directory
`/tmp/claude-0/audit-l38/`; SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` matches the
card. pdftotext -layout; PDF pp. 14-23 rendered with pdftoppm (printed page = PDF page) and Lemma 3.8, (3.1), Lemmas
3.2-3.3, Prop 3.4, Props 3.10-3.11, §4.1 and §4.2.4 read against the card. [14] local copy SHA-256
`79190b2ca18cb8aca0645a7bf97c1fb48e8984af4785cf18079d9b4f74c90031` matches; (1.4)-(1.5) and (1.13) read.
Script re-run with `python3.13 -I`: output identical to the stored `.out` apart from runtime (before the fixes).

**Verdict: the classification survives.** Lemma 3.8 is proved relative to (3.22) for smooth profiles, Prop 3.4
and Prop 3.5. There is no ERROR and no GAP in [8], and the five TERSE points stand.

What was attacked and held:
- Smooth to bounded. On each count-tuple piece ν has a Lebesgue density (ρ_D(t0/u0)/m! · Π 1/u_j ≤ u0^{-m}), so ν
  is absolutely continuous: no atoms, and the closure faces t0 = 0, u_j = u0, u_j = ζ are null. The only discrete
  boundary mass (a = 1, at t0 = 0) is 1/B_R → 0 and does not affect a Portmanteau sandwich anyway. The "atom at
  zero" of §4.2.4's band laws is an atom of the band-block coordinate, not of ν: in (t0; u) coordinates an empty band
  is an open region whose boundary {u_j = band endpoint} is null, as the card says. The marginal argument (step 3) and
  the (k+1)-coordinate exact-face argument (step 4, with D_G null by Fubini and the a–a′ overlap costing
  O(Σ_{p>w0} p^{-2})) are correct.
- Constants. (3.1) (rendered p. 14), (3.3), (3.7), (3.9) with calligraphic 𝒞_x (rendered p. 16) and (3.23) agree
  with the card: one B_R^{-1} per coordinate and 𝒞_x/P_x = 1/ρ*. (3.35) = 0.336133604... < 17/50 is reproduced. The
  right-endpoint and L_21 arguments are correct. Prop 3.11's z_j are the Selberg cutoffs of Lemma 3.9, not profile
  caps, so they put no condition on u0.
- Heredity. The [14] (1.5) caps 68225 ≥ 49152 ≥ 46580 (outer), 68225 ≥ 44781 ≥ 35265 (base) and 68225 ≥ 44976 ≥ 35419
  (enlarged) are nonincreasing in the cell-index sum j, with ranges contiguous from 0. Deleting a prime lowers some
  floor(t_i/h), hence j, and lowers the max fragment, so membership is kept. [8] p. 24 states the same. The
  companion's ζ = ξ0/ρ differs from [8]'s ζ = ξ0/ρ*; this is harmless by (3.24), since every cap ≤ 68225h < ξ0/ρ
  (checked in [I]).

Mutation tests (scratch copies, not committed): swapping two outer caps fails the monotonicity check. Inverting the
base caps fails monotonicity, H0⊆H1⊆Hf and (after the fix) the randomised deletion check. (3.7) with B_R^{-2}
fails the face identity, (3.8) and the exact-face square. K_ex = 0.336 fails (3.35) < K_ex. A non-hereditary support
fails Lemma 3.2. The checks are not vacuous.

Findings (0 ERROR, 0 GAP, 2 OVERSTATEMENT, 3 SLIP, 1 STYLE), all fixed in place:
1. **SLIP (card, step 8).** "If supp y is divisor-closed, so is supp λ(y)" is false because of cancellation. The
   correct statement, and the one in [8] Lemma 3.2, is supp λ(y) ⊆ S for any divisor-closed S ⊇ supp y. The same
   slip affects "supp y^(i) is the projection". No effect on the conclusion.
2. **SLIP (script [C]).** The (3.16) piece factorisation compared two floats with tolerance 1e-20, which demands
   bitwise equality. It passed by rounding luck and failed under an immaterial change of ρ* (discrepancy 2.8e-17).
   It is now compared in 30-digit mpmath.
3. **OVERSTATEMENT (card step 8 / script [I]).** The randomised deletion test drew fragments ≤ 30000, below 35265, the
   smallest cap, and kept only ~5% members, so it never tested the cap condition. It is redrawn (1734 members, 54 with
   fragments above the smallest cap, 36 shell-changing deletions), with an added non-vacuity check; now 50 checks.
4. **SLIP (card step 2).** The sandwich omitted the symmetrisation of g, h and the uniform local mass bound needed for
   sup-norm density. Both are routine and have been added.
5. **OVERSTATEMENT (card step 8).** "divisor-closed iff L down-closed": only "if" is shown or needed.
6. **STYLE (card §1).** The quote of (b) omitted its second clause ("smoothness is asserted only for ...").

Also not checked by the audit (these remain [Cl]): the Mertens/Dickman inputs to (3.22), [12, Lem 5.1], Prop 3.5's
residue averaging and (3.11), Prop 2.23's (2.27), and the CRT counting of Prop 3.10. The card labels these Claimed,
and the audit found no overstatement of their status.
