# Pilot: recomputing Lichtman's twin-prime upper-bound constant 3.29956 (float64, two programs)

Session 91 (11:34 AM CT research run, 8 Dec 2026). This refines the 14 Dec review material
(notes/proposals-2026-12-14.md §3; scoping in notes/twin-upper-constant-scoping.md). It is a **pilot**: floating-point,
**not a certificate**. The twin prime conjecture is open. This concerns the *upper* bound
π₂(x) ≤ (C + o(1))·2Π₂x/log²x, which the parity barrier does not block.

Source: J. D. Lichtman, arXiv:2109.02851v2 (SHA-256 9abce2d6…3d0f07f0), §6.1-6.3 and the table on p.35. Published in
Algebra Number Theory 19(1) (2025); only the arXiv version was read. Ancillary files on arXiv v1 (openly downloadable
from arxiv.org/src/2109.02851v1/anc/): LinearTwin.nb (481 093 bytes) and SieveFunctions.m (Diamond-Halberstam-Galway
2009 package). We read the notebook as text and did not run it. Neither file is committed here.

## 1. What was recomputed (Program 1, main session: code/twinupper/)
- `sieve_functions.py`: F, f (linear sieve) and the Buchstab ω are built per unit interval as degree-48 Chebyshev
  series, from the delay-differential equations. Closed-form spot checks agree to 1e-15.
- `lichtman_In.py`: I₉..I₁₉ by nested quadrature. The innermost variable uses Gauss-Legendre split at the kinks of ω.
  A second variable order (`/tmp` script, same ω) agrees to 1e-12 on I₉, I₁₀ and I₁₄.
- `lichtman_Gn.py` and `lichtman_Gn_part.py`: G(c), G₀..G₈ and G₂^Wu. Exact reductions remove the 1/ε cancellations;
  they are listed in the module docstring, e.g. G(c) = 1/c + R(c) for c ≤ 1/5, where R is the triple integral of 1 − f.
- `lichtman_delta.py`, `lichtman_delta_bruteforce.py`: the m = 1 terms of Γ₁₆..Γ₂₁ (§3).

## 2. Agreement with the paper (3-dimensional I_n and the G_n)
| quantity | ours (Program 1) | paper (table p.35) | notebook output |
|---|---|---|---|
| I₉ | 0.0332156954 | 0.0332157 | |
| I₁₀ | 0.0228327048 | 0.0228322 | 0.02283212468 |
| I₁₁ | 0.0092563762 | 0.0092564 | |
| I₁₂ | 0.0150100922 | 0.0150101 | |
| I₁₃ | 0.0547244376 | 0.0547244 | |
| I₁₄ | 0.0260206951 | 0.0260202 | 0.02602019293 |
| I₁₅ | 0.0124635926 | 0.0124636 | |
(G-table: §5.)

- **I₁₀, I₁₄.** Ours differ from the notebook by +5.8e-7 and +5.0e-7 (relative 2e-5).
  - Two variable orders of our code agree to 1e-12, and the helper's independent program (Program 2) gives the same
    Σ_{9..15} I_n = 0.173523593907, to 1e-11.
  - The notebook's NIntegrate values are therefore slightly low. The effect on C is below 1e-6.

## 3. Finding: the 4-prime terms I₁₆..I₂₁ are computed with ω := 1 below 1
- **Notebook.** `BuchF[u_] := Piecewise[{{BuchstabF[u], 1<u<5}, {BF5, u>5}}, 1]`, so ω is set to **1** for u ≤ 1, and
  also for negative arguments. I₁₆..I₂₁ are `NIntegrate[BuchF[(1-t-u-v-w)/v]/(t u v^2 w), {t,u,v,w} ∈ D_n]`.
- **Reproduced.** Monte Carlo with ω := 1 below 1 (our ω elsewhere, 6·10⁶ points) gives
  I₁₆..I₁₉ = 1.3167e-4, 3.1498e-4, 2.6866e-4, 1.6318e-4 (±3e-7). The paper prints 1.314e-4, 3.15e-4, 2.69e-4 and
  1.64e-4.
- **What is true (Proved here, elementary; possibly folklore).**
  - On every D_n with n ≥ 16 we have t + u + v + w ≥ 4τ₂ = 0.8347. So the cofactor m ≤ x^{1−Σ} < x^{0.166} is smaller
    than p₃ ≥ x^{0.2087}. Since m has no prime factor < p₃, this forces **m = 1**.
  - Hence the switched set B_n consists of the numbers p₁p₂p₃p₄ − 2 ≤ x, and the true ω-part of every I_n
    (n ≥ 16) is 0.
  - The m = 1 terms are not negligible when the product of the four primes can reach x:
    |B_n| ~ (x/log x)·δ_n, where δ_n = ∫ dt du dv/(t u v w) with w = 1 − t − u − v and (t,u,v,w) ∈ D_n.
- **Values (closed-form inner integral plus quad; an independent Monte Carlo with 2·10⁷ points agrees to 3σ).**

| n | δ_n (true) | paper prints | sign of the error |
|---|---|---|---|
| 16 | 0 (4τ₃ = 0.9836 < 1, so no product reaches x) | 1.314e-4 | over |
| 17 | 6.3566e-6 | 3.15e-4 | over |
| 18 | **4.6885e-4** | **2.69e-4** | **under** |
| 19 | 1.0773e-4 | 1.64e-4 | over |
| 20 | 0 (min sum τ₂ + 4τ₃ = 1.192 > 1, so the set is empty) | ≤ 2.70e-6 | over |
| 21 | 0 (min sum 6τ₃ = 1.475 > 1, so the set is empty) | ≤ 5.50e-9 | over |
| total | 5.8293e-4 | 8.80e-4 (table); 8.79e-4 (notebook) | over in total |

- **Direct count.** We counted the products for Γ₁₈ exactly, #{p₁<p₂ in [x^τ₂, x^τ₃), p₃<p₄ in [x^τ₃, x^ρ),
  p₁p₂p₃p₄ ≤ x}, at x = 10¹⁰, 10¹², 10¹⁴: 273 691, 26 210 570 and 2 530 614 533.
  - These counts match the finite-x continuous model ∫ x^{Σ} dt du dv dw/(tuvw) to ratios 0.82, 0.88 and 0.95, rising
    toward 1.
  - The model's normalised value tends slowly to δ₁₈ = 4.69e-4 (5.5e-4 at x = 10²⁰⁰).
  - All of these are well above the paper's 2.69e-4.
- **Consequence.**
  - One printed term (I₁₈) is **too small**, which is the unsafe direction. But the printed total of I₁₆..I₂₁ exceeds
    the true total by about 2.97e-4, so the final inequality still holds.
  - Correcting the total lowers C by about G(1/5)·2.97e-4/(5e^γ) ≈ 2.0e-4, from 3.299556 to about **3.29936**
    (float, pending §5). This is a bookkeeping slack, not new mathematics.
  - It is not a record: the unrefereed preprints claim 3.2290 (Lichtman 2023) and 3.203 (Pascadi 2025).
  - Whether the same ω := 1 convention enters those preprints (same 21-term inequality) has **not** been checked.
