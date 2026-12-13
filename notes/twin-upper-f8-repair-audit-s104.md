# F8 repair (S104): fresh-context adversarial audit

**Verdict: holds, with two minor repairs (findings 6, 7).** The level-11/21 repair of the non-D^well part of the 2021
G5 term is a valid black-box argument modulo Maynard I Thm 1.1. Its cost is reproduced independently. At the S104
point, C = 3.29944413 + 1.8927e-4 = 3.29963339 (Computed, float, not interval-certified) is consistent with every
check I could make. This is parameter optimisation of others' method. It is presumed wrong until an outside expert
reviews it.

**Sources.** Opened by curl from arXiv and read with pdftotext:
- Maynard I, 2006.06572v2;
- Lichtman, 2109.02851v2, §§3, 5, 6;
- Wu, 0705.1652, Lemma 4.2.

Nothing was blocked, and I accessed no paywalled host.

## Findings

1. **Maynard I, Thm 1.1 statement (p. 3): holds.**
   - Hypotheses: (1.3) Q₁Q₂² < x^{1−100ε}, (1.4) Q₁¹²Q₂⁷ < x^{4−100ε}, (1.5) Q₁²⁰Q₂¹⁹ < x^{10−100ε}.
   - The sum runs over *all* q₁ ≤ Q₁ and q₂ ≤ Q₂ with (q₁,a) = (q₂,a) = 1. It takes absolute values, and it
     imposes no coprimality between q₁ and q₂ and no conditions on coefficients.
   - With Q₁ = x^{1/21−100ε} and Q₂ = x^{10/21−100ε}, the exponents are 1 − 300ε, 82/21 − 1900ε and 10 − 3900ε,
     so all three conditions hold.
   - Here a = −2, so the moduli must be odd. Lichtman's sums carry (d,a) = 1 (Prop. 5.4), and 2 cannot be a
     sieving prime for A = {p+2}: |A₂| = 1 while |A|/φ(2) = |A|. So V(z) and S₂ are over odd primes, and
     p₁, p₂ ≥ x^{ρ′} are odd. Residue, ranges and absolute values are all fine.

2. **Factorisation of the sieve support: holds for every d.**
   - Lichtman (3.1)–(3.2) gives D⁺(D′) ⊂ D^well(D′), where p₁⋯p_{l−1}p_l² ≤ D′.
   - *Proved here* (greedy argument). Put the primes of d, in decreasing order, into d₁ while d₁ stays ≤ D₁, and
     otherwise into d₂. If some p_l fits in neither, then p₁⋯p_{l−1}p_l² > D₁D₂ = D′, a contradiction. This works
     for any D₁D₂ = D′, and d₁ = d covers D₁ ≥ D′.
   - On the repair region, D′ = x^{L−t−u} ≥ x^{0.118} > Q₁, so the case D′ < Q₁ never arises. Even if it did,
     q₂ = p₁p₂ ≤ x^{2τ₂} < Q₂.
   - Caveat: Iwaniec's λ̃⁺ (5.17) is supported only in D^well(D^{1+τ}). The repair should use the classical Rosser
     weights μ·1_{D⁺}, with |λ| ≤ 1, on these (p₁,p₂). Absolute values make well-factorable *weights* unnecessary,
     and only the support matters. Severity: **low** (a wording point).

3. **Multiplicity: holds, and it is simpler than claimed.** The map (p₁,p₂,c) ↦ (q₁,q₂) = (d₁, p₁p₂d₂) is
   *injective*, because p₁p₂ is exactly the x^{ρ′}-rough part of q₂. Cauchy–Schwarz is not needed. Info.

4. **Remainder shape and main term: holds.**
   - Each S(A_{p₁p₂}, x^{ρ′}) is bounded separately by a linear upper sieve of level D′ = x^L/(p₁p₂) on
     A_{p₁p₂}, with X = |A|g(p₁p₂). The remainder is Σ_{p₁,p₂}Σ_{c∈D⁺(D′), c|P(x^{ρ′})} |r(A, p₁p₂c)|, which is
     exactly Maynard's quantity after finding 2.
   - The linear-sieve hypothesis holds for g(p) = 1/(p−1) with p odd.
   - Here s = (L−t−u)/ρ′ ∈ [0.943, 1.07] at τ₂ = 0.2027. For s < 1, S(A′,z) ≤ S(A′,D′) ≤ XV(D′)F(1) =
     XV(z)·2e^γ/s, so the old s ∈ [1.54, ...] and the new s both lie in the 2e^γ/s range.
   - Normalisation: Γ₅ ≲ (Π/e^γ)G₅ (6.14)–(6.16), and C = ΣG/(5e^γ) (6.7). The cost is therefore
     (2/5)∬[1/(L−t−u) − 1/(θ−t−u)] du dt/(tu), and it is independent of ρ′. **The repo formula is right.**

