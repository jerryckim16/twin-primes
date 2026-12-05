# H_2 δ screen: option (A), first bounded step

5 Dec 2026, helper. This is an input for the weekly review of 7 Dec. It does **not** restart the H_m programme. It runs
the "first bounded step" of option (A) in `notes/proposals/2026-12-02-restart-options.md` (l. 22-24) with the decision
rule fixed there (l. 75): restart only if some input gives k_min < 34 000.

**Scope.** No bound in status changes. The established, claimed and project numbers (246; 176 claimed; 236
conditional) are untouched. Everything here concerns H_2 (three primes, k ≈ 3·10^4, windows ≈ 4·10^5). Nothing here
bears on twin primes: the parity barrier keeps k = 2 out of reach of every input below.

## Method

- Script: `code/hm/delta_screen.py`. It imports `code/hm/pm8b_mk_lower.py` unchanged: PM8b Thm 6.7 in arb balls, with the
  same Nelder-Mead over (θ, β) and the same bisection on k.
- Command: `/usr/bin/python3 -I code/hm/delta_screen.py code/hm/delta_screen.json`. Output is in `code/hm/delta_screen.{json,out}`.
- Runtime: 215 s on 1 core in total, 22-55 s per input. The ~90 s per k quoted earlier was a whole run: one Thm 6.7
  evaluation takes ~0.01 s.
- python-flint 0.9.0, mpmath 1.4.1 and numpy 2.5.3 had to be reinstalled for `/usr/bin/python3` with pip. They were missing.
- **Region inputs** (MPZ[ϖ,δ] on a linear region; PM8b Thm 3.10):
  - Criterion: M_k^{[T]} > 2/(1/4+ϖ), with δ = T(1/4+ϖ) inside the region. This is the same criterion as in
    `pm8b_mk_lower.py`.
- **Point inputs** (stated at a single level ϑ = 1/2+2ϖ0 and smoothness δ0, for a minorant with mass loss κ):
  - Criterion: M_k^{[T]} > 2/((1/4+ϖ0)(1−κ)), with cap T ≤ T0 = δ0/(1/4+ϖ0).
  - This is the transfer from `notes/hm-programme.md` l. 143. **It is Heuristic**: a criterion of PM8b Thm 3.10 type for a
    minorant is not proved here.
  - Elementary floor: for F on [0,T]^k, Cauchy-Schwarz gives (∫F dt_1)^2 ≤ T∫F^2 dt_1. Hence M_k^{[T]} ≤ kT, and the
    criterion needs k > threshold/T0.
- Every k_min below is certified at k_min by arb, given Thm 6.7. Minimality (that k_min − 1 fails) is heuristic, because
  it rests on the optimiser and on monotonicity in k, as in `notes/hm-programme.md` l. 123-124.

## Inputs and results (m = 2)

| Input | Largest explicit (ϖ, δ) recorded | Source in repo notes | k_min | Label |
|---|---|---|---|---|
| PM8a / PM8b Thm 2.5 | region 600ϖ+180δ < 7; optimum ϖ = 0.005419, δ = 0.02082 | `hm-programme.md` l. 89-90; `oai186-distinputs-check.md` l. 89 | **35 410** | Computed (= PM8b's k) |
| Stadlmann 2023 Cor 2 | region 80ϖ+80δ/3 < 1; hers (0.00556625, 0.0207987); optimum ϖ = 0.005627, δ = 0.02062 | `hm-programme.md` l. 41-44, 118-122 | **35 262** | Computed |
| [8] (OAI 186) Cor 2.19, prime side, r = 1 / 2 / 3 | 108ϖ+30δ < 1 / 280ϖ+80δ < 3 / 240ϖ+80δ < 3 | `sources-182.md` l. 70-71 (via the 182 paper's (3.4)); `oai186-distinputs-check.md` l. 119-120 | 37 522 / 36 103 / **35 262** | Computed. Exact: r = 3 equals Stadlmann's Cor 2, and r = 1, 2 lie inside it. r = 3 rests on [8] Prop 2.18 [Cl] |
| Union of all regions above | — | — | **35 262** | Computed |
| Stadlmann 2026 Lemmas 3-7 | no enlargement of the MPZ region (σ > 1/10 binds) | `hm-programme.md` l. 186-192 | 35 262 | Heuristic (input reading ours, unverified) |
| [8] Prop 2.22 / [19] Lemma 18 (minorant) | ϖ = 253/20000 (level 0.5253), δ < 10^-6 ([19]: δ = 10^-10), κ ≤ 2·10^-5 | `oai186-distinputs-check.md` l. 103-104, 127 | **> 2.0·10^6** (T0 = 3.8·10^-6) | Floor from M ≤ kT (Proved here, elementary). Transfer Heuristic. Thm 6.7 not run |
| Sharifi bundle (182): Type II + Type III + minorant | ϑ = 0.5284 (ϖ = 0.0142), κ' = 139/200000; δ only "sufficiently small", δ ≤ δ0 = 1/108 | `hm-programme.md` l. 68, 141-142 | **44 387** at δ = 1/108 (T0 = 0.03505, threshold 7.57529) | M bound Computed; input and transfer Heuristic. δ = 1/108 is an upper end, so the true k_min is ≥ this |
| Song-Yue 2026 | not recorded | `hm-programme.md` l. 62-63 | — | not determined |

Further details:
- **Sharifi break-even (Computed, same criterion).** k = 33 999 would need T0 ≥ 0.05141, i.e. **δ ≥ 0.01358** at
  ϖ = 0.0142. That is 1.47 times the largest δ the source allows (1/108 = 0.00926). This matches the S30 estimate of
  "≈ 34 600 at T = 0.05" (`hm-programme.md` l. 145-146).
- **Earlier values reproduced.** S30's 35 262 and 35 410 are reproduced exactly. The S30 exploration's "≈ 44 450 at
  δ = 1/108" becomes 44 387.
- **Ordering of the region inputs.** In the regions, δ is what binds. At the ϖ ≈ 0.0055 that the criterion needs,
  Stadlmann's region allows the largest δ. PM8a's region is larger only for ϖ < 1/240, and the optimiser never uses that part.

## Decision

**No gain.** The smallest k_min over all inputs is 35 262 (Stadlmann 2023 = [8] r = 3), which is not below 34 000.
Every 2026 input gives k_min ≥ 35 262, and the two minorant inputs are far worse (44 387; > 2·10^6) because their δ is
small. Option (A) should not be restarted on present inputs. It would need an explicit δ ≥ 0.0136 at ϑ ≈ 0.528. No
source recorded in the repo gives one.

## Not determined

- The admissible δ of the Sharifi Type II/III at ϑ = 0.5284. Only the upper end 1/108 is recorded, so that row is optimistic.
- Song-Yue's inputs (not read).
- Whether [8] Prop 2.18 (App. A.4) holds: [8]'s r = 3 row is conditional on it. It does not matter here, since the row
  equals Stadlmann 2023.
- A rigorous criterion for minorants in the H_2 setting (the transfer is the heuristic from S30).
- H(k) at any of these k (not computed).