- **Label.** Computed (float64, two methods) and Proved here (elementary counting). The finding needs outside expert
  review before it is quoted. Flagged as a minor (c) item in notes/flags-for-jerry.md: the paper's theorem is
  unaffected.

## 4. Misprints / slips noticed (minor; Literature, read in the source)
1. p.29: "F(s) = 2e^γ/s·[1 + ∫₂^{s−1} f(t)dt]" should be sF(s) = 2e^γ + ∫₂^{s−1} f(t) dt. The printed form does not tend
   to 1; Theorem 2.10 and the notebook use the standard F.
2. After (6.21): "Σ G_n ≤ 28.34581". The table on p.35 sums to 28.346282 and the notebook prints 28.3452804. The table
   values reproduce (6.22) 3.30041 and (6.24) 3.299553.
3. (6.24) prints 3.299552; the notebook's final output is 3.2995562633. Theorem 1.2's 3.29956 is still ≥ both.
4. "Σ I_n ≤ 0.174404": the table entries sum to 0.1744047 (rounding); the notebook gives 0.1744032.
5. p.32, the |B| integral after (6.19) runs over τ₁ < t₁ < t₂ < t₃ < τ₂, but D₉ has upper limit τ₃ (found by Program 2).
6. G₁ is low by 7.0e-4 and G(1/5) high by 4.3e-5 (§5). The table's G entries, not "28.34581", are what reproduce (6.22).

## 5. G-table (two programs) and the constant
- **Programs.**
  - Program 1 (main session; `lichtman_Gn*.py`, parts in `lichtman_Gn_parts.jsonl`, assembly in
    `lichtman_assemble.py/.out`).
  - Program 2 (fresh-context helper; written from the paper alone; plane splitting; `code/twinupper/indep/`). It
    reached the same 1/c reduction independently.
  - The two agree on every G to ≤ 3e-11. Program 1 is stable to 1e-11 under a change of Gauss order (24 → 40) and of
    tolerance (1e-10 → 1e-12).

| | ours (both programs) | paper table | notebook |
|---|---|---|---|
| G₁ = 4G(ρ′)+G(τ₁) | **39.0023318** | 39.00163 | 39.0016252 |
| G₂ | −5.5910004 | −5.591009 | |
| G₃ | −3.9865366 | −3.986553 | |
| G₄ | −5.0604926 | −5.060499 | |
| G₅ | 1.8641338 | 1.864133 | 1.8641329 |
| G₆ | 0.7411801 | 0.741181 | 0.7411801 |
| G₇ | 0.4536627 | 0.453663 | 0.4536625 |
| G₈ | 0.9237344 | 0.923736 | 0.9237356 |
| G₀ | −3.6839309 | | −3.6839474 |
| G(1/5) | 5.9923273 | ≤ 5.99237 | 5.9923694 |
| G₂^Wu | −5.5986586 | ≤ −5.598667 | −5.5986674 |
| Σ G_n | 28.3470133 | ≤ 28.34581 | 28.3452804 |

- **The difference is in G₁.** Ours is 7.1e-4 above the notebook's.
  - Probable cause: in G(c) the notebook evaluates terms of size about (1/ε)·½log²(c/ε) ≈ 4·10³ that cancel down to
    about 8. It does this with NIntegrate at WorkingPrecision 15 and the default PrecisionGoal (about 7-8 digits), so
    an absolute error of order 10⁻⁴ per G is expected.
  - Our reduction G(c) = 1/c + R(c) has no cancellation. This explanation is a hypothesis: we did not run the
    notebook.
  - G₂..G₄ and G(1/5) differ by 1e-5 to 4e-5, in both directions.
- **The constant (6.24)** uses Σ G with G₂ → G₂^Wu: C = (Σ_{n≠2} G_n + G₂^Wu + G(1/5) Σ I_n)/(5e^γ).

| inputs | C |
|---|---|
| paper's printed numbers | 3.299552 (notebook 3.2995563) |
| our G's + printed I₁₆..I₂₁ (ω := 1) | 3.299636 (above 3.29956: the G correction alone would break the stated value) |
| **our G's + true I₁₆..I₂₁ (m = 1 counts)** | **3.299434** |

- **Net effect.** The two corrections pull in opposite directions: +7.9e-5 from G₁ and −2.0e-4 from the I's.
  - With both applied, Lichtman's Theorem 1.2 (π₂(x) ≤ 3.29956 Π(x)) **holds** under its stated inputs, with about
    1.3e-4 to spare.
  - Labels: Computed (float64, two independent programs; not interval-certified); the analytic inputs are the paper's
    (Literature).
- **2023 preprint.** Its I₁₆..I₁₉ understate the true m = 1 counts by 1.8e-4 in total (§3; adversarial audit below).
  - This alone moves (7.13) from 3.22899 to 3.22911, above the stated 3.2290.
  - Its G's (different θ(t), Kim-Sarnak) were **not** recomputed. The G₁-type cancellation could move the value
    either way. So the honest statement is "the printed computation does not establish 3.2290; the true value of the
    method is open (≈ 3.2291 ± 10⁻³)". It is unrefereed and needs outside expert review.
  - Pascadi's 3.20254 shares these I's: +1.2e-4 from the I's, still below his stated 3.203. His G's were not
    recomputed.

## 6. Audit (fresh-context, adversarial; Session 91)
- **Claims (1)-(3) of §3 hold.** "I could not break the claim."
- **(1) m = 1 is forced.** The maxima of 1−Σ on D₁₆..D₁₉ (0.165, 0.128, 0.092, 0.100) lie below the sifting prime's
  exponent. Nothing in (6.17)-(6.20) or Lemma 6.2 excludes m = 1.
- **ω := 1 is not a structural upper bound.** For X < y the true count of rough m ≤ X is exactly 1, not X/log y.
  Whether the notebook's value is too high or too low is a numerical accident.
- **The notebook's regions are wrong as well as its ω.** Its D₁₆..D₂₁ do not impose Σ < 1, and BuchF returns 1 at
  negative arguments, so the notebook also integrates over prime products above x.
- **Numbers.**
  - Its independent δ values match ours to 6 digits (2021: 0, 6.3566e-6, 4.68851e-4, 1.07726e-4; 2023: 0,
    1.45372e-5, 7.34166e-4, 3.34320e-4).
  - Its direct prime count for D₁₈ (x = 10¹²..10¹⁶) is within 3-13% of the finite-x integral. Convergence to δ is very
    slow, which does not matter for an asymptotic theorem.
  - For 2023 it gets (7.13) → 3.229113.
- **2023 Goldbach (7.15) is unaffected.** There Σ ≤ 0.9385 on D₁₆..D₁₉ and min Σ = 1.101 on D₂₀, so the true terms are
  O(x^0.94). The printed ones are overestimates, so (7.15) is conservative.