5. **Independent cost: holds.** Own scipy dblquad code (scratchpad ref/cost.py), with L = 11/21 and region
   u ∈ [(1−2t)/3, t]:

   | τ₂ | full region, L = 11/21 | K only, L = 11/21 | full region, L = 1/2 |
   |---|---|---|---|
   | 0.2027 | 1.892658e-4 (repo: 1.8927e-4) | 1.4239e-4 | 3.0943e-4 |
   | 0.20867 | 2.011665e-3 | 1.5247e-3 | 3.3371e-3 |

   - At Lichtman's own parameters, the repaired constant is 3.299552 + 0.002012 ≈ 3.30156 > 3.3. So **3.3 is
     recovered only through the re-tune**, not at (6.21).
   - At the S104 point I also recomputed G₆ independently: 0.76883945, equal to the repo value. I also confirmed
     that C622 and C624 assemble correctly from the stored G, ΣI and G(1/5).
   - The "two programs" share FR.R, so they were not independent on the repair. My computation fills that gap.

6. **"Only G5" (s102 §3): correct for t > 1/5 and for K, but incomplete for the full non-D^well region.**
   Severity: **low**, numerically about 0.
   - At τ₂ = 0.2027, the following meet D^well:
     - G₆: needs τ₃ < (2/3 − 2τ₁)·3/4 = 0.25118; τ₃ = 0.24139, and the driver asserts this.
     - G₈'s t > 1/5 term: t + 2u ≤ 0.5345 < θ.
     - G(τ₂), G₂ and G₄ (u ≤ ρ′): ρ + 2ρ′ = 0.5217 < θ(ρ) = 0.5765.
   - But the ε-level 2-d terms of G₅ (first term) and of **G(1/5)** (the switched sets B, Cor. 5.6) use
     (D₁,D₂) ∈ D^well at the fixed level θ_ǫ = (3−ǫ)/5 = 0.5996. This fails on the corner
     {u ≤ t ≤ 1/5, t + 2u > 0.5996}, of area about 1.3e-8, which contributes about 2e-5 to C.
   - This corner lies outside K, and it exists at Lichtman's parameters too, independently of τ₂.
   - Repair: use level 1/2 there. For A this is Bombieri–Vinogradov. For B it is a BV-type theorem for products of
     primes, which is standard but **not** Maynard I verbatim. Then s ≥ 50 and F = 1 to double precision, so the
     cost is about 0.
   - The analogous 3-d corners (t + 2u ≥ θ(t,u,v) − ε′) have measure → 0 as ε′ → 0.

7. **Wu and the four-prime m = 1 switching: hold at τ₂ = 0.2027.**
   - Wu Lemma 4.2 (wu p. 17) needs only 1 ≤ s ≤ κ₃ < κ₂ < κ₁ ≤ s′ ≤ 10, which is an ordering.
   - Lemma 6.4 refines only G₂ at t ≥ 1/4. Its conditions involve ρ and ρ′, not τ₂: ρ + 2ρ′ < θ(ρ), and
     θ(ρ) ≥ 4/7 because ρ < 2/7.
   - m = 1 forcing: 5τ₂ = 1.0135 ≥ 1 (Γ₁₆–₁₈), τ₁ + 4τ₃ > 1 (Γ₁₉), and τ₂ + 5τ₃ > 1. The driver asserts these.
     The margin 5τ₂ − 1 = 0.0135 is small, so any search must keep τ₂ ≥ 1/5.

8. **Status of the input: caveat, medium.** Maynard I is cited as an arXiv preprint, v2 of 5 Apr 2021. I did not
   check whether it has been refereed. The repaired 2021 bound inherits that status, in addition to the existing
   reliance on Maynard II.

## Not checked

- Lichtman's own D^well-part argument (Cor. 3.8 / (3.7)).
- The repo's G₁–G₅, G₇, G₈, I and δ engines at the new point. Only G₆, the repair term and the assembly were
  recomputed.
- Whether a BV-type level-1/2 result for B is written down in an open source in exactly the needed form
  (finding 6).
- Any interval certificate.
- The still-running search.
