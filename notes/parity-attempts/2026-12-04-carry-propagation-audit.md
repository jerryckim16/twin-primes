# Audit of route card L (2026-12-04-carry-propagation.md), fresh context, 2026-12-04

The twin prime conjecture is OPEN, and nothing in the card or in this audit changes that. The card claims no progress.
Its header and Prop. E label Σ Λ(n)λ(n+2) = o(x) and two-point Chowla correctly as Open.

**Counts: 2 errors / 5 gaps / 2 overstatements / 7 slips / 2 style.**
**Classification "located (no-go met; folklore in substance)": stands.** The no-go criterion fixed before reading is
met: λ fails Def. 1 by two valid proofs, and the remaining input (Type II (5) for λ(·+2)) is open. The audit
strengthens "folklore" because the −1/3 constant is classical (Mahler 1927, recorded in [MR10] p. 1594).

## What was checked and holds
- **Prop. A** was checked line by line. t(2m)t(2m+2) = t(2m+1)t(2m+3) = t(m)t(m+1), so B(2N) = 2A(N).
  t(2m)t(2m+1) = −1 and t(2m+1)t(2m+2) = −t(m)t(m+1), so A(2N) = −N − A(N). The recursions for E hold. The closed
  form a_k = −(2^k + 2(−1)^k)/3 satisfies a₀ = −1 and the recursion. B(2^K) = 2a_{K−1} = −(2^K − 4(−1)^K)/3 for
  K ≥ 1 is correct.
- **Prop. B1** was checked against [MR15] Def. 1, which I opened (p. 2597). The definition matches the card's quote,
  including "implied constant may depend only on q and f". The parameter choice is valid: ρ < λ iff r < m, ρ ≥ 1 for
  r ≥ 3, and k₂ = 2 < 4. The C = 1 argument for t is correct, since a carry out of bit r−1 forces ℓ ≡ −1 mod 2^ρ.
- **Defect law for t** is correct. The undetermined classes are 2^r−2 and 2^r−1, and the parity of the residual
  trailing-ones count has law (2/3, 1/3).
- **Prop. B2** is correct. |w − c|² ≥ (1−u)² because |c| ≥ |u|. The 1/(Qm+a) ↔ 1/(Qm) swap costs O(1). Tao's
  Thm 1.2 applies with a₁ = a₂ = Q, b₁ = a, b₂ = a+2, ω(x) = x, and 1 ≤ ω ≤ x is allowed (p. 2).
- **Cor. B3 Proof 1** is correct: count bad n, extend to all N with constant 8C, apply partial summation to get
  16C·2^{−r} log X + O_r(1), and contradict B2.
- **Cor. B3 Proof 2** is correct for λ. λ(u2^κ) = (−1)^κλ(u). Davenport gives γ(λ) = A log₂λ − O_A(1), so
  γ/log λ → A/log 2, and (9) needs A > 20·c₂(2) = 80, with c₂(2) = 2 + max(2, 1/2) = 4 per [MR15] p. 2598.
  Σ Λ(n)λ(n) = −θ(x) + O(√x).
- **Prop. C** is correct given [MMR14] Thm 1, which I opened (p. 16). The theorem is uniform in β and covers f ∈ F₀
  with θ = α₁ − α₀. Each class {c(n) = j} is two residue classes mod 2^{j+2}.
- **Prop. D** is correct. Among odd n, c(n) = j is the single class 2^{j+1}−1 mod 2^{j+2}, of prime density
  2^{−j−1} by PNT in APs. The tail is p ≡ −1 mod 2^{J+2}. −Σ(−1)^j 2^{−j−1} = −1/3. p = 2 contributes O(1).
- **Prop. E / first unresolved implication** was checked against [MR10] Lemme 1 (p. 1598, opened). The lemma has
  q ≥ 2, 0 < β₁ < 1/3, 1/2 < β₂ < 1, and arbitrary g. Its conclusion |Σ_{x/q<n≤x} Λ(n)g(n)| ≪ U(log x)² matches the
  card. (6) for λ(·+2) is Bombieri–Vinogradov for λ at level x^{1/3} (no main term), which is known (secondhand).
  So (5) is indeed the missing input.
