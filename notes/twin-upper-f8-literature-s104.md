# F8 window: adversarial literature check (Session 104, 13 Dec 2026)

**Question.** Is there an open-access theorem that bounds
Σ_{p₁,p₂} c(p₁,p₂) Σ_d λ(d) r(A, p₁p₂d), with A = {p + 2 : p ≤ x} and r(A, q) = π(x; q, −2) − π(x)/φ(q), at a
level D > x^{1/2}? Here p₁ = x^t ≥ p₂ = x^u, t + 4u > 1, t ≤ τ₂ ≈ 0.21 (so u > 0.198 and t + u ∈ (0.398, 0.42]),
c is bounded, and λ is the linear upper-bound sieve weight of level D/(p₁p₂), supported on D⁺(D/(p₁p₂)).
The method uses D = x^{θ(t)}, and θ(t) = (2 − t)/3 ≈ 0.597 in 2021.

**Sources opened.** These are the arXiv PDFs, downloaded with curl and read with pdftotext:
- Maynard I (2006.06572v?, 102 pp.);
- Maynard II (2006.07088v1, 26 pp.);
- Maynard III (2006.08250, 79 pp.);
- Lichtman (2211.09641v1, 27 pp.).

All four downloads succeeded. The page numbers below are the arXiv page numbers. I did **not** check where or whether these
papers appeared in journals.

**Not opened.** I did not try any paywalled host, so there are no errors to record. That leaves unread:
- BFI I and II (Acta 1986, Math. Ann. 1987);
- Iwaniec 1980;
- Fouvry, Fouvry–Grupp;
- Drappeau (Compositio 2015);
- Polymath 8a.

Statements of BFI Thm 10, BFI Thm 8 and Zhang/Polymath appear below only as quoted in Maynard I/II and Lichtman 2022.

## 1. Candidate theorems

**(a) Maynard I, Thm 1.1 (p. 3). Literature (opened).** Let a ∈ Z and ε > 0, and let Q₁, Q₂ satisfy
- (1.3) Q₁Q₂² < x^{1−100ε},
- (1.4) Q₁¹²Q₂⁷ < x^{4−100ε},
- (1.5) Q₁²⁰Q₂¹⁹ < x^{10−100ε}.

Then Σ_{q₁≤Q₁, (q₁,a)=1} Σ_{q₂≤Q₂, (q₂,a)=1} |π(x; q₁q₂, a) − π(x)/φ(q₁q₂)| ≪_{a,ε,A} x/(log x)^A.

The error is taken with **absolute values**, so there are no conditions on the coefficients. The maximum of
Q₁Q₂ is x^{11/21}, at (Q₁, Q₂) = (x^{1/21}, x^{10/21}) (Cor. 1.4, p. 4). Condition (1.4) gives Q₁ < x^{1/10}, so
the "convenient factor" q₁ can never contain p₁ or p₂.

**Application. Proved here** (a short reduction, not a new estimate). Set D = x^{11/21−200ε},
Q₁ = x^{1/21−100ε} and Q₂ = x^{10/21−100ε}; then (1.3)–(1.5) hold. Every d ∈ D⁺(D′), with D′ = D/(p₁p₂),
factors as d = d₁d₂ with d₁ ≤ Q₁ and d₂ ≤ D′/Q₁. This is Iwaniec's factorisation property, quoted in Maynard II,
p. 23. If D′ < Q₁, take d₁ = d. Then q₁ = d₁ ≤ Q₁ and q₂ = p₁p₂d₂ ≤ D/Q₁ = Q₂.

The hypotheses check as follows:
- *Residue.* (q, 2) = 1, because the twin sieve uses odd primes only, and a = −2 is fixed.
- *Multiplicity.* Each (q₁, q₂) has at most τ₃(q₂) preimages (p₁, p₂, d). Cauchy–Schwarz with the trivial bound
  |r(A, q)| ≪ x/φ(q) costs only a power of log, against the (log x)^{−A} saving.
- *Ranges.* t + u ≤ 0.42 < 10/21, so q₂ can always hold p₁p₂.

**So Maynard I covers the whole window term at level 11/21 − ε, uniformly in (t, u).** It cannot give more for
these moduli: 11/21 is the maximum of Q₁Q₂ under (1.3)–(1.5).

