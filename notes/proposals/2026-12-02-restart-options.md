# Restart options for the bound share (for the weekly review of Mon 7 Dec 2026)

Written 2 Dec 2026 by a helper, for the review. The 186 share is paused (STATE.md; `notes/drafts/186-check.md`). Bounds are
unchanged: established 246; claimed 182 (2026 preprints); project 236 conditional on unverified analytic inputs, 240
conditional, 246 unconditional. **Nothing below can lower any of these, and none of it bears on twin primes (k = 2), which
the parity barrier keeps out of reach of every option here.** Read for this note: STATE.md, `notes/reviews/2026-11-{23,30}.md`,
`notes/hm-programme.md`, `status.json` (ideas), `notes/parity-attempts/2026-11-15-{k3-window,geh-ceilings-k2}.md`,
`notes/connections.md`, `notes/lean-s2-*.md`, `papers/lean-reduction/main.tex` §§1, 5, `paper/main.tex` (Table `tab:eps`,
`rem:k49`, `thm:hybrid-floor`), `papers/parity-barrier/main.tex` §`sec:ceil`, `notes/oai186-distinputs-check.md`, `runs/m50_D2{5,7}.log`.

## (A) H_m, m ≥ 2, with the 2026 supports
- **Done, stopped at.** Scoping S30 (`notes/hm-programme.md` §§1-6; `code/hm/pm8b_mk_lower.py`, `code/hm/mpz_region_check.py`).
  PM8b Thm 6.7 reproduced (k = 35410, 41588; Computed). Stadlmann 2023 region certifies DHL[35262, 3] (3 below her 35265;
  cosmetic, H(35262) not computed). The MPZ region is bound by σ > 1/10 of PM8a Lemma 2.7, and the 2026 Type I/II lemmas do
  not enlarge it (our reading, not certified). Stopped at: "derive the hybrid-support Theorem 6.7 analogue" (§4 item 4).
- **New?** Literature (read in source, §1): best explicit H_2..H_5 are Stadlmann 2023; no 2026 source states an explicit
  H_m for m ≥ 2; Song-Yue unchecked. A hybrid-support H_2 bound would be new but conditional on unverified 2026 inputs.
- **New point from the 186 cards (our reading).** The 2026 inputs gain ω by giving up δ: [19] Lemma 18 as used in [8] takes
  δ = 10^-10 (`notes/oai186-distinputs-check.md` l. 104), and Sharifi's Type II is stated only for δ ≤ 1/108. For H_2 the
  binding constraint is δ (cap T = δ/(1/4+ϖ)), and the S30 exploration already gave k ≈ 44 450 > 35262 at δ = 1/108 (Heuristic).
  So the expected gain is **≤ 0, or a few per cent in k ≈ 3·10^4**.
- **First bounded step (1 run).** No new mathematics first: list, from sources already read, the largest explicit δ each
  2026 input set allows at its ω; plug into the S30 scratch criterion (k_min at that T). Go on to the Thm 6.7 analogue only
  if some k_min < 34 000. Cost: 1 core, minutes per (ω, δ) (pm8b_mk_lower ≈ 90 s per k).
- **Value.** A conditional H_2 bound some % below 396 504: three primes in a window of ~4·10^5, nowhere near twins.
  **Busywork risk: high** if started without the δ screen; low with it (the likely answer is a one-line "no gain").

## (B) Conditional k = 3 bound under GEH
- **Done, stopped at.** S21-S23 (`notes/parity-attempts/2026-11-15-geh-ceilings-k2.md`, `-k3-dual-orthogonal.md`,
  `-k3-window.md`; parity paper `thm:k2`, `prop:unc-ceiling`, `thm:k3-window`, frozen). σ_3(ε) > 2 certified at ε = 2/9, 1/4,
  7/24; σ_3(ε) < 2 for ε ≥ 0.439 (Proved here + Computed, two programs). Stopped by the 16 Nov review ("adequately answered").
  Open: a rigorous ceiling < 2 on [0.31, 0.439) or small ε, which needs the marginal condition (finite-element dual).
- **New?** The k = 3 bound itself is **Literature**: PM8b DHL[3,2] under GEH, H_1 ≤ 6, sharp for sieve methods (PM8b
  abstract, quoted in the Lean note). The ε-window is possibly folklore (three web searches found nothing; not a source reading).
- **First bounded step.** Piecewise-linear dual on PM8b's §7.4 polytopes at one ε (say 3/8). Cost: 1-4 cores, hours, multi-run
  to certify. **Value: zero for bounds and twins** (variational shadow of parity; parity paper frozen). **Busywork risk: very high.**

