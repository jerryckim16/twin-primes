# Audit: 2026-11-29-lww-p45-46-prop45ii.md (fresh-context adversarial audit, 29 Nov 2026)

Scope:
- every step N1-N8 of the card;
- Part 1 (U2-U7);
- the claimed terse places T1-T4 and slips S1-S2 in LWW;
- the "Update (Session 64, 29 Nov)" block at the top of 2026-11-26-lww-p37-47-prop45.md;
- the script and its output.

Source:
- arXiv:2610.20242v2, fetched with curl into a new empty directory /tmp/claude-0/lwwpdf.NWUfEW. SHA-256
  `7ac341311b4a648c32c2b23b3029e1f4a3202258b55614a33ba7e8282423d000` (matches).
- Converted with pdftotext -layout. pp. 36-47 rendered at 110 dpi; pp. 37 and 46 were read from the images.
- The abs page was re-fetched: v1 is 14 Oct 2026 14:18:41 UTC, v2 is 19 Nov 2026 16:45:02 UTC, and there is no v3.

Read in source: pp. 6-7, 9-10, 13, 16-21, 27, 34-47 and 58 ((4.150), to see which restriction Section 4.8 uses).

Script: re-run with `/usr/bin/python3 -I code/parity/lww_p45_46_check.py` (37.2 s). The output is identical to the
committed .out apart from the runtime line: 9 POS, 7 NEG, 0 unexpected.

## Re-derived and found correct (no finding)
- **Statement and definitions.** These match the page images:
  - (4.94) has the |·| around ∫_{M_1}.
  - Φ carries |η(a/Y)η(b/Y)ψ_1(t′/Y)| and ρ^{(ω_ℓ(z_0)+ω_ℓ(z_1))/2 − K(J+1)}.
  - p′_i ∈ P_i \ {p_{i,1}, ..., p_{i,J+1}}.
  - The B_0 and B_1 displays, "#Q_∂ ≪ x^{c_δ/4}", "0 ⩽ W ⩽ 1" and "log S ≪_K (J+2+B)L^{0.2} ≪ L^{0.96}" (p. 46) are
    printed as the card quotes them.
  - Section 4.8 uses the restriction at (g̃z_0, p) (p. 58, before (4.150)). The card is right on this.
- **N1.** The membership conditions read off (4.90) are right, with bD = ∏∏_{j≤J+1}p_{i,j} and aD = ∏p′_i∏_{j≤J}p_{i,j}.
  g̃z_0 = (u, (u−v)/2) = T(u, v), so g̃z_0 ∈ Ω′ ⟺ (u, v) ∈ Ω ⟺ (s, t_0) is in the cube. [z_0]_p = ℓ_p(g′) ⟺ p | u
  follows from (4.83).
- **N2.** ψ_1(u) = 0 for |u| ≥ 8 (p. 17) gives |k| < 8DY < 16d_0Y. From s ∈ [1, 16] and sτ ∈ [1, 16] we get
  τ ∈ [1/16, 16], and with r < 1, |h| ≤ 16 + 2|k|. LWW's "coordinate estimate in (i)" is the j = 1 case of p. 39
  (u_1/u ∈ [1/16, 16] uses P_0, P_1 ∈ Ω), so T2 is a fair description.
- **N3.**
  - The H_{1,p} factorisation is right. The exact averages are 2(1−√ρ)/(p+1) and (1−ρ)/(p+1), and the threshold
    ρ ≥ 1/4 is right.
  - For p | D, the term dies iff p ∤ k.
  - The Bonferroni bound |∏(1−x_q) − Σ_{k<B}(−1)^k e_k| ≤ e_B holds for x_q ∈ [0, 1].
  - Under the product measure on ℓ, avg e_B = e_B(avg H) ≤ (Σ avg H)^B/B!.
- **N4.**
  - There is no (4.26)/(4.27) condition in B_0, so Q_∂ = S_□ with only j = 1.
  - The IVT counts follow p. 40, and τ ≥ 1/32 on the box is right.
  - The derivative bounds hold because |k| ≪ d_0Y = x^{o(1)}.
  - The error is #Q·x^{−c_δ} = x^{−5c_δ/8}, and vol(∪Q_∂) = x^{−c_δ/8+o(1)}.
- **N5.**
  - S = abDq_1⋯q_k is odd and squarefree: the P_i are disjoint ((2.12)), and the entries are distinct within each list.
  - log S ≤ (K(J+2)+B)·2L^{0.2}.
  - The number of terms is exp(O(L^{0.95})) = x^{o(1)}, since L = log x (p. 4, (2.1)). So it beats x^{−c_δ/8}.
  - The ℓ-side bound (2K)^B/B! ≤ exp(−L^{3/4}) holds for large L.
  - The P-side truncation via e_B with modulus q_1⋯q_B is the p. 44 template.
- **N6.**
  - The weight bound is exp(O(L^{0.01})) and the configuration count is exp(O(L^{0.21})). Both are beaten by
    exp(−cL^{3/4}).
  - The main-term interchange is sound: only finitely many z_1 have B_0 ≠ ∅, and the terms with B_0 = ∅ vanish on
    both sides.
