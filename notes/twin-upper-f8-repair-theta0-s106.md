# F8 repair + re-tune at Pascadi's θ = 0 (Session 106, 14 Dec 2026 UTC)

**Label: Heuristic / exploratory (float64, two-parameter local probe, one program). NOT a certificate.**
Follow-up 0a(ii) of Session 104 (STATE.md). Upper bounds for twin primes only; nothing about their existence.

## Question
At Pascadi's θ = 0 (Lichtman's (7.10) method, arXiv:2309.08522v1; Pascadi arXiv:2505.00653v2, Cor. 1.4), the S103
gap-free point (ρ, τ₃, τ₂, µ, τ₁, ρ′) = (0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113) is interval-certified,
C ∈ [3.19364791, 3.19366288]. Does allowing µ and/or τ₂ slightly above 1/5, and paying the F8 window repair at level
11/21 (Maynard I, arXiv:2006.06572, Thm 1.1; the S104 reduction) on the corner K = {t + 4u > 1}, give a lower C?
In the refereed 2021 setting this was decisive (gap-free ≈ 3.30012 > 3.3; repaired 3.29958 < 3.3, S104-S105).

## Method
`code/explore/f8_repair_theta0_s106.py` (new driver; engines unchanged): C₀ from `code/explore/twin_upper_retune.py`
(Program 2, audited S101-S103) and the repair ΔC = (SI·ΔG(µ) + ΔG₅)/(5e^γ) from `code/explore/f8_corner_cost_level.py`
at level 11/21 (S104), with quadrature grid (40, 40, 240). Only τ₂ and µ were moved; the other four parameters stay at
the gap-free point. Output: runs/s106/theta0_repair_grid.jsonl, theta0_repair_pts.jsonl.

## Results (float)
| τ₂ | µ | C₀ | repair | C |
|---|---|---|---|---|
| 0.2 | 0.1999 | 3.19365536 | 0 | 3.19365536 (reproduces S102/S103) |
| 0.201 | 0.1999 | 3.19362365 | 1.94e-5 | 3.19364307 |
| 0.201 | 0.201 | 3.19354941 | 2.22e-5 | 3.19357161 |
| 0.202 | 0.202 | 3.19350877 | 8.97e-5 | 3.19359845 |
| 0.203 | 0.203 | 3.19352369 | 2.04e-4 | 3.19372755 |
| 0.2005 | 0.2005 | 3.19359110 | 5.5e-6 | 3.19359662 |
| **0.2012** | **0.2012** | 3.19353676 | 3.20e-5 | **3.19356878** |
| 0.2015 | 0.2015 | 3.19352204 | 5.02e-5 | 3.19357223 |

(14 grid points plus 4 refinement points; full table in the jsonl files.) Grid check at the best point: the repair
cost changes by 1.4e-4 relatively from grid (40, 40, 240) to (80, 80, 480), i.e. by about 5e-9 in C.

## Conclusion
- The repair + re-tune gains only about **8.7e-5** at θ = 0 (3.1935688 against the certified gap-free 3.1936554),
  roughly 0.003% of C. The repair cost grows quadratically, like (τ₂ − 1/5)² as in 2021, so the optimum sits at
  τ₂ ≈ µ ≈ 0.2012.
- A joint search over all six parameters might add a little more. Its scale is set by this probe: about 1e-4.
- Classification: **inconclusive / negligible gain**. Not interval-certified, and not worth certifying unless the
  14 Dec review decides to write the twin upper-bound line up. The gap-free certified value stays the reference at θ = 0.
- This is parameter optimisation of others' method. Its analytic inputs (Lichtman Prop. 7.1, Pascadi θ = 0, Maynard I at
  11/21, Wu's table) are unverified by us. Presumed wrong until checked; needs outside expert review.

Resume: `OMP_NUM_THREADS=1 python3 code/explore/f8_repair_theta0_s106.py grid` (~10 min on 4 cores);
`... pts '<json list of {"t2":..,"mu":..}>'`.
