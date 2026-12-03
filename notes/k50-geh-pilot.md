# Pilot scan: M_{50,1/49} (H_2 under GEH at k = 50) — data for the 7 Dec review

Session 77 (11:34 AM CT research run, 3 Dec 2026). Restart option (D1) of notes/proposals/2026-12-02-restart-options.md,
with the correction of notes/literature-check-h2-geh-k50.md (PM8b's remark after Thm 3.12 allows ε = 1/(k−1) = 1/49).
**Pilot data only: the review decides whether (D1) is restarted.** Question: is M_{50,1/49} > 4? (If yes, PM8b Thm 3.12(ii)
would give DHL[50,3] and H_2 ≤ 246 under GEH, vs. PM8b's 252 at k = 51. Small, conditional on GEH; nothing about twins.)

## Data (Computed: exact Rayleigh quotients of rational vectors, `code/scan_eps.py 50 D 1/49`, existing certified pipeline
`code/mk_general.py`, EVEN_ONLY; /usr/bin/python3 with python-flint 0.9.0; logs `runs/scan_k50_geh_D*.{jsonl,log}`)

| D | basis size | certified lower bound for M_{50,1/49} | (ε = 1/50, earlier runs) |
|---|---|---|---|
| 20 | 707 | 3.978086626973 | 3.977610309474 |
| 22 | 1041 | 3.985451720084 | — |
| 24 | 1508 | 3.990157956760 | — |
| 25 | 1780 | 3.991741896515 | — |
| 27 | 2526 | 3.994020819281 | — |

All are certified lower bounds, all < 4: none proves M_{50,1/49} > 4. (No second program was run, since nothing is claimed.)

## Extrapolation (Heuristic, `code/extrapolate_eps.py` models on D = 20, 22, 24)
- Geometric (Aitken): limit 3.99849. Power law: limit 4.00180 (α = 3.90).
- Their predictions for D = 25: 3.99183 / 3.99187; observed 3.99174 (below both). For D = 27: 3.99423 / 3.99445;
  observed 3.994020819281.
- Calibration: at ε = 1/25 the same models from D = 18, 20, 22 predicted 4.0119 / 4.0214; the certified D = 27 value is
  4.00431 and still rising, and the method is known to be optimistic by up to 0.0012 at k = 50 (proposal).

## Outcome
**No-go for (D1), by the proposal's own criterion (go only if the extrapolated limit exceeds 4.0015).** Certified values
rise 3.97809 → 3.99402 from D = 20 to 27, and both D = 25 and D = 27 come in BELOW the predictions of both models fitted
on D = 20-24 (D27: 3.99402 vs 3.99423 / 3.99445). So both extrapolations overestimate here; the geometric limit 3.9985 is
already below 4, and the power-law 4.0018 overshoots the later points (so its limit is likely too high as well). Heuristic conclusion: M_{50,1/49} is very
likely below 4 (or within ~10^-3 of it), so k = 50 does not give H_2 ≤ 246 under GEH with PM8b's criterion. This matches
the parity paper's "gap in the method" for k = 46-50 (rem:ceil-locates) and is a one-line negative, not a theorem
(no upper bound for M_{50,1/49} is certified). Recommendation to the review: close (D1); do not run higher D.
Total cost: about 1 h wall-clock on 3 cores.
