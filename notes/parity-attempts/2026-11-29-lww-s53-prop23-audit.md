# Audit: route card 2026-11-29-lww-s53-prop23.md (LWW Prop. 2.3, pp. 7-10; Section 5.3, pp. 69-70)

Fresh-context referee audit, 2026-11-29. Audited: the card, `code/parity/lww_s53_prop23_check.py` and its `.out`.

## Method
- Source: arXiv:2610.20242v2 PDF, copied into the new empty directory /tmp/claude-0/audit-s53-ref (not committed);
  SHA-256 `7ac341311b4a648c32c2b23b3029e1f4a3202258b55614a33ba7e8282423d000` (matches the card). Pages 4, 5, 7-10,
  15-18, 63, 69-70 rendered with `pdftoppm -r 120 -png` and read from the images. Page 70 (5.32) and page 5 (2.3)
  re-rendered at 250 dpi to settle single symbols.
- Every displayed step of pp. 7-10 and pp. 69-70 re-derived independently (below: "Verified"), then compared with the card.
- Script run with `/usr/bin/python3 -I code/parity/lww_s53_prop23_check.py`: 14 positive, 7 negative, 0 unexpected,
  9.9 s. Output identical to the committed `.out` except the timing line (9.9 s vs 10.3 s).
- One extra experiment (scratchpad only, not committed) on the (H) test's discriminating power (F4).

## Verified (no finding)
- (2.13)-(2.15), W1-W4: the bound on W, the product formula (2.14) (units mod P, p odd so −2 is a unit, CRT),
  m_W = 2^{K(ρ−1)} + o(1) from Mertens, and (2.15) from W² ≤ ‖W‖_∞ W and m_W ≫ 1.
- (2.17)-(2.20): ℓ(1−ρ)^{ℓ−1}V^ℓ/(V ℓ!) = ((1−ρ)V)^{ℓ−1}/(ℓ−1)!; union bound over the coordinate that exceeds R gives
  s·e^{s−1}·e/R!, times 3x: exactly 3se^s x/R!. Correct.
- (2.21)-(2.22): correct (the 1/(p−1) vs 1/p normalisation mismatch costs a factor (V′_i/V_i)^{s} = 1 + o(1)).
- (2.23): d ≤ (exp(2L^{0.2}))^{2KR} = exp(4KRL^{0.2}) = x^{o(1)}; |c_d| ≤ ∏_i R/V_i ≪ R^{2K}; each d occurs once
  (unique decomposition d = d_1⋯d_s); d | P odd so (−2, d) = 1; the BV main term y/φ(d) gives Σ_d c_d/φ(d), which is
  the residue average by (2.21). BV error ≪ R^{2K}xL^{−A} = o(x). Correct; no stronger input than BV needed.
- (2.24): log R! ≥ R log R − R ≥ log L(log log L − 1), so L/R! → 0. Correct.
- (2.25) and the expansion on p. 10: diag + b(b−1)/b² − 2 + 1 + o(1) = diag − 1/b + o(1); diag ≤ (1/b²)·b·
  (‖W‖_∞/m)(1 + o(1)). So the left side of (2.16) is ≤ (C − 1)/b + o(1) with C = sup_j ‖W_j‖_∞/m_j
  ≤ (2/log 2 · sup_u uρ^{u−1})^K · 2·2^{K(1−ρ)} for x ≥ x_0(b, a_{j,i}). C depends on K, ρ only. Correct.
- Section 5.3: |α_m| ≤ R_Z(m), |β_n| ≤ (log 2x)R_Z(n) ≤ L²R_Z(n); M, N ≥ x^{1/5} ≥ x^δ for any fixed δ < 1/5;
  MN ∈ (x(1 − L^{−B})/4, x(2 + L^{−B})) so X ≍ x; |v| ≤ L^{2B} ≤ x^{C_0}; Prop. 4.2 (p. 18) chooses K and A_0
  from A′ "independently of the fixed exponents a_i", so K before b is legitimate; Q_Y ≥ 0 by (4.7); the
  Cauchy–Schwarz chain on p. 70 and the order of limits (x → ∞, then b → ∞); the dyadic summation and partial
  summation (M8). All correct.
- The remark that the weight removal uses nothing about μ beyond |μ| ≤ 1: correct for the step after (5.33) (it
  uses μ² ≤ 1 and (5.33) for each W_j only). See F7 for the wording around it.

## Findings

