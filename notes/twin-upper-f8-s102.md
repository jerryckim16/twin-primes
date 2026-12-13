# F8: well-factorability of p₁p₂ in Lichtman's twin upper-bound method (Session 102, 12 Dec 2026)

**Label.** The window obstruction (§2) is *Proved here* (elementary; checked by an exact LP script).
The costs and gap-free constants (§4, §5) are *Computed (float)*, from the audited Program 2 engines, and are not
interval-certified. The reading of the sources (§1, §3) is *Literature*: the sources were opened this run.

**Status.** Presumed wrong until a fresh-context adversarial audit (notes/twin-upper-f8-window-audit.md) and outside
expert review. Upper bounds for π₂ are not blocked by parity, and nothing here bears on whether twin primes exist.
The twin prime conjecture is open.

## 1. The question (S101 audit, finding F8)

- Lichtman's level-of-distribution results for linear-sieve remainders have this shape:
  - 2021 (arXiv:2109.02851v2): Prop. 5.4, via Prop. 3.3, Cor. 3.8 and the conditions (3.7);
  - 2023 (arXiv:2309.08522v1): Prop. 6.6, via Prop. 6.1, Lemma 6.3 and Prop. 5.2.
- Both are stated for prime vectors in D^well (5.18 / 6.11), i.e. p₁ < D^{1/2} and p₁p₂² < D, and so on.
- Both proofs need, **for every** N ∈ [x^δ, x^{1/3}] (the Type II variable), a factorisation d = d₁d₂d₃ with
  - d₁ ≤ N x^{−δ},
  - N²d₂d₃² ≤ x^{1−δ},
  - N d₁ d₂⁵ d₃² ≤ x^{2−δ},
  - and one θ-dependent condition.

  See 2021 Prop. 3.3, where N is arbitrary in that range, and 2023 Prop. 6.1 with A = Nx^{−δ} and Prop. 5.2.
- Question: in the twin upper-bound computations, are these propositions applied to b = p₁p₂ with p₁p₂² ≥ D?

## 2. The window obstruction (Proved here; elementary)

**Lemma.** Let p₁ = x^t ≥ p₂ = x^u be primes with t + u > 2/5 and t + 4u > 1. Put N = x^λ with
(1 − t − 2u)/2 < λ < u. Then no modulus d divisible by p₁p₂ has a factorisation d = d₁d₂d₃ with d₁ ≤ N,
N²d₂d₃² ≤ x and N d₁ d₂⁵ d₃² ≤ x².

**Proof.**
1. Since p₁ ≥ p₂ > N ≥ d₁, neither prime divides d₁.
2. If both primes divide d₂, then N d₁ d₂⁵ d₃² ≥ x^{5(t+u)} > x².
3. If both divide d₃, then N²d₂d₃² ≥ x^{2λ+2t+2u} > x, since 2t + 2u > t + 2u > 1 − 2λ.
4. Otherwise one prime divides d₂ and the other d₃. Then N²d₂d₃² ≥ x^{2λ + min(t+2u, 2t+u)} = x^{2λ+t+2u} > x. ∎

**Consequences.**
- The obstruction does not depend on the level D, on the rest of d, or on θ: the θ-condition only adds
  constraints.
- So for terms whose two largest primes lie in K = {u ≤ t, t + 4u > 1} (K needs t > 1/5), these propositions give
  no level above 1/2 by their method of proof.
- The window has width (t + 4u − 1)/2, at most about 0.02 here. N in it cannot always be avoided. Example: a
  Heath-Brown configuration (x^λ, x^{0.4}, x^{0.4}) with λ in the window has no subproduct in [x^ε, x^{1/3}] other
  than x^λ, and Prop. 3.2 (2023) needs Q ≤ x^{2/3−λ} < x^{1/2}.
- Plain well-factorability of level Q (BFI) needs Q ≥ t + 2u > 3/5 for such moduli. So the 4/7 theorem does not
  apply either.

**Check.** code/explore/f8_corner_lp.py computes the feasible λ-set by exact elimination over all placements of the
primes. At (t, u) = (0.201, 0.2), the infeasible λ-set at every level tested from 0.401 to 0.6015 contains
[0.1995, 0.19998]. It agrees with scipy's LP at (0.18, 0.17), where the maximal level is 5/8.