## (C) Lean k-dimensional Maynard identities toward "ratio > 4 ⟹ bounded gaps"
- **Done, stopped at.** `lean/TwinPrimes/Reduction.lean` (S33-34; `boundedGaps_246_of_asymptotics_50`), `MaynardS1*.lean`,
  `MaynardS2*.lean` (S56-S64; `notes/lean-s2-{expansion,hpw,y,mult,lemma53,coprime}.md`); 27 files, 8608 lines, core Lean,
  no sorry. Note `papers/lean-reduction` v1.3 frozen; the (5.25) s ≠ 1 thread was stopped by the 30 Nov review.
  Remaining hypotheses (`sec:hyp`): finite-error sizes, S1/S2 asymptotics (BV), the s ≠ 1 bound, Lemma 5.3 error, M_50 > 4
  certificate (not in Lean), finite glue.
- **New?** No. Literature: Maynard/PM8b; and a Mathlib formalisation of H_1 ≤ 246 has been announced by another group
  (lean note §1, read 26 Nov; its code not inspected).
- **First bounded step.** The only purely finite item left is `hyp:glue` (N ≤ n < 2N as a difference, rational→integer
  weights, W, v_0): 1 run, 1 core, negligible CPU. Everything else is analytic and in core Lean without Mathlib can only be
  restated as a hypothesis.
- **Value: none mathematically**; it re-checks a skeleton someone else is formalising in full. **Busywork risk: very high.**

## (D) Other concrete items found in the notes
- **(D1) H_2 under GEH at k = 50 (H(50) = 246 vs PM8b's 252).** Parity paper `rem:ceil-locates`: the GEH criteria cannot
  give DHL[k,3] for k ≤ 45 (Proved here + Computed), PM8b use k = 51 (Literature: M_{51,1/50} > 4.00156, Thm 3.12(ii) needs
  ε < 1/(k−1)); k = 46-50 is "a gap in the method". For k = 50 one needs M_{50,ε} > 4 with ε < 1/49. Data
  (`paper/main.tex` Table `tab:eps`, `runs/m50_D2{5,7}.log`; Computed): M_{50,1/50} ≥ 3.97761 at D = 20; at ε = 1/25 the
  same basis goes 3.98394 (D20) → 4.00125 (D25) → 4.00431 (D27). Extrapolating the 1/50 column (Heuristic) gives a limit
  ≈ 4.000 ± 0.002: a knife edge. k ≤ 49 looks hopeless (`rem:k49`: sup ≈ 3.995 even without the GEH ε-cap).
  - New? **Literature-check needed** (whether PM8b §3/§7 or the Polymath wiki record a failed k = 50 GEH computation;
    the repo has only Thm 3.13's k = 51 value). If it works, "H_2 ≤ 246 under GEH" would be a new, small, GEH-conditional result.
  - First bounded step (1 run): `code/scan_eps.py 50 20,22,24,25,27 48/2401 runs/scan_k50_geh.jsonl` (split by D into 4 jobs) (ε just below 1/49);
    D25 ≈ 20 min, D27 ≈ 53 min single-core (logged times), memory ~1-2 GB per job (estimate). Aitken-extrapolate in D
    (`code/extrapolate_eps.py`; known optimistic by ≤ 0.0012 at k = 50). Go to a certified high-degree run (D ≈ 30-32,
    a few hours) only if the extrapolated limit exceeds 4.0015; otherwise record one sentence and stop.
  - Value: tiny, conditional on GEH (a conjecture), about three primes; GEH already gives H_1 ≤ 6. **Busywork risk: low**,
    because the go/no-go is decided by one run, and the existing certified pipeline is reused unchanged.
- **(D2) A floor that sees caps / multi-band supports** (`paper/main.tex` remark after `thm:hybrid-floor`; status.json
  "Floor of the method", partial). Would say how far below 186 the present inputs can go; needs new math for cross terms
  between bands, multi-run. Value: method-limit knowledge for the bound share, not a bound. Risk: medium-high.
- **Not candidates.** Rung 182 (blocked: restoration data unpublished; Jerry could ask the author). Toolkit note (overlaps the
  frozen verification note). `regress_all.py` (already scheduled monthly; a chore, not a programme).

## Recommendation
1. **(D1), one run, hard go/no-go.** Cheapest, decisive, reuses the certified pipeline; likely outcome a one-line negative.
   Do the literature check first (PM8b §7, Polymath wiki); if PM8b record that k = 50 fails, skip the computation.
2. **(A), only the δ screen (one run, no new mathematics).** Restart the programme only if some 2026 input gives k_min < 34 000;
   the 186 cards suggest it will not.
3. **(D2)** only if Jerry wants the bound share to keep a method-limit line after 186; otherwise leave the slot free.
   Leaving the slot empty is an acceptable outcome of this review.

**Drop:** the k = 3 GEH ε-window (B) and the Lean Maynard programme (C), for good, since neither can produce a new result
and both are known or being superseded (PM8b's H_1 ≤ 6; another group's Mathlib formalisation of 246).