- **N7.**
  - r_{g̃z_0} ≡ −2r: z_0 = (1, 0), w_0 = (m, 1), τ(w_0) = m − 2r.
  - (4.26) and (4.27) at (g̃z_0, p) depend only on (r, p) (p. 21). F_I(r) is a weighted sum of indicators, so its
    breakpoints lie in R_0.
  - ‖2ar‖ = ϑ has exactly 4|a| roots in [0, 1) for 0 < ϑ < 1/2.
  - The □ ⊆ B_1 contradiction transfers.
- **N8.**
  - The equation is linear in r after clearing τ(z_1). It is never identically satisfied, since that would force
    w_1 ∥ z_1, contradicting det(z_1, w_1) = 1.
  - ∂_r = −2a/τ² ≠ 0.
  - Validity depends on r alone, so the box argument transfers.
  - "Almost identical" is fair.
- **U3-U7.** All confirmed in source, at the pages given, apart from finding 3 below:
  - V_i: p. 7.
  - η: p. 16, and 0 ≤ η ≤ 1 on p. 17, inside the proof of Lemma 4.1.
  - ψ_1 and (4.13): p. 17.
  - J, (4.17) and Ω (4.18): p. 18.
  - R = ⌈L^{1/2}/2⌉: p. 27, right after (4.53).
  - B: pp. 43 and 46.
  - c_δ: p. 35, and the reuse of the name in (2.9) on p. 6.
  - The symmetry M_1 = −M_1 via j/k ↦ (k−j)/k is right.
  - c_δ = δ/200 is indeed the Lemma A.1 card's choice.
- **S1 (LWW, p. 46).** This is a genuine harmless slip: (4.107) and p. 42 give x^{c_δ/4+o(1)}, but p. 46 prints
  x^{c_δ/4}.
- **Classification.** "Conditional" with the inputs listed is the right label for (4.96) itself, subject to finding 1.
  The card makes no claim about twins or parity.

## Findings
1. **Overstatement.** Location: "First unresolved implication": "The Section 4 chain from (4.1) to (4.157) now rests
   on (A.2) (Weil/Estermann), Mertens, and the cards' argument-only box steps." This is the same overstatement as
   finding 1 of 2026-11-29-lww-divisor-bound-audit.md. It is false as a complete list.
   - 2026-11-25-lww-p54-identity.md is "proved under reading R1".
   - 2026-11-25-lww-p55-58-emem.md is "proved here under R1".
   - 2026-11-26-lww-p48-53-norms.md has U1 = R1.
   - The Lemma A.1 card is "relative to standard inputs", which are (A.2) **and** textbook facts: τ(m) ≪ m^ε, a
     smooth φ with decaying φ̂, and Σμ(ℓ)/ℓ² = 1/ζ(2).

   The header bullet "(4.88) ... discharged ... relative to the Weil/Estermann bound (A.2)" also drops these textbook
   facts.

   Fix: "the Section 4 chain is conditional on (A.2), Mertens, the textbook inputs of the Lemma A.1 card, **reading
   R1** (p54/p55-58/p48-53 cards), and the argument-only box steps". Alternatively, give a list compiled from those
   cards. In the header, add "and the textbook facts listed there".
2. **Overstatement (script evidence).** Location: N7 "(C), 12,000 exact evaluations. NEG +2r fails", and N3/(A)
   "Identities 82,944/82,944".
   - Both checks are tautological. The script sets tau_w = mm − 2r and tests frac(tau_w) == frac(−2r), which holds
     for any r.
   - In (A1), Hl[p] = 1 − s^{m_p} and w = Σ_p m_p by construction, so ∏(1 − Hl) = s^w is identically true.
   - The matching NEGs ("+2r", "exponent m instead of m/2") only compare against a different formula. They cannot
     detect a mistake in the card's derivation.
   - The genuine evidence for r_{g̃z_0} ≡ −2r is the integer-P block of (C): r_{TP} is computed from (4.25) with an
     independently solved complement, 3,000 cases.
   - For F_1, the genuine evidence is the (A3) factorisation against the independently computed F_1 = s^w·1[...],
     together with the average closed form.

   Fix: relabel the 12,000 and 82,944 counts as "consistency (tautological)" and cite the integer-P block and (A3) as
   the evidence. If wanted, replace the (C) r-test by applying g̃ to z_0 and to a w_0 obtained by solving
   det(z_0, w_0) = 1 with a random m, then reading the r-value off the first coordinates, as on p. 37.
