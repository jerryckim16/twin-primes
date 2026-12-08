# Audit of `2026-12-08-decoupling-Dplus.md` (Theorem D⁺; Lemmas TT, T2, QQ′)

Fresh-context adversarial referee, 2026-12-08. Read: the D⁺ card, card D (and its audit block), and
`code/parity/decoupling_Dplus_check.py`/`.out`. The script was not run. The `.out` stops after part C: part D (LP)
and the controls E1–E2 are not in it yet, and there is no final count. Scratch checks with exact rationals are in
`/tmp/claude-0/tt.py`. The twin prime conjecture is OPEN; nothing here bears on it.

**Verdict: holds with repairs.** 0 errors, 1 gap, 1 overstatement, 4 slips, 2 style. Every inequality in Theorem D⁺
was rechecked and holds. The constants are chosen in a consistent order. No parity-sensitive input is used.

## Line-by-line checks (all confirmed)
- **Hyperbola.** τ = 2A + 1_□ holds. The ranges are n > max(d², e²−2). Each (d,e) pair gives one residue class
  modulo lcm([d,e], qq′), so each term is (N − max)⁺g_w + O_w(1).
  - There are ≤ √N·√(N+2) pairs, so the O(1) terms cost O(N).
  - The max-terms cost Σ_{e≤d≤√N} 2d·(d,e)/(de)-type sums, which is about NL, as claimed.
- **κ_p, recomputed by exact enumeration and by hand.**
  - Generic odd p: κ = 1 at (1,1) and −1 at (p,p).
  - p = 2: κ = 1, 1, −2 at (1,1), (2,2), (4,4).
  - p = q with q | n imposed: κ = 1/q, 1−1/q, −1/q, −1+1/q at (1,1), (q,1), (1,q), (q,q).
  - All three agree with the card.
- **Convergence.** Σ|κ|(1+log ab)²/(ab) < ∞, because the support is essentially squarefree m paired with itself,
  weighted 1/m². The tail Σ_{a or b>Y} is then o(1/log²Y), which is why the squared-log weight is needed.
- **Main term.** The main term is H log²Y + O(log Y). With Y = √N, 4N·H·(L/2)² = HNL².
- **Generating function.** Σκ_p p^{−i−j} = (1−1/p)²·E_p[(v(n)+1)(v(n+2)+1)w_p]. This is correct.
- **Local means.**
  - Odd p: 1 + 2/(p−1) = (p+1)/(p−1).
  - Odd p with p | n imposed: p/(p−1) − (1 − 1/p) = (2p−1)/(p(p−1)).
  - p = 2: ½·1 + ½·2·(2+2) = 9/2.
  - Hence K_p = 1 − p⁻², K₂ = 9/8, H(1) = 9/π², and this matches Ingham's (6/π²)σ₋₁(2).
  - R_q = (2q−1)/(q(q+1)).
- **Products and signed weights.** R_q − 1/q = (q−2)/(q(q+1)). Also (q−2)/(q+1) ≥ 3/4 for q ≥ 11, so
  H(h_qh′_{q′}) ≥ (9/16)C₀/(qq′) ≥ C₀/(2qq′).
  - The bound fails at q = 7, so the hypothesis q ≥ 11 is needed.
  - Linearity in w for the signed weights is automatic: Σ Xw is linear in w, and each indicator has its own
    O_w(NL) error.
- **Lemma T2.** The coefficient is (1/q′)(1−1/q′)(2/q−1/q²) − (1/q′)(2/q−1/q²) − (1/(qq′))(1−1/q′) + 1/(qq′)
  = −(q−1)/(q²q′²). Exact check at (5,7): −4/1225. The data's O(1) gap is constant in N (about 0.0227 at (5,7)).
- **Lemma QQ′.** If q ∤ DE, then n mod q is independent of n mod lcm([D,E], q′) by the CRT, and E h_q = 0, so the
  tuple contributes 0 up to O_{q,q′}(1)/N per tuple.
  - The restricted Euler product gives 2S²(F_q²−1)(F_{q′}²−1).
  - F_q²−1 ≤ (4/q²)(2+4/25) ≤ 9/q² for q ≥ 5. The bound holds.
- **Theorem D⁺, twin side.** At a twin, |2−Eτ|(|b|+|c|) ≤ 2s for L ≥ 2, and |4−EX| ≤ 2L².
- **Theorem D⁺, Case E.**
  - s·max(q−1,q′−1)/(q²q′²) ≤ κe/(qq′·min).
  - Both subtracted terms are ≤ C₀/40 times e/(qq′), by the choice of min(q,q′).
  - The bracket is therefore ≥ 0.45C₀, which is ≥ C₀/4 with room for o(e).
