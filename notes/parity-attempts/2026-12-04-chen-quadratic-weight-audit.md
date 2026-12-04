# Audit of route card M (2026-12-04-chen-quadratic-weight.md) and code/parity/chen_weight_check.py

Fresh-context adversarial audit, 2026-12-04. Sources re-fetched with curl into an empty /tmp directory, then
`pdftotext -layout`: arXiv:2612.04863v1 [WZS], 2612.04463v1 [GLLSY], 0705.1652v1 [Wu04], 0709.3764v1 [Wu08],
2405.05727v4 [Li], 2309.08522v1 [Lich]. Pages are PDF pages. Script re-run (`/usr/bin/python3 -I`): 37 PASS, 0 FAIL,
9.4 s. Output identical to the committed .out except the runtime line. Twin prime conjecture: OPEN, untouched.

**2 errors, 4 gaps, 2 overstatements, 8 slips, 2 style.** Classification stands (see end).

## Errors
1. Q1, last [GLLSY] bullet: "[GLLSY] gives no new D_{1,2} constant" is false. [GLLSY] Prop. 2.2 (p. 8): "D1,2(N) >
   2.05987786939020877659 HN", with the same H_N (p. 2: C_N = C₂∏(ℓ−1)/(ℓ−2), C₂ = ∏(1−1/(ℓ−1)²)). Claimed, and above
   [WZS] 1.98819 and [Li] 1.9728. Effect: [WZS] is not the largest claimed Goldbach Chen constant. Heuristic verbatim
   twin transfer gives 1.030 Π(x) < 1.104 Π(x), so the no-go holds. Fix: correct Q1/Q2/header; add the 1.030 line.
2. Q3.3, header, "first unresolved implication", script part E: "For a = −2, drop the θ-entry: v_tw =
   min((1+t)/2, (32−34t)/39)" and "w: the 153/256 entry disappears". [Lich] (6.2) p. 24 is ϑ_α(t) = min((1+t)/2,
   (1−(3/2−2θ)t)/(1+θ), 1−(αθ+3t)/2), and w (p. 24, (6.9) p. 27) has the entry (5−αθ−3t₃)/8. Twins are α = 0, so only
   the θ-part goes. The entries become 1 − 3t/2 (smaller than (32−34t)/39 for t > 2/7) and (5−3z)/8 (smaller than
   (66−34z)/107 for z > 1/7; z = β = 0.155 occurs in (5.5)). (7.11) p. 31 is a simplification valid for t ≤ 2/7. The
   inequality v_tw ≥ v_Gb, the endpoint 2/7 and μ₀ = 25/107 all survive (checked exactly). The stated twin caps for the
   re-tune are too large. Fix: v_tw = min((1+t)/2, (32−34t)/39, 1 − 3t/2), with 153/256 − 3z/8 replaced by (5−3z)/8.

## Gaps
3. First unresolved implication / Conclusion: the target 1.2759 Π ([Li] Thm 1.3) is reached with Pascadi's θ-free
   twin levels ([Li] p. 3–5, Lemmas 2.3–2.4: θ₀ = 0, max level 2497/4000; secondhand for Pascadi), not with Lichtman's
   θ = 7/32 caps. A fair re-tune should use ϑ₀ with θ = 0, i.e. min((1+t)/2, 1 − 3t/2), μ₀ = 1/4 (d₀ → 1/4, not 25/107),
   square endpoint 2/7. Fix: say so (done).
4. Q4 parity model: "the method's conclusion is L − 2KJ_even = 5.118 > 0" and "1−λ world: L − 2KJ_odd = −1.14, the
   method proves nothing there" use the wrong quantity. The method's output is always L − KJ. Parity needs every
   input to be true in the model world. For the switched bound the model truth of (1/7)Σ_p E(N−p)/H_N is 4J_world
   (density doubled): 0.024 (1+λ) and 1.87 (1−λ), both ≤ KJ = 3.21. Fix: rewrite with this check (done). The script
   should assert 4·J_world ≤ K·J in place of "L − 2K J_even > 0".
5. Script D: the key parity claim (|L_even − L_odd| within MC error) is printed, not asserted. The "MC se ~3e-4" is a
   hard-coded string. The se of L_even − L_odd is about 4·sqrt(Σ se_k²) ≈ 6e-4. The three "printed L ≤ L_world" checks
   follow from one another once balance holds. Fix (script, not applied): compute se_Δ and assert |Δ| < 3·se_Δ.
6. Script E: v_tw omits 1 − 3t/2 (error 2), and the only control (reverse inequality fails) cannot detect a wrong
   v_tw. The "(32−34t)/39 = twin cap" check is an algebraic identity. Fix (script, not applied): build v_tw from [Lich]
   (6.2) with α = 0 and add a control that the card's two-entry v_tw differs from it at t = 2/5 (0.472 vs 0.400).