- **Literature** was opened by me in each case.
  - [MR10] (Annals PDF). Thm 1 is on p. 1596, and it has no β. The French quote on p. 1597 is verbatim. Lemme 1 is on
    p. 1598, Prop. 1 on p. 1604 and Lemme 5 on p. 1607.
  - [MR15] (EMS PDF). Def. 1 and Def. 2 are on p. 2597. Thm 1, Remark 1 / (9) and c₂(q) are on p. 2598. The Queffélec
    citation for RS has the Lebesgue correlation measure.
  - [MMR14] (IMPAN PDF). Thm 1 is on p. 16.
  - [Tao] (arXiv:1509.05422v4 PDF and abs page). Thm 1.3 is on p. 5 and Cor. 1.5 on pp. 5–6. The p. 5 quote
    "essential fashion … not appear to have any bearing as yet on twin prime-type sums" is verbatim. Entropy
    decrement is on p. 4.
  - Davenport and Queffélec are correctly marked secondhand.
- **Script.** I re-ran `/usr/bin/python3 -I code/parity/carry_propagation_check.py` (numpy 2.5.3). The output is
  byte-identical to the committed .out except the runtime line (19.9 s vs 18.2 s). The result is 22 PASS and 8 FAIL,
  and the FAILs are exactly the 8 [neg] controls (30 checks). The card's numeric quotes (B3 −0.33322, D3 range
  [0.491, 0.499], D9 > 0.98, class means 0.012/0.073, C1 = 1246, E2 pattern) match the output.

## Findings

1. **Error. Location:** Cor. B3, the bullet "The same proofs apply to λ(·+2)", and the summary "(Cor. B3, two
   proofs)".
   **Problem:** Proof 2 does not transfer to λ(·+2). It needs λ(·+2) ∈ F_{γ,c}, which the card itself labels Open
   two bullets later. It also needs |Σ Λ(n)λ(n+2)| ≫ x, which is unknown and conjecturally false. Only Proof 1
   applies.
   **Fix:** State that Proof 1 applies to λ(·+2) and Proof 2 does not, and why. Change the summary to "two proofs for
   λ, only Proof 1 for λ(·+2)".

2. **Error. Location:** Sources, [MR15] bullet "p. 2597–98 states … ([MR10, Lemmas 16, 9])".
   **Problem:** [MR15] p. 2598 cites "[23, Lemmas 16 and 9]". Its bibliography gives [23] = Mauduit–Rivat, "La somme
   des chiffres des carrés", Acta Math. 203 (2009) 107–148. [MR10] is [24] there. The attribution is wrong.
   **Fix:** Cite [MR15] ref. [23] (Acta Math. 2009), mark it secondhand, and change the page to p. 2598.

3. **Gap. Location:** Section "1_P(·+2)".
   **Problem:** [MR15] Def. 1 is stated for f: N → U (unimodular). 1_P(·+2) is {0,1}-valued, so it is outside MR's
   class before any counting. "Fails Def. 1" silently uses a formal extension. The same applies to the Λ remark.
   **Fix:** Say the count is for Def. 1 formally extended, and note the domain restriction.

4. **Gap. Location:** Summary ("every shift correlation f(n+k)f̄(n) … O(2^{−r})") and Prop. B1.
   **Problem:** The proof covers only k = 2. For general k one needs κ = ⌈log₂(k+1)⌉, and the constant becomes
   2^κ·C, so the error is O_k(2^{−r}).
   **Fix:** Write O_k(2^{−r}) and add the one-line general-k remark.

5. **Gap. Location:** Prop. A, last proof line "B(x) = −x/3 + 2E(⌊x/2⌋) + O(1)".
   **Problem:** The stated explicit bound (4/3)log₂x + 2 needs the O(1) made explicit. The parity correction δ is in
   {0, 4/3, −2/3}, and ⌊log₂N⌋ + 1 ≤ log₂x. The claim is true, but the step is not shown.
   **Fix:** Write out B(x) + x/3 = 2E(N) + δ and the resulting (4/3)log₂x + 4/3.

6. **Gap. Location:** Cor. A′, "Rudin–Shapiro is in 𝒦 ([MR15])".
   **Problem:** [MR15] §10 gives (i), (iii) and (iv) for RS. Item (ii), the Type I/II bounds literally in the form of
   [MR10] (5), (6), is not stated for RS. [MR15] bounds its Type I/II sums in its own normalisation. The "silent"
   conclusion survives with (i), (iii), (iv) alone.
   **Fix:** Qualify the claim with the section pointers.

7. **Gap. Location:** Prop. A / classification "folklore in substance".
   **Problem:** The card does not point to prior art for the −1/3 constant. [MR10] p. 1594 Thm A records Mahler
   (1927): the TM correlations converge and are nonzero for infinitely many k. Keane identified them with the Riesz
   product. Mahler's recursion γ(2k) = γ(k), γ(1) = −1/3 gives γ(2) = −1/3. This supports the classification.
   **Fix:** Add a prior-art bullet under Sources (secondhand via [MR10]).