**F1 (gap; pp. 15, 63, 69-70; card M2-M3).** Prop. 5.3 (p. 63) assumes α_m = μ(m)R_Z(m) on all of (M, 2M]
(times m^{iv} or a *smooth* weight). T_3(F) on p. 15 carries the cut m > U = x^{1/5}. If a dyadic block (M, 2M]
straddled U, its coefficient would be μR_Z·1_{m>U}, which is not of the required form (a sharp cutoff is not a
smooth weight). The card's M3 says "Same α, β ... Met." without addressing this. The sibling card
2026-11-29-lww-s52-prop53.md (lines 234-237) explicitly hands this question to "the Section 5.3 checker", so it
was owed here. It is not an error in LWW: p. 15 says the segments are those "with M, N ≥ x^{1/5}", which forces a
grid anchored at U (M = 2^k U, k ≥ 0), so the cut m > U is automatic. On the n side c_V(n) = 0 for n ≤ V, so no
cut is needed. **Fix:** add to M2/M3: "the m-grid is M = 2^k U (as p. 15's 'M ≥ x^{1/5}' requires), so α_m =
μ(m)R_Z(m)m^{iv} on all of (M, 2M]; on the n side c_V vanishes for n ≤ V. This answers the hand-off in the S52 card."

**F2 (slip in LWW, missed by the card; p. 70, (5.32) first line).** The first line of (5.32) prints
(MN/Y · MNYL^{−A})^{1/2}. The bound just established on p. 69 is Q_Y ≪ MNYL^{−A′}, and the second line uses
L^{−A′/2}. So L^{−A} in line 1 is a misprint for L^{−A′}. (Checked at 250 dpi.) Read literally, line 2 does not
follow from line 1. The card's M5 silently uses L^{−A′}, and its summary says "no slip that matters (one harmless
notational point, S1)". **Fix:** add S2: "(5.32) line 1: L^{−A} should read L^{−A′}; harmless".

**F3 (overstatement; card M5, script (G)).** The claim "A′ = 2A + 4 would not suffice (NEG)" is false as a
statement about the proof. It only holds against LWW's crude count of L³ dyadic triples. The true count is
≪ L·O(1)·KL^{0.2}: M takes ≪ L values, MN ≍ x leaves ≤ 4 values of N, and Y takes ≪ Σ_i L^{a_i} ≪ KL^{0.2} values.
With that count, A′ = 2A + 4 (indeed 2A + 3) gives xL^{−A−2}·L^{1.2+o(1)} log L ≪ xL^{−A}. More basically, A > 0 is
arbitrary, so any A′ = 2A + c works after renaming A. The (G) NEG therefore tests only that L log L > 1. **Fix:**
reword to "with the printed count L³, A′ must exceed 2A + 6; the true count makes the constant immaterial". Relabel
(G)-NEG as a sharpness check of the printed bookkeeping, not a negative control.

**F4 (gap, script; (H)).** (i) The check "Cauchy–Schwarz step holds" cannot fail, since Cauchy–Schwarz is a theorem
(observed margins 1819 ≤ 709252 and similar). It is a print, not a check. (ii) The 10% "diagonal prediction" test has
no negative control. My scratchpad experiment with the same x, sets and code: if every set also contains {5, 7}, the
ratios are 1.00, 1.33, 2.05, 2.70, 3.37, 4.09 (FAIL, as it should). If every set shares only the prime 197, the ratios
are 1.00, 1.01, 1.02, 1.03, 1.06, 1.09 (PASS). So the test catches gross but not mild violations of disjointness.
(iii) The docstring and printout say "nearly equal V", but V_1 = 0.333 ({3} alone) against 0.221-0.226 for the others.
**Fix:** demote the CS line to a print; add a NEG with overlapping sets (e.g. {5, 7} shared); correct "nearly equal V";
recount (13 positive, 8 negative).

**F5 (gap; card header and Inputs J3).** "Proved here relative to ... Prop. 5.3 (checked in parallel this session)"
does not carry over that card's own conditions. That card is relative to Lemmas 5.1-5.2 (card s51, no audit file
present) and to Prop. 2.2 as printed. Neither the S52 nor the S51 card has an audit yet (no `*-audit.md` for them in
notes/parity-attempts). "The chain ... is closed at the level of Section 5.3" is therefore conditional on two more
unaudited items than the header lists. **Fix:** in the header and J3, add "Prop. 5.3 via card S52, itself relative to
Lemmas 5.1-5.2 (card S51) and Prop. 2.2; neither card audited yet".

**F6 (overstatement; card lines 4, 11).** "Every step re-derived (M1-M8)" and "no slip that matters" are too strong
given F1 (a hypothesis of Prop. 5.3 not checked) and F2 (a printed misprint not noticed). Also, M5 does not mention
that the errors O(XL exp(−L^{1/20})) of (4.5) and Lemma 4.1, summed over (M, N) and v, are what (4.8)'s "+xL^{−A}"
absorbs. That is a Section-4 matter, but the card should say it is taken from the Section-4 cards. **Fix:** "every
displayed step of pp. 69-70 checked; (4.4)-(4.8) taken from the Section-4 cards", plus F1 and F2.

**F7 (overstatement; card lines 120-124).** "All the parity content of Theorem 1 sits in (5.33), i.e. in Props. 4.2
and 5.3" is too narrow. (5.33) also rests on Prop. 3.1 (Type I, through the BV-type estimate (3.1) for μ), and
Prop. 5.3 rests on Prop. 2.2 (an ineffective, Siegel-type estimate for sifted μ). The "|μ| ≤ 1" statement itself is
correct. **Fix:** "sits in (5.33), i.e. in Props. 3.1, 4.2 and 5.3 (with 2.2); the weight removal works for any
f with |f| ≤ 1 satisfying (5.33) for every admissible W."

