# Fresh-context computation audit of the S101 re-tuned interval certificate

**Audited claim (Computed, interval).** At Pascadi's θ = 0, Lichtman's (7.10)/(7.13) (arXiv:2309.08522v1, Prop. 7.1),
with every input an arb interval, at (ρ, τ₃, τ₂, µ, τ₁, ρ′, ε) = (0.274, 0.2579, 0.204, 0.203, 0.174, 0.12313, 0.002)
gives **C ∈ [3.19438813, 3.19440575]**. The float value from runs/s101/point_cert.json is 3.19439690.

**Scope.** This audit covers the computation only: the code, the run files and the assembly. The analytic inputs are
out of scope (Pascadi Thm 5.4, Prop. 6.6 / 7.1, Wu's H-table, and F7/F8 of notes/twin-upper-retune-s101-audit.md).

**Read.**
- code/twinupper/{certify_R_pascadi, certify_Gbig_pascadi, certify_2D_pascadi}_s101.py, certify_I_s101.py and
  lichtman_delta_arb_s101.py, each diffed against its audited original. Also the engine lichtman_delta_arb.py.
- assemble_retune_s101.py, diffed against assemble_full_pascadi.py.
- Every file in runs/s101/cert/, including jobs*.txt and xargs.log; runs/s101/point_cert.json.
- The reductions in the lichtman2023_Gn.py docstring, and pascadi2025_p2/check_args.py.

**Own code.** Scratchpad folder audit101/ (spot.py, closed.py, twod.py, gbar.py), run single-core with
OMP_NUM_THREADS=1, about 8 minutes of CPU in total.

## Verdict: **holds** (two cosmetic slips, one tight-but-valid allowance; no repair needed for the stated interval)

## Findings

1. **(holds) The copies differ from their originals only in the parameter header.**
   - `diff` of each of the five `_s101` files against its original (certify_R_pascadi.py, certify_Gbig_pascadi.py,
     certify_2D_pascadi.py, certify_I_2023.py, lichtman_delta_arb_2023.py) shows exactly one changed line each: the
     parameter tuple.
   - Every script predates every output (scripts 12:57:33, outputs 12:57–14:08). The job lists call the `_s101`
     scripts.
2. **(holds) No parameter-specific structure in the originals breaks at the new point.** I checked each place where
   it could.
   - **R certifier.**
     - Region vertex lists are built from the header names.
     - The v-structure (breakpoints, active lines, gates) is proposed numerically, then certified exactly on each
       polygon. A failing form cuts the polygon. A "zero max" or uncertified structure raises; nothing is silently
       dropped.
     - No kink list, ordering or "cut" constant is hard-coded.
     - Every run reports `tiny 0`, so the crude bound is never used.
   - **Gbar(c).**
     - Kinks of ϑ come from `kinks(mu, c)`, so the kink at t = 1/4 (now inside [µ, τ₃], since τ₃ = 0.2579) is split
       off automatically.
     - c > µ holds for all three c, including τ₂ = 0.204 > µ = 0.203.
     - Ψ uses the closed form only when its argument is ≤ 3. A(t) = c(t)/ρ′ − 1 ≥ 1.558 > 0.
   - **2D (J5, G6, J8, H2Wu).**
     - `checks()` re-certifies 0 < s ≤ 3 on J5/G6/J8 and c/ε − 1 > 3 for H2Wu. The assembler enforces it
       (`chk(D2.checks())`).
     - Numbers at the new point: G6 has s ∈ [1.47, 2.23] (the minimum is at (τ₃, τ₁), on the line 1 − 3t/2).
     - The H pieces are recomputed: [(0.203, 2), (0.211968, 1), (0.236594, 0), (0.25, 0), (0.252244, −1),
       (0.274, —)]. The kink 1/4 is included, and A(µ) = 2.2364 falls in Wu cell 2 ([2.2, 2.3]) as listed.
     - Domains need ρ′ < τ₁ < µ ≤ τ₂ < τ₃. These hold, with margins 0.051, 0.029, 0.001 and 0.054.
   - **I₉..I₁₅.**
     - `D3` matches the driver's `LI_D3` entry for entry. The first audit checked that table against the paper's
       D₉..D₁₅.
     - The docstring assumption "KMAX = 5 suffices since Xa ≤ 4.13" still holds. The largest Xa is now 4.027, in
       I₁₂. In any case KMAX only adds cut lines, and the ω table reaches SMAX = 7.
     - The utilities imported from certify_R_2023 (J, cut, bisect, poly_moments, A, aval) take no parameters.
   - **δ₁₆..δ₁₉.**
     - The engine's flags are (u ≥ t, v ≤ w). They encode only the orderings t ≤ u ≤ v ≤ w inside each box, through
       `lo = max(v_low, u, S − w_high)` and `hi = min(v_high, S − w_low, S/2)`. They do not depend on 4τ₃ < 1.
     - δ₁₆ is therefore handled correctly now that 4τ₃ = 1.0316 > 1, and comes out non-zero. The printed
       "Γ₁₆: 4τ₃ < 1 (δ₁₆ = 0): False" is a diagnostic only.
     - `E.D` is replaced before any call. The engine's own old header values (0.27195, …) are never read.
   - **1/ε reductions.** The argument bound is generic, so I recomputed it at the new point.
     - The minimum F/f argument is:
       - 97.75 for G(c), G0, G5 and G8 (((1 − µ)/2 − µ)/ε);
       - 76 for G7 ((1/2 − 2τ₁)/ε, down from 87);
       - 157 for Gbar.
     - All are ≥ 22, which is where the certified tail δ = 2.757e-12 applies.
3. **(holds) The R(µ) strips cover the triangle exactly once, and so do the R5 strips.**
   - Strip ends are exact Fractions ε + (µ − ε)·k/K. Strip 3/4 (the aborted K4 k3) is exactly the union of
     K16 strips 12..15 (12/16 = 3/4).
   - The printed areas sum to 0.0202005 = (µ − ε)²/2:
     - K4 strips 0–2: 1.2625e-3 + 3.7876e-3 + 6.3127e-3;
     - K16 strips 12–15: 1.9727e-3 + 2.1305e-3 + 2.2883e-3 + 2.4462e-3.
   - R5 strips K2 0 and 1 have areas 7.974e-4 + 2.392e-3 = 3.1896e-3 = (µ − ρ′)²/2.
   - The assembler reads only these seven Rmu files and the two R5 files. It never opens Rmu_K4_k3.killed.
   - A budget of 1e-3 instead of 1e-4 on strips 12–15 only widens their radii, which enter the result.
4. **(holds) Parsing, radii and signs in the assembly.**
   - **R values.** Each R value is mid + ball(rad.mid + rad.rad + 1e-38). The bracketed and the bare-radius forms of
     `rad` are both parsed. The midpoint radius is checked ≤ 1e-38, and each strip label k/K is checked.
   - **I values.** Each I is mid + ball(mid radius + 1.000001·rad.upper + rad radius). The assembler checks
     `sorted(I) == 9..15`, so a missing or extra result would stop it.
   - **G(c).** Each G(c) is the printed centre ± (printed radius + 1e-9), as in S98/S99.
   - **δ sum.** The printed [lo, hi] at 10 significant figures is widened by 1e-12, which exceeds the rounding of
     the printed endpoints (≤ 1e-12).
   - **Formulas.** These lines are byte-identical to assemble_full_pascadi.py and match the lichtman2023_Gn.py
     reductions and the float driver's `C = (ΣG − H2Wu + G(µ)·ΣI)/(5e^γ)`:
     - G1 = 4(1/ρ′ + R(ρ′)) + 1/τ₁ + R(τ₁);
     - G0 = −A/ρ′ + R0;
     - G_{2,3,4} = G0 + Gbar(ρ, τ₂, τ₃);
     - G5 = A²/(2ρ′) + J5 + R5;
     - G7 = log(τ₁/ρ′)/ρ′ − 1/ρ′ + 1/τ₁ + R7;
     - G8 = log(µ/τ₁)(1/ρ′ − 1/τ₁) + J8 + R8;
     - G(µ) = 1/µ + R(µ).
   - **Parameters.** The closed-form parts use the new values `rhop, t1, mu = 0.12313, 0.174, 0.203`, and the 2D
     module is imported from the `_s101` copy.
   - **W = 1e-7.** It is added to G1, G0, G5, G7, G8 and G(µ), exactly as in S99. G0 enters G2–G4 three times, so
     its W is counted three times; that is conservative.
   - **ΣI.** It includes I₉..I₁₅ and δ₁₆..δ₁₉.
   - **I₂₀ = I₂₁ = 0.** The assembler requires the delta run's line saying Γ₂₀ is empty (τ₂ + 4τ₃ = 1.2356 > 1) and
     Γ₂₁ is empty (6τ₃ = 1.547 > 1). Five or more primes ≥ x^{τ₂} cannot divide n ≤ x.
5. **(tight, valid) The W allowance for G1.**
   - The 1/ε terms of G1 = 4G[ρ′] + G[τ₁] total 3.493e4, against 3.475e4 at τ₁ = 0.163. Times δ = 2.7569e-12 this
     gives 9.63e-8 ≤ 1e-7, a margin of 4%.
   - The other G's are far below their allowances; for example, G(µ) has about 8.1e3 × δ = 2.2e-8.
   - The true error is much smaller, since the arguments are ≥ 76 and not 22. This is a note, not a repair.
6. **(slip, cosmetic) Stale float references in the copies.**
   - The text-substituted copies still print comparisons with the *printed-point* floats: `fl` in certify_R,
     `float_vals` in Gbig, `fl`/`fl2` in 2D, and `P1`/`NB` in certify_I. Hence the many "contained: False" lines in
     runs/s101/cert/*.out.
   - They are not used by the assembler, which compares against point_cert.json instead.
   - The docstrings likewise still describe the printed parameters.
   - Nothing to repair for the certificate. Anyone reading the .out files should ignore those flags.
7. **(slip, cosmetic) "G6 contained: False" in assemble_retune_s101.out.**
   - The G6 enclosure has radius 2e-18, and the double 1.226064574403029 differs from its centre at the 1e-16 level.
     So this is a last-ulp effect, not a disagreement.
   - My own dblquad from the definition gives 1.226064574403029.
8. **(holds) Independent spot checks** (own code, direct definitions, θ = 0 level with Pascadi's w(u,t,v) reading).

   | piece | own float | certified interval | |
   |---|---|---|---|
   | R(µ) (triple integral; composite Gauss–Legendre in (t,u), midpoint in 1/v, M = 2·10⁴) | 0.8913739 | Σ strips = 0.8913747 ± 6e-6 | ✓ |
   | R5 (same) | 0.5188508 | 0.5188528 ± 2.1e-7 (+ my quadrature error ~2e-6) | ✓ (near) |
   | R0 (M = 8·10⁴) | 0.20632686 | [0.20632646, 0.20632741] | ✓ |
   | G(µ) = 1/µ + R(µ) | 5.8174831 | [5.817478136, 5.817488031]; JSON 5.817482998 | ✓ |
   | J5 / G6 / J8 (dblquad of the definitions, F = 2e^γ/s) | 0.037268670196877 / 1.226064574403029 / 0.024185793656266 | match to 1e-15 | ✓ |
   | H2Wu (u-integral directly, Wu cells, t-breaks at the H crossings and 1/4) | 0.019534848181772 | 0.0195348481817718 ± 3e-21 | ✓ |
   | Gbar(ρ) / Gbar(τ₂) / Gbar(τ₃) (direct u-quad with the float F) | −2.01389809523 / −0.03533705453 / −1.66554889212 | match to 1e-11 | ✓ |
   | δ₁₆ (plain Monte Carlo, 2·10⁷ points) | 5.606e-5 ± 3.4e-7 | [5.5530e-5, 5.6807e-5] | ✓ |
   | C rebuilt from the certified midpoints (own closed forms) | 3.19439694 | [3.19438813, 3.19440575] | ✓ |

   - My R quadrature carries an O(h) error from the gate discontinuities of ϑ₃ in v. R0 moved from 0.2063261
     (M = 2·10⁴) to 0.2063269 (M = 8·10⁴), into the interval, so the small offsets for R(µ) and R5 are mine.
   - The rebuilt G1..G8 agree with the assembled intervals and with point_cert.json to ≤ 1e-7.
   - ΣI agrees: midpoint 0.16111221, against the float 0.16111217.
9. **(holds) Run hygiene.**
   - xargs.log records that the first job batch was terminated (signal 15). Every output used was rewritten
     completely, by jobs2 (K16 strips) or jobs3 (R7, Rrhop, I, Gbig, 2D, δ).
   - Each used file ends with its RESULT and stats line.
   - The killed file is the only incomplete one, and it is unused.
10. **(out of scope, carried over)** The certificate does not touch the framework questions of the first audit. One
    is F7: well-factorability of p₁p₂ in G6 has a margin of only 0.0073 (τ₃ + 2τ₁ = 0.6059 < ϑ(τ₃) = 0.6132), and no
    certifier asserts it. The other is F8: the µ-corner for µ > 1/5. The interval is a statement about the formula
    (7.10) at these parameters, not about π₂.

## Summary (10 lines)
1. Verdict: the computation **holds**. C ∈ [3.19438813, 3.19440575] is a valid interval evaluation of (7.10) at θ = 0 and the new parameters.
2. All five `_s101` certifiers differ from their audited originals only in the parameter line.
3. No hidden parameter-specific logic breaks: kinks, H pieces, regions and orderings are all derived or certified at run time.
4. Kink t = 1/4 inside [µ, τ₃] is split off in Gbar, G6 and H2Wu. δ₁₆ (4τ₃ > 1) is handled by a generic engine.
5. R(µ) strips (K4 0–2 plus K16 12–15) and the R5 strips (K2 0, 1) tile their triangles exactly once, as exact areas confirm.
6. The assembly parses every RESULT with correct radii and signs. Formulas are identical to S99 with the new rhop, t1 and mu.
7. W = 1e-7 is applied as in S99. For G1 it is tight but valid (9.63e-8 ≤ 1e-7). I₂₀ = I₂₁ = 0 is enforced by an exact emptiness check.
8. Own float checks agree: R(µ), R0, R5, G(µ), J5, G6, J8, H2Wu, the three Gbar's and δ₁₆ (Monte Carlo), within the intervals or within my quadrature error.
9. Cosmetic only: stale printed-point float references in the copies ("contained: False" lines), and a last-ulp "G6 contained: False".
10. Not covered: the analytic inputs and the first audit's F7 (G6 well-factorability, margin 0.0073) and F8 (µ-corner).
