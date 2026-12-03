# Scoping a check of the claimed H_1 ≤ 176 (Song–Yue arXiv:2612.03693v1) — for the 7 Dec review

Session 77 (11:34 AM CT research run, 3 Dec 2026). Input for the review question "open a check of the 176 claim?".
Status of the claim: **Claimed** (preprint v1, 2 Dec, 324 pp.; flag (f) of 3 Dec). Nothing here verifies the bound.
PDF: arxiv.org/pdf/2612.03693 (v1, SHA-256 6a1682b7…e46b0, same file as Session 76; not committed).

## What was checked this run (Computed; `code/news/sy176_lemma63_check.py`, /usr/bin/python3 -I, mpmath, ~33 s; output `.out`)
1. **Theorem 4.1 / Lemma 4.2 arithmetic (PDF pp. 36-37).** Exact rational arithmetic on the five printed
   (numerator, denominator) pairs: the least ratio is the last row (v ∈ ((15/16)V, V]) and equals
   1 + 5.935687·10^-8 > 1.000000059356864 (excess 1.2·10^-15). The printed statement is consistent. The relative
   margin is ~6·10^-8 (the 186 paper's margin was far larger).
2. **Lemma 6.3 (directed fourth-order Dickman cell integration, PDF p. 52).** Proof read line by line (Proved here as
   a check of their proof): α_j, β_j, η_j are exactly the corrected-trapezoid (Euler–Maclaurin) weights for
   f(u) = ρ(u−1)/u on cells of width 1/m, with f'(u) = −1/u² on (1,2) and f'(u) = −ρ(u−1)/u² − 1/(u(u−1)) on (2,3);
   the remainder (1/24)∫(u−a)²(b−u)² f⁽⁴⁾ has the right sign since f⁽⁴⁾ > 0; the bounds f⁽⁴⁾ ≤ 24 on (1,2) and
   ≤ 35/4 on (2,3) (value at u = 2⁺: 0.75 + 1.5 + 1.5 + 2 + 3) and 0 < −f⁽³⁾ ≤ 23/8 check out; the directions of
   L/U in the recursion are right because α_j, β_j > 0. Numerically, for m = 1, 2, 3, 7, 20, 50 (n = 3m) the printed
   recurrence encloses ρ(j/m) and the cell masses (59) (12 PASS). Negative controls: dropping 1/(30m⁵) or η_j breaks
   the enclosure (e.g. m = 20: 40 resp. 20 indices fail). Widths scale like m⁻⁴, so the relative width < 10⁻¹⁸
   claimed in Lemma 6.4 for m ≥ 1.4·10⁵ is plausible (Heuristic extrapolation; not recomputed at their m).

No error found in these two places. They are a tiny fraction of the argument.

## What a real check would involve (from the table of contents and §§4, 6.2; read only at that level)
- **Data are printed.** The trial ("frozen enriched 38-coordinate profile", Lemma 6.2, eq. (58)) has 1452 = 3·22·22
  exact dyadic coefficients in Lemmas C.15-C.17 (PDF pp. ~225-235), plus two perturbations (C.10) and the hereditary
  weight G_h (C.18). So, unlike rung 182, the inputs needed for an independent recomputation appear to be in the text
  (transcription from PDF required; no code or ancillary files are mentioned).
- **The objects are new for our pipeline.** The profile lives on a fragment/cap model with Dickman cell masses
  (grid N = 393216, ten cap indices, 3,931,780 cell masses), cubic B-splines in a radial variable and angular
  "signatures" — not the symmetric-polynomial trials our exact Gram pipeline (`code/mk_general.py`) handles. A main-term
  reproduction would need a new 38-dimensional cell-step integrator with directed rounding: a multi-run project.
- **The margin is 6·10^-8.** Any reproduction must be interval-exact; float evaluation cannot decide it. The losses
  (§7, 40 pp.) and the five-prime minorant distribution (§8, 50 pp.; with sheaf-theoretic inputs, App. A) are where an
  error would most likely sit; those are analytic, like 186's deep inputs that we left to an expert.
- **Cheapest decisive next checks (if the review opens a check):** (i) transcribe the 1452 coefficients and recompute
  one simple norm the paper prints (e.g. Z_plain or N_plain of Lemma 6.2, or one row of Lemma 7.2's V) — about one
  run, decides whether the printed data are internally consistent; (ii) read §4.3/§5.1 against our 186 cards to see
  which of its loss terms are the 186 ones re-used.

## Recommendation (for the review to decide)
Open at most a **one-run data-consistency check** (item (i)); do not start a full reproduction while the preprint is
one week old, v1, with a 6·10^-8 margin. Keep the number as Claimed with flag (f).
