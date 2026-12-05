# Audit: route card O (class groups of Q(sqrt(n^2-1)) and twins), fresh context, 2026-12-05

Target: [route card](2026-12-05-class-groups-richaud-degert.md), `code/parity/class_group_twins_check.py` / `.out`. Time box
about 45 min. The twin prime conjecture is OPEN. This audit does not change the classification **located (no-go met)**.
It corrects one false sentence in the classification paragraph and changes the scope of the "parity-sensitive average"
claim. I re-fetched all seven opened sources into /tmp/claude-auditO/ (curl, `pdftotext -layout`; not committed). All
seven sha256 prefixes match the card. I checked each cited page, re-ran the script with `/usr/bin/python3 -I` (17 PASS /
0 FAIL, 4.8 s; output identical to the committed `.out` apart from the timing lines) and ran independent checks
(sympy, scratchpad only). I did not edit the card or the script. Every fix below is a proposal.

Findings: **3 errors, 4 gaps, 3 overstatements, 4 slips, 3 style** (17).

## Errors
- **E1 (classification paragraph, lines 20–21; also §2.3).** "Kopp–Lagarias prove … that only finitely many n have a
  2-torsion class group." This is false if it is read as a statement about Cl(K_n). [KL] Thm 1.5 (p. 4) is about the
  *orders* O_Δ, Δ = 4(n²−1), i.e. Z[√(n²−1)]. A field recurs for infinitely many n (Pell). For example, K_n = Q(√3), which
  has h = 1, for n = 2, 26, 362, 5042, 70226, … (checked: n² − 1 = 3f²). Cl(O_K) is a quotient of Cl(O_Δ), so finiteness
  for orders does not transfer to fields. **Fix:** "only finitely many orders Z[√(n²−1)] have 2-torsion class group;
  for squarefree n² − 1 (in particular for twins) this is O_{K_n}". The §2.3 deduction for twins is correct as written.
- **E2 (§2.5 and the classification paragraph, "That is Σ 2^{ω(d₀)−1}").** The [KL] p. 23 statistic is
  (1/X)Σ_{n≤X}|Cl(O_{Δ±_n})[m]| over unit-generated *orders*, over all of their n (both parities, both ± families). By
  [KL] Prop. 5.1 (p. 20), for our even n (Δ = 4(n²−1) ≡ 12 mod 16) the 2-part of the order's class group is governed
  by ω(n²−1), not by ω(d₀). So the quoted statistic is Σ 2^{ω(n²−1)−1}-type, not Σ 2^{ω(d₀)−1}. **Fix:** say "for the
  orders, Σ 2^{ω(n²−1)−1}; for the fields K_n, Σ 2^{ω(d₀)−1}; both are divisor-type". This does not change the
  conclusion.
- **E3 (§2.4, last sentence).** "For odd ℓ ∤ d₀, χ(ℓ) = ((n²−1)/ℓ)" is false when ℓ divides the square part f. Then
  ((n²−1)/ℓ) = 0, while χ(ℓ) = (d₀/ℓ) = ±1. **Fix:** "for odd ℓ ∤ n² − 1". Part C is not affected, because it
  restricts to squarefree n² − 1.

## Gaps
- **G1 (classification paragraph, lines 26–27; §2.5 "no source treats it"; Summary).** The card leaves out that
  (−1)^{ω(d₀(n))} = λ(n²−1) = λ(n−1)λ(n+1) holds exactly (λ(f²d₀) = λ(d₀) = μ(d₀); checked for all even n ≤ 10⁵).
  So Σ_{n even}(−1)^{rank₂ Cl(K_n)} = −Σ_k λ(2k−1)λ(2k+1). This is the two-point Chowla sum with a₁ = a₂ = 2,
  b₁ = −1, b₂ = 1. Its *logarithmically averaged* version is a theorem: Tao, arXiv:1509.05422, Thm 1.2 (p. 2), as
  quoted in the repo's notes/sources-chowla-quantitative.md, gives Σ λ(2k−1)λ(2k+1)/k = o(log x). **Fix:** state the
  identity, cite Tao16 (Literature, secondhand via sources-chowla-quantitative.md), and say that the Cesàro version is
  the open two-point Chowla conjecture.
- **G2 (§1.5, "Computed B3").** The claim that the narrow 4-rank depends only on p mod 8 has a one-line proof, which
  the card does not give. With q = p + 2 and Δ = p*·q*·(−4), every Rédei-matrix entry is one of (q*/p) = (±2/p),
  (p*/q) = (∓2/q), (−4/p), (−4/q) and the 2-row symbols of p*, q*. All of these are functions of p mod 8. Independent
  check: the symbol tuple is single-valued on each class p mod 8 for twins p < 2·10⁵. **Fix:** add the argument and
  label it Proved here. B3 then becomes a check of that argument.
