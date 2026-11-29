# Audit of the route card for LWW Section 5.1 (Lemmas 5.1, 5.2, Remark 5), 2026-11-29

Audited:
- `notes/parity-attempts/2026-11-29-lww-s51-lemmas51-52.md` (the "card")
- `code/parity/lww_s51_check.py` and `.out`

Referee: fresh context, adversarial. Every step was re-derived; nothing was taken from the card.

## Sources I used
- LWW, arXiv:2610.20242v2.
  - Copied to /tmp/claude-0/s51audit/lww.pdf. SHA-256 `7ac34131…2d000` (matches).
  - Rendered pp. 60-70 and p. 7 at 120 dpi and **read pp. 61-69 and p. 7 from the images**.
  - The arXiv abs page lists only v1 and v2.
- Matomäki–Radziwiłł, arXiv:1501.04585v4. SHA-256 `ec546fdf…f5329277` (same file as the card used).
  - Read Lemmas 6-8 on p. 15 and the proof of Lemma 8 on p. 16, from the images.
- MPPTW, arXiv:2610.09567v1. SHA-256 `98c1fec1…bcfd41f82df1`. Read Lemma 2.4 on p. 9 from the image.
- Not opened:
  - [13] Montgomery–Vaughan: doi.org redirects to doi.wiley.com, which returns **403**. I confirmed this.
  - [6] Iwaniec–Kowalski (book). Its Cor. 8.13 and Thm 8.4 were **not read by me either**.
  - Statements below about Titchmarsh Thm 5.13 and IK Thm 8.20 are from memory and are marked as such.
- Script: `/usr/bin/python3 -I code/parity/lww_s51_check.py` reproduces the `.out` exactly, except the runtime
  (0.4 s against 0.5 s). The result is 10 POS and 10 NEG, with 0 unexpected outcomes.

## Re-derivation summary (agreements)
I re-derived each of the following and agree with the card:
- **c_u identity and support.** c_u is supported on (X, 4X].
- **Σ|c_u|² ≪ L^{2C+3}/X.** The steps are d² ≤ d_4, then Σ_{n≤y} d_4 ≤ y(1+log y)³ by induction, then
  (T+X)Σ|c_u|² = L^{2C+3}(1+T/X).
- **Parity-class separation.**
- **|u_r − u_s| ≤ 4XL^B + 2 ≤ 5XL^B ≤ X².**
- **Normalisation of a_p.** |a_p| ≤ 1, and P_MR(1 + i(−t_I)) = 𝒫(t_I)/2, with V = 2L^{A_1} and T = 2XL^B + 1.
- **MR Lemma 8.** The statement on p. 15 has no further hypotheses. Its proof on p. 16 implicitly needs T to be
  large: it uses k = ⌈log T/log P⌉ and absorbs 5^k k! into exp(2(log T/log P) log log T). This holds here
  because T ≍ xL^B.
- **The bound log(2+|I|) ≪ L^{0.9} log L.**
- **Range 1.** By Euler–Maclaurin, |S_N(u)| ≤ 3N/√(1+u²) + 1 + |u|(log 2)/2.
- **Range 2.** This is the second-derivative test with |f''| ≍ |u|/N² and ratio ≤ 4.
- **The neighbour bound.** Σ_{s≠r} 1/|u_r − u_s| ≤ 2H_R.
- **The o(1).** It holds since log R ≪ L^{0.9} log L = o(L/(log L)²).
- **Duality.** Schur's test gives ‖G‖ ≤ max row sum, and the result is L^{2C+1}.
- **Remark 5.** It follows from MPPTW Lemma 2.4 applied to U = {−u_r} inside one parity class.
- **The uses on pp. 64-69.**
  - (5.3) is used for Q and Q̃ on p. 66, together with |B_λ| ≪ 1 via (5.1).
  - (5.29) needs 2A_1 ≥ A + 2C + 3 + B_1.
  - For (5.30):
    - v_p = P/p, and 𝒫 = 𝒫_1 ∩ [P, 2P).
    - If [P, 2P) meets 𝒫_1, then L^{a_1} − log 2 < log P ≤ 2L^{a_1}.
    - B = B_1.
    - The set {|t| ≤ 2XL^{B_1}, |𝒫| > L^{−A_1}} is covered by the intervals of I.
  - The twists preserve the coefficient bounds.