- **Uncertain.** The 2023 I₉..I₁₅ were not recomputed, and the 2023 (6.1) analogue was not read line by line.
- Scripts: /tmp/claude-0/audit/ (not committed; the δ code is reproduced by `lichtman_delta.py`).

## 7. What this means for the 14 Dec review (proposal §3)
- **Feasibility.** The certified reproduction looks feasible. Every printed number of §6.2 is reproduced or explained
  by two float programs in one run (about 1 h of compute).
- **The pilot already found two real slips** in the refereed computation (G₁ and the I₁₆..I₂₁ convention). They cancel
  in sign, so the theorem stands. In the 2023 preprint the I-slip alone breaks the 4th decimal of the stated constant.
- **Next step, if the review adopts it.**
  1. Interval versions of Programs 1 and 2 (arb/flint): F and f via rigorous DDE enclosures, the R-integrals with
     validated quadrature.
  2. Then the 2023 G's under Kim-Sarnak θ, to settle 3.2290 vs 3.2291.
- **Novelty.** This is verification work, not a record. The best claimed constants (3.2290, 3.203) are unrefereed and
  use stronger inputs.

## 8. Interval certificate for the four-prime terms (Session 92, 8 Dec paper run)
- **Scripts.** `code/twinupper/lichtman_delta_arb.py` (2021 parameters (6.21)) and `lichtman_delta_arb_2023.py`
  (2023 preprint arXiv:2309.08522v1, parameters (7.12): ρ = 0.275, τ₁ = 0.163, τ₂ = 0.211, τ₃ = 0.24589; regions (7.1),
  read in the source this run, same shapes as 2021). Ball arithmetic (python-flint arb, 80 bits): v-integral in closed
  form, (t,u) by adaptive box subdivision (3·10⁶ boxes, ~1.5 min each); outputs `*.out`.
- **2021 (refereed).** δ₁₆ = 0, δ₁₇ ∈ [6.3196, 6.3937]·10⁻⁶, **δ₁₈ ∈ [4.6589, 4.7183]·10⁻⁴** (printed I₁₈ = 2.69·10⁻⁴),
  δ₁₉ ∈ [1.0641, 1.0907]·10⁻⁴; Σ δ₁₆..₁₉ ∈ [5.786, 5.873]·10⁻⁴ < printed 8.794·10⁻⁴; Γ₂₀, Γ₂₁ empty (exact).
  With the G's of §5 this lowers C by at least 1.97·10⁻⁴ (G(1/5) = 5.99233), i.e. the I-part of §3 is now certified;
  the G-part is still float.
- **2023 preprint.** δ₁₇ ∈ [1.4461, 1.4614]·10⁻⁵, **δ₁₈ ∈ [7.3002, 7.3833]·10⁻⁴** (printed 2.87·10⁻⁴),
  δ₁₉ ∈ [3.3026, 3.3841]·10⁻⁴ (printed 2.31·10⁻⁴); Σ ∈ [1.0747, 1.0913]·10⁻³, which exceeds the printed I₁₆..I₂₁ total
  (incl. the bounds for I₂₀, I₂₁) by **at least 1.7213·10⁻⁴** (certified). With the paper's own G(µ) = 5.90044 this adds
  at least 1.1405·10⁻⁴ to (7.13): 3.22899 → 3.22910 > 3.2290. So the stated 3.2290 is **not established by the printed
  computation**, conditional only on the printed G's (which we have not recomputed; in 2021 the G's carried errors of
  order 10⁻⁴ in C, so the true value of the 2023 method remains open, about 3.2291 ± 10⁻³).
- **Audit.** Fresh-context adversarial audit of the 2021 script: holds (notes/twin-upper-delta-arb-audit.md; 1 latent
  gap, repaired: non-finite balls now raise; 1 slip, 2 style). Independent δ₁₈ checks (other quadrature order 4.68851e-4;
  Monte Carlo 4.6951e-4 ± 3.2e-7) lie inside. The 2023 run reuses the audited engine; its region table was checked here
  against (7.1) and its enclosures contain the S91 audit's independent float values (1.45372e-5, 7.34166e-4, 3.34320e-4).
- **Labels.** Computed (interval, arb) for the δ's; the counting lemma (m = 1 forced) is Proved here (§3, audited S91).
  Not a record; the parity barrier does not block upper bounds; needs outside expert review.
- **Next (if the 14 Dec review adopts the line).** Interval versions of the G-integrals (linear sieve F, f via DDE
  enclosures), first G₁ = 4G(ρ′) + G(τ₁) where the float discrepancy sits; then the 2023 G's under the Kim-Sarnak θ.

## 9. The 2023 G's under Kim-Sarnak θ (Session 93, 9 Dec, 3:34 AM CT research run)
- **Question (from §5, §8).** Does the 2023 preprint's method (arXiv:2309.08522v1 §7, (7.2)-(7.13), parameters (7.12),
  θ = 7/32, α = 0) give ≤ 3.2290 once the G's are recomputed? Until now its G's were printed values only.
- **Sources read.** The paper §6 ((6.2), (6.4)) and §7 (arXiv PDF, SHA-256 665693af…); its notebook
  PrimeAPTwinTheta.nb from arXiv v1 anc, read as text, not run, not committed.
- **Program 1** (main session): `code/twinupper/lichtman2023_Gn.py` (G-parts, ~45 min on 4 cores; parts in
  `parts2023.jsonl`), `lichtman2023_In.py` (I₉..I₁₅, reuses the audited 2021 engine), `lichtman2023_assemble.py/.out`.
  Exact reductions as in 2021 with 1/5 → µ = 0.210 (module docstring); every eps-weighted F, f argument is ≥ 92 on its
  domain (checked), so those terms are exactly 1 to < 1e-14.
- **Program 2** (fresh-context helper, written from the paper alone, without Program 1 or the notebook):
  `code/twinupper/indep2023/` (own F, f; exact breakpoints at all kinks and ψ jumps; quadrature-order error ≤ 3e-12).
- **Level function.** The notebook omits the third term 1 − 3t/2 of (6.2) and the term (5 − 3t₃)/8 of w; neither
  binds on the integration domains (checked on 20 000 random points: max difference 0; Program 2 agrees). Program 2
  notes that (6.4)/(7.3) print w(t₁,t₃,t₂) while the proof (case (iv), Lemma 6.4) suggests w(t₂,t₁,t₃); all three
  readings give the same G's to 1e-12. Recorded as a possible misprint only.