3. **Slip (citation).** Location: "What was read" ("p. 13 (R = ⌈log L⌉ there, Section 2-3)"), U5 ("Section 2's
   R = ⌈log L⌉, p. 13"), and the Update block of 2026-11-26-lww-p37-47-prop45.md ("on p. 13"). R = ⌈log L⌉ is set on
   p. 9 and used on p. 10 (Section 2). p. 13 is in Section 3 and does not define R. Fix: "p. 9 (used p. 10)" in all
   three places.
4. **Slip (claimed slip in LWW is not a slip).** Location: S2, and the header tally "two harmless slips (S1, S2)".
   - LWW's "log S ≪_K (J + 2 + B)L^{0.2}" is literally correct, since K(J+2) + k ≤ K(J+2+B).
   - LWW also state correctly that abD "has K(J + 2) prime factors".
   - N5 itself calls it "the same bound".

   Fix: delete S2, or move it to a remark. Make the header "one harmless slip (S1)".
5. **Slip (count).** Location: N3, "(A): ... 72 (z_1, p, p′) cases". The script runs 2 values of ρ × 6 (p, p′)
   configurations × 3 z_1 = 36 cases, and 36 × 2,304 = 82,944, the reported identity count. Fix: "36 (ρ, z_1, p, p′)
   cases (18 per ρ)".
6. **Slip (wording).** Location: U2, "Φ's W(t′ − b + a) matches K_{1,ℓ}'s 1_{t′=b−a} and ∫e(θ(t′ − b + a))". With the
   |·| of (4.94), which the card itself uses in N6, the second W is |∫...|, the modulus of K_{1,ℓ}'s term and not that
   term. Likewise Φ has |ηηψ_1|. So Φ is a majorant, not a match, and this is what the use in Section 4.8 requires
   ((4.150) is an upper bound). Fix: "matches up to absolute values: each of Φ_W's summands is |the corresponding part
   of K_{1,ℓ}|".
7. **Slip (inconsistent input).** Location: Inputs I2 ("Only log 2/2 ≤ V_i ≤ 1 ... is used") against U3 and N6 (which
   use V_i ≥ 1/2, giving 2^{K(J+2)}). Both follow from Mertens, but they are different statements. Fix: state one
   bound and use it throughout, e.g. "1/2 ≤ V_i ≤ 1 for x ≥ x_0".
8. **Gap (minor, unlisted input).** Location: N4 and N6 use "log(d_0Y) ≤ 2K(J+1)L^{0.2} (p. 40)". LWW only assert this
   ("one may deduce"), and it is not in the card's Inputs list. The header says (ii) rests "only on the same two
   inputs". The bound is derivable, but the card should derive it or list it:
   - d_0 ≤ D ≤ exp(2KJL^{0.2}) from (2.12) and (4.17);
   - η(a/Y) ≠ 0 forces Y ≤ a = ∏p′_i ≤ exp(2KL^{0.2}). Terms with η(a/Y) = 0 vanish.

   (The p55-58 card lists the same p. 40 bound as an input.) Fix: add the two-line derivation in N4.
9. **Style.** Location: N1, "(by (4.68))". The box [d_0YM, 16d_0YM] × [N, 2N] is Ω of (4.18) (p. 18). (4.68) only
   gives Ω′ = TΩ. Fix: cite "(4.18) and (4.68)", and add (4.18) to the definitions list.
10. **Style.** Location: header, "(ii) no longer rests on the (i) card's N4-N6". N4 still calls the τ ≥ 1/32 step "the
    (i) card's S1 fill-in" and says "exactly as on p. 42". The content is restated in enough detail to stand alone,
    so this is acceptable. Fix: say "re-stated here (following the (i) card's N5 template)" rather than "no longer
    rests on".
11. **Style (script coverage).** Location: (E) and Limits.
    - The "count × weight × tail" check uses only the ℓ-side tail (2K)^B/B!, not the P-side x^{−c_δ/16}. The P-side
      term is the binding one, and it is checked separately and only for L ≥ 10^{100}.
    - (D)'s z_1 variant scans n only in |n| ≤ X + 60.

    Fix: state both in Limits.
12. **Style.** Location: N3, "Call F_{1,0}(ℓ) the first two factors". F_{1,0} includes the constant C. N5 then writes
    F_{1,<B} = C Σ..., which a reader may take as C appearing twice. Fix: write "F_{1,0} := C·∏_{p|abD}1[ℓ_p = λ_p]"
    explicitly.

## Tally and verdict
0 errors, 1 gap, 2 overstatements, 5 slips, 4 style.

The mathematics of N1-N8 checks out against pp. 36-46. Every "as in (i)" step transfers:
- the B_0 and B_1 box counts;
- the grouping;
- both truncations;
- the summation over (z_1, p, p′).

The errors beat the configuration count, x^{−c_δ/16} and exp(−cL^{3/4}) against exp(O(L^{0.21})) terms with weights
exp(O(L^{0.01})).

I found no error in LWW. Of the card's two LWW slips, S1 is genuine and S2 is not a slip (finding 4). U3-U7 are
confirmed in source, but the page for Section 2's R is wrong (finding 3).

**Verdict: "conditional" is justified for (4.96)** (unrestricted and both restricted forms), relative to (4.88) and
Mertens. Two changes are needed: the input list should include the p. 40 size bound (finding 8), and the claim about
the whole Section 4 chain must be weakened (finding 1). Findings 2-7 are wording and bookkeeping fixes.
