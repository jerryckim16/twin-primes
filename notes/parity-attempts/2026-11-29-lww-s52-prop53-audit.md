# Audit of the route card for LWW Section 5.2 (Prop. 5.3, (5.6)-(5.30), pp. 63-69) (2026-11-29)

Audited: `notes/parity-attempts/2026-11-29-lww-s52-prop53.md` (the "card") and `code/parity/lww_s52_check.py` / `.out`.
Referee: fresh context, adversarial. Nothing else was edited; nothing committed.

## Source and method
- PDF copied to the new directory /tmp/claude-0/aud-s52/, SHA-256
  `7ac341311b4a648c32c2b23b3029e1f4a3202258b55614a33ba7e8282423d000` (matches). Rendered with `pdftoppm -r 120 -png`:
  pp. 5, 6, 7, 15, 16, 17, 18, 59-69. **All displays below were read from the images.**
- pdftotext was used only to locate the definitions on p. 4: `L = log x, Z = exp(L^{0.24}), U = V = x^{1/5},
  R_Z(n) = 1_{P^-(n) > Z}`.
- Re-derived independently: (4.13) → p. 64's union; (5.7); (5.8); the bound at the top of p. 65; (5.10)-(5.17) with all
  2π, 1/X and (YX)^{-iu} factors; (5.13); (5.19)-(5.24); (5.25)-(5.27); the dyadic step; (5.28)-(5.30); the order of
  constants; the last paragraph of p. 69. I also checked every use of Lemma 5.1, Lemma 5.2 and Prop. 2.2 against the
  printed statements (pp. 5, 61-62).
- Ran `/usr/bin/python3 -I code/parity/lww_s52_check.py`: 4.1 s. Apart from the runtime line, the output is
  byte-identical to `lww_s52_check.out`: 9 POS, 18 NEG, 0 unexpected.
- Extra computation (scratchpad, numpy): ∫|ĝ_λ| for λ = 0, 1, 4, 8, 32, 128 is 4.66, 6.27, 10.65, 14.54, 28.35, 56.44.
  ∫|ĝ_λ|/√(1+λ) is 4.66, 4.43, 4.76, 4.85, 4.94, 4.97, so the true size is ≍ √(1+λ) (see F3).

## Independent verdict on the mathematics (LWW pp. 63-69)
**No error in LWW Section 5.2 found.** My re-derivation agrees with the card on every display. The points I was asked
to attack:
- **M_{-2} vs (4.13), and the moduli.**
  - −2θ ≡ j/k + ε with (j, k) = 1 and |ε| ≤ 2L^{A0}/Y gives θ ≡ J/(2k) − ε/2, where J runs over the residues mod 2k
    with (J, k) = 1. So the set is exactly p. 64's union: radius L^{A0}/Y, q = k ≤ L^{A0}, (j, q) = 1.
  - In reduced form j/(2q) = h/k: k = 2q when j is odd, and k = q (q odd) when j is even. So k ≤ 2L^{A0}, and the map
    (q, j) ↦ h/k is injective.
  - Different centres are at least 1/(kk′) ≥ 1/(4L^{2A0}) apart. So the arcs are disjoint once Y > 8L^{3A0}, which holds
    since Y ≥ a/4 ≥ ¼exp(KL^{1/10}). LWW leave this implicit (card T1, correct).
- **(5.8).** P^-(abmnrs) > exp(L^{1/10}) > 2L^{A0} ≥ k, so everything lies on (Z/k)^{*6}. The printed c_χ, with the
  conjugate over the whole product and 1/φ(k)^6, is the correct orthogonality coefficient. Each |c_χ| ≤ 1, so
  Σ_χ|c_χ| ≤ φ(k)^6 ≤ 64L^{6A0}. Total loss: 2L^{2A0} · 64L^{6A0} · 2L^{A0} = 256L^{9A0}. ✓
