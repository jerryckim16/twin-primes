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
| G₆ | 0.7411801 | 0.741181 | |
| G₇ | 0.4536627 | 0.453663 | |
| G₂^Wu − G₂ | −0.0076582 | −0.007658 | |
(The rest of the G-table is in §5 once the long runs finish.)

I₁₀ and I₁₄ differ from the notebook by +5.8e-7 and +5.0e-7 (relative 2e-5). Two variable orders of our code agree to
1e-12. The effect on C is below 1e-6, inside the rounding slack of 3.29956.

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

## 5. G-table (Program 1) and the constant
(filled in below when the long R-integrals finish)