8. **Overstatement. Location:** Summary last sentence, Prop. E last sub-bullet, and the final paragraph ("the
   bilinear (B) input of card 2026-11-14 in another guise" / "It is the bilinear (B) input").
   **Problem:** FI98 (B) (per card 2026-11-14) is Σ_m |Σ_n γ(n,C)μ(mn)Λ(mn+2)|, a fixed Möbius weight against
   Λ(mn+2). MR (5) for λ(·+2) is Σ_m |Σ_n b_n λ(mn+2)|, arbitrary b_n against λ(mn+2). They are analogous (Type II,
   parity-sensitive, shifted), but no equivalence or implication is shown.
   **Fix:** Replace "is … in another guise" with "an analogue of … (not shown equivalent)".

9. **Overstatement. Location:** Classification, bullet 2 ("That is also why Thue–Morse has a nonzero shift-2
   constant").
   **Problem:** This is a non sequitur. Limit-periodic correlations do not force a nonzero mean. Rudin–Shapiro has the
   carry property and a shift-2 correlation of exactly 0 on [0, 2^23) (E1, Cor. A′).
   **Fix:** Say that limit-periodicity makes the constant an average of class values (TM −1/3, RS 0).

10. **Slip (wrong locator). Location:** Sources [Tao] ("The λ case is in the abstract"), summary, Prop. B2 header and
    proof, Cor. A′ bullet.
    **Problem:** The Liouville statement is [Tao] Theorem 1.2 (p. 2). Cor. 1.5 is the Elliott version for general
    non-pretentious g₁. It covers λ only after (1.8) is checked, and Tao does that on p. 6 via Vinogradov–Korobov.
    **Fix:** Cite Thm 1.2 throughout, and note the Cor. 1.5 ⇒ Thm 1.2 remark on p. 6.

11. **Slip. Location:** Sources [MMR14], "Remarque 1 (p. 16)".
    **Problem:** Remarque 1 is on p. 15. Thm 1 is on p. 16.
    **Fix:** Change to p. 15.

12. **Slip (notation clash). Location:** Prop. C, "x^{1−c₂/4}".
    **Problem:** c₂ is MMR14's c_q at q = 2, a small constant. The same symbol c₂(q) is [MR15]'s log exponent, with
    c₂(2) = 4, which is used in (9) and in Cor. B3. Read literally, x^{1−4/4} is nonsense.
    **Fix:** Rename it c′ and say what it is.

13. **Slip. Location:** Prop. E, the form of (6).
    **Problem:** [MR10] Lemme 1 (6) is Σ_{M/q<m≤M} max_{x/(qm)≤t≤x/m} |Σ_{t<n≤x/m} g(mn)|, dyadic in m. The card
    writes Σ_{m≤M} max_t, which is stronger, so the claim is harmless. The card's (5) also silently takes the
    lemma's q = 2.
    **Fix:** Quote the lemma's form and say q = 2.

14. **Slip. Location:** Prop. B1 proof, "There are O(C·2^{λ−ρ}) = C·N·2^{−r} bad ℓ".
    **Problem:** An O(·) is equated to an exact expression. C is the implied constant.
    **Fix:** Write "at most C·2^{λ−ρ}".

15. **Slip. Location:** Prop. B1 / Cor. B3.
    **Problem:** Def. 1 needs f(0) (ℓ = 0, k₁ = 0), and λ(0) is undefined. (The script sets lam[0] = 0, which is not
    unimodular. This affects one point of D9 only.)
    **Fix:** Add the convention λ(0) := 1 and note that it is immaterial.

16. **Slip (missing label). Location:** 1_P(·+2), last bullet ("aimed the wrong way … twin primes are rare").
    **Problem:** This is an informal remark about an unbounded Λ that is outside Def. 1, stated without a label.
    **Fix:** Label it Heuristic.

17. **Style. Location:** script docstring "~30 s" vs card "18 s".
    **Problem:** The measured runtime is 18–20 s.
    **Fix:** None applied, because the script is out of scope for edits. Update the docstring when the script is next
    touched.

18. **Style. Location:** Classification bullet 1, "the property is incompatible with class-wise two-point
    cancellation".
    **Problem:** This holds for unimodular f (|c_r| = 1). For |f| ≤ 1, as in B1, c_r may vanish.
    **Fix:** Insert "for unimodular f".

All fixes except 17 are applied in place in the card and marked "[audit]".