| | Program 1 | Program 2 | notebook | printed |
|---|---|---|---|---|
| G₁ | 38.921450942 | 38.921450942 | 38.921538793 | 38.9215 |
| G₀ | −4.074830695 | −4.074830695 | −4.074661793 | |
| G₂ | −5.804823586 | −5.804823586 | −5.804650409 | −5.80465 |
| G₃ | −4.108746674 | −4.108746674 | −4.108577705 | −4.10858 |
| G₄ | −5.170832070 | −5.170832070 | −5.170660107 | −5.17066 |
| G₅ | 1.876819247 | 1.876819247 | 1.876818498 | 1.87682 |
| G₆ | 0.636696129 | 0.636696129 | 0.636696137 | 0.636696 |
| G₇ | 0.428798818 | 0.428798818 | 0.428799120 | 0.428799 |
| G₈ | 0.928681921 | 0.928681921 | 0.928682427 | 0.928682 |
| Σ G₁..G₈ | 27.70804473 | 27.70804473 | 27.70864675 | ≤ 27.7086 |
| G(µ) | 5.900657257 | 5.900657257 | 5.900436529 | **≤ 5.90044 (fails by 2.2e-4)** |
| H₂^Wu | 0.0193098469 | 0.0193098469 | 0.0193098474 | ≥ 0.019309 |

- **I₉..I₁₅ (Program 1 only).** Sum 0.1797725427 against the notebook's 0.1797721425 (I₁₀ notebook low by 2.4e-7,
  I₉ by 9e-8, as in 2021). Effect on C: about 3e-7.
- **Where the differences sit.** G₀ (shared by G₂-G₄) and G(µ), the triple integrals with t ∈ (τ₁, µ); they have
  opposite signs. Probable cause: NIntegrate error across the ψ jump discontinuities (hypothesis; notebook not run).
- **The constant (7.13).**
  - notebook inputs: 3.2289991 (reproduced);
  - our G's with the notebook's I's: 3.228936 (the G-corrections alone lower C by 6.3e-5);
  - our G's + our I₉..I₁₅ + the certified lower bound on the true four-prime terms (§8, +1.7213e-4):
    **C ≥ 3.229049** (corrected S94 from "3.229050": the audit found that the certified excess had been added to the
    notebook's unrounded I₁₆..I₂₁; with the certified lower bound Σδ ≥ 1.074740e-3 one gets 3.2290492, re-derived in the
    main session), i.e. 4.9e-5 above the stated 3.2290; with the float midpoints of the four-prime terms, 3.2290547.
  - **Framing (S94 audit, F1).** The G-corrections alone *lower* (7.13) (3.2289991 → 3.2289359); the only failing printed
    G-inequality is G(µ) ≤ 5.90044 (effect on C +4.5e-6). The move above 3.2290 comes entirely from the four-prime
    terms of §8.
- **Conclusion.** The preprint's Theorem 1.1 constant 3.2290 is not reached by its own method with its stated inputs;
  the method gives about **3.22905** (so "3.2291" after rounding up). This is a 4th-5th decimal correction to an
  unrefereed preprint, not a new bound. Labels: Computed (G's and I₉..I₁₅: float64, two independent programs for the
  G's agreeing to ~1e-9; four-prime terms: interval, §8). The analytic inputs (Prop. 6.6, Kim-Sarnak, Wu's H) are
  Literature, not verified. Needs outside expert review. The 5e-5 margin is far above the float uncertainty (~1e-8),
  but the G's are not interval-certified.
- **Next (only if the 14 Dec review adopts the line).** A fresh-context audit of this section. Then interval G's,
  starting with G₀ and G(µ) where the notebook differs. Possibly Pascadi's 3.203 (G's not yet recomputed).