**I found no error in LWW §5.1.** The findings below are against the card. The one LWW-side item, F4, is a gap.

## Findings

**F1. ERROR (card), p. 61, T1 and N2: the "change of variables" criticism is backwards.**
- Under t = t_0 − v, the interval (t_0, t_0+T] maps to v ∈ [−T, 0), and u^{it} = u^{it_0}·u^{−iv}.
- This is exactly the n^{−it} convention of MR Lemma 6 and IK Thm 9.1, with coefficients c_u u^{it_0} and
  [−T, 0) ⊂ [−T, T]. **No conjugation is needed.**
- The substitution t = t_0 + v is the one that needs conjugation (or v ↦ −v).
- If MV Cor. 3 is the ∫_0^T form, then t_0 − v needs only a shift by T, which can be absorbed into the
  coefficients.
- LWW's wording is correct.
- *Fix:* delete T1. In N2, say "t = t_0 − v gives the n^{−iv} form directly".

**F2. GAP/SLIP (card), I1 and N2: the "standard form" quoted from MR Lemma 6 is false as printed, and the card's
arithmetic silently uses a different form.**
- MR Lemma 6 (p. 15, image) reads ∫_{−T}^{T}|A(it)|² dt = (T + O(N))Σ|a_n|².
- For N = 1 the left side is 2T|a_1|². So the main term must be 2T; MR has a misprint.
- The card adopts the printed form as I1. It then writes "this gives the LWW form with 2T + O(4X)" in I1, and
  "(T + O(4X))" for ∫_{−T/2}^{T/2} in N2.
- Both of those are correct only under the *true* form (2T + O(N)). Under the form the card quotes, they would be
  T + O(4X) and T/2 + O(4X).
- This is harmless for the ≪ in (5.3). But the card's claim "the form used is the one MR state as their Lemma 6"
  is inaccurate, and an input it lists is false.
- *Fix:* state I1 as ∫_{−T}^{T} = (2T + O(N))Σ|a_n|², or as MV's ∫_0^T = Σ|a_n|²(T + O(n)). Record the MR
  misprint.

**F3. ERROR (card), N7 and script (G) NEG: the claim that |I| ≤ exp(L^{1−ε′}) would make R·T_*^{−1/2} blow up is
false.**
- For every fixed ε′ > 0, L^{1−ε′} = o(L/(log L)²). So R·T_*^{−1/2} → 0 in that case too.
- The condition that is actually needed is log R ≤ (½ − ε)L/(log L)².
- In terms of P this means (log L)·L/log P ≪ L/(log L)², that is, log P ≥ (log L)^{3+ε} suffices.
  LWW's hypothesis log P ≥ cL^{1/10} has enormous room.
- The (G) NEG uses log P = L^{0.01}. It "fails" only because it is evaluated at L ≤ 10^{200}.
  - In the same log-domain model, the NEG reverses (R·T_*^{−1/2} < 1) at L ≈ 10^{1200} for A_1 = 10, and at
    L ≈ 10^{1250} for A_1 = 30. I computed this.
  - So it is a finite-range artefact, not a negative control of the mathematics.
- The card also contradicts its own no-go criterion, which correctly says "exp(L^{1−o(1)})".
- *Fix:* rewrite N7 as follows: "(5.4)-first is needed exactly to get log R = o(L/(log L)²); any
  log P ≥ (log L)^{3+ε} would do". Relabel the (G) NEG as a finite-L illustration, or replace it with
  log P = (log L)² (which really fails), and drop it from the count of negative controls.

