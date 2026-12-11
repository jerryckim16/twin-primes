# Computation audit (S99): θ = 0 2D terms, R(µ), R5, R7, R8 and the full interval assembly of Pascadi's constant

Fresh-context helper, 11 Dec 2026 (Session 99, research run); adversarial brief; no repository files modified by it.
Summary of its report (main session's record; the repairs were applied by the main session afterwards).

**Verdict: holds.** C ∈ [3.20266453, 3.20267646]; C < 3.203 and C > 3.20254 certified, given the S94-S98 audited components.

Checked:
1. certify_2D_pascadi.py vs certify_2D_2023.py: four changes only (docstring, TH = 0, LINES merged to [(1+t)/2, 1−3t/2],
   range(3) → range(len(LINES)), float references). Merging is exact at θ = 0 (and keeping both would divide by zero in
   kinks_in). No hard-coded 3 left; H47 byte-identical; reduction hypotheses hold at θ = 0 (G6: s_max 2.20 ≤ 3,
   s_min 1.74 > 0; c' < 0 on both lines). J5, J8 unchanged from 2023 because (1+t)/2 is the min line on [µ, τ₂].
   Re-run reproduces runs/s99/certify_2D_pascadi.out; H2Wu pieces match the auditor's own computation.
2. assemble_full_pascadi.py: formulas, the constant 5e^γ, I/Δ parsing and widening line-for-line as the audited
   2023 assembler; regexes parse the right numbers (arb radii rounded up); all S99 R runs used 2000 / 1e-4; the five
   R(µ) strips cover the region exactly once; allowances as S98 repair 4 (generous for G0, G5, G7, G8, G(µ)); θ-free
   I's (S97 audit; certify_I_2023.py has no TH); rounding readings correct. Re-run byte-identical.
3. Own code, no project imports: mpmath double quadrature gives G6, J5, J8, H2Wu agreeing with the enclosures to
   < 1e-19. Own DDE solution for f, own θ = 0 level function, nested scipy quad: R7 = 0.1283736425 (enclosure
   0.1283736946 ± 5.9e-8; difference 5e-8), R8 = 0.3914935719 (enclosure 0.3914935549 ± 1.2e-7). R7 unchanged under
   Lichtman's w(t,v,u) reading. Recomputed C from midpoints: 3.2026705; float band [3.2026650, 3.2026759] inside.

Issues (none change a number) and what was done:
- (low) `assert`s in the assembler (disabled by python -O). REPAIRED: replaced by chk() that raises.
- (low) fixed 1e-38 midpoint allowance unchecked. REPAIRED: the printed midpoint ± is parsed and checked ≤ 1e-38.
- (info) G8's nearest-rounding exclusion is marginal (6.5e-8, below the 1e-7 allowance). RECORDED: called marginal in
  the notes; G8 fits upward rounding; the independent discrepancies are G1 and G0 only.
- (info) "upward" means toward +∞ (irrelevant for G2-G4, gap 1.6e-4). RECORDED in the code comment.
- (cosmetic) stale "three lines" comments in certify_2D_pascadi.py. REPAIRED.
- Main session, after the audit: the strip runs of R(µ) completed; the parser was extended to exact radii (strip 6/8
  prints an exact radius) and the whole-region and strip enclosures are checked to overlap: [1.07916 ± 2.02e-6] vs
  [1.07916 ± 2.03e-6], consistent. Final output unchanged.

Not checked: internals of certify_R_pascadi.py, certify_Gbig_pascadi.py, certify_I_2023.py, sieve_arb tables and the
four-prime engine (S94-S98 audits relied on); R5, R(µ), R(ρ'), R(τ₁), R0 independently; transcription of (6.2)/(6.4)
and Wu's H values against the papers; whether 1e-7 bounds the 1/ε reduction errors in G5, G7, G8, G(µ) beyond the
S97 argument minima and S98's δ estimate.