- **Theorem D⁺, Case 1.** 1 − 0.53 − 5/200 = 0.445 ≥ 1/3.
- **Theorem D⁺, Case 2.** 1.01·(9/π²)·5/200 = 0.0230 ≤ 1/30, and 1/6 − 1/30 = 0.133 ≥ 1/8.
  - Card D's Case-2 hypothesis A < 4s_D(L+2) holds, since A < 4s = 4s_D L.
  - The final reduction A + s + e ≤ max(1+κ, 1.26, 5.03)·(the dominant quantity) is correct.
- **Order of constants.** κ (absolute) → q₀(k) → q, q′(k) → N₀. κ = 200 satisfies the Case-2 requirement
  κ ≥ 1.01·C₀·150 ≈ 138 independently of q₀. There is no circularity.
- **Centring.** E_I[h_qh′_{q′}] = O(1/N) by the CRT, and on 𝒩 it is O(ρ). The cross terms Eτ·Ew and EX·Ew are
  therefore o(L) and o(L²).
- **Parity.** Only congruence tests, divisor sums, ρ → 0 (Chebyshev) and Lemma N are used. Primes are never counted
  from below.

## Issues
- **G1 (gap, minor).** Lemmas TT and T2 are stated for n ≤ N (E_I), but the theorem uses E over 𝒩.
  - Removing the twins changes E[Xw] by O(ρ(E_I X + 4)) = o(L²), not O(L).
  - It changes E[τw] by O(ρL) = o(L), not O_{q,q′}(1).
  - The proof survives, since only o(e) and o(s) are needed, but the transfer is never written. Lemma TT alone
    cannot justify "1.01" in Case 2 or the "o(e)" in Case E.
  - *Repair:* add one line quoting card D's twin-removal estimate with g = Xw (|g| ≤ 4 at twins) and g = τw.
- **O1 (overstatement).** Lemma TT is listed under "New lemmas (Proved here)". It is a weak, elementary form of a
  classical result: Ingham 1927, Estermann's power-saving x·P₂(log x) + O(x^{11/12+ε}), and the many later refinements
  in residue classes.
  - *Repair:* relabel it "Proved here (elementary re-proof of a classical asymptotic, with congruence conditions;
    Literature: Ingham 1927, Estermann 1932)". A 5-minute search found only the general shifted-convolution literature
    (e.g. arXiv 1605.02364, 1903.01566), and nothing on (D⁺) itself.
  - Theorem D⁺ itself is a model-problem statement that is very likely not in the literature in this form. The method
    (congruence tests plus a hull and norm argument) is routine, so "possibly folklore" stands.
- **S1 (slip).** The square terms in X(n) are 2A(n)1_□(n+2) and 2A(n+2)1_□(n). The card bounds only Σ τ(j²−2) and
  omits Σ τ(j²+2). Both are O(N^{1/2+ε}).
- **S2 (slip).** Case 1's 2(L+2)/L ≤ 2.1 needs L ≥ 40. *Repair:* add "L ≥ 40" to N₀.
- **S3 (slip).** Card D's Case 2 switches to h′_{q₀} when |c| > |b|. The new-term bound must then use
  H(h′_{q₀}) = H(h_{q₀}), which holds by the symmetry n ↦ −n−2. Likewise Lemma TT states H(1_{q|n}) but uses
  H(1_{q′|n+2}) = C₀R_{q′}. *Repair:* state both.
- **S4 (slip).** Computations, part A: for w = h₁₁h′₁₃, H = C₀·(9/132)·(11/182) ≈ **0.0038**, not 0.0043. The
  "39 %" figure is consistent with 0.0038·L² ≈ 0.976.
- **Y1 (style).** In Lemma QQ′, |h_qh′_{q′}| ≤ 1, so the factor (1+1/q)(1+1/q′) is unnecessary. It is harmless.
  Lemma T2's title "L/(qq′²)" should read (q−1)L/(q²q′²).
- **Y2 (style/pending).** The Computations section defers to the `.out` for part D, E1–E2 and the totals, which are
  not yet written.
  - When the run ends, record the PASS/FAIL count. The present partial `.out` has 1 FAIL (A1 at h₁₁h′₁₃), which the
    card honestly reports.
  - D2 ("min ratio increases with N") is an empirical expectation, not a consequence of the theorem. If it fails, that
    is not evidence against D⁺.
  - State that E1 and E2 are sanity controls.

## Classification check
"Part (i) proved, given Lemma N" is honest once G1 and S1–S3 are repaired. Lemma N and card D's Case 2 are reused
with matching hypotheses and normalisation (s_D = s/L).

Part (ii), "located", is correctly marked Heuristic/Open. The lemmas (μ) and (C) are plausible but unproved. The
recommendation to close the line after D⁺ is reasonable: each step adds one more congruence test, and the
contribution is modest.
