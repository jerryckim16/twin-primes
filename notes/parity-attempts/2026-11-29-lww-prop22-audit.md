# Audit: route card 2026-11-29-lww-prop22.md (LWW Prop. 2.2, (2.6)-(2.11)) (2026-11-29)

Fresh-context referee. Sources copied to a new empty dir /tmp/claude-0/audit-eeUB/: LWW arXiv:2610.20242v2
(SHA-256 7ac34131...d000, matches the card), MSTT arXiv:2204.03754 (SHA-256 57b39066...14b1, matches the card).
Read as 120 dpi images: LWW pp. 4, 5, 6; MSTT p. 50 (Lemma 3.9). MSTT Section 1.5 (notation: implied constants may
depend "possibly ineffectively" on the subscripted parameters; log^A X = (log X)^A) read from the text layer.
Script re-run: `/usr/bin/python3 -I code/parity/lww_prop22_check.py`, 3.8 s, output the same as the .out except for the timing line.

## Re-derivation (independent of the card)
- **(2.6) compared with [12, Lemma 3.9(ii)].** MSTT: "Let 0 <= T_0 <= X and alpha in (0,1]. (ii) For any A > 0, any
  1 <= r <= X, and any character chi of modulus q <= log^A X, sup_{|t|<=X} sup_{I subset [X^alpha, 2X^alpha]}
  |sum_{l in I} mu(rl)chi(l)/l^{1/2+it}| <<_{alpha,A} X^{alpha/2}/log^A X." LWW (2.6) has the same t-range, interval
  range, r-range, modulus range (one A_0 for both modulus and saving, as in MSTT), saving, and constant dependence
  (alpha_0, A_0; not r, q, chi). T_0 plays no role in (ii). LWW add "X >= 3"; MSTT's X is "large". For X <= X_0(alpha, A)
  the trivial bound sum_{l <= 2X^alpha} l^{-1/2} << X^{alpha/2} covers the difference. The specialisation is faithful.
- **X = H^R.** R > max(1, 2(C+1)/delta), alpha_0 = 1/R in (0,1); X^{alpha_0} = H; X >= x^{R delta/2} > x^{C+1} >= max(x, 3)
  for large x. So |t| <= x^C lies inside |t| <= X. log X >= log x, so q <= (log x)^B <= (log X)^{A_0} and
  (log X)^{-A_0} <= L^{-A_0} once A_0 >= max(A, B). Only the lower bound log X >= L is needed. Partial summation against
  n^{1/2} on J subset [H, 2H] (sup + variation <= 2(2H)^{1/2}) and t -> -t (the t-range is symmetric) give (2.7) with
  a constant depending on (1/R, max(A,B)), i.e. on delta, C, A, B. Correct.
- **Identity.** R_Z(mn) = R_Z(m)R_Z(n) for all m, n, so both sides are multiplicative. At p^j, j >= 1:
  RHS = sum_{i=0}^{j} mu(p^{j-i}) = 0 if p <= Z; it is mu(p^j) if p > Z. That equals LHS. Correct. (2.8): n = ak with
  a | n Z-smooth, a <= n <= 2D, k in I/a; chi and n^{it} are completely multiplicative. Correct.
- **a <= D^{1/2}.** H = D/a lies in [D^{1/2}, D], which is inside [x^{delta/2}, 2x], and I/a is inside [H, 2H]. (2.7)
  with A+1 is uniform in H. sum_{P^+(a)<=Z} 1/a = prod_{p<=Z}(1-1/p)^{-1} << log Z = L^{0.24}. Total << D L^{-A-0.76}.
  Correct.
- **a > D^{1/2}.** #(Z cap I/a) <= |I|/a + 1 <= D/a + 1 <= 3D/a since a <= 2D: O(D/a) is right (and trivial). Rankin:
  sum_{a>Y} 1/a <= Y^{-eta} prod_{p<=Z}(1-p^{eta-1})^{-1} with Y = D^{1/2}. With eta = 1/log Z, p^eta <= e for p <= Z.
  The log of the product is sum p^{eta-1} + O(sum e^2/p^2), and
  sum_{p<=Z} (p^eta - 1)/p <= (e-1) eta sum_{p<=Z} log p/p = O(1). So the product is << log Z (asymptotically
  ~ e^gamma e^{Ein(1)} log Z, about 6.65 log Z). D^{-eta/2} = exp(-log D/(2 log Z)) <= exp(-(delta/2)L^{0.76}). Correct.
- **(2.11).** For each t, Abel summation gives |sum_I c_d w(d)| <= (|w(end)| + Var_I w) max_{J subset I}|sum_J c_d|, and
  (2.5) is uniform over J subset [D, 2D]. Correct; the constant does not depend on w.

LWW's argument is correct as printed, relative to [12, Lemma 3.9(ii)]. I agree with the card's main conclusion.

## Findings