**F4. GAP (LWW p. 63, Range 3; the card hedges but does not flag it): "a fixed k with kδ > 2" works only if
[6, Thm 8.4] has the printed Weyl-type shape.**
- The standard k-th derivative test is Titchmarsh Thm 5.13, and IK Thm 8.20 is of the same shape (both from
  memory). With K = 2^{k−1} and λ = |u|/N^k it gives S ≪ Nλ^{1/(2K−2)} + N^{1−2/K}λ^{−1/(2K−2)}.
- At |u| ≈ N this gives N^{1 − 2/K + (k−1)/(2K−2)}. That exponent is > 1 for every k ≥ 5 (k = 5 gives 1.008).
- When δ ≤ 1/2, kδ > 2 forces k ≥ 5. So with the standard test, LWW's single k saves nothing at the bottom of the
  range.
- The printed shape, N(|u|/N^k + 1/|u|)^{4/(k2^k)} log 3N, looks like a Weyl-inequality bound obtained through
  Taylor approximation. For k = 2 it matches the second-derivative test up to the log, so it is plausible. It is
  unverified.
- The conclusion |S_N(u)| ≪ N X^{−η_δ} is true. The proof (standard test, from memory) chooses k by subrange:
  - For N^{k−1} ≤ |u| ≤ N^{k−1/2}, use the k-th derivative test. Then λ ∈ [N^{−1}, N^{−1/2}], the first term is
    ≤ N^{1−1/(4K−4)}, and the second is ≤ N^{1−2/K+1/(2K−2)}. This is a saving since K ≥ 2.
  - For N^{k−1/2} ≤ |u| ≤ N^k, use the (k+1)-th test with K′ = 2K. Then λ ∈ [N^{−3/2}, N^{−1}], and the second
    term is ≤ N^{1−2/K′+3/(4K′−4)}. This is a saving since K′ > 8/5.
  - Covering N ≤ |u| ≤ X² ≪ N^{2/δ+o(1)} needs k ≤ 2/δ + 2. Take η_δ to be the minimum of the savings.
- *Fix:*
  - In the card, record that LWW's "fixed k" step depends on the unread form of Thm 8.4.
  - Insert the argument above in N6 Range 3. It replaces "standard consequence … not re-proved here".
  - Relabel I4 as "k-th derivative test (Titchmarsh 5.13 / IK 8.20), not read".

**F5. OVERSTATEMENT (card), header and N6/N8: "proved here relative to listed inputs" for (5.4)-second and (5.5).**
- Range 2 rests on I3, which was not read.
- Range 3 rests on I4, whose form the card itself did not check, plus a "standard consequence … not re-proved
  here". That is neither a listed input in a checked form nor a proof.
- *Fix:* until F4 is inserted, say "proved relative to I3 and an assumed power saving on N ≤ |u| ≤ X²". After F4
  is inserted, the classification can stand, relative to the k-th derivative test.

**F6. SLIP (card N8, script (G)): Remark 5 exponent.**
- With T ≍ XL^B = x^{1+o(1)}, T^{(9/2)η^{3/2}} = x^{(9/2)η^{3/2}+o(1)}, not x^{9η^{3/2}}.
- The card's bound is valid but wasteful and unexplained. With the correct exponent, η = min(1/2, δ²/81) suffices.
- Moreover, for every δ ≤ 1, η = δ²/324 makes 9η^{3/2} = ηδ/2 an **exact equality**. So the (G) check
  "9η^{3/2} ≤ ηδ/2" passes only through the 1e−12 tolerance and tests nothing.
- *Fix:* use (9/2) and η = δ²/81, and check a strict margin, for example η = δ²/100.

**F7. SLIP (script (D)): the bound |u_r − u_s| ≤ 4W + 2 is tested with a factor-2 slack.**
- The docstring sets W = XL^B. But the intervals are generated to meet [−W, W], which corresponds to
  |t| ≤ XL^B, not 2XL^B.
- So the actual differences are ≤ 2W + 2. The check would also pass the false bound "2XL^B + 2", and there is no
  NEG for it.
- *Fix:* generate the intervals to meet [−2W, 2W]. Add a NEG of the form "|u_r − u_s| ≤ 3W" that must fail.