## 3. Where the method applies the propositions inside K (Literature, read this run)

- **2021, refereed (ANT).**
  - Lemma 6.2: Γ₅ = Σ_{x^{ρ′} ≤ p₁ < p₂ < x^{τ₂}} S(A_{p₁p₂}, x^{ρ′}). Here p₁ < p₂; we write t for the larger prime.
  - G₅ (p. 29) contains (1/ρ′) ∫_{1/5}^{τ₂} ∫_{ρ′}^{t} F((θ(t) − t − u)/ρ′) dt du/(tu), with θ(t) = (2 − t)/3 for
    t > 1/5 (3.14) and τ₂ = 0.20867 (6.21).
  - On {2t + 3u ≥ 1} we have t + 2u ≥ θ(t): the vector is not in D^well, and Prop. 5.4 is applied outside its
    hypothesis.
  - On the smaller set K the window obstruction holds.
  - No other 2021 term has two primes in K: G(c) and G₀ have t ≤ 1/5; G₆, G₈ and H₂ have u ≤ τ₁ or u ≤ ρ′.
- **2023 preprint (θ = 7/32) and Pascadi 2025 (θ = 0).**
  - With µ = 0.210 > 1/5, the following terms reach K:
    - the 3-d f-terms of G(µ) (domain TC) and of G₅ (T5);
    - the 2-d term of G₅ over t ∈ [µ, τ₂].
  - Their ε-level 2-d F-terms are unaffected numerically: (1/2 − t − u)/ε ≥ 40, so F = 1 to double precision.

## 4. Cost of a crude valid repair (Computed, float; runs/s102/f8_corner_cost.json, code/explore/f8_corner_cost.py)

Repair: use level 1/2 (Bombieri-Vinogradov, which holds for any bounded weights) on the terms with two primes in K.
For the 2021 G₅ term, F(s) = 2e^γ/s is used for s ≤ 3, including s < 1, by monotonicity of S(A, z) in z.

| setting | ΔC of the repair | margin of the stated constant |
|---|---|---|
| 2021 refereed, (6.21) | +2.54e-3 (window region only) | 3.3 − 3.29956 = 4.4e-4 |
| Pascadi θ = 0, printed | +4.93e-3 | 3.203 − 3.20267 = 3.3e-4 |
| Lichtman 2023 θ = 7/32, printed | +4.9e-3 (with ΣI ≈ 0.16) | 3.2290 stated, method gives 3.22905 |
| S101 re-tune θ = 0 (µ = 0.203) | +5.7e-4 | — |
| re-tune θ = 7/32 (µ = 0.199; M5 only) | +2.9e-4 | — |

The repair is crude: it lowers the level on the whole term. A sharper treatment of the window N might cost much
less. This table bounds the cost of the cheapest *standard* fix we know; it does not show that the true constant is
larger.

## 5. Gap-free parameters (Computed, float)

- Every two-prime term avoids K exactly when no integration range lets both of its two largest primes exceed 1/5
  with t + 4u > 1. For 2023/θ = 0 this holds if τ₂ ≤ 1/5 (so µ ≤ 1/5). For 2021 it holds if τ₂ = 1/5.
- With these choices the D^well hypotheses hold wherever the f-terms are positive (f(s) > 0 forces t + u + 3v < ϑ).
- G₆'s condition t + 2u < ϑ(t) is asserted in the drivers.

**τ₂ = 1/5 boundary.** At τ₂ = 1/5 exactly, the excluded sets have measure zero:
- the four-prime m = 1 forcing (5τ₂ ≥ 1) holds;
- t + 4u ≤ 1 holds on every two-prime range.

C is continuous in τ₂, so these values are limits of valid constants. With τ₂ < 1/5 the four-prime shortcut fails
(I₁₆ acquires m > 1 terms), and the driver rejects such points.