**(b) Maynard II, Thm A (= BFI Thm 10, quoted p. 2), Def. 1. Literature (opened).** Λ is well-factorable of
level Q ≤ x^{4/7−ε}: for every Q = Q₁Q₂, Λ = γ⁽¹⁾ ⋆ γ⁽²⁾ with 1-bounded γ⁽ⁱ⁾ supported on q ≤ Qᵢ.

*Proved here.* Suppose c(p₁,p₂)λ(d) is well-factorable of level Q = x^Q. Take Q₁ = x^a with a ∈ (Q − t − u, u).
- Then p₁, p₂ > Q₁, so neither prime can go into γ⁽¹⁾.
- So both go into γ⁽²⁾, which needs Q − a ≥ t + u. That contradicts the choice of a.
- The interval for a is empty only when Q ≥ t + 2u. The condition Q ≥ 2t is implied, since 2u ≥ t.
- Conversely, Q ≥ t + 2u suffices, by Iwaniec's factorisation of λ at level Q/(p₁p₂).

In the window, t + 2u > 1/2 + t/2 > 3/5 > 4/7, since t + 4u > 1 and t > 1/5.

**Verdict: BFI Thm 10 does not apply at any level.** The obstruction depends on t and u, not on D. The note's
claim "plain well-factorability needs Q ≥ t + 2u" is **confirmed**.

**(c) Maynard II, Thm 1.1 (p. 2): triply well-factorable, level x^{3/5−ε}. Literature (opened).**
- A triply well-factorable weight, with Q₃ = 1, is well-factorable.
- By (b), it would need Q ≥ t + 2u > 3/5. **Does not apply.**

**Maynard II, Thm 1.2 (p. 3). Literature (opened).**
- It is stated only for the weights λ⁺ themselves, at level x^{7/12−ε}.
- It does not cover a weight of the form "fixed primes p₁p₂ times λ".

**Maynard II, Prop. 8.2 (p. 19). Literature (opened).**
- It does allow arbitrary 1-bounded γ_{q₁}λ_{q₂}ν_{q₃}, so p₁, p₂ could sit in any slot.
- Its conditions are Q₁ < N x^{−ε}, N²Q₂Q₃² < x^{1−8ε}, N²Q₁Q₂⁴Q₃³ < x^{2−15ε} and N Q₁Q₂⁵Q₃² < x^{2−15ε}.
- These are exactly the shape of our window lemma (S102 §2). The lemma's proof uses only the first, second and
  fourth conditions, so the factorisation is impossible for N in ((1 − t − 2u)/2, u). *Proved here* (re-check of the
  lemma against this statement).
- The proof of Thm 1.1 (p. 8) needs Prop. 5.1 for every N ∈ [x^ε, x^{2/5}], or else Prop. 5.2, which needs
  Q ≤ x^{2/3−ε}/M.
- For the Heath-Brown configuration (x^λ, x^{(1−λ)/2}, x^{(1−λ)/2}), Prop. 5.2 gives only x^{2/3−λ} < x^{1/2}.
  **No rescue.**

**(d) Maynard III. Literature (opened).**
- Thm 1.1 (p. 3) is uniform in a, but its error is only O(δπ(x)), with Q₁ ≤ x^{1/10−3δ}.
- Thm 1.2 (p. 3) needs δ < 1/1000, so its level is ≤ x^{0.501}.
- Thm 1.3 is a *minorant* for primes, which is useless for an upper bound.
- **Weaker than (a).**

**(e) Lichtman 2022, Thm 1.4 (p. 2). Literature (opened).** Let Q, R, S satisfy QR < x^{1/2+ε}, QS² < x^{1/2−2ε}
and S² < R < x^{1/32−ε}. Then, with coefficients |λ_q|, |ν_r|, |η_s|, |µ_t| ≤ τ^{B₀},
Σ_{q≤Q, r≤R, s,t≤S} λ_qν_rη_sµ_t [π(x; qrst, a) − π(x)/φ(qrst)] ≪ x/(log x)^A.

- The level goes up to x^{17/32−ε}, with (Q, R, S) = (x^{15/32+2ε}, x^{1/32−ε}, x^{1/64−2ε}).
- To exceed level x^{1/2}, every d would have to split as d₀·r·s·t with r ≤ R and s, t ≤ S. Since R < x^{1/32},
  the product r·s·t has to be close to x^{1/16}.