- **G3 (§1.2, genus-character step).** The step "the genus character attached to ℓ* takes the value (m/ℓ) = (−1/ℓ)"
  needs two things the card does not state: α must be chosen with ℓ ∤ N(α) (e.g. α = k + √d₀ with ℓ ∤ k), and
  −m = x² − d₀y² ≡ x² ≢ 0 (mod ℓ) gives (−m/ℓ) = 1. **Fix:** add these two clauses.
- **G4 (script: controls and B2).** (a) The control "A5 narrow rank_2 Cl+ = ω(d₀) − 1" is implied by A5 passing
  (narrow2 = ω(d₀) ≠ ω(d₀) − 1), so it is tautological, and so is the card's §1.1 sentence about it. Demote it to
  an [Info] line, or replace it with a control that can fail independently (e.g. narrow rank = ω(n² − 1), which
  differs from A5 on non-squarefree n). (b) B2 is labelled "narrow 2-rank 2 and wide 2-rank 1" but only tests
  h⁺ ≡ 0 (mod 4) and 2 | h. That would also pass for cyclic Z/4, and the actual rank statement is already covered by A5.
  **Fix:** test the ranks directly (log2 #Cl⁺[2] = 2 and wide 2-rank = 1, from the A-loop data), or relabel B2 as a
  divisibility check. The other controls are meaningful: A5-ω(n²−1) fails on 56 non-squarefree n, B3-ω = 3 is
  independent data, and C3 shows the KS test has power. Independence from genus theory holds for A1–A4/A6 (ρ-cycles,
  duplication, class number formula). B3 for p < 10⁶ uses the Rédei formula, as the card says.

## Overstatements
- **O1 (lines 26–27 "is exactly the open problem"; Summary lines 154–156).** By G1, the parity-sensitive average is
  two-point Chowla for λ(n−1)λ(n+1). That is neither the twin prime problem nor sufficient for it, and its
  log-averaged form is known. The Summary also lists "any o(x) bound for Σ(−1)^{rank₂}" as part of the first unresolved
  implication. That item is not on the route to twins. **Fix:** keep only the lower bound
  #{n ≤ x : n even, μ²(n²−1) = 1, rank₂ Cl(K_n) = 1} → ∞ (≫ x/(log x)²) as the first unresolved implication. By §1 it
  *is* the twin prime conjecture, so the route is circular. Move Chowla to a remark ("Cesàro: open two-point Chowla;
  log-averaged: Tao 2016; neither gives twins").
- **O2 (§2.1, "So the higher-rank theorems condition on the prime factorisation of d. They take ω as input and do not
  output it").** This is the author's interpretation, but it sits under the Literature heading. [Sm] Thm 1.4 and FK are
  unconditional averages over all squarefree d. The supporting quotes ([KP] p. 2 on Gerth, [Sm] p. 7 on Legendre
  matrices) do not say "condition on ω". **Fix:** label the sentence Heuristic and keep (ii) "averages over all d,
  not along the family" as the sourced point.
- **O3 (labels for [KL]; Summary "(Literature)").** [KL] arXiv:2512.11311v3 (21 Apr 2026) and [Be] arXiv:2412.06351v2
  are preprints. The card defines a label "Claimed (preprint)" and never uses it. The Table 3 completeness for
  Δ < 10¹⁰ comes from the authors' SageMath computation (p. 21). **Fix:** label Table 3 and Thm 1.5 "Claimed
  (preprint)". This audit read the proof of Thm 1.5 (p. 21: Prop. 5.1 + (5.1) + Thm 3.3(1)), which is short. The card
  may say "proof read" for it, but not for the table.

## Slips
- **S1 (Summary line 152 "only p = 3, 5, 11 give h = 2 below 10¹⁰").** The bound 10¹⁰ is on Δ = 4p(p+2), so it covers
  p < 5·10⁴, not p < 10¹⁰. **Fix:** "for Δ = 4p(p+2) < 10¹⁰, i.e. p < 50,000".
- **S2 (§1.2, "[KL] Prop. 4.3(3)(c) … is consistent with this").** Clause (c) (Δ = pq odd) never occurs for even n,
  where Δ = 4d₀. The relevant clause is (3)(b), Δ = 4p with p ≡ 3 (mod 4): ω(d₀) = 1, wide rank 0, h odd. **Fix:** cite
  (3)(b) for the even-n identity and keep (c) only for the general rule A4.
- **S3 (Sources, Fouvry–Klüners).** The DOI exists: 10.1007/s00222-006-0021-2, Invent. Math. 167 (2007) 455–513
  (Crossref). The guessed URL …/s00222-007-0043-2 was wrong. **Fix:** give the DOI. The paper is still not opened, so
  its use stays secondhand.
- **S4 (§1, "n ≥ 4 even").** The identity also holds at n = 2 (d₀ = 3, Δ = 12, narrow rank 1 = ω(d₀), wide rank 0).
  The restriction is harmless but unnecessary. The twin equivalence is unaffected (n = 2 has wide rank 0). **Fix:**
  "n ≥ 2 even", or note n = 2.

## Style
- **T1 (title).** "(route card O)" appears twice.
- **T2 (§1.5 "This sharpens the Session 64 entry").** B3 largely repeats Session 64 item (2) (Rédei symbols
  single-valued mod 8 for twins), now with the full matrix. **Fix:** say "repeats Session 64 (2) with the full Rédei
  matrix". The genuinely new correction (narrow rank ω(d₀), wide rank ω(d₀) − 1, d₀ not D) is correctly flagged.
- **T3 (§2.5 "Heuristic: Selberg–Delange type").** Σ_n 2^{ω(n²−1)} = Σ_d μ²(d)·#{n : d | n²−1} is an elementary
  divisor-sum computation, so "Heuristic" undersells it. **Fix:** "standard (not written out here)".

## Confirmed
- **Mathematics.** For even n, n² − 1 ≡ 3 or 7 (mod 8), f is odd, d₀ ≡ n² − 1 (mod 8), Δ = 4d₀, narrow rank ω(d₀)
  (Gauss, [KP] p. 1; [KL] Prop. 5.1/μ(Δ) = r + 1 for Δ ≡ 12 mod 16). Also N(ε) = +1 and wide rank ω(d₀) − 1.
  Twin equivalence: n − 1, n + 1 are odd and coprime and both > 1 for n ≥ 4, so a squarefree n² − 1 with
  ω = 2 forces both to be prime. n = 2 (p = 1) is excluded automatically (wide rank 0). Without μ², rank 1 also occurs
  for n² − 1 = pqm² (§1.4, correct). The sign identity Σ(−1)^{rank₂} = −Σ(−1)^{ω(d₀)} holds. The narrow 4-rank is
  1 for p ≡ 1, 7 (mod 8) and 0 for p ≡ 3, 5 (mod 8). The odd-n formula n² − 1 = 8·m(m+1)/2 holds, with d₀ ≡ 1, 2, 3
  (mod 4) all occurring (n = 9, 3, 7). The Degert unit is n + √(n² − 1), N = +1.
- **Sources.** [KL] pp. 1–4 (Thm 1.2 p. 2, Thm 1.3 p. 3, Thm 1.5 p. 4), p. 10 (Thms 3.2, 3.3), p. 13 (Thm 4.1,
  Prop. 4.3), p. 14 (Thm 4.5(1),(2) with their n = 2m; the card's renaming m = 2n is consistent), p. 15 (Thm 4.6), p. 20
  (Prop. 5.1), p. 22 (Table 3: the Cl = Z/2, Cl⁺ = (Z/2)², f = 1 row contains 60, 140, 572 and no other even Δ = 4p(p+2)),
  p. 23 (quote verbatim). [KP] p. 1 (Gauss formula), p. 2 (Gerth quote), p. 3 (Rédei/FK quote). [Sm] p. 4 (Thm 1.4, FK
  "modifying the strategy used by Heath-Brown"), pp. 4–5, p. 7 ("difficult to use for more specialized sets of
  integers", verbatim). [BL] p. 1 ("the method developed by Biró"), p. 2 (Biró–Granville). [Mi] p. 2 (Thm 1.3 as
  quoted). [CHM] p. 3 (exclusion of n² − 1 ≡ 3 mod 4), p. 5 (Degert formula (3.1)). [Be] (1.1) p. 1.
- **Script.** Re-run gives 17 PASS / 0 FAIL, deterministic, identical output. The Part C numbers in §3 match the
  output. The duplication step is correct: gcd(A, Δ) = 1 forces gcd(A, B) = 1, and the assert checks B₂² ≡ Δ
  (mod 4A²). The wide 2-rank computation via {x : x² ∈ {1, c}}/⟨c⟩ is correct.
- **Repetition.** No earlier card in notes/parity-attempts treats class groups. Session 64 is acknowledged (see T2).

The classification **located (no-go met)** stands once E1 and O1 are fixed. Nothing here bears on the twin prime
conjecture, which remains open.
