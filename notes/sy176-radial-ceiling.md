# Song–Yue 176 (arXiv:2612.03693v1): Lemma 7.4 radial ceiling and Lemma 7.3 piece masses (Session 88, 7 Dec 2026)

Status of H_1 ≤ 176: **Claimed** (preprint v1). This is data consistency and a sanity check only. Nothing here verifies or
refutes the bound. Part (a) of the review's 176 item (notes/reviews/2026-12-07.md §4, §8); this was the last 176 run
before handing to an expert.

**Read (Literature, opened; PDF SHA-256 6a1682b7…e46b0, re-downloaded):** pp. 75–79 (Lemma 7.2 proof and table,
Lemma 7.3 piece table, Lemma 7.4).

**Computed** (`code/news/sy176_radial_ceiling.py`, `/usr/bin/python3 -I`, needs python-flint, mpmath, numpy; first run
30 min product stage on 4 processes, peak ~7 GB, then 78 s; output `code/news/sy176_radial_ceiling.out`). It reuses the
exact 2^-256 contraction of `sy176_eq66_check.py` (S80, audited), with one extra radial breakpoint at 376489, and
restricts the radial sum to index ranges. Masses are in units of I = ‖F‖².

| quantity (paper reference) | mass / I |
|---|---|
| total (control: reproduces printed L, /L − 1 = −2.075e-19, as in S80) | 1 |
| Lemma 7.4 ceiling ∫1{r ≥ 352699}F² (p. 79; value **not printed** in the paper) | **0.106466162433117184** |
| G1 piece 352699–376450, cap 196608 (p. 78) | 0.079969779621808951 |
| G1 piece 376451–376488, cap 186253 | 0.000072089585530181 |
| G2 piece 376451–393177, cap 186253 | 0.026496382811308233 |
| complement r ≤ 352698 | 0.893533837566882816 |

Checks (12 PASS, 0 FAIL): total reproduces L; the eight printed Lemma 7.2 rows sum below the printed V; additivity
(ceiling = G1a + G2 pieces, ceiling + complement = 1, both to 1e-25); all masses positive; G1b ⊂ G2. Cancellation in the
tail: Σ|WP|/I = 718 (grid-rounding bound 2.6e-19 of I), so the tail masses carry about 17 good digits.

**Findings.**
- The radial ceiling is **6556 times** the printed V (0.1065 against 1.62e-5). So Lemma 7.4 alone is useless for the
  margin, and the whole value of V comes from the event cover of Lemma 7.2: the offender conditions (two marks ≥ q,
  T(q) + (m−1)q > U) must remove 99.985 % of the tail mass. No inconsistency: the printed G1 rows (4.70e-7) are 5.9e-6 of
  the G1 piece masses (0.0800) and the printed G2 rows (1.58e-5) are 6.0e-4 of the G2 piece mass (0.0265), so every
  printed row total is below the trivial piece bound, as it must be.
- Consequence for an expert check: V (and its 88 % G2-rank row) cannot be sanity-bounded by any radial-only quantity;
  a check needs the marked-kernel contraction (K1/K2 insertion, Lebesgue small-mark law), which the review judged
  beyond the 176 budget. **Not done; the 176 line now stops** (review §8) and passes to an expert with flag (f).

**Not checked:** any V row (all need marked kernels); §6 main term beyond eq. (66); §7 losses; §8; analytic inputs.
Second program: none for the restricted masses themselves (the ingredients were checked by the independent S80 audit
program to 1e-18; the restriction is internally checked by additivity only). Heuristic/limited, as stated.