- **(5.10)-(5.17).**
  - On the support: w ∈ (1, 16], and ψ_0(w)ψ_0(w′) = 1.
  - F = (2π)^{-2}∫∫K e^{-i(·)} inverts to (5.14) without further constants.
  - With z = log w′ and ζ = X log(w/w′): e^{i(vζ+uz)} = w^{iXv}(w′)^{i(u−Xv)}. Then v = t/X gives the 1/X in (5.15).
  - w^{it}(w′)^{i(u−t)} = (YX)^{-iu}·(...). The 1/X cancels MN in M·M_α · N·N_β, and Σ_b, Σ_a contribute
    Y∏V_i·B_λ and Y∏V_i·B̃_λ. So the integrand is XY²(YX)^{-iu}Q(t)Q̃(u−t). ✓
- **(5.13), (5.19), (5.20)-(5.22).**
  - K_λ has fixed compact support: z ∈ (log ½, log 32), |ζ| ≲ 32.
  - ∂_ζ of the phase is 2πλe^{z+ζ/X}; ∂_z of it is 2π·λX(w − w′), which is O(|λ|) on supp ψ_{-2}. Hence (5.13).
  - Two integrations by parts give (5.19), and 1 + |λ| ≤ L^{B0}.
  - The dyadic sum in (5.20) needs j > 1; the u-integral needs j > 1. The exponents in (5.20) and (5.21) are exactly
    as printed. With B1 − B0 = 2, the stated choice of j gives L^{-A}. ✓
- **Order of constants.**
  1. A0 and K are fixed first (in Section 5.3, by Prop. 4.2 applied with A′).
  2. Then B0 > A0 and B1 = B0 + 2. Neither depends on A.
  3. Then j = j(A, C, B0, B1), then A1 = A1(A, …) and A2 = A2(A, …).

  Lemma 5.2 needs "fixed large B, A1": take B = B1 and A1 as chosen. Its bound L^{2C+1} does not depend on A1 (A1
  enters only the implied constant and the L-threshold). Not circular.
- **(5.25)-(5.27).**
  - g_λ(b/Y)/b = η(b/Y)e(2λb/Y)/Y.
  - ĝ = (2π)^{-1}·(the Fourier transform of g(e^z)), and g(y) = ∫ĝ(ξ)y^{iξ}dξ.
  - The factorisation over A uses that the P_i are disjoint (2.12).
  - (5.26) follows from two integrations by parts on z ∈ [0, log 4].
  - (5.27) uses |∏_{i≥2}…| ≤ 1, then Cauchy-Schwarz.
  - The number of dyadic P is ≤ L^{a1}/log 2 + 2 ≤ L. The total loss L^{1+A0}·L^{A0}·L = L^{2+2A0} is correct.
- **Lemma 5.2 in (5.30).**
  - 𝒫 = P_1 ∩ [P, 2P) and v_p = P/p ∈ (1/2, 1].
  - log P ∈ [L^{a1} − log 2, 2L^{a1}] ⊂ [½L^{1/10}, 2L^{1/5}].
  - χ = χ4. The t-range is |t| ≤ 2XL^{B1}, the set is covered by ∪_{I∈ℐ} I, and |𝒫_{P,ξ}| ≤ Σ_{P≤p<2P} 1/p ≤ 1.
  - The implicit hypothesis N ≥ x^δ (used in its proof on p. 62) holds.
- **Prop. 2.2 in (5.30) and on p. 69.**
  - D = M ∈ [x^δ, 2x] and I = (M, 2M] ⊆ [M, 2M].
  - The modulus is k ≤ 2L^{A0} ≤ (log x)^{A0+1}, with L = log x (p. 4).
  - |t| ≤ 2XL^{B1} ≤ x^2.
  - The (2.5) constant depends only on A, B, C, δ, so it is uniform in χ (the principal character included) and in I.
- **Last paragraph of p. 69.**
  - Twist: |t ± v| ≤ x^2 + x^{C0}, so Prop. 2.2 applies with C = max(2, C0) + 1.
  - Smooth weights: this is exactly LWW's own (2.11) (p. 6; see F5).
  - n^{iv} and weights on β do not affect Lemmas 5.1 and 5.2.

## Findings (numbered; type; page)