1. **Gap (card, description of the literature input).** The card says [12, 3.9(ii)] follows from "the known zero-free
   region" and "implicitly needs Siegel". It leaves out that the t-range |t| <= X, with an interval of length X^alpha,
   needs a **Vinogradov–Korobov-type** zero-free region. With the classical region sigma > 1 - c/log(q(|t|+2)), the
   width at height |t| ~ X is about c alpha/log(X^alpha), and the contour saving is only (X^alpha)^{-c alpha/log X^alpha}
   = e^{-c alpha}, which is O(1). VK width (log X)^{-2/3-o(1)} gives exp(-(log X)^{1/3-o(1)}), which beats every log power.
   Siegel handles the exceptional zero for q <= log^A X. This does not affect the truth of the statement (MSTT is
   right, and VK holds for these small moduli), but the input the card leaves unchecked is stronger than its description
   suggests. Fix: write "uses the Vinogradov–Korobov zero-free region for L(s, chi), q <= log^A X, and Siegel's theorem
   (ineffective); MSTT Section 1.5 explicitly allows ineffective constants".
2. **Overstatement (script (D), card P2 "Checks (D), (E)").** (D) tests R delta/2 > C+1 for R > 2(C+1)/delta, and its
   NEG tests the converse. Both are tautologies, true by rearrangement. They exercise neither the modulus condition
   q <= (log X)^{A_0} nor the saving L^{-A}, nor the range X^{alpha_0} = H. Calling it a check of P2 overstates it. Fix:
   relabel (D) as "arithmetic sanity check (tautological)", or drop the NEG. Better still, test the actual chain
   q <= (log x)^B <= (log X)^{max(A,B)} and (log X)^{-A_0} <= L^{-A} on a grid of (x, H, delta, C, A, B).
3. **Gap (script (C)).** The printed ratio prod/log Z at Z <= 13 (17.3, 13.1, 8.5, 8.8) says nothing about the claim
   prod_{p<=Z}(1-p^{-1+eta})^{-1} << log Z. There eta = 1/log Z is 0.39-0.62, outside the regime, and the values are not
   even monotone. My recomputation at Z = 10^2 ... 10^7 gives 6.18, 6.19, 6.27, 6.33, 6.38, 6.42, slowly rising
   toward the predicted e^gamma e^{Ein(1)} ~ 6.65. That is the evidence the card wanted. Also, the enumerated sum is
   truncated at a <= 10^12, so "enum <= bound" is implied by, not a test of, Rankin. The docstring already says
   "illustration". Fix: print the ratio for Z up to 10^6-10^7, or label (C) a pure illustration.
4. **Gap (weak negative control (A)).** NEG (A) replaces mu(n/a) by mu(a)mu(n/a). Any wrong formula "differs somewhere",
   so this control does not probe the one place a misreading is plausible: the boundary conventions P^+(a) <= Z versus
   < Z, and R_Z = 1_{P^-(n) > Z} versus >= Z. For prime Z in {2, 3, 5, 7}, the variant P^+(a) < Z fails at n = Z. Fix: add
   this NEG.
5. **Slip (script).** The docstring says "~10 s", the card says "~4 s", and the measured time is 3.6-3.8 s. The labels
   also print "NEG (A) NEG ..." (doubled). Fix: correct the docstring and drop the inner "NEG".
6. **Style (card P2).** "Take an integer R" is not required (LWW's R is real, and X = H^R is fine). "log X ≍_R L" is true
   (H <= 2x), but only log X >= L is used. The card could also say that LWW's "X >= 3" in place of MSTT's "X large"
   is harmless (trivial bound for bounded X).
7. **Style (script (E)).** The Abel test uses only real w in [0, 2], but LWW's (2.10)-(2.11) allow complex w. The
   inequality holds verbatim for complex w, so the test should use complex w. There is no NEG for (E). For example,
   dropping ||w||_inf fails for constant w.
8. **Style (LWW terseness the card missed).** (a) In (2.11), ||w||_inf means the sup over I, but Section 2.1 defines
   ||F||_inf as the max over (x, 2x]: notation overload. (b) "The sum on the left of (2.5) therefore equals (2.8)": the
   left side of (2.5) is a sup of absolute values; the identity is for the inner sum. Neither affects correctness.
   Could be added as T4.

The card's T1-T3 are accurate. The SHA-256 values and the transcription of MSTT Lemma 3.9(ii) in P1 are correct. P3-P7
match my re-derivation, including c_delta = delta/2.

## Counts
error 0; gap 3 (1, 3, 4); overstatement 1 (2); slip 1 (5); style 3 (6, 7, 8). Total 8.

## Verdict
**Card stands, with minor fixes.** No error in LWW Prop. 2.2 / (2.6)-(2.11), and none in the card's mathematics. (2.6)
is a faithful specialisation of [12, Lemma 3.9(ii)], and the X = H^R step, the identity, the D^{1/2} split, the Rankin
bound and the Abel summation all check out with constants depending only on delta, B, C, A. Corrections needed: name
the Vinogradov–Korobov input (1), and stop calling (D) and the small-Z ratio in (C) checks (2, 3). The analytic
content still rests on MSTT's unproved-here Lemma 3.9(ii), as the card says.
