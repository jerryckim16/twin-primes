# F8 repair: Maynard I's level 11/21, plus a τ₂ re-tune, recovers the refereed 3.3 (Session 104, 13 Dec 2026)

**Labels.**
- The literature reading is *Literature*. Maynard I (arXiv:2006.06572), Thm 1.1 and Cor. 1.4, was opened by the
  helper, by the main session (p. 3) and by the auditor.
- The reduction to Maynard I (§2) is *Proved here*: a short black-box argument, possibly folklore.
- All constants are *Computed (float)*: two programs for G and I, and two independent codes for the repair cost.
  Nothing is interval-certified.

**Status.**
- This optimises the parameters of someone else's method, and every analytic input is unverified by us.
- It is presumed wrong until fully checked and **needs outside expert review**.
- Upper bounds only. It says nothing about whether twin primes exist; the twin prime conjecture is open.

Files:
- notes/twin-upper-f8-literature-s104.md (helper's literature check);
- notes/twin-upper-f8-repair-audit-s104.md (fresh-context audit: **holds with two minor repairs**);
- code/explore/f8_repair2021_s104.py, code/explore/f8_cost_level_s104.py, code/explore/f8_corner_cost_level.py;
- code/explore/twin_upper_retune2021_wu.py (RETUNE_REPAIR=1);
- code/explore/p1_2021_point_s104.py;
- code/explore/audit_s104/ (the auditor's own scripts);
- runs/s104/.

## 1. What the literature gives (Literature, opened)

- **Maynard I, Thm 1.1 (p. 3).** If Q₁Q₂² < x^{1−100ε}, Q₁¹²Q₂⁷ < x^{4−100ε} and Q₁²⁰Q₂¹⁹ < x^{10−100ε}, then
  Σ_{q₁≤Q₁, q₂≤Q₂, (q₁q₂,a)=1} |π(x; q₁q₂, a) − π(x)/φ(q₁q₂)| ≪ x(log x)^{−A}.
  - The error is taken with absolute values, so no coefficient conditions are needed.
  - q₁ and q₂ need not be coprime to each other.
  - At (Q₁, Q₂) = (x^{1/21}, x^{10/21}) the level is x^{11/21} (Cor. 1.4).
- **No opened theorem reaches the method's level** θ(t) ≈ 0.597 for the window moduli:
  - BFI's 4/7 (as quoted) and Maynard II's 3/5 fail for structural reasons: they need Q ≥ t + 2u.
  - Lichtman 2022's 17/32 covers only part of the sieve support.

  The helper's note has the details.

## 2. The repair (Proved here, modulo Maynard I)

- On the non-well-factorable part {t ∈ (1/5, τ₂], u ∈ [(1−2t)/3, t]} of G₅'s 2-d term (Lichtman 2021,
  Lemma 6.2, p. 29), replace the level θ(t) = (2−t)/3 by L = 11/21 − ε.
- Write d ∈ D⁺(D/(p₁p₂)) as d₁d₂ with d₁ ≤ x^{1/21}, using the classical Rosser weights (audit repair 1). Then
  q₁ = d₁ and q₂ = p₁p₂d₂ ≤ x^{10/21}.
- The map (p₁, p₂, d) → (q₁, q₂) is injective, because p₁p₂ is the x^{ρ′}-rough part of q₂.
- Main term: F((L−t−u)/ρ′) with s ∈ [0.94, 1.07]. F(s) = 2e^γ/s, which is valid for s < 1 by monotonicity.
- Cost in C:

  R(τ₂) = (2/5) ∫∫ [1/(L−t−u) − 1/(θ(t)−t−u)] du dt/(tu).

  | τ₂ | R(τ₂), full region, L = 11/21 | K only, L = 11/21 | full region, L = 1/2 |
  |---|---|---|---|
  | 0.201 | 2.58e-5 | 1.93e-5 | |
  | 0.2027 | 1.8927e-4 | 1.424e-4 | 3.09e-4 |
  | 0.20867 (printed) | 2.0117e-3 | 1.5247e-3 | 3.34e-3 |

  The mpmath values (f8_repair2021_s104.py) match the auditor's scipy values. The K-only value at L = 1/2 and 0.20867,
  2.5359e-3, reproduces S102.
- R grows like (τ₂ − 1/5)², while the gain from raising τ₂ is linear. So a τ₂ slightly above 1/5 is better than the
  gap-free τ₂ = 1/5.
- **Audit repair 2.** The ε-level 2-d terms of G₅ and G(1/5) also fall outside Prop. 5.4's hypothesis, on a tiny corner
  t + 2u > (3−ε)/5 with t ≤ 1/5. This corner exists at Lichtman's own parameters too.
  - There (1/2 − t − u)/ε ≥ 40, so F = 1 already at level 1/2, and the repair costs essentially nothing.
  - For the switched sets this step needs a standard Bombieri–Vinogradov theorem for products of primes, not Maynard I.

## 3. Numbers (Computed, float)

**Lichtman's printed parameters (6.21).** With the full repair, C ≈ 3.29956 + 0.00201 ≈ 3.30157 > 3.3.

**Re-tuned parameters.** (ρ, ρ′, τ₁, τ₂, τ₃, ε) = (0.27045, 0.12563, 0.16588, 0.2027, 0.24139, 0.002):

| quantity | Program 2 (indep engines) | Program 1 (S91 engines, text-substituted) |
|---|---|---|
| (6.22), no Wu | 3.300245 | 3.30024504 |
| (6.24), with Wu | 3.2994441 | 3.29944413 |
| + repair 1.8927e-4 | **3.2996334** | **3.29963339** |

- The Wu savings come from the same audited S91 code in both programs.
- The repair cost has been computed by two independent codes.
- The search (runs/s104/search2021_repair.jsonl) lowers this to 3.29958: see §4.

**Reading.**
- The F8 gap in the refereed proof, if it is real, appears to be **repairable at a cost the method can absorb**.
- With Maynard I's level 11/21 on the bad region and a re-tuned τ₂, the constant is about 3.29958 (§4). That is below the
  headline 3.3 with a float margin of about 4.2e-4.
- So the refereed statement π₂(x) ≤ 3.3 Π₂(x) would survive. Its proof as printed would still need the repair or the
  re-tune.
- This *downgrades* the significance of flag (c) S102: the probable gap remains, but its consequence for the headline
  seems nil.

## 4. Search result

- The pattern search ran with RETUNE_REPAIR=1 over (τ₂, ρ, ρ′, τ₁, τ₃), steps 0.002 → 0.0005. It was stopped by hand
  after iteration 6, while gains were about 1e-5 per iteration.
- Best point: (ρ, ρ′, τ₁, τ₂, τ₃, ε) = (0.27095, 0.12513, 0.16488, 0.2032, 0.24139, 0.002).

| quantity | value |
|---|---|
| C(6.22), no Wu | 3.30013097 |
| Wu savings | 8.206e-4 |
| repair R(0.2032) | 2.665e-4 |
| **C, Program 2** | **3.29957687** |
| C, Program 1 (runs/s104/p1_final/result.json) | 3.29957687 (agrees to 8e-11) |

- The margin below 3.3 is 4.2e-4. That is about the same as Lichtman's own printed margin (3.3 − 3.29956), now with
  the repair included.
- The search is local, so a lower value may exist.

## 5. What is not checked

- Interval certificates for the 2021 setting. There is no full 2021 certifier yet: the 2023 / θ = 0 certifiers would
  need text-substituted 2021 versions.
- The refereed status of Maynard I. The repaired bound inherits its status.
- Lichtman's argument on the well-factorable part; Wu's H-table.
- Whether a sharper Type II argument covers the window at level θ(t). That would make even the printed parameters
  fine.
- 2023 / Pascadi: the same repair at level 11/21 on the window costs +3.00e-3 at Pascadi's printed θ = 0 parameters
  (runs/s104/f8_corner_cost_L0.523810.json; it was 4.93e-3 at level 1/2). This is still above 3.203. The S103 gap-free
  certificate (3.19365) is unaffected.