## Overstatements
7. Header/Conclusion: "The only Goldbach-specific input is the level cap", "the only place the two problems differ".
   §3.3–3.11 (distribution transfer) and the product-boundary and switching transfer (§3 end, §4, §6) were not audited.
   Fix: "the only N-dependent input found in the parts read" (done).
8. Q4: "the main terms of every S_j input are parity-blind". Only the aggregate signed sum was tested. Fix: "the
   aggregate" (done). (Per-k counts do balance: Σ(−1)^k tuple mass ≈ −2e-4, consistent with this.)

## Slips
9. Q1: the Lean quote "relative to well-established mathematical results" is in the abstract (p. 1). p. 24 says
   "building upon well-established classical results". Fixed.
10. Q3.3: the Lemma 3.2 quote is from its proof and reads "the only aR-dependent entry of the minimum is ...". Fixed.
11. Q2: "Li uses Lichtman's and Pascadi's levels" for Goldbach 1.9728. Goldbach uses Lichtman θ₁ = 7/32 (Lemmas 2.1–2.2).
    Pascadi's levels are for twins (Lemmas 2.3–2.4). Fixed.
12. Q1: "Neither preprint mentions twin primes except [GLLSY] §5". [GLLSY] p. 2 names C₂ the twin-prime constant, and
    p. 3 mentions shift 2 / Wei. Fixed.
13. Q1: the [GLLSY] cap is min{(1+t)/2, 57/64 − 3t/2} only for t < 57/224 and 1/2 beyond (p. 4). Fixed.
14. Computation A: "b₀ within 1e-9 of the printed bracket". Its true distance above 0.745927705 is 8.9e-10. The
    script asserts only < 1e-8 from the midpoint. Fixed text; tighten the script to the card's claim.
15. Q3.3/header: "v_tw ≥ v_Gb holds pointwise (Computed)" comes from a 1/2000 grid that misses the breakpoints. It is
    true termwise (dropping or enlarging an entry of a min), so it is Proved here. Fixed.
16. Sources: the [WZS] arXiv stamp is "3 Dec 2026" (paper dated 2 Dec). "Listed 4 Dec" was not verified. Fixed.

## Style
17. Q2: "twins have had levels beyond 1/2 since Fouvry–Grupp" has no source. Marked secondhand: [Li] p. 2 (Fouvry–Grupp
    0.71); [Lich] p. 2–3 has such levels for twin upper bounds from Fouvry–Iwaniec 1983.
18. Q3.4 and script: "Computed comparison" of three hard-coded constants is plain arithmetic. Relabelled.

## Verified correct (spot list)
[WZS] p. 1–5, 16–23: (1+a) definition, Thm 1.1, (2.1), (3.1), "a = N" p. 4, (3.6)–(3.7), (5.1)–(5.4), Lemma 5.1,
Prop. 4.1 K, (4.4), (4.7), D(10) ≤ 6.07699e-9, Table 1, (6.2)–(6.4), §7 Q_F table, (8.1)–(8.4), bracket, and the
"F decreases to 1" slip p. 3. [Wu04] p. 1–4: Θ = H_N, (1.5) 0.67, Thm 2 0.836, Thm 4 1.104 Π with C = 2∏, and
Halberstam–Richert p. 239 on p. 2. [Wu08] p. 2: 0.899. [Li] p. 1–2: (3), 1.9728, (7) C₂ = 2∏, 1.2759, Cai 1.123/1.13.
[Lich] p. 2 quote, Thm 1.1/1.2 3.2290/3.3907, Thm 1.7 levels 66/107, 153/256, (7.11) μ₀ = 25/107, μ₁ = 25/128.
[GLLSY] p. 2–3, 40–41: Li–Liu exponents, Thm 3.12/4.1, ref. [18], Wei 0.67440, Zhu 1.67293. Normalisations: H_N ↔
C₂x/(log x)² and Π = 2C₂x/(log x)², so 1.98819 H → 0.994 Π, and 1.2759 Π = 2.5518 H. MC J (6.2) formula and
simplex/ordering factor: correct. Lemma 5.1 exhaustive check and the (5.4) identity with controls: meaningful.

## Classification
Neither error changes it. Verbatim transfer stays below Wu's 1.104 Π even from [GLLSY]'s larger constant, and the
corrected twin caps still dominate the Goldbach caps. **Located (no-go met for verbatim transfer; retuned transfer
Open)** stands. The re-tune specification is corrected (error 2, gap 3).