**F8 (overstatement, minor; card T2/W8).** "BV is needed, Siegel–Walfisz is not enough". The second half is right: the
moduli reach exp(4KRL^{0.2}). "Needed" overstates. The moduli are ≤ exp(L^{0.2+o(1)}) ≤ exp(c√L), so Landau–Page,
with the exceptional-modulus multiples bounded by x·2^{O(K)}/φ(q_1) and Siegel to dispose of small q_1, also
suffices. LWW only say BV "allows" the step. **Fix:** "an input beyond Siegel–Walfisz is needed; BV suffices (so would
Landau–Page + Siegel)".

**F9 (overstatement, minor; card T1).** "'similarly as above' hides the mismatch ... V′_i/V_i". On p. 9 LWW state
both facts that settle it, "V_i ≫ 1" and Σ 1/(p−1) = log 2 + o(1), immediately before (2.22). **Fix:** "terse but the
needed facts are stated".

**F10 (slip; card M5).** "Y ranges over dyadic values of a ∈ [∏ exp(L^{a_i}), ∏ 4exp(2L^{a_i})]". From p. 16
(Y ≤ a ≤ 4Y, a ∈ 𝒜), the correct range is Y ∈ [¼∏exp(L^{a_i}), ∏exp(2L^{a_i})]. The count ≪ KL^{0.2} is
unaffected. **Fix:** correct the interval.

**F11 (style; card T4).** "B ≥ A′ + 2" is sufficient but more than needed. (4.4)'s O(xL^{2−B}) ≪ xL^{−A} needs
only B ≥ A + 2. The real point left unstated is the order of choices. B is fixed "sufficiently large" in Section 4.1,
before A appears, so the order must be A → A′ → (K, A_0) and B ≥ A + 2. B enters Props. 4.2/5.3 only via
|v| ≤ L^{2B} ≤ x^{C_0}, and enters elsewhere only through ∫|ψ̂| ≪_B log L. So no circularity. The letter B is also
LWW's BV level in (3.1) and the card's L^{−B} in W8. **Fix:** state the order and the minimal B; rename the W8 B.

**F12 (style; card M4).** K = K(A′) depends on A, so the weight W in (5.31)-(5.33) depends on A. This is harmless
because the weight removal needs (5.33) for a single fixed A (any A > 0 gives o(x)). The card should say so, so that
"K is fixed before b" is not read as "K is absolute". **Fix:** one sentence in M4.

**F13 (slip, script).** Docstring (C) is garbled: "exact sum |F - F_R| <= 3? -> the printed chain". (C) uses
N = 2P, a multiple of every d, so the floor effects of Σ⌊3x/d⌋ are never exercised. The test reduces to
e_ℓ(1/p) ≤ V^ℓ/ℓ!. The (C) NEG "e/(R+1)! is violated" checks the sharpness of an intermediate constant, which LWW do
not claim. The (G) positive check reduces to log L ≤ L. None of this is wrong, but the card's "14 positive checks"
counts several near-tautologies. **Fix:** repair the docstring; use a non-multiple N in (C); describe (C)-NEG and (G)
as bookkeeping prints.

**F14 (style; criteria timing).** The timing note ("written after a first read ... not strictly before") is honest
and adequate. One weakness: the no-go list names "coefficient sizes, M, N ≥ x^δ, the v-range" but not the exact
coefficient *form* required by Prop. 5.3, although the sibling card had raised it (F1). **Fix:** none needed beyond
F1; optionally add the form condition to the no-go list in future cards.

## Counts
- error: 0
- gap: 3 (F1, F4, F5)
- overstatement: 5 (F3, F6, F7, F8, F9)
- slip: 3 (F2 [in LWW, missed by card], F10, F13)
- style: 3 (F11, F12, F14)
- Total 14.

## Verdict
No error in LWW Prop. 2.3 or Section 5.3 found. I re-derived every displayed step of pp. 7-10 and 69-70 and agree
with the card on all substantive questions:
- the −1/b expansion and the use of the PNT;
- C_{K,ρ} independent of b;
- BV's modulus range and the coprimality of the moduli with −2;
- (2.20);
- K chosen before b;
- X ≍ x, δ < 1/5 and the v-range.

LWW contain one misprint the card missed (F2, harmless). The card's classification **"proved here relative to listed
inputs" stands after two repairs**:
- F1: the Prop. 5.3 coefficient-form hypothesis at m > U, settled by the U-anchored dyadic grid that p. 15 implies.
- F5: the input list must carry the S52 card's own conditions (Lemmas 5.1-5.2, Prop. 2.2; both cards unaudited).

"Closed at the level of Section 5.3" should be softened accordingly. The script's negative controls (A), (B), (D),
(E) are meaningful. (C)-NEG and (G)-NEG are not controls of LWW claims (F3, F13), and (H) lacks one (F4).