**F1 — overstatement (script + card N3, Computation).** The (B) negative control "expansion at a non-unit argument" is
not computed. In the code it is the literal `negB2 += 1   # |e(.)| = 1 != 0`. The output still prints
"cases=2 failures=2 -> as expected", and the card reports "NEG (non-unit argument) fails 2/2". It is also counted among
the "18 negative controls, all failing as they must". The card's Limits section admits that the (G) NEGs are
tautological, but says nothing about this one.
- Fix: either compute it (evaluate Σ_χ c_χ χ(x) at an x with gcd(x_i, k) > 1, get 0, and compare with |e(·)| = 1) or
  label it as a stated fact. Then say "18 NEG, of which 3 are tautological or hard-coded: (B)-2, (G)-1, (G)-2".

**F2 — overstatement (script (G), card N10/N14 "36/36 exact").** The (G) POS check is largely true by construction.
- A1 and A2 are defined as the solutions of the (5.29)/(5.30) inequalities with equality, so e529 and e530 close
  automatically.
- The only things actually tested are the j-loop for (5.20)/(5.21) and the final sum, all with one choice B0 = A0 + 1.
- The two (G) NEGs are `2C+3+2B0 > −A9` and `9A0 − A > −A`, which are trivially true (the card admits this).
- Fix: describe (G) as "bookkeeping transcription, not an independent check". The independent content is the hand
  derivation in N10/N14, which I confirm.

**F3 — overstatement / slip (script (F), card N12 and Limits).** Both the POS and the NEG halves of the λ-growth test
are marginal, not only the NEG.
- POS "∫|ĝ_λ|/(1+λ) bounded" passes with max/min = 4.656/1.616 = 2.88 against a threshold of 3.
- NEG "∫|ĝ| ≪ 1 fails" has ratio 3.12 against 3.
- The decreasing sequence 4.66, 3.14, 2.13, 1.62 already shows that the true order is √(1+λ), not 1 + λ. Stationary
  phase at ξ = 4πλy gives |ĝ| ≈ λ^{-1/2} on a ξ-range of length ≍ λ. My numerics up to λ = 128 give
  ∫|ĝ|/√(1+λ) ≈ 4.4-5.0.
- So (5.26) is true but loses a factor √(L^{A0}) (harmless). The test cannot separate "O(1)" from "O(λ)" at λ ≤ 8.
- Fix: state the √λ order and drop or re-threshold both controls (for example, test ∫|ĝ|/√(1+λ) ∈ [c, C] up to
  λ = 128).

**F4 — gap (card, "Source" / "What was read").** The card read pp. 5, 7, 15-18 and 60-70, but not p. 4 or p. 6. It still
uses definitions printed there:
- L = log x, needed for "k ≤ 2L^{A0} ≤ (log x)^{A0+1}" in I3;
- Z = exp(L^{0.24}) and R_Z = 1_{P^-(n)>Z}, needed in N3;
- U = V = x^{1/5}.

All are used correctly, but they are not sourced. Fix: add p. 4 (the definitions) and p. 6 ((2.11), log Z = L^{0.24})
to the read list and to the input list.

**F5 — slip (card I3, T7; p. 69 vs p. 6).** T7 calls the smooth-weight extension "a sketch" that the card fills by
partial summation. LWW state it themselves as (2.11) on p. 6: sup_{|t|≤x^C}|Σ_{d∈I} μR_Zχ(d)d^{it}w(d)| ≪ DL^{-A}
(‖w‖_∞ + Var_I(w)).
- So the weight part is an input, (2.11), not a terse step. Only the m^{iv} part (|t+v| ≤ x^{O(1)}) is LWW's one-line
  argument.
- Also unstated in the card: with a weight on α, Lemma 5.1's |α_m| ≤ 1 needs α to be rescaled by ‖w‖_∞ (trivial).
- Fix: list (2.11) as input I3′, and restrict T7 to the twist.

**F6 — gap (card I2 table, p. 62).** The hypothesis check for Lemma 5.2 omits two conditions.
- (i) "Fixed large constants B, A1". Met: B = B1, and A1 is chosen after j.
- (ii) N ≥ x^δ. This is used in the lemma's proof (p. 62, "by the bound N ≥ x^δ") and is inherited from the
  Section 5 standing assumption. Met by Prop. 5.3's hypothesis.