| setting (float, Program 2 engines) | parameters (ρ, τ₃, τ₂, µ, τ₁, ρ′) | C |
|---|---|---|
| 2021 refereed, (6.21) with τ₂ = 1/5, no Wu | 0.27195, 0.24589, 0.2, 1/5, 0.16288, 0.12313 | 3.3016119 |
| 2021, τ₂ = 1/5, searched (runs/s102/search2021_t2_02.jsonl), no Wu | 0.27045, 0.24139, 0.2, 1/5, 0.16588, 0.12563 | 3.3009223 |
| same, minus Wu savings 8.009e-4 (code/explore/wu_savings_2021.py at ρ = 0.27045) | | **≈ 3.30012** |
| same with ρ = 0.27195 (Wu savings 8.600e-4) | 0.27195, 0.24189, 0.2, 1/5, 0.16588, 0.12513 | 3.3009981 − 0.00086 ≈ 3.30014 |
| Pascadi θ = 0, printed with τ₂ = 0.2, µ = 0.1999 | 0.275, 0.24589, 0.2, 0.1999, 0.163, 0.12313 | 3.2042079 |
| θ = 0, gap-free, searched (runs/s102/search0_gapfree.jsonl) | 0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113 | **3.1936554** |

**Readings.**
- **2021.** Our searches found no gap-free parameters reaching 3.3. The best is about 3.30012, 1.2e-4 above. This
  is a local pattern search, with the Wu term added afterwards and depending only on ρ. A joint search, or other
  values of µ ≤ 1/5, might close 1.2e-4. **Not established either way.**
- **θ = 0.** The gap-free re-tune gives 3.19366, below both Pascadi's 3.203 and the S101 value 3.19440. Freeing ρ′
  (from 0.12313 to 0.13113) more than pays for τ₂ = 1/5. So, under Pascadi's claimed inputs, a constant below 3.203
  exists that avoids the gap (float only).
- **Independent check.** Program 1 re-evaluation at the θ = 0 gap-free optimum: see §5a.


## 5a. Independent re-evaluation of the θ = 0 gap-free point

- Program 1 (code/explore/twin_upper_retune_p1.py: Program 1 G's, the S91 helper's I-terms, Monte Carlo δ's) gives
  C = 3.1936552 (MC s.e. 1.7e-6) at (0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113, ε = 0.002).
- Program 2 gives 3.1936554, so the two agree to 2e-7. Output: runs/s102/p1_gapfree.json.
- Float only. This is not an interval certificate.

## 5b. Interval certificate at the θ = 0 gap-free point (Session 103, 13 Dec 2026)

- Certifier copies code/twinupper/*_s103.py (text substitution of the six parameters into the audited *_s101.py
  copies); jobs runs/s103/cert/jobs.txt (~70 min on 3 cores); assembly `python3 assemble_retune_s103.py` from
  code/twinupper, output runs/s103/cert/assemble_retune_s103.out.
- Result (Computed, interval; every input an arb enclosure): at (ρ, τ₃, τ₂, µ, τ₁, ρ′, ε) =
  (0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113, 0.002), **C ∈ [3.19364791, 3.19366288]**. Float Program 2: 3.19365536
  (inside); Program 1: 3.19365525 (inside).
- Fresh-context computation audit (notes/twin-upper-gapfree-cert-audit-s103.md): **holds**, no repair. Its two
  robustness items are applied (assembler checks 5τ₂ ≥ 1; W allowance margin noted). It also found that the S91
  helper's float I-engine (code/twinupper/indep/indep_In.py) is off by ~8e-8 in I₉ at this point (the certificate
  and an independent scipy evaluation agree to 3e-13); this affected only the float cross-check of §5a.
- Scope: conditional on the unverified analytic inputs (Pascadi Thm 5.4 at θ = 0, Lichtman Prop. 7.1 and (7.10),
  Wu's H-table) and on the reading of §5 that τ₂ = 1/5 avoids the F8 window (range-level check re-done by the audit).
  Parameter optimisation of others' method; presumed wrong until checked; needs outside expert review.

## 6. What is not checked

- Whether a sharper argument covers the window N:
  - another Type II estimate;
  - a different combinatorial decomposition;
  - BFI-type results for moduli with a fixed factor p₁p₂.

  This is the first unresolved implication, and it is a question for an expert.
- The analytic inputs, as before.
- No interval certificate at the 2021 gap-free point (the θ = 0 point is certified in §5b).