**F8. OVERSTATEMENT (card "Computation" and SUMMARY): "10 negative controls, all failing as they must".**
- Several of these do not discriminate:
  - (A) both NEGs are trivial algebra.
  - (C) NEG ("no O(n) term") fails for any nonconstant polynomial at small T.
  - (G) NEG is the finite-range artefact of F3.
- Several POS checks are tautological or tuned:
  - (A) support, and (F) duality, which is Schur's test (the card admits this).
  - (G) "log|I| ≤ (4(A_1+2)/c)L^{0.9} log L", whose constant was chosen to pass.
  - (G) Remark 5, see F6.
- The genuinely informative checks are (B), (D) row sums, (E) and (F) range 1.
- *Fix:* say which controls are substantive. Do not count tautologies as checks.

**F9. SLIP (card I4): wrong cross-reference.**
- "Even … exp(−L^{0.95}) would suffice (N6)": the o(1) argument is in N7, not N6. The claim itself is correct,
  since L^{0.9} log L = o(L^{0.95}).

**F10. SLIP (card N7): "G_{r,r} = N".**
- In fact G_{r,r} = ⌊2N⌋ − ⌊N⌋, and N is not assumed to be an integer. LWW correctly write G_{r,r} ≪ N.

**F11. STYLE / MILD OVERSTATEMENT (card T4 and Lo1).**
- T4 says the o(1) "silently uses log R = o(L/(log L)²)". In fact LWW explicitly invoke R ≤ exp(O(L^{0.91}))
  immediately before (5.5). Only the comparison with T_* is left unstated.
- Lo1: LWW's ≪ NL is simply the trivial bound log(2+R) ≪ L, since R ≤ 4XL^B + 3, so it is independent of
  (5.4)-first. Saying so clarifies that the first estimate is used **only** for the o(1) (compare F3).

**F12. STYLE (LWW slips the card missed).**
- p. 66: "Rankin's trick, together with (5.1)" is a misnomer. |B_λ| ≪ 1 uses only η(b/Y)/Y ≪ 1/b on
  Y ≤ b ≤ 4Y, together with (5.1).
- p. 61: the hypothesis T ≥ 1 in Lemma 5.1 is never used. The bound holds for every T > 0, which parallels the
  card's S2.
- p. 62: "Almost the same time" should read "At almost the same time".
- p. 62: T is reused (the length in Lemma 5.1 and 2XL^B + 1 in Lemma 5.2), and I is reused (an interval, and the
  set of intervals).

**Checked and correct in the card (no finding):** S1, S2, T2, T3 (as far as it goes), T5, N3, N4 (mathematics),
N5, N8 duality, the claim that H_R holds within one parity class, the thresholds 10^{70} and 10^{82}, the SHA-256
hashes, the v2 status, the 403, and the uses list on pp. 63-69.

## Counts
- Errors (card): 2 (F1, F3).
- Gaps: 2 (F2 in the card; F4 in LWW, hedged but not flagged by the card).
- Overstatements: 2 (F5, F8), plus a mild one inside F11.
- Slips: 4 (F6, F7, F9, F10).
- Style: 2 (F11, F12).
- **Total: 12.**
- Genuine errors in LWW §5.1: **0**.

## Verdict on the classification
- **Lemma 5.1 / (5.3):** proved relative to the MV mean value theorem. Fix F1 and F2 first: the input must be
  stated in its correct (2T) form. Agree.
- **(5.4)-first:** proved relative to MR Lemma 8, which I read, together with its hidden "T large" condition,
  which holds here. Agree.
- **(5.4)-second, (5.5) and Remark 5:** "proved here" is overstated (F5) until the Range 3 argument (F4) is
  supplied. With F4 inserted, the status becomes "proved relative to the second- and k-th derivative tests (not
  read)". Remark 5 is correct after F6.
- **"No error in LWW":** upheld. The one substantive LWW-side issue is F4, a gap that depends on the unread form
  of IK Thm 8.4, not an error.
- **The card's account of why (5.4)-first matters (N7):** wrong as stated (F3), and must be corrected.
