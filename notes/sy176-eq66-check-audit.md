# Audit of the eq. (66) reproduction (fresh context, 2026-12-04)

Audited: `code/news/sy176_eq66_check.py`, `code/news/sy176_eq66_check.out`, `notes/sy176-eq66-check.md`, against
Song–Yue arXiv:2612.03693v1. PDF SHA-256 6a1682b7f33b62d9cdb73a2560a27c9bc43271be1c4ed6c7f0d1e786e35e46b0 (matches).
I read pp. 51–59, 224–225 myself. Status of H_1 ≤ 176 stays **Claimed**. Nothing here verifies the bound.

## 1. Circularity: none found
- The printed numbers (L, U, the (66) window, the I38 window) appear in the script only as comparison constants
  (`W66`, `WI38`, `L_IN`, `U_IN`). Nothing is fitted. The inputs are the p. 51 constants (N, S, g), the p. 224 shell and
  knot table, the coefficients (pilot parse) and the Dickman ρ. N_plain uses the pilot's own 40-digit Z_plain, which is
  computed and not printed in the paper, and only for the I38 check.
- Trial history (scratch logs in /tmp/claude-sy176/run). `f64_nocontrols.log` is a float64 run with the same reading,
  and its caps 186253 and 196608 already match the final values to 6–7 digits. `full.log` is the first exact run, also
  with the final reading. Its value was 4.798659598062483102858e-11, which is −9.8e-19 from L. Since the first exact run
  already agreed to 18 digits, there is no sign that readings were searched for. Three changes came after that run, and
  the note did not mention them:
  (a) the Z0 renormalization to the exact sum of the same long-double cells. It is principled, and it moved
      value/L − 1 from −9.8e-19 to −2.1e-19 (18.0 → 18.7 digits);
  (b) the printed decimals are now parsed at 50 digits. In the first run the (66)-window check FAILed because of
      53-bit parsing;
  (c) the last-bit mantissa perturbation was a CTRL-FAIL in the first run. It is now reported as "sensitivity (not a
      control)". This is honest in substance, but it was relabelled after the fact.
  I cannot see any trials that left no log.
- Could a wrong reading give 18 digits? Only if it changed the value by less than about 1e-17. The tested alternatives
  (dropping 1_HO, shift 38, dropping 38^{Σσ−|σ|}, swapping caps) change it by 2e-5 to 73 %, and one coefficient × (1+2^-20)
  changes it by 8.7e-9. A wrong reading that survives would have to affect only a negligible part of the measure.
  Readings 2 and 5 are in fact stated in the text: p. 224 gives r := Σ j_i and the rows end at n − 1; p. 225 gives the
  column order. **Verdict: no circularity; an accidental match from a wrong reading is implausible.**

## 2. Independent recomputation (`code/news/sy176_eq66_audit_indep.py`, `.out`; 211 s)
My own code, written from the PDF, for cap 141720:
- Dickman cell masses in closed form, using (uρ)' = ρ(u) − ρ(u−1) and Li2 for ρ on [2,3]. This is a different method
  from the script's Taylor series plus Gauss–Legendre. I cross-checked it against mpmath quad to 1e-44.
- g², Z0 and the weights at 50 digits; the shell table and knots typed in from pp. 224–225; my own exact truncated
  products on the 2^-256 grid (9 flint mul_low); my own Cox–de Boor (eq. 207) at 40 digits.
Results:
- (A) Segment falling-factorial moments (d = 0, 6; 27 segments) of A_0^38 and A_0^36 A_8^2 agree with the script's
  cached products to a relative difference of ≤ 1.03e-18.
- (B) The empty-signature-only contribution of cap 141720 (my W_{c,()}, my P) is 8.82224463983073712e-12. The script
  gives 8.82224463983073711e-12 on the same zeroed table. The relative difference is 9.8e-19.
The script's uncorrected Z0 accounts for 7.7e-19 of these differences (it is removed later in the script). The rest,
≈ +2.1–2.6e-19, is consistent and of one sign. If it carries over to the full value, the script's value would rise by
≈ 2e-19, cancelling the reported −2.1e-19 gap to L. This is heuristic: it is not a recomputation of the full
signed sum.

## 3. Reading of pp. 51–58 (page references are correct; misreadings listed)
- Formulas (58), (65), the definitions of W_{c,θ}, A_{c,e} and q, the five caps, the 230 θ, "3390 products / 1150 terms",
  "degree ≤ 6 between breakpoints", the 256-bit grid and the L/U digits all match the text.
- Misstatement: the note's error budget says "λ vs. true masses ≤ 1e-18". Lemma 6.6 only certifies ε ≈ 3.07e-17 per
  atom, which gives (1+ε)^38 − 1 < 1.17e-15. Interpretation item 6 says "≤ 1e-15", but the correct figure is < 1.17e-15.
- Lemma 6.9 defines s(r) through (r+38)h, and p. 58 says "(r+38)h decides support". The note's reading, that this is
  already encoded in the table's r-rows, is consistent with p. 51 ("A shell in d coordinates uses its whole-cell upper
  total (r+d)h") and with p. 224 (index r := Σ j_i). The note did not test the alternative, a 38-step shift of the
  Outer boundaries, because that would need new segment moments.

## 4. Controls and PASS criteria
- The controls are real tests. Each one changes the reading or the data and is required to move the value by more than
  10^3 (66)-widths, and each does.
- What the controls do not cover: nothing tests at the scale of the 18.7-digit claim; there is no Dickman-cap control
  (the note says so); and the Outer-boundary shift is not tested.
- The PASS for "(66) window" and the PASS for "I38 window" are redundant with the L comparison. They are also fragile:
  the value is only 1.4e-18 above the lower end of (66).
- "PASS float64 unusable" is a diagnostic, not a check.

## 5. Honesty
The note says clearly that this is data consistency only and that §6.6–§8, ε, V and the analytic inputs are untouched.
It does not claim the bound is verified. I did not check the "6·10^-8 margin of Theorem 4.1" figure here.

## Findings by category
- error: 0
- gap: 3
  - G1: the post-first-run changes (a)–(c) were not disclosed;
  - G2: the (66) and I38 PASSes are redundant with the L comparison and fragile (margin 1.4e-18);
  - G3: there is no control at the level of the digits claimed, and no test of the Outer-row (r+38) alternative.
- overstatement: 1
  - O1: the error budget. "λ vs. true ≤ 1e-18" and "inputs ~1e-18 at most" are not established. The a priori bounds
    are 1.17e-15 and ≈ 5e-18, so 18.7 digits is the observed agreement, not a guaranteed one.
- slip: 2
  - S1: the floor rounding is described as "biased downward", but the weights are signed, so its effect has no
    definite sign;
  - S2: "(1+ε)^38 ≤ 1e-15" should read < 1.17e-15.
- style: 1
  - Y1: interpretations 2 and 5 are presented as confirmed only by the agreement, but they are stated in the text.

## Does "reproduced to ~18.7 digits (data consistency only)" stand?
Yes, with one qualification. The computed value agrees with L to −2.1e-19 (18.7 digits). The guaranteed accuracy of
our own evaluation is about 17 digits. The comparison with L is certified a priori only to about 1e-15 (the λ-vs-true
gap). It remains data consistency only.