- Both are met, but a hypothesis table that claims "every application meets the hypotheses" should list them.
- Fix: add both rows.

**F7 — slip (card I4).** "∏V_i^{-2} ≪ 1 implicitly" is wrong: the proof of Prop. 5.3 never uses it. The
1/V_i normalisations cancel exactly: B_λ and B̃_λ carry ∏V_i^{-1} each, and |B_λ| ≤ 4 follows from (5.1) as an
identity. The only Mertens-type input is V_1 ≫ 1, in (5.27) and before (5.28).
- Fix: delete the clause, and note that a lower bound V_1 ≫ 1 is enough.

**F8 — slip (card N4).** "The trivial bound for S_χ … is ≍ XY²L^{2C}" asserts a lower bound that was not established.
The trivial count gives ≪ XY²L^{2C+O(1)}, with divisor-type losses from s being determined by (a, b, m, n, r).
- Fix: replace "≍" with "≪ … up to L^{O(1)}". The conclusion still stands: the saving must come from M_α.

**F9 — style (LWW slip missed; p. 64).** "χ = (χ1, …, χ6) ranges over all six Dirichlet characters modulo k" should
read "all 6-tuples of Dirichlet characters mod k". The card repeats the wording in its Criteria ("in the six characters
mod k").
- Fix: add it as S3 (wording) and correct the card's own phrase.

**F10 — style (LWW, p. 66, missed).** "ᾱ_r = α_r = μ(r)R_Z(r)" is false under the twist of p. 69: there
ᾱ_r = μR_Z(r)r^{-iv}w̄(r). It is harmless, because Prop. 2.2 / (2.11) are then applied at t − v.
- Fix: mention it under T4/T7.

**F11 — style (card N14, "implied constants depend on A, A0, C, δ and the bumps").** The list is incomplete. The
L-thresholds also depend on:
- a_1, …, a_K (the P_i are disjoint only "for sufficiently large x", and log P must lie in Lemma 5.2's range);
- A0 (k < exp(L^{1/10}) and Y > 8L^{3A0});
- C0 in the twisted case.

The constants do not depend on K except through these thresholds (the V_i cancel). Make explicit that A0 = A0(A′) comes
from Prop. 4.2 and that Prop. 5.3 is then applied with the same A′; this is non-circular, because Prop. 5.3 holds for
every fixed A0 and every A.

## What the card got right (verified)
- All the normalisation claims (N6, N7), the coprimality argument (N3), the exponent arithmetic (N10, N13, N14), and the
  injectivity and disjointness of the arcs (T1, T2). T3-T6 and S1-S2 are accurate. ("We" is capitalised on p. 69;
  "Rankin's trick" is just 1/Y ≤ 4/b.)
- Script items (A), (B)-POS, (C), (D), (E), (H)-POS are computed and meaningful at the stated, illustration-level scope.
  (C)'s closed form F for the shifted Gaussian is correct: (2π)^{-2}·(2π/√3)·exp(−(u² − uv + v²)/3)·e^{-i(uz0+vζ0)}.
  (D) does test the 1/X ↔ MN cancellation and the (YX)^{-iu} factor.
- The U-straddling remark for Section 5.3 is legitimate (p. 15). It is harmless here, since Lemma 5.1 and (2.5) allow
  I_M ⊊ (M, 2M].

## Counts
- error: **0**
- gap: **2** (F4, F6)
- overstatement: **3** (F1, F2, F3)
- slip: **3** (F5, F7, F8)
- style: **3** (F9, F10, F11)
- Genuine errors in LWW Section 5.2: **0** (two minor LWW wording/consistency slips, F9 and F10).

## Verdict on the classification
"Proved here relative to the listed inputs; no error in LWW" is **upheld for the mathematics**, provided that:
- (a) the input list adds (2.11) (p. 6) and the p. 4 definitions, plus Lemma 5.2's two implicit hypotheses (F4-F6);
- (b) the computation claims are toned down: 18 NEGs of which 15 are genuinely computed and non-tautological; (G) is
  bookkeeping; (F)'s λ-tests are marginal, and the true order is √λ (F1-F3).

Nothing found affects (5.6).
