# Audit: 2026-11-29-lww-divisor-bound.md (fresh-context adversarial audit, 29 Nov 2026)

Scope: every step of the proof, the two LWW uses (read in /tmp/claude-0/lww/all.txt, p. 17 lines 1060-1110 and
pp. 26-27 lines 1790-1860), the script and its output, and the labels. The script was re-run
(`/usr/bin/python3 -I code/parity/lww_divisor_bound_check.py`, 7.9 s). Its output matches the committed .out
(failures 0, controls 5/6).

## Re-derived and found correct (no finding)
- Step 1. r ≥ 2k would give n ≥ n_1 > t^{2k} = n, so r ≤ 2k − 1. Each closed block is in (t, t²]. From
  t^c < n_2 ≤ t^{2k} we get c ≤ 2k − 1, so s ≤ 2k blocks in all, each a divisor of n of size ≤ n^{1/k}. The cases
  n_2 = 1 and n = 1 are fine. For k = 2: 2^{4k−2} = 64, exponent 8, d ≤ √n.
- Step 2. Both sides are multiplicative, and the telescoping products are right. The chord bound
  (1 + u)^m ≤ 1 + (2^m − 1)u holds on [0, 1]. Each e_i in d = e_1···e_M is ≤ d ≤ y, and Σ_{e≤y}1/e ≤ 1 + log y.
- Step 3. Solvability needs g | 2. Then gcd(ℓ/g, d/g) = 1, so the solutions form one class mod d/g and number at most
  gH/d + 1. Counting all h ≤ H, including those with ℓh ≤ 2, only enlarges the set.
- Step 4. 1 ≤ n < ℓH ≤ H² gives d ≤ √n < H. For d ≤ H, 2H/d + 1 ≤ 3H/d, so the constant is 64·3 = 192.
- Uses. (4.10): Cauchy-Schwarz gives √(S(a)S(b)) ≪ (X/Y)L^{256}, times L^{4C}, times Y²e^{−L^{1/10}} from (4.11).
  This is still ≪ XYe^{−L^{1/20}}. (4.50): only XYL^{O(1)} is needed ((4.49)). The saving in (4.48) is
  J²exp(−cL^{0.1}) with J = ⌊L^{0.01}⌋ (line 1194). Y ≤ exp(O_K(L^{0.2})) = x^{o(1)}, and X = MN ≍ x (line 1165).
  Oddness of a, b is not needed.
- Other uses. "(4.9)" occurs only at lines 1077 (the label), 1082 and 1823. I also searched for τ-sums and
  Cauchy-Schwarz uses that do not cite the label. (4.51) uses Σ_{k≤4X}τ(k)² ≪ XL³, which is the classical bound and
  not (4.9). The τ-sums in Section 3 (lines 823, 931) are of other types. In the project cards, the p23-27 card's
  R5 reaches (I1) only through R1, so it is covered. No other dependence was found.
- Labels. Nothing is claimed as new, and no attribution is made. "Proved here" is accurate for the Proposition.

## Findings
1. **Overstatement.** Location: "What this does and does not do", bullet 1: "the Prop. 4.2 chain is now conditional
   only on the standard inputs named there (I2 Mertens, Weil/Estermann (A.2), the U2-U7 machinery ...)". This list is
   not complete. Two examples:
   - The Prop. 4.3 card lists Prop. 4.6 as conditional on I1-I11 of the p55-58 card (I7 discharged, under R1).
   - The p48-53 card is conditional on its own U1-U11.

   Fix: "no longer rests on Shiu or (I1); it remains conditional on the inputs listed in the earlier cards (for
   example ...)". Alternatively, give a complete list taken from those cards.
2. **Slip.** Location: Statement, "H ≍ X/Y". The Proposition needs an explicit upper bound for h. Fix: take
   H = ⌊(4X + 2)/Y⌋, as in R1 of the p23-27 card (ah = mn + 2 ≤ 4X + 2, a ≥ Y). S is monotone in H. Then ℓ ≤ 4Y ≤ H
   once Y² ≤ X/2, and 1 + log H ≪ L.
3. **Slip.** Location: Checks (C).
   - The script's "intermediate" is 64·Σ_{d≤√(ℓH)}τ(d)^8·#{h ≤ H : ℓh > 2, d | ℓh − 2}. That is a sharper
     quantity than the Step 4 sum over d ≤ H. It implies Step 4's inequality but is not "the Step 4 intermediate
     inequality exactly".
   - The loss factors are 8.8·10^5 to 3.0·10^8 (S/(64·inter) runs from 1.14e-6 down to 3.32e-9), not "10^6-10^9".

   Fix: reword both.
4. **Style (checks are weak, though not overclaimed).** Location: Checks (A) and the script's controls. I ran mutation
   tests with n ≤ 10^5 and k = 2, 3.
   - (A) still passes after any of these changes: the exponent 2k replaced by 2k − 1 or by k; the constant
     2^{2k−1} replaced by 2^{2k−2}; the range d ≤ n^{1/k} replaced by d ≤ n^{1/(k+1)} or by d ≤ n^{1/(2k)}.
   - Only removing the constant fails (9,592 and 15,530 failures, all at primes).
   - So at this range (A) tests almost nothing beyond τ(p) = 2.
   - The script's controls are also weak. "τ(n) ≤ max τ(d)" is near-trivial, and k = 1 is counted as a non-caught
     control, which gives the "5/6".
   - A meaningful Step 3 control is "count ≤ H/d + 1", which drops g. It fails for every even ℓ tested (18-147 d's
     per case).

   Fix: add the c = 1 and no-g controls. Report the controls as 5 of 5 applicable. State in the card that (A) cannot
   distinguish the exponents at n ≤ 3·10^5.
5. **Style.** Location: "A text search ... finds only these two uses". Fix: add the semantic check from the bullet
   "Other uses" above, so that the caveat "would miss a use that does not cite the label" is answered.
6. **Style (optional).** Location: Classification, "possibly folklore". Inequalities of this shape
   (τ(n) ≤ C_k Σ_{d|n, d≤n^{1/k}} τ(d)^{c_k}) are commonly attributed to Landreau (1989). I did not read that paper
   either. If a pointer is wanted, add "cf. Landreau (not read)". The present no-attribution wording is acceptable.

## Tally and verdict
0 errors, 0 gaps, 1 overstatement, 2 slips, 3 style. The Proposition and its proof are correct as written, with the
stated constant 192(1 + log H)^{256}. Both LWW uses ((4.10) via Lemma 4.1, and (4.50)) tolerate L^{O(1)}, and no
other dependence on (4.9) was found. **Verdict: "proved here" is justified.** After finding 1 is fixed, the claim
that (I1) is discharged is justified for the LWW chain.