## 10. Interval enclosures: sieve functions, G(c > µ), and the disputed R-terms (Session 94, 9 Dec, 11:34 AM CT research run)
Pre-review feasibility work for the 14 Dec review (the review decides whether the line continues). Everything here is
Program A (main session, python-flint arb, outward-rounded ball arithmetic); the float Programs 1 and 2 of §9 serve as
the independent comparisons.
- **Certified F, f** (`code/twinupper/sieve_arb.py`). Grid s_j = j/N aligned with the integers; node values of
  sF(s) = 3F(3) + ∫₃ˢ f(t−1)dt and sf(s) = 4f(4) + ∫₄ˢ F(t−1)dt accumulated by the trapezoid rule with its exact
  remainder −h³/12·g''(ξ), g'' enclosed on each cell from the delay equations (f' = (F(s−1)−f)/s,
  F' = (f(s−1)−F)/s, f'' = (F'(s−1)−2f')/s, F'' = (f'(s−1)−2F')/s; all kinks at integers are cell boundaries).
  Cell ranges by the integral form, tightened by the mean-value form. Also Ψ(x) = ∫₂ˣ(F−1), Φ(x) = ∫₂ˣ(1−f) at nodes.
  - N = 4000, s ≤ 24: node radius ≤ 5.2e-13. Certified on the grid: F' < 0 on [1, 11.94], f' > 0 on [2, 11.94],
    f < 1 < F on [1, 11.1] (beyond, |F−1| is below the enclosure width).
  - Checks: all 26 286 checked nodes overlap the independent float program `indep2023/sieve2.py` (S93 helper's,
    Chebyshev, deviation form) with 1e-14 slack (`sieve_arb_vs_indep.py`); mpmath ODE check `sieve_mp_check.py`
    (Taylor-series odefun, method of steps, s ≤ 8): see below.
- **Invariance lemma (Proved here, elementary; possibly folklore).** If a ≤ F, f ≤ b on [S−1, S] with S ≥ 5, then
  a ≤ F, f ≤ b on [S−1, ∞). *Proof.* F, f are C¹ on (4, ∞). Fix ε > 0 and let x* be the first x ≥ S where one of
  F(x), f(x) leaves (a−ε, b+ε); suppose x* < ∞. Say F(x*) = b+ε (the other cases are symmetric). Then F'(x*) ≥ 0, but
  F'(x*) = (f(x*−1) − b − ε)/x* < 0 because x*−1 ∈ [S−1, x*) gives f(x*−1) < b+ε. Contradiction; let ε → 0. ∎
  Used as the tail: |F−1|, |f−1| ≤ δ beyond SMAX−2 = 22, δ read off the certified ranges on [22, 23]
  (δ = 2.76e-12 at N = 2000, 1.3e-13 at N = 4000).
- **G(ρ), G(τ₂), G(τ₃)** (`certify_Gbig_2023.py`, output `.out`). The u-integral is exact
  (s = c(t)/u − 1 with c = θ(t)−t gives (1/c)[Ψ(c/ε−1) − Ψ(c/ρ'−1)]); the t-integral is the composite midpoint
  rule with remainder (b−a)³/24·g''(ξ), g'' enclosed by interval arithmetic, kinks of θ split off exactly. Result
  (N = 4000, 20 000 cells per smooth piece, ~6 s):
  - G(ρ) ∈ −1.7299928910 ± 5.2e-11, G(τ₂) ∈ −0.03391597869 ± 2.1e-12, G(τ₃) ∈ −1.0960013753 ± 7.4e-11;
    each contains the float value of Programs 1/2. These enter G₂, G₃, G₄ as G₀ + G(c); the notebook agrees with
    them, so the notebook's G₂-G₄ discrepancies come entirely from G₀ (i.e. R0).
- **R-terms (G₀ = −A/ρ' + R0, G(µ) = 1/µ + R(µ))** (`certify_R_2023.py`). The v-integral is exact in Φ on each
  v-interval where θ is one line; the (t,u) domain is cut into convex polygons on which the v-structure is
  *certified* constant (structure read exactly at the centroid, verified by exact sign checks of affine forms at the
  vertices; a failing affine form becomes a cut). On each polygon: midpoint rule at the centroid with remainder bounded
  by an interval Hessian (second-order jets) over the bounding box and the exact second moments of the polygon.
  Test: R(ρ') ∈ 0.01680 ± 5.5e-6 (N = 1000, budget 1e-3; 5 762 polygons, 13 structure cuts; contains the float
  0.0167967).
- **Result (Computed, interval; `assemble_R_certified.py/.out`, strip outputs runs/s94/certify_R*_K*.out).** Strips in
  t (fractions [0,½], [½,¾], [¾,⅞], [⅞,15/16], [15/16,1]), N = 2000, remainder budget 1e-4 (first two strips) and
  1e-3 (last three). Final numbers are from the re-run after the computation audit's fixes (below):
  - R0 ∈ [0.260965941, 0.260968971] ⇒ **G₀ ∈ [−4.074832182, −4.074829152]** (radius 1.5e-6). Notebook −4.074661793
    is excluded (by 1.67e-4); Programs 1/2 (−4.074830695) inside.
  - R(µ) ∈ [1.138747239, 1.138757911] ⇒ **G(µ) ∈ [5.900652001, 5.900662673]** (radius 5.3e-6). So the printed
    G(µ) ≤ 5.90044 is false and the notebook's 5.900436529 is excluded; Programs 1/2 inside.
  - Cost: about 1.5 core-hours for the final strips (Python; ~0.4 M polygons), plus earlier aborted/superseded runs.
  - Implementation notes: the structure proposal is computed in floats, with exact-rational fallbacks (merge by the
    active line, then by the full component state; a fully unmerged fallback produced an arrangement of all event lines
    and was dropped). A gated (ψ / w) component may be certified "off" on an interval (some line ≤ its threshold at
    both endpoints; equality only on a null set).
- **Computation audit** (fresh context, notes/twin-upper-interval-audit.md): holds with repairs. Two real code errors
  in the first version: (1) a v-coverage hole (a dropped last v-interval could leave the structure ending before u;
  it occurred in a test run) and (2) a misaligned block hull in `range_hull` (up to 16 cells missing from hulls, so Φ,
  1−f, −f' under-enclosed). Plus float-margin and guard slips. All repaired (grep "S94 audit"); after the fix every one
  of 8.96 M sampled cell ranges is contained in the block hull. All ten strips were re-run; the enclosures moved by
  < 1e-9 in the midpoints. The first-run numbers are superseded and not used.
- **What is now interval-certified for (7.13).** G₀, G(µ), G(ρ), G(τ₂), G(τ₃) (so G₂, G₃, G₄ and G(µ)); the
  four-prime terms (§8). **Still float only:** G₁, G₅-G₈, H₂^Wu, I₉..I₁₅ (two float programs for the G's). A fully
  certified lower bound for (7.13) needs those too (same machinery; R-type terms R(ρ'), R(τ₁), R5, R7, R8 by
  certify_R_2023.py after adding their regions, the 2D terms J5, G6, J8, H₂^Wu by a 2D variant).
- **Audits.** §9 audit (fresh context, notes/twin-upper-2023-G-audit.md): holds with repairs (C ≥ 3.229049, framing;
  applied in §9). Computation audit of this section: above (holds with repairs; re-check after fixes in the audit file).
- **Labels.** F, f, Ψ, Φ enclosures, G(c > µ), G₀, G(µ): Computed (interval, one rigorous program; the float Programs
  1/2 and the audit's own code agree). Invariance lemma: Proved here (elementary; possibly folklore, not searched).
  Analytic inputs of the paper: Literature, not verified. Needs outside expert review (low priority). Not a new bound.

## 11. Interval enclosures of the remaining R-type terms; G₁ and G₇ fully certified (Session 95, 9 Dec, 7:34 PM CT paper run)
- **Change.** `code/twinupper/certify_R_2023.py` gets the regions of R(τ₁), R7, R8 (v-range ε < v < u, as before) and R5
  (ε < v < ρ'), the last through a module-level upper v-limit VUP (u by default, ρ' for R5). Fresh-context computation
  audit (notes/twin-upper-interval-audit-s95.md): **holds**; regions match `R_triple` in `lichtman2023_Gn.py`; every
  v-limit use goes through VUP; pointwise arb-vs-float check of the R5 integrand and a coarse full R5 run agree.
- **Runs** (whole regions, N = 2000, remainder budget 1e-4 per unit area; outputs runs/s95/certify_*_K1_k0.out; about
  3.5 core-hours, R5 and R8 slowed by exact-rational fallbacks near degenerate points):

  | term | enclosure | float P1 (= P2 to ~1e-9) |
  |---|---|---|
  | R(ρ') | [0.016797 ± 5.02e-7] | 0.0167967393 (inside) |
  | R(τ₁) | [0.233304 ± 7.80e-7] | 0.2333042434 (inside) |
  | R5 | [0.679824 ± 4.69e-7] | 0.6798242237 (inside) |
  | R7 | [0.1371699 ± 7.76e-8] | 0.1371699213 (inside) |
  | R8 | [0.406550 ± 3.86e-7] | 0.4065502610 (inside) |

- **Assembled** (`code/twinupper/assemble_R_certified_s95.py`, output `assemble_R_certified_s95.out`):
  - **G₁ ∈ [38.9214495, 38.9214525]** (fully interval): the notebook's 38.9215388 is excluded (by 8.6e-5); the printed
    38.9215 is the 4-decimal rounding of the true value (rounded up). Programs 1/2: 38.9214509 (inside).
  - **G₇ ∈ [0.42879876, 0.42879887]** (fully interval): the notebook's 0.42879912 is excluded (by 2.5e-7); the printed
    0.428799 is the 6-decimal rounding. Programs 1/2: 0.42879882 (inside).
  - G₅ = [1.876819 ± 4.9e-7] and G₈ = [0.928682 ± 2.0e-7] with their R-parts certified and J5, J8 still float.
- **Effect on (7.13).** None beyond §9: these enclosures contain the float values already used there (C ≥ 3.229049
  with float J5, G6, J8, H₂^Wu, I₉..I₁₅). The G₁ shift is already in §9's float analysis.
- **Still float only:** the 2D integrals J5, G6, J8, H₂^Wu and I₉..I₁₅. A 2D variant of the polygon machinery (no
  v-integration; F instead of 1 − f) would finish a fully interval lower bound for (7.13). Whether to do it is for the
  14 Dec review.
- **Labels.** Computed (interval, one rigorous program; two independent float programs inside every enclosure); audited.
  A 5th-decimal check of an unrefereed preprint's constant; not a new bound; nothing about twin-prime existence;
  needs outside expert review (low priority).

## 12. The last float inputs: J5, G6, J8, H₂^Wu and I₉..I₁₅ interval-certified; (7.13) fully interval (Session 96, 10 Dec, 3:34 AM CT research run)
- **2D terms** (`code/twinupper/certify_2D_2023.py`, output `.out`). On every domain the F-argument lies in (0, 2.21]
  (certified by interval evaluation on 2000 t-strips), where F(s) = 2e^γ/s exactly. Then the u-integral is
  elementary (Proved here, elementary): ∫du/(u(c−u)) = (1/c) log(u/(c−u)), giving
  J5 = E∫_µ^τ₂ (tc)⁻¹[log(t/(c−t)) − log(ρ′/(c−ρ′))]dt, G6 and J8 = E∫(tc)⁻¹[log(τ₁/(c−τ₁)) − log(ρ′/(c−ρ′))]dt on
  (τ₂,τ₃) and (µ,τ₂), and H₂^Wu = ∫_µ^ρ (tc)⁻¹ P(c/ρ′−1) dt with P a sum of logs over Wu's H-steps (c = θ(t) − t,
  E = 2e^γ). The t-integrals are done by Arb's rigorous integrator (acb.integral) on pieces where θ is one line and
  the H-step is fixed; inexact split points carry an explicit sliver bound. Radii ≤ 5e-19:
  J5 = 0.03962563891083597, G6 = 0.63669612852333846, J8 = 0.01883015929240275, H₂^Wu = 0.01930984685587041.
  Program 2 (fresh-context float, S93) agrees to ≤ 2.4e-16; Program 1 to 2e-17 (J5, J8) and 3e-11 (G6, H₂^Wu: float
  error in Program 1); the auditor's own 30-digit mpmath evaluation of the original 2D integrals lies inside all four.
- **I₉..I₁₅** (`code/twinupper/certify_I_2023.py`; runs `runs/s96/certify_I_N4000_b1e-6*.out`, 4 processes, ~6 min).
  Rigorous Buchstab table from the exact identity sω(s) = 1 + Ω(s−1) (s ≥ 2), Ω = ∫₁ω, trapezoid with exact
  remainder (N = 4000; node radii ≤ 1e-11). The u-integral is exact in Ω (X = (1−t−v)/u − 1, du/u² = −dX/(1−t−v));
  the (t,v) domain is cut by the lines where the formula changes (t = u_lo, v = u_hi, t = v, …, X_a = k, X_b = k),
  then the audited S94 polygon midpoint rule with interval Hessians (budget 1e-6 per unit area). Radii ≤ 2.4e-9:

  | n | enclosure | P1 (float) | notebook |
  |---|---|---|---|
  | 9 | 0.03302956 ± 7.2e-9 | 0.033029555 inside | 0.033029464 excluded |
  | 10 | 0.02478493 ± 6.8e-9 | inside | 0.024784689 excluded |
  | 11 | 0.00846703 ± 1.8e-9 | inside | inside |
  | 12 | 0.01675353 ± 4.2e-9 | inside | 0.016753503 excluded |
  | 13 | 0.05668276 ± 6.5e-9 | inside | 0.056682712 excluded |
  | 14 | 0.02644592 ± 3.3e-9 | inside | 0.026445916 excluded |
  | 15 | 0.01360883 ± 1.7e-9 | inside | inside |

  Σ I₉..I₁₅ ∈ [0.1797725314, 0.1797725540] (notebook 0.1797721425, low by 4.0e-7). This is the first independent
  check of the I's (Program 1 was the only float program for them); the auditor's own separate 2D quadrature agrees
  with Program 1 to ~1e-12.
- **(7.13) fully interval** (`code/twinupper/assemble_full_2023.py`, output `.out`): every input is now an enclosure
  (G-terms from S94/S95/S96, I₉..I₁₅ above, true four-prime terms §8):
  **C ∈ [3.2290484, 3.2290611]**, so C > 3.2290 is certified (by 4.8e-5). Correction to §9: the fully interval lower
  endpoint is 3.2290484, i.e. §9's "C ≥ 3.229049" (float G's) should read **C ≥ 3.229048** once every input is an
  interval. The width (1.3e-5) comes almost entirely from the four-prime δ-enclosure (first-order boxes at their
  3·10⁶ cap); a second-order δ engine would narrow it, but nothing depends on it.
- **Audit** (fresh context, notes/twin-upper-interval-audit-s96.md): **holds**. Two slips (checks() printed but not
  enforced; endpoint tolerances not explained) and style points (assert → raise; KMAX note), all repaired in S96;
  33 660 pointwise Ω/ω checks against an independent mpmath Buchstab function passed.
- **Conclusion.** With the preprint's own method, parameters (7.12) and stated analytic inputs, the constant is
  C ∈ [3.2290484, 3.2290611], not ≤ 3.2290: now a complete interval certificate (one rigorous program for each piece,
  independent float programs inside every enclosure, audited). Labels: Computed (interval). The analytic inputs
  (Prop. 6.6, Kim-Sarnak, Wu's H-table) are Literature, not verified. A 5th-decimal correction to an unrefereed
  preprint, not a new bound, nothing about twin-prime existence; needs outside expert review (low priority).
  The pilot's feasibility question for the 14 Dec review is answered: certified reproduction of a published
  twin upper-bound constant is doable in this project at modest cost.

## 13. Pascadi's 3.203 (θ = 0): G's recomputed by two float programs (Session 97, 10 Dec, 7:34 PM CT paper run)
- **Source (read).** Pascadi, arXiv:2505.00653v2 (SHA-256 2d0ba499…), proof of Cor. 1.4, p. 32: Lichtman's §7.1-7.2
  computation with θ = 0 instead of 7/32 (his Thm 5.4 replaces Lichtman's Prop. 6.6) and the typo
  w(t₁,t₃,t₂) → w(t₂,t₁,t₃) in Lichtman's (6.4) corrected; "adapting PrimeAPTwinTheta.nb"; new table of G₁..G₈;
  result ≤ 3.20254 Π₂(x) (stated 3.203). He does not restate the parameters; that (7.12) is kept is *inferred*
  ("we very closely follow"; supported by G₅-G₈ matching). Lichtman's I_n = I_n(ρ, ρ', τ₁, τ₂, τ₃) of (7.1) do not
  involve θ (arXiv:2309.08522v1 p. 29), so Pascadi's I's are Lichtman's; H₂^Wu and G(µ) *do* depend on θ and were
  recomputed at θ = 0 (Wu's H-table for ϑ = 4/7 stays valid: ϑ ≥ 0.5875 > 4/7 on [µ, ρ]).
- **Programs.** Program 1: `code/twinupper/pascadi2025_Gn.py` (S93 Program 1 with TH = 0 and the second w-term read
  as w(u,t,v); segment form checked against the direct formula at 4000 random points: 1.1e-16). Program 2:
  `code/twinupper/pascadi2025_p2/` (the S93 fresh-context program with TH = 0; X23 guarded, since pieces 2 and 3 of
  (6.2) coincide at θ = 0; `check_args.py`: every 1/ε-weighted argument ≥ 87, so the exact reductions still hold).
  Quadrature orders m = 7 and m = 10 agree to 2e-12; the two programs agree on every G to ≤ 2e-10.
- **Results** (float; `pascadi2025_assemble.out`):

  | | P1 = P2 | Pascadi p. 32 | difference |
  |---|---|---|---|
  | G₁ | 38.899520441 | 38.8989 | +6.2e-4 |
  | G₂ | −5.886227834 | −5.88606 | −1.7e-4 |
  | G₃ | −4.131217726 | −4.13106 | −1.6e-4 |
  | G₄ | −5.201810661 | −5.20164 | −1.7e-4 |
  | G₅ | 1.840269305 | 1.84027 | rounding |
  | G₆ | 0.628687878 | 0.628688 | rounding |
  | G₇ | 0.420002591 | 0.420003 | rounding |
  | G₈ | 0.913625215 | 0.913626 | −7.9e-7 (same small notebook offset as in 2023, §9) |
  | G(µ), H₂^Wu | 5.841065801, 0.0182982857 | not printed | |

  - G₂-G₄ share G₀ = −4.097301747; their common shift (≈ −1.7e-4) is the same size and sign as the 2023 notebook's
    G₀ error (§9-§10), so it is most likely inherited from the adapted notebook.
  - G₁: cause **not located**. All readings of the second w-term (printed, derived, none), dropping any single term
    of (6.4) (`pascadi2025_p2/diag_G1.out`: G₁ only increases) and keeping the 2023 kink µ₀ = 25/107 in (7.11)
    (`pascadi2025_diag_mu0.py`: G₁ = 38.8729) fail to give 38.8989. In 2023 the notebook's G₁ was off by +8.8e-5,
    here by −6.2e-4, so this is not the same slip. The G₁ value rests on the two programs only (Program 2 is a
    θ-edited copy of the S93 independent program, so they share a lineage); G₁ has not been checked by a third code.
  - G₀ was checked by a third, independent code (the auditor's own DDE sieve functions and quadrature): −4.097301744
    (programs −4.097301747; control at θ = 7/32: −4.074830679 vs −4.074830695).
- **Constant (7.13).** Pascadi's printed G's with our G(µ), H₂^Wu and the notebook I's give 3.2025392 (his 3.20254:
  consistent). Our G's with the notebook I's give 3.2025529; with the certified I₉..I₁₅ and the true four-prime
  terms (§8, §12): **C ∈ [3.2026650, 3.2026759]** (G's float). So by Pascadi's own method and inputs his
  Corollary 1.4 (3.203) **holds**, with margin ≈ 3.2e-4, but the method gives ≈ 3.20267, not 3.20254 (≈ +1.1e-4
  from Lichtman's I-terms, i.e. the four-prime terms and I₉..I₁₅ (§5, §12), which Pascadi inherited, plus +1.4e-5
  from ΣG; so the gap is mostly not Pascadi's G's).
- **Labels.** Computed (float64, two programs; not interval-certified: the S94-S96 interval machinery would need its
  level-function tables regenerated at θ = 0). The analytic inputs (Pascadi's Thm 5.4, Wu's H-table) are Literature
  / Claimed, not verified. Unrefereed preprint; a 4th-5th-decimal correction; not a new bound; nothing about
  twin-prime existence; the twin prime conjecture is open.
- **Audit** (fresh context, notes/twin-upper-pascadi-audit-s97.md): **holds with wording repairs** (parameters inferred,
  not stated; H₂^Wu and G(µ) θ-dependent; the gap is attributed mainly to the I-terms; G₁ not checked by a third
  code), all applied above. No computational error found.

## 14. Pascadi θ = 0: G₀-G₄ interval-certified; the notebook discrepancies located as numerical (Session 98, 11 Dec, research run)
- **Source re-read.** Pascadi arXiv:2505.00653v2 (SHA-256 2d0ba499…, same file as §13), (5.7)-(5.8) and p. 32:
  ϑ(t) = min((1+t)/2, (2−3t)/2); (5.8) is Lichtman's (6.4) at θ = 0 with w(t₂,t₁,t₃) as the second w-term;
  w(t₁,t₂,t₃) = ψ(min((5−3t₃)/8, 1−2t₂−2δ), (1+t₁)/2). So his Theorem 5.4 gives exactly the level function our programs
  use (δ → 0); the G₁ gap is **not** a level-function difference.
- **Interval program.** `code/twinupper/certify_R_pascadi.py`: certify_R_2023.py (S94-S95, audited) by text
  substitution: θ = 0, coincident lines removed, sixth component w(u,t,v). Exact level function checked against
  Program 1's θ = 0 theta3 at 5000 random points (max difference 1.1e-16). Runs (runs/s98/, N = 2000, budget 1e-4):
  R(ρ') ∈ [0.0162277473 ± 2.6e-7] (90 s), R(τ₁) ∈ [0.2136497 ± 5.0e-7] (16 min); both float programs inside.
- **Result.** `assemble_G1_G0_pascadi_s98.py`: **G₁ ∈ [38.8995188, 38.8995222]** (widened by 1e-7 for the F = f = 1 step of the reduction, audit repair) (θ = 0, Pascadi's level function and
  Lichtman's (7.12) parameters). Pascadi's printed 38.8989 is excluded, by at least 5.7e-4 even allowing for his
  rounding. The float value of §13 (38.899520441) is inside.
- **Redundancy (found by the audit, proved there).** For t₁ ≤ 1/4 the component w(t₂,t₁,t₃) is always
  ≤ max(ϑ(t₁), w(t₁,t₂,t₃)), so Pascadi's typo fix only *removes* Lichtman's printed w(t₁,t₃,t₂); our substitution cannot
  change any R value (consistent with §13's diag: printed/derived/none give the same G₁). Proof in
  notes/twin-upper-pascadi-interval-audit-s98.md (Proved here, audited once; possibly folklore).
- **The notebook's numbers (cause NOT located).** The notebook (PrimeAPTwinTheta.nb, read as text, not run) computes
  G[l] = F(ϑ_ε/ε)/ε − (1/ε)∫f/t + (1/ε)∫∫F/(tu) − ∫∫∫ f/(tuv²) with NIntegrate at WorkingPrecision 15 and the default
  PrecisionGoal (documentation: "related to WorkingPrecision", value not stated). Since every F, f argument carrying 1/ε
  is ≥ 87, the four terms are 1/ε, L/ε, L²/(2ε) and L²/(2ε) − L/ε + 1/ε − 1/l − R(l) (L = log(l/ε)); they cancel exactly
  to our 1/l + R(l) (sympy check, `notebook_cancellation_s98.py`). So the formulas agree and the gap is numerical, in
  the notebook or in Pascadi's adaptation of it. Sizes: for G₁ = 4G[ρ'] + G[τ₁] the largest cancelling terms total
  ≈ 2.2·10⁴, and the gap is 2.8e-8 of that; the same notebook was off by only +8.8e-5 (4e-9) in 2023, so the θ = 0
  error is about 7 times larger and of opposite sign: **unexplained**. G₀'s offset is the same at θ = 7/32 (+1.69e-4,
  certified, §10) and at θ = 0 (+1.68e-4 on G₂, float); the large cancelling parts do not depend on θ, which fits a
  θ-independent quadrature error (hypothesis). Table: `notebook_cancellation_s98.out`.
- **Audit spot check** (auditor's own level function and crude quadrature): R(ρ') = 0.0162277 ± 1e-7,
  R(τ₁) = 0.213652 ± 3e-6, G₁ ≈ 38.89952 ± 1e-5.
- **G₀, G₂-G₄ at θ = 0 (interval).** R0 ∈ [0.2384964 ± 9.1e-7] (`certify_R_pascadi.py R0 2000 1e-4`, 38 min, 112 656
  exact-rational fallbacks); G(ρ), G(τ₂), G(τ₃) by `certify_Gbig_pascadi.py 4000 20000` (θ = 0 copy of the S94
  certifier, radii < 1e-10). So **G₀ ∈ [−4.0973024, −4.0973011]** (the auditor's third code of §13, −4.097301744, is
  inside) and **G₂ ∈ [−5.8862285, −5.8862272], G₃ ∈ [−4.1312183, −4.1312171], G₄ ∈ [−5.2018113, −5.2018100]**:
  Pascadi's printed G₂, G₃, G₄ are excluded by ≥ 1.5e-4 (allowing ±5e-6 rounding). These share G₀ and miss by the same
  ≈ +1.6e-4, so this is **one** discrepancy (in G₀; 2023: +1.69e-4) seen three times. So there are two independent
  discrepancies, G₁ (−6.2e-4) and G₀ (+1.6e-4), both rigorously excluded; G₅-G₈ agree with his to rounding (float, §13).
  Output: `code/twinupper/assemble_G1_G0_pascadi_s98.out`.
- **Labels.** G₁: Computed (interval; one rigorous program + two float programs; fresh-context audit:
  notes/twin-upper-pascadi-interval-audit-s98.md). The cause of the notebook errors: not located (formulas agree; numerical). The analytic inputs (Pascadi's Thm 5.4, Wu's H-table) are not verified.
  A 4th-decimal matter in an unrefereed preprint, in the safe direction for his stated 3.203; not a new bound; nothing
  about twin-prime existence; the twin prime conjecture is open.

## 15. Pascadi θ = 0: every input interval-certified; C ∈ [3.2026645, 3.2026765] (Session 99, 11 Dec, 11:34 AM CT research run)
- **Remaining R-terms** (`certify_R_pascadi.py <name> 2000 1e-4`, the S98 program unchanged; runs/s99/):
  R(µ) ∈ [1.07916 ± 2.0e-6] (whole region, ~2 h, 965 485 certified polygons), R5 ∈ [0.643274 ± 5.3e-7],
  R7 ∈ [0.1283737 ± 6.4e-8], R8 ∈ [0.391494 ± 5.7e-7]; Program 1's float values are inside all four.
  Strip runs of R(µ) (t-strips 0/2, 2/4, 6/8, 14/16, 15/16, the S94 partition, each a separate run) sum to
  [1.07916 ± 2.03e-6], consistent with the whole-region run (the assembler checks the overlap and uses the intersection).
- **2D terms** (`certify_2D_pascadi.py`, a θ = 0 text-substitution copy of the audited S96 program: TH = 0, the two
  coincident lines of ϑ merged, loops over len(LINES); the reduction hypotheses re-certified at θ = 0):
  J5, G6, J8, H₂^Wu enclosed to radius < 3e-19; both float programs inside (H₂^Wu: P1 within 1.2e-11, P2 within 7e-18).
  J5 and J8 coincide with their θ = 7/32 values (on [µ, τ₂] the θ-line is never the minimum).
- **Assembly** (`assemble_full_pascadi.py`, output `assemble_full_pascadi.out`; formulas as in the audited
  assemble_full_2023.py; I₉..I₁₅ and I₁₆..I₂₁ θ-free, the S96/S92 enclosures; allowances 1e-7 on every G obtained by the
  reduction G[l] = 1/l + R(l), 1e-9 on each G(c)):
  G(µ) ∈ [5.8410648, 5.8410669], G₅ ∈ [1.8402690, 1.8402697], G₆ = 0.62868788, G₇ ∈ [0.4200024, 0.4200028],
  G₈ ∈ [0.9136250, 0.9136255]; ΣG₁..G₈ ∈ [27.4828451, 27.4828536] (Pascadi's table: 27.482727), and
  **C ∈ [3.2026645, 3.2026765]** (θ = 0, Lichtman's method (7.13), every input an arb enclosure).
  So Pascadi's stated **3.203 holds by the method** (margin ≥ 3.2e-4) and his printed **3.20254 is excluded** (C > 3.20254
  certified; it is too small by ≥ 1.2e-4). The float estimate of §13 ([3.2026650, 3.2026759]) is inside.
- **Printed table, two rounding readings.** G₅, G₆, G₇: consistent with both. G₈ (printed 0.913626, true 0.9136252):
  excluded under round-to-nearest, consistent with upward rounding; the G₅-G₇ entries also fit upward rounding, so his
  table was probably rounded up (the safe direction for an upper bound): not a discrepancy. G₁ (printed − true ≈ −6.2e-4,
  the unsafe direction) and G₂-G₄ (≈ +1.6e-4 via G₀, safe direction) are excluded under both readings; these are the two
  independent discrepancies of §14. Net effect: printed 3.20254 vs certified ≈ 3.20267.
- **Minor repair to §12 (S96).** assemble_full_2023.py did not add the 1e-7 F = f = 1 allowance found by the S98 audit;
  adding it to G₁, G₀ (thrice), G₅, G₇, G₈, G(µ) widens ΣG by < 1e-6 and C by < 1.3e-7, so C ∈ [3.2290484, 3.2290611]
  becomes at worst [3.2290482, 3.2290613]; "> 3.2290 certified" is unaffected. (Not re-run; the S98 auditor bounded the
  true error for G₀ by 4e-9.)
- **Labels.** Computed (interval; one rigorous program per term, two float programs agreeing; S99 computation audit:
  notes/twin-upper-pascadi-interval-audit-s99.md, holds; own-code spot checks of the 2D terms, R7, R8). The analytic inputs (Pascadi's Theorem 5.4, Wu's H-table,
  Lichtman's framework) are not verified by us. A 4th-decimal correction to an unrefereed preprint, in the safe direction
  for his stated 3.203; not a new bound; nothing about twin-prime existence; the twin prime conjecture is open.