- The coefficients must be *products* (a quadrilinear form), so λ must be a finite sum of 4-fold convolutions.
- *Proved here: this fails for part of the support.* Take d = p′₁p′₂ ∈ D⁺(D′) with p′₁ ≈ p′₂ ≈ D′^{1/3}, where
  D′ = x^{δ′} and δ′ = θ − t − u ≤ 0.13.
  - Here D′^{1/3} > x^{1/32}, so nothing can go into r, s or t.
  - q = p₁p₂d ≈ x^{θ−δ′/3} would then need to be ≤ Q = x^{θ−1/16}, i.e. δ′ ≥ 3/16. That is false.
- **So Thm 1.4 covers only the part of λ supported on d with enough small prime factors.** The remaining part
  falls back to (a). As a black box it is *partial*, and the uniform level stays 11/21.
- Lichtman notes (p. 2): "the shifted primes problem appears too rigid for [Maynard II, Thm 1.1]".

**(f) Quoted only, not opened. Literature (secondhand).**
- *BFI Thm 8* (via Lichtman 2022, p. 3): level 29/56 < 11/21. Weaker than (a).
- *Zhang/Polymath, Maynard I Thm C* (p. 4): needs every p | q to satisfy p ≤ x^η. This fails here, since
  p₁, p₂ ≈ x^{0.2}, and the level x^{1/2+7/300} < x^{11/21} anyway.
- *Drappeau 2015*: concerns smooth *integers n*, not smooth moduli. Maynard II, p. 3, says it gives no benefit
  beyond x^{3/5}. Not relevant.

## 2. Sharper repair cost at level 11/21 (Computed, float)

The window terms are repaired at level 11/21 − ε instead of 1/2. The bound F(s) = 2e^γ/s is still valid for s ≤ 3,
including s < 1 by monotonicity, as in the S102 audit.

- **2021 G₅ window term.** The cost is (2/5)∫_{0.2}^{0.20867}∫_{(1−t)/4}^{t}[1/(L − t − u) − 1/(θ(t) − t − u)]
  du dt/(tu). This is scipy dblquad in the scratchpad script cost2021.py, and it reproduces 2.5359e-3 at L = 1/2.
  - L = 11/21: **ΔC = 1.525e-3**.
  - For reference, L = 17/32 would give 1.289e-3. That level is not available uniformly; see (e).
  - The 2021 margin is 4.4e-4, so **3.3 is still not recovered** by a black-box repair. The constant becomes
    ≈ 3.3011 with the 2021 parameters (6.21).
- **2023 / Pascadi.** These are the S102 corner terms at level 11/21. I ran a scratchpad copy of
  code/explore/f8_corner_cost.py with `min(lev, 11/21)`. Its result is: see §2a below.

## 3. Verdict and first unresolved implication

- **Partially.** Maynard I, Thm 1.1 (open access, arXiv; the error is taken with absolute values) covers the window
  moduli at level 11/21 − ε, for all (t, u) in the window. This is a valid black-box repair, *Proved here* modulo
  the theorem.
- No opened theorem reaches the method's level θ(t) ≈ 0.597 (2021), or 0.59–0.6 in 2023/Pascadi, for these moduli.
  - BFI 4/7 and Maynard II 3/5 fail for structural reasons: Q ≥ t + 2u, and the window lemma.
  - Lichtman 2022's 17/32 applies only to part of the sieve support.
- **First unresolved implication (Open).** Does a Type II estimate exist for N = x^λ with
  λ ∈ ((1 − t − 2u)/2, u), with moduli p₁p₂d (d well-factorable), at a level above 11/21?
  - One could combine Maynard I's absolute-value Type II (Prop. 7.1, p. 13, with Q₁Q₂² < x, Q₁¹²Q₂⁷ < x⁴) with
    Lichtman's (3.7) factorisations outside the window.
  - That would need a new argument, so it is not a literature citation. Even then, the 2021 target 3.3 needs the
    window cost to fall below 4.4e-4.
  - The clean alternative stays the gap-free re-tune (τ₂ = 1/5, S102 §5).
