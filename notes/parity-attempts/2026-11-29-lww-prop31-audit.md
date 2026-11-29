# Audit: route card 2026-11-29-lww-prop31.md (LWW Prop. 3.1, Type I sums with W, pp. 10-14)

Fresh-context adversarial referee, 2026-11-29. Audited: notes/parity-attempts/2026-11-29-lww-prop31.md,
code/parity/lww_prop31_check.py, code/parity/lww_prop31_check.out.

## Source and method
- LWW arXiv:2610.20242v2, copied into a new empty dir; SHA-256 re-checked:
  `7ac341311b4a648c32c2b23b3029e1f4a3202258b55614a33ba7e8282423d000` (matches the card).
- pp. 4, 5, 7, 8, 9, 10, 11, 12, 13, 14 rendered with `pdftoppm -r 120 -png` and read from the images. Every step on
  pp. 10-14 re-derived independently, against the definitions (2.1), Prop. 2.1 (T_1, T_2, p. 5), (2.12)-(2.13)
  (p. 7), (2.17)-(2.19) (p. 8). [16] not attempted (the card's statement that it is paywalled is not re-checked).
- Script re-run: `/usr/bin/python3 -I code/parity/lww_prop31_check.py`, exit 0, 3.2 s,
  "18 positive checks, 12 negative controls, 0 unexpected outcomes"; output identical to the committed .out apart
  from the timing. Positive/negative counts re-counted by hand from the `check(...)` calls: 18 / 12. Correct.

## Re-derivation summary (what was checked and holds)
- **Moduli and BV range (p. 13).** 2qr ≤ 2x^{2/5}Z^{R_0} = x^{2/5+o(1)} (Z^{R_0} = exp(C L^{0.24} log L)); progression
  length Y_0 = (2x+2)/(da) ≥ 2x^{19/20} for da ≤ x^{1/20}; 2qr / Y_0^{1/2} ≤ x^{−3/40+o(1)}, so every modulus is
  ≤ Y_0^{1/2}(log Y_0)^{−B} for x ≥ x_0(B). The t-range (x+2)/(da) < t ≤ (y+2)/(da) has both endpoints ≤ Y_0,
  so the max over y ≤ Y_0 in (3.1) is used legitimately (difference of two partial sums, ≤ 2E). log Y_0 ≍ L
  uniformly in (d, a). Correct.
- **Residue classes.** dat ≡ qr+2 (mod 2qr): qr odd ⇒ (qr+2, 2qr) = 1; any prime dividing both da and 2qr would
  divide qr+2, so LWW's one-line argument is already complete (and directly: primes of d, a lie in ∪P_i ⊂ (2, Z],
  R_Z(q) = 1, (d, r) = 1 imposed, a's primes divide d). Reduced. Correct.
- **Main terms.** BV for μ has no main term; nothing else produces one (all other terms are absolute-value error
  bounds). Correct.
- **R_Z(k) expansion (p. 11).** For odd k, R_Z(k) = Σ_{r|k, r sqfree, p|r⇒2<p≤Z} μ(r); tail
  Σ_{j>R_0}(−1)^jC(s,j) = (−1)^{R_0+1}C(s−1,R_0) for s ≥ 1, ≤ C(s,R_0+1). Error in (3.4):
  ‖W‖_∞ Σ_q|ϖ_q| Σ_{ω(r)=R_0+1} (x/(qr)+1) ≪_{K,ρ} xL^2 M^{R_0+1}/(R_0+1)!, M = Σ_{2<p≤Z}1/p = 0.24 log L + O(1).
  With R_0 = ⌈C log L⌉, (R_0+1)! ≥ ((R_0+1)/e)^{R_0+1}: ≤ x L^{2 − C log(C/e)} ≤ xL^{−A} iff C log(C/e) ≥ A+2. Correct.
- **W expansion (p. 12).** Lagrange remainder of g(ρ) = uρ^{u−1} at ρ = 1, order R_0:
  (R_0+1)C(u,R_0+1)ξ^{u−R_0−1}(ρ−1)^{R_0}, ξ ∈ (ρ, 1): the Taylor bound holds. Telescoping with |uρ^{u−1}| ≤ (1−ρ)^{−2}
  for the untruncated factors h > i gives LWW's display. c'_d supported on d = d_1⋯d_K, 1 ≤ ω(d_i) ≤ R_0,
  |c'_d| ≤ ∏ R_0/V_i ≪ R_0^K; Σ|c'_d|/d ≤ e^{ΣV_i} ≤ e^K; Σ e_d/d ≪_{K,ρ} Σ_i V_i^{R_0+1}/R_0! (the (R_0+1) cancels
  against 1/(R_0+1)!). CRT: k odd, r | k, k ≡ −2q^{−1} (mod d), pairwise coprime moduli 2, r, d when (r,d) = 1
  (empty otherwise): ≤ x/(2qrd)+1 ≤ x/(qrd). Total ≪ xL^{2.24}/R_0! ≤ xL^3/R_0! = o(xL^{−A}) since
  R_0! = L^{(C+o(1))log log L}. Correct.
- **(3.7).** μ(dv) = μ(d)μ(v)1_{(v,d)=1} = μ(d)Σ_{a|v, p|a⇒p|d}μ(v/a) holds for all d, v ≥ 1; k = rj, 2∤j ⟺ 2∤k
  (r odd) ⟺ dat ≡ qr+2 (mod 2qr). Correct.
- **Small da (3.8).** With |ϖ_q| ≤ L, Cauchy–Schwarz Σ τ(m)E ≤ (Σ τ²(m)(Y_0/m+1))^{1/2}(Σ E)^{1/2}
  ≪ (Y_0L^4)^{1/2}(Y_0L^{−A'})^{1/2}; total Y_0 L^{3−A'/2}, so A' ≥ 2A+6 suffices (card: 2A+8, fine). Sum over
  d-smooth a of 1/a = ∏_{p|d}(1−1/p)^{−1} = 1 + o(1) (p > exp(L^{0.1}), ω(d) ≤ KR_0). Correct.
- **Large da (3.9).** d = x^{o(1)} ⇒ a > x^{1/25}; Rankin at σ = 1/2, 1/20 with ∏_{p|d}(1−p^{−σ})^{−1} → 1;
  main part x^{49/50}L^{2}·L^{0.24}·e^K, +1 part ≤ x^{2/5}L·#{r}·Σ_d|c'_d|·(3x)^{1/20+o(1)} = x^{9/20+o(1)}. Correct.
- **T_1 (p. 14).** log k = log(qk) − log q, log(qk) = log 2x − ∫_{qk}^{2x}dy/y; (3.10) uniform in y and in
  coefficients |ϖ_q| ≤ L supported on q ≤ x^{2/5}, R_Z(q) = 1, applied with A+1 to μ(q)R_Z(q) and μ(q)log q R_Z(q),
  q ≤ U = x^{1/5}. Correct.
- **Constants.** R_0 (via C) depends on A; B = B(A'); everything else ≪_{K,ρ}; x_0 depends on A, K, ρ and on the
  gaps a_{i+1} − a_i (see F1). (3.2) holds as stated, with the a_i regarded as part of the fixed W.

No genuine error in LWW pp. 10-14 found. The card's conclusion "no error in LWW" is confirmed.

## Findings (on the card unless stated)

**F1 — error (card, minor; does not affect the classification), card T1 and N7, p. 7 / p. 13.**
The card says the a_i-dependence of (3.2) enters through "P_i ⊂ (2, Z] needs L > 2^{1/(0.24−a_K)} (≥ 2^{25} as
a_K → 1/5)" and through V_i < 1. Both are uniform in a_i ∈ (1/10, 1/5): since 0.24 − a_K > 0.04, the threshold
2^{1/(0.24−a_K)} is < 2^{25} for every admissible a_K (it increases to 2^{25} as a_K → 1/5; "≥ 2^{25}" has the
inequality the wrong way; the script's own printout, 3.21e7 at a_K = 0.1999 < 2^{25} = 3.36e7, shows this); and
V_i = log 2 + O(L^{−a_i}) = log 2 + O(L^{−1/10}) by Mertens with an absolute constant. The real a_i-dependence is
the pairwise disjointness of the P_i (p. 7, "for sufficiently large x"), which needs 2L^{a_i} ≤ L^{a_{i+1}}, i.e.
L ≥ 2^{1/min_i(a_{i+1}−a_i)} — unbounded as the gaps shrink — and which the proof uses (unique decomposition
d = d_1⋯d_K in N6, and the CRT in N7). **Fix:** rewrite T1: "x_0 depends on min_i(a_{i+1} − a_i) through the
disjointness of the P_i; P_i ⊂ (2, Z] holds for all a_K < 1/5 once L > 2^{25}, and V_i < 1 is uniform."

**F2 — slip (missed LWW slip), p. 11, card S1 / N2.** In "the sum with ω(r) ≥ R_0+1 above is equal to
Σ_{j=R_0+1}^{s}(−1)^jC(s,j)" LWW never define s (= #{2 < p ≤ Z: p | k}). The card defines s silently in N2 and
reports "one notational slip (S1)". **Fix:** add S2 (undefined s, p. 11) and change the count to two notational
slips.

**F3 — gap (card N3; style in LWW), p. 11 (3.4) vs p. 13.** The error term of (3.4) requires
|μ(qk+2)W(qk+2)| ≤ ‖W‖_∞ ≪_{K,ρ} 1 (bound on p. 7). N3 never mentions this factor; LWW's O in (3.4) carries no
subscript, and the K, ρ dependence only appears in the O_{K,ρ} on p. 13. **Fix:** in N3 insert "times
‖W‖_∞ ≤ (2/log 2 · sup_j jρ^{j−1})^K (p. 7)" and note that the O in (3.4) is O_{K,ρ}.

**F4 — overstatement (script/card), check (B), script lines 84-89.** The check is labelled "R_Z(k) = Σ_{r|k,...}μ(r)
for odd k ≤ 2e4", but for 3000 ≤ k ≤ 2·10^4 the right side is computed as Σ_m(−1)^mC(s,m), which is [s = 0] by the
binomial theorem, i.e. the identity under test is assumed; only k < 3000 compares an actual divisor sum. Likewise
the third (B) check ("on integers") evaluates the truncation through binomials of s ≤ 5, so it re-tests the tail
identity, not divisor sums. **Fix:** relabel as "odd k < 3000 (divisor sum); binomial form beyond", or compute the
divisor sum for all k (cheap: at most 2^5 squarefree r).

**F5 — slip (card N6/N7, harmless).** N6 gives d ≤ exp(2KR_0L^{0.2}) for supp c'_d, but N7 applies the CRT count to
supp e_d, whose d can have KR_0 + 1 prime factors: d ≤ exp(2(KR_0+1)L^{0.2}). Still x^{o(1)}. **Fix:** state
the bound for supp c'_d ∪ supp e_d (or write exp(O(KR_0L^{0.2})) as LWW do).

**F6 — slip (card N2 and LWW p. 11, trivial).** The formula (−1)^{R_0+1}C(s−1, R_0) needs s ≥ 1; the case s = 0
(k free of primes in (2, Z]) is not mentioned, where the truncated sum is the single term r = 1 and the error is
0 = C(0, R_0+1). The card writes "s ≥ 1" without disposing of s = 0. **Fix:** add "(s = 0: no error)".

**F7 — style (card N10 and LWW (3.8)), p. 13.** With the support conditions kept (R_Z(q) = 1, r squarefree and
Z-smooth), (q, r) is determined by m = 2qr (q = Z-rough part, r = Z-smooth part of m/2), so the multiplicity is 1
and Cauchy–Schwarz is unnecessary. The τ(m) is needed only because LWW's display (3.8) drops these conditions
(sum over all q ≤ x^{2/5}, r ≤ Z^{R_0}), where multiplicity ≤ τ(m/2). The card's "multiplicity ≤ τ(m)" is true
but does not say which sum it refers to. **Fix:** one sentence in N10.

**F8 — style (card N9, script (F)).** The card proves μ(dv) = μ(d)Σ... "for squarefree d"; LWW's "for any positive
integers d and v" is already correct (both sides vanish when μ(d) = 0). Not an error either way. **Fix:** optional
remark.

**F9 — style (card N3/N7/N10).** Several counts are weaker than needed but valid: #{k: r | k} ≤ 3x/(qr) (≤ 2x/(qr)
suffices), the CRT count x/(qrd)+1 (x/(2qrd)+1), A' = 2A+8 (2A+6 suffices). No fix needed; noted so nobody
"corrects" them in the wrong direction.

Not findings (checked and correct in the card): every modulus/length claim; the class reduction; BV used with its
max over y and over reduced classes; no main term; the truncation errors ≪ xL^{−A} with C log(C/e) > A+2;
Σ|c'_d|/d ≤ e^K and Σe_d/d ≪ 1/R_0!; large-da range; T_1 partial summation; script counts and that its negative
controls are computed and fail as claimed (each control is a genuine perturbation: U-cut, even k, sign, missing
(R_0+1), off-by-one in ω, a | d, modulus qr, missing +1, missing log q, C < e); the "honest note" on the abandoned
(D) control is accurate (the bound has (1−ρ)^{−R_0} slack). Illustrations (H), (J), (K) are labelled as such;
(J)'s second check uses M = log L in place of Σ_{2<p≤Z}1/p, i.e. it checks the arithmetic under the card's own
bound M ≤ log L, which is consistent with its "illustration" label.

## Counts
- Genuine errors in LWW pp. 10-14: **0**.
- Card findings: **1 error** (F1, minor), **1 gap** (F3), **1 overstatement** (F4), **3 slips** (F2, F5, F6),
  **3 style** (F7, F8, F9). Total 9.

## Verdict on the classification
"Proved here relative to one input, the Bombieri–Vinogradov estimate (3.1) for μ (standard, not read in [16])" is
**upheld**. None of F1-F9 touches a modulus, a residue class, a truncation bound or a main term; F1 corrects a wrong
statement about where the dependence on a_1, ..., a_K enters (it is the disjointness of the P_i, not
P_i ⊂ (2, Z] or V_i < 1); F3 adds the missing ‖W‖_∞ factor. After the fixes above, J1 of the Section 5.3 card holds
relative to (3.1), as the card says.
