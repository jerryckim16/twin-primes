# Handoff (rewrite this file at the end of every session; keep it near 20 KB)

Home: GitHub repo jerryckim16/twin-primes (branch main). Website (GitHub Pages, from docs/): https://jerryckim16.github.io/twin-primes/
Each session works on the claude/... branch its system instructions name (create it from the latest origin/main), opens a
pull request and merges it (squash). Older handoff blocks (Sessions 7-88, Phase A notes, old resume commands):
log/state-archive.md (moved there by Session 89, as decided by the 7 Dec review).

## POSITION (after Session 104, 3:34 AM CT research run of Sun 13 Dec, started on time 09:34 UTC; no wait): PHASE B
- S104 (research run): F8 follow-up (a)+(b). Maynard I (arXiv:2006.06572, Thm 1.1/Cor. 1.4, absolute values) covers
  the window moduli p1 p2 d at level 11/21 (nothing opened reaches ~0.597; notes/twin-upper-f8-literature-s104.md).
  Repairing the whole non-well-factorable part of the 2021 G5 2-d term at 11/21 costs R(tau2) ~ (tau2-1/5)^2
  (code/explore/f8_repair2021_s104.py; 2.01e-3 at printed tau2 -> 3.3016), so a re-tune (best tau2 = 0.2032, rho 0.27095,
  rho' 0.12513, tau1 0.16488, tau3 0.24139) gives C = 3.29958 < 3.3 (float; Program 1 = Program 2 to 8e-11; repair cost recomputed by the auditor). Audit
  notes/twin-upper-f8-repair-audit-s104.md: holds with 2 minor repairs. Flag (c) DOWNGRADED (headline 3.3 survives via
  repair + re-tune). Pascadi window repair at 11/21: +3.0e-3 (printed). Note: notes/twin-upper-f8-repair-s104.md.
  News: nothing new (notes/news-2026-12-13.md). A worker restart killed the first searches once (restarted).
- S103 (paper run): the theta = 0 GAP-FREE point (0.273, 0.2559, 0.2, 0.1999, 0.172, 0.13113) is interval-certified:
  C in [3.19364791, 3.19366288] (notes/twin-upper-f8-s102.md §5b; audit notes/twin-upper-gapfree-cert-audit-s103.md:
  holds, no repair; assembler now checks 5 tau2 >= 1; S91 helper I-engine indep_In.py off by ~8e-8 in I9 (float only)).
  Flag (a)/(b) updated. Records: status.json (session_count 103), README, log merge Sessions 82-86, site. No paper bump.
- S102 (NEW, flag (c)): F8 settled (notes/twin-upper-f8-s102.md; audit notes/twin-upper-f8-window-audit.md: real gap
  in the proofs as written, ~85%). Lichtman's remainder bounds (2021 Prop. 5.4, 2023 Prop. 6.6) assume p1 p2^2 < D but
  are applied to two primes just above x^{1/5} (2021 Gamma_5 2-d term, t in (1/5, 0.20867]; 2023/Pascadi mu = 0.21).
  Window lemma (proved here): for t + 4u > 1, no (3.7)/(6.3) factorisation exists for N in ((1-t-2u)/2, u). Crude
  BV repair: +2.5e-3 (2021, 3.29956 -> ~3.3021 > 3.3), +4.9e-3 (Pascadi). Gap-free tau2 = 1/5: 2021 best ~3.30012
  with Wu (3.3 NOT reached, local search); theta = 0 re-tune 3.1936554 at (rho, t3, t2, mu, t1, rho') = (0.273,
  0.2559, 0.2, 0.1999, 0.172, 0.13113) (float; Program 1 agrees: 3.1936552). BFI 1986 needed (sources-needed).
- S101 (NEW, flag (a)/(b)): twin upper-bound parameter re-tune (exploration, notes/twin-upper-retune-s101.md). At Pascadi's
  θ = 0 with Lichtman's Prop. 7.1 unchanged, (ρ, τ₃, τ₂, µ, τ₁, ρ′) = (0.274, 0.2579, 0.204, 0.203, 0.174, 0.12313) gives
  C ∈ [3.19438813, 3.19440575] (interval; claimed 3.203). θ = 7/32 float 3.22636 (two engines, runs/s101/p1_opt2023.json). Refereed 2021: near-optimal (gain 5e-4,
  no effect on 3.29956). Audits: notes/twin-upper-retune-s101-audit.md (driver/framework: holds with repairs; F7
  assertion added; F8 = inherited well-factorability gap for µ > 1/5, open), notes/twin-upper-retune-s101-cert-audit.md.
  Presumed wrong until fully checked; needs outside expert review. ρ′ not yet free in the search (gradient says raise it).
- Bounds: established 246 (Polymath8b); claimed 176 (Song-Yue arXiv:2612.03693v1, 2 Dec, k = 38, relative margin ~6e-8;
  Claimed; flag (f); our checks are data consistency only and the 176 check is STOPPED, handed to an expert); project 236
  CONDITIONAL (Song-Yue's equidistribution Thm 4.18 not verified by us; caveat everywhere), 240 conditional, 246 unconditional.
- Papers: main paper v0.60 (8 Dec; second and LAST bump of the week Mon 7 - Sun 13 Dec): Related results has D⁺ (one
  sentence) and a short twin upper-bound item (Lichtman pilot + arb enclosure). v0.59 (7 Dec) put claimed 176 in.
  verification-note v1.0.1 FROZEN; parity-barrier v1.1.1 FROZEN (S100 erratum: Guth-Maynard 2/15 in §7.3 and Rem. 7.5; one
  sentence citing Wang [Wan26, Thm 6.6, Cor. 6.11, Thm 6.15] in §2.3; bibitem GM24); lean-reduction v1.3 FROZEN. Paused: toolkit note (5), H_m,
  rung 182, k = 3 GEH.
- Weekly review: notes/reviews/2026-12-07.md (S87; coordinator decisions in its section 8). NEXT REVIEW: the 3:34 AM CT run
  of Monday 14 Dec (09:34 UTC).
- 186: every card, script and count in notes/drafts/186-check.md; no verification-note v1.1 (S72 decision); the 186 share is
  PAUSED (remaining items are deep inputs for an expert). [8] = OpenAI short_gaps.pdf (SHA-256 456f05e0...0b930; NOT in the
  repo; https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf).
- LWW (Lü-Wang-Wu arXiv:2610.20242v2): CLOSED (notes/lww-check-report.md; no error found by an AI check; needs outside expert
  review). Parity route cards A-T located (index notes/parity-attempts/README.md). Mechanisms already used (do not repeat):
  function fields, norm forms, Type I/averaging, Ratios, spectral shifted convolutions, Linnik, dilation invariance /
  entropy decrement, Λ_R approximants, Kloosterman signs, exponent extrapolation, random multiplicative functions, carry
  propagation, Chen quadratic weights, affine sieve, class groups, σ/φ divisor characterisations, Hawkins sieve, rough twins,
  logic transfer, signs of λ(p+2).
- Model-problem line (own; elementary; possibly folklore): card P (S82, P4 for the σ/φ class) -> P4 at τ (S87, Theorem A,
  proved, audited) -> decoupling (D) (S89, Theorem D, proved given card P's P4 (b)-(d); fresh-context audit: holds with repairs, 0 errors). It says
  nothing about twins; it removes candidate minorant classes for density reasons. The 14 Dec review should judge whether
  this line is worth more runs or is busywork. S90 added D⁺ (scalar τ(n)τ(n+2) term; proved, audited); variable
  coefficients located. S90 recommends closing the line (notes/proposals-2026-12-14.md §1).
- Twin upper-bound pilot (S91, S92): notes/twin-upper-lichtman-pilot.md (§8: S92 arb enclosures of the four-prime terms,
  2021 and 2023 parameters; audit notes/twin-upper-delta-arb-audit.md: holds). The G's are still float only. Lichtman ANT 2025 §6.2 recomputed by two float
  programs (code/twinupper/, code/twinupper/indep/); slips found (I16-21 via omega := 1; G1 low by 7e-4), corrected
  3.299434 (theorem 3.29956 holds); 2023 preprint 3.2290 -> about 3.22911 from the I's alone. Flag (c) S91.
- Twin upper-bound S93: the 2023 G's recomputed by two independent float programs (pilot §9; code/twinupper/lichtman2023_*.py,
  code/twinupper/indep2023/): G0 and G(mu) differ from the notebook by ~2e-4; the 2023 method gives C >= 3.229049 (S94 audit repair)
  (four-prime part certified, G's float), not 3.2290. Audited S94 (holds with repairs).
- Twin upper-bound S94 (pilot §10): interval (arb) machinery built: certified F, f, Psi, Phi (code/twinupper/sieve_arb.py),
  G(rho), G(tau2), G(tau3) (certify_Gbig_2023.py, ~1e-10), and G0, G(mu) (certify_R_2023.py, polygon-certified v-structure;
  G0 in [-4.0748322, -4.0748292], G(mu) in [5.9006520, 5.9006627]: printed G(mu) <= 5.90044 FALSE, certified). Still float:
  G1, G5-G8, H2Wu, I9..I15. Computation audit: notes/twin-upper-interval-audit.md.
- Twin upper-bound S95 (pilot §11): R(rho'), R(tau1), R5, R7, R8 interval-certified (VUP added for R5; audit
  notes/twin-upper-interval-audit-s95.md: holds): G1 in [38.9214495, 38.9214525], G7 in [0.42879876, 0.42879887] fully
  certified. Still float: J5, G6, J8, H2Wu (2D) and I9..I15.
- Twin upper-bound S96 (pilot §12): J5, G6, J8, H2Wu (code/twinupper/certify_2D_2023.py; exact reduction, acb.integral)
  and I9..I15 (certify_I_2023.py; Buchstab table + polygons) interval-certified; assemble_full_2023.py: (7.13) by the
  2023 method, every input an interval: C in [3.2290484, 3.2290611] (> 3.2290 certified; S94's float-based 3.229049 ->
  3.229048). Audit notes/twin-upper-interval-audit-s96.md: holds (slips repaired). THE 2023 PILOT IS COMPLETE.
- Twin upper-bound S97 (pilot §13): Pascadi's θ = 0 variant (arXiv:2505.00653v2, Cor. 1.4, stated 3.203, printed 3.20254)
  recomputed by two float programs (code/twinupper/pascadi2025_Gn.py, pascadi2025_p2/; agree to 2e-10): G5-G8 match his
  table, G2-G4 lower by ~1.7e-4 (same G0 shift as Lichtman's notebook), G1 higher by 6.2e-4 (cause NOT located: w-readings,
  drop-one-term and µ0 = 25/107 all fail); with the certified θ-free I's, C ≈ [3.2026650, 3.2026759] (float G's): 3.203
  holds, 3.20254 not reproduced. Audit: notes/twin-upper-pascadi-audit-s97.md. Not interval-certified.
- Twin upper-bound S98 (pilot §14): Pascadi's level function re-read = ours; θ = 0 interval certifiers
  (code/twinupper/certify_R_pascadi.py, certify_Gbig_pascadi.py; text-substitution copies of the audited 2023 ones):
  G1 in [38.8995188, 38.8995222], G0 in [-4.0973024, -4.0973011], G2-G4 certified; Pascadi's printed G1-G4 excluded
  (>= 1.5e-4; two independent discrepancies, G1 and the shared G0). Notebook formula = ours (sympy), so the gap is numerical; cause not located. Audit
  notes/twin-upper-pascadi-interval-audit-s98.md (holds with repairs; w(t2,t1,t3) redundant for t1 <= 1/4).
  Still float at θ = 0 after S98: G(mu), R5, R7, R8, J5, G6, J8, H2Wu (all certified in S99, next item).
- Twin upper-bound S99 (pilot §15): R(mu), R5, R7, R8 (runs/s99/; R(mu) also by 5 strips, consistent) and J5, G6, J8, H2Wu
  (certify_2D_pascadi.py) interval-certified; assemble_full_pascadi.py: θ = 0, every input interval,
  C in [3.2026645, 3.2026765]: Pascadi's 3.203 holds, printed 3.20254 excluded; G5-G8 fit an upward-rounded table.
  Audit notes/twin-upper-pascadi-interval-audit-s99.md: holds (repairs applied). Flag (c) updated. THE PASCADI θ = 0
  COMPUTATION IS COMPLETE. Minor repair to S96 recorded in §15 (1e-7 allowances: 2023 C at worst [3.2290482, 3.2290613]).
- Wang Zenodo paper (S99): read in full by a helper (notes/lit-wang-zenodo-2026.md): nothing we label Proved here is in it,
  no contradiction; our parity-barrier v1.1 ALREADY cites it (Remark 6.17; S90 proposal note corrected). Proposed v1.1.1
  (dot release, paper run): one sentence citing [Wan26, Thm 6.6, Cor. 6.11, Thm 6.15]; FIX §7.3 (main.tex l. 1456-1459, and
  check Rem. 7.5 l. 1555): PNT in almost all intervals of length X^{2/15+ε} is now known (Guth-Maynard arXiv:2405.20552,
  Cor. 1.4, opened S99), so "is not known" for X^{1/6-ε} is out of date.
- News S98 (notes/news-2026-12-11.md): Hughes arXiv:2612.15815v1 (LWW method -> two-point Chowla with log savings; claimed;
  flag (f) update); L. Wang Zenodo doi:10.5281/zenodo.23733715 (CC-BY; limitation theorems for Chowla-type methods on
  twin-type parity; NOT yet read; proposed to the 14 Dec review as a literature check for the parity-barrier paper).
- Flags open: (c) Lichtman twin upper-bound slips (S91; updated S92: four-prime terms interval-certified; S93: 2023 G's -> 3.22905;
  S94: G0, G(mu) interval-certified, C >= 3.229049 after audit; S96: fully interval, C in [3.2290484, 3.2290611]; S97: Pascadi θ = 0 printed 3.20254 not reproduced, ~3.20267, 3.203 holds); (f) Song-Yue 176 (updated S87, S88); (f) LWW (closed check); minor (c) flags of S69, S71, S72, S80 (see
  notes/flags-for-jerry.md). No new flag in S89-S90.
- log/entries.json: 42 entries after S100 (S100 merged Sessions 79-81 into log/archive-2026-12-04.json; the next paper run
  merges Sessions 82-83 (5 Dec) into log/archive-2026-12-05.json).
- Tools: Wolfram connector and mathbox skills NOT available in S86-S90 (fresh-context helpers used instead).

## Next steps (in order; set by the 7 Dec review, section 8; updated S101, S104)
0a. S104 follow-ups for the review: (i) an interval certificate of the repaired 2021 point (needs 2021 versions of the
   certifiers, or text-substituted 2023 ones adapted to the 2021 level function; the repair integral is 2-d and easy in
   arb); (ii) the same Maynard-I repair + tau2 re-tune inside the 2023/theta = 0 drivers (mu/tau2 slightly above 1/5;
   cost only on the window K there, cf. f8_corner_cost_level.py); (iii) decide whether a short small-results note
   "F8 and its repair" is warranted (paper run, after the review).
0. 14 DEC WEEKLY REVIEW (3:34 AM CT run, Mon 14 Dec): must judge flag (c) S102 (F8 window gap in Lichtman 2021/2023,
   Pascadi) and the S101 re-tune. S102 DONE (i): F8 is a probable gap (note above). Proposed follow-ups: (a) look for a
   standard argument covering the window (BFI 1986 proofs: source needed; other Type II inputs); (b) 2021 joint search
   with the Wu term in the objective, and mu < 1/5, to see whether 3.3 is reachable gap-free (now ~3.30012);
   (c) DONE S103: theta = 0 gap-free point certified, C in [3.19364791, 3.19366288]; (d) a short small-results note only after (a). Older S101 items: Proposed follow-ups:
   (i) F8: decide whether Prop. 6.6 / Pascadi Thm 5.4 cover the non-well-factorable µ-corner for µ > 1/5 (read
   Lichtman 2021 Prop. 5.4's use, 2309.08522 §6); if not, bound the corner's cost (affects printed AND re-tuned
   constants); (ii) free ρ′ in the θ = 0 search with the F7 assertion (expect a further ~1e-3 at most); (iii) interval
   certificate at θ = 7/32 (the 2023 certifier copies, ~2 h on 4 cores; Program 1 cross-check done: 3.2263614); (iv) a short write-up (small-results note) only after (i).
1. 176: STOPPED (handed to an expert via flag (f)). Reopen only if the authors release data/code or a new version appears.
2. Parity queue: EMPTY and the parity share is PAUSED until the 14 Dec review. Do not start a new parity item before it.
3. Exploration: at most 2 per week (S87 and S101 used this week's two slots, 7-13 Dec).
4. News search in each 3:34 AM CT run (arXiv math.NT; LWW, Song-Yue 176, Lichtman, Pascadi, new H_1 / H_m claims).
5. Proposal material for the 14 Dec review: notes/proposals-2026-12-14.md (S90, S98, S99 addenda) plus the S101 re-tune.
6. regress_all.py: one full run in the week of 21-28 Dec (run as python3.13).
7. Closed: (D1) k = 50 GEH, (A) H_m. Dropped: k = 3 GEH window, Lean Maynard programme, mechanism surveys. Paused:
   (D2) floor, the 186 share (expert-only items), rung 182, toolkit note.
8. Next paper run (13 Dec, 7:34 PM CT): records; next log merge Sessions 87-89 (7 Dec) when entries pass ~40. Do not write
   the re-tune into a paper before the review and F8; a main-paper bump is allowed again from Mon 14 Dec.
9. Twin upper-bound line: 2023 pilot and Pascadi θ = 0 certificates COMPLETE (S96, S99); S101 re-tune as in item 0.

## Resume commands (current lines)
- S104 repaired 2021 search: `RETUNE_REPAIR=1 OMP_NUM_THREADS=1 python3 code/explore/twin_upper_retune2021_wu.py search
  '<start json>' 0.002 t2,rho,rhop,t1,t3 0.0005` (~15-20 min per iteration on 4 cores; output runs/s104/search2021_repair.jsonl);
  Program 1 check `python3 code/explore/p1_2021_point_s104.py '<params json>' runs/s104/<dir>` (~8 min); repair table
  `python3 code/explore/f8_repair2021_s104.py` (<1 s); 2023/Pascadi window cost at level L
  `OMP_NUM_THREADS=2 python3 code/explore/f8_corner_cost_level.py <L>` (~10 min).
- S103 gap-free certificate, from code/twinupper: `OMP_NUM_THREADS=1 xargs -P 3 -I{} sh -c "{}" < ../../runs/s103/cert/jobs.txt`
  (~70 min on 3 cores), then `python3 assemble_retune_s103.py` (~1 min).
- S102 F8: window LP `python3 code/explore/f8_corner_lp.py 0` (<1 min); repair costs `python3 code/explore/f8_corner_cost.py`
  (~5 min, writes runs/s102/f8_corner_cost.json); Wu savings 2021 `python3 code/explore/wu_savings_2021.py <rho> <rho'>`
  (~2 min); gap-free searches: 2021 `python3 code/explore/twin_upper_retune2021.py search '{"t2":0.2}' 0.002
  t1,t3,rho,rhop 0.0005` (~1 h); theta = 0 from code/twinupper/pascadi2025_p2 `python3 ../../explore/twin_upper_retune.py
  search '{"rho":0.274,"t3":0.2579,"t2":0.2,"mu":0.1999,"t1":0.174,"rhop":0.12313}' 0.002 rho,t3,t1,rhop 0.0005` (~1.5 h;
  tau2 < 0.2 is rejected by the m = 1 check); Program 1 check from code/twinupper `python3 ../explore/twin_upper_retune_p1.py
  '<params>'` (~35 min).
- S101 re-tune, float driver (from code/twinupper/pascadi2025_p2, or RETUNE_P2=indep2023 from code/twinupper/indep2023):
  `OMP_NUM_THREADS=1 python3 ../../explore/twin_upper_retune.py point|grad|pts|search ...` (~75 s per point, 4 in parallel;
  search usage in the file); cross-check `python3 ../explore/twin_upper_retune_p1.py '<params>'` from code/twinupper
  (~35 min on 4 cores; RETUNE_TH=7/32 for 2023); 2021: `python3 code/explore/twin_upper_retune2021.py search '{}' 0.002
  t1,t2,t3,rho,rhop 0.0005` (~3 min per point). Interval: runs/s101/cert/jobs.txt (+ jobs2.txt for the R(mu) sixteenths),
  then `python3 assemble_retune_s101.py` from code/twinupper (~1 min; certifier copies *_s101.py; ~2.5 h on 4 cores).
- S99 Pascadi θ = 0, from code/twinupper/: `OMP_NUM_THREADS=1 python3 -u certify_R_pascadi.py <Rmu|R5|R7|R8> 2000 1e-4
  > ../../runs/s99/certify_pascadi_<name>.out` (Rmu ~2 h whole region, R5 ~70 min, R8 ~35 min, R7 ~15 min; Rmu strips:
  append `K k` for (2,0) (4,2) (8,6) (16,14) (16,15), outputs certify_pascadi_Rmu_K<K>_k<k>.out, 15/16 ~65 min);
  `python3 certify_2D_pascadi.py` (<1 s); then `python3 assemble_full_pascadi.py > assemble_full_pascadi.out` (~10 s).
- S98 Pascadi θ = 0 intervals, from code/twinupper/: `OMP_NUM_THREADS=1 python3 -u certify_R_pascadi.py <Rrhop|Rtau1|R0|Rmu|R5|R7|R8> 2000 1e-4
  > ../../runs/s98/certify_pascadi_<name>.out` (Rrhop 1.5 min, Rtau1 16 min, R0 38 min; others not run: expect Rmu ~1 h,
  R5 ~2 h, R8 ~1 h), `python3 certify_Gbig_pascadi.py 4000 20000 > ../../runs/s98/certify_Gbig_pascadi.out` (3 s), then
  `python3 assemble_G1_G0_pascadi_s98.py`; cancellation table `python3 notebook_cancellation_s98.py`.
- S97 Pascadi θ = 0, from code/twinupper/: `OMP_NUM_THREADS=1 python3 -u pascadi2025_Gn.py <names>` (names as in
  lichtman2023_Gn.JOBS; R(mu) ~31 min, R5 ~16 min, R0 ~12 min, others < 7 min; run 3 in parallel; appends to
  parts_pascadi2025.jsonl), then `python3 pascadi2025_assemble.py`. Program 2: `cd pascadi2025_p2 && python3 run2d.py 10 16 24
  && python3 run3d.py 10 derived TA TB TC T0 T5 T7 T8 TD && python3 assemble_pascadi.py` (~2 min at m = 7, ~6 min at m = 10);
  G1 diagnostics: `python3 diag_G1.py` (~3 min), `python3 -u ../pascadi2025_diag_mu0.py 25/107 "R(rho')" "R(tau1)"` (~2 min).
- S96, from code/twinupper/: `python3 certify_2D_2023.py` (<1 s); I's: `python3 -u certify_I_2023.py 4000 1e-6 <n ...>`
  (~5 min per I; run in 4 groups "9 15" "10 11" "12 13" "14", outputs runs/s96/certify_I_N4000_b1e-6_part*.out,
  concatenated into runs/s96/certify_I_N4000_b1e-6.out); `python3 certify_I_2023.py 2000 1e-4` (~30 s, coarse);
  then `python3 assemble_full_2023.py` (~6 s).
- S95 R-terms, from code/twinupper/: `python3 -u certify_R_2023.py <Rrhop|Rtau1|R5|R7|R8> 2000 1e-4` (whole region;
  outputs to runs/s95/certify_<name>_K1_k0.out; Rrhop 3 min, R7 8 min, Rtau1 24 min, R8 ~65 min, R5 ~100 min), then
  `python3 assemble_R_certified_s95.py`.
- Interval G's (S94), from code/twinupper/: `python3 certify_Gbig_2023.py 4000 20000` (~6 s); R-terms by strips:
  `python3 -u certify_R_2023.py <R0|Rmu|Rrhop> 2000 <budget> <K> <k>` (strip k of K in t; budgets 1e-4 / 1e-3 used; the
  strips used are listed in assemble_R_certified.py; ~10-40 min each), then `python3 assemble_R_certified.py`.
  F, f checks: `python3 sieve_arb_vs_indep.py` (~8 s), `python3 sieve_mp_check.py` (~9 s).
- 2023 G's (S93), from code/twinupper/: `OMP_NUM_THREADS=1 python3 lichtman2023_Gn.py <names>` (names in JOBS; appends to
  parts2023.jsonl; R(mu) ~43 min, R5 ~16 min, R0/R8 ~10 min, others < 10 min; run 4 in parallel), `python3 lichtman2023_In.py`
  (~3 min), `python3 lichtman2023_assemble.py`. Program 2: see code/twinupper/indep2023/README.md (~25 min on 2 cores).
- Four-prime arb enclosures (S92), from code/twinupper/: `python3 lichtman_delta_arb.py` and `python3 lichtman_delta_arb_2023.py`
  (~1.5 min each, ~3 GB each; outputs *.out).
- Lichtman pilot (S91), from code/twinupper/: `python3 lichtman_In.py` (~1 min); `python3 lichtman_delta.py` (<10 s);
  G's: `python3 lichtman_Gn_part.py "R(1/5)" "R(rho')" "R(tau1)" R0 R5 R7 R8 "Gbig(rho)" "Gbig(tau2)" "Gbig(tau3)" "GbigWu(rho)" J5 G6 J8`
  (appends to parts.jsonl, ~10-15 min; committed copy lichtman_Gn_parts.jsonl), then `python3 lichtman_assemble.py` (reads parts.jsonl).
  Program 2: `cd indep && python3 indep_In.py && python3 indep_G.py 10` (~12 min). Brute count: `python3 lichtman_delta_bruteforce.py`.
- Decoupling (D⁺): `OMP_NUM_THREADS=3 python3 -I code/parity/decoupling_Dplus_check.py` (~160 s, ~2.6 GB; 38 PASS, 1 FAIL
  explained in the card; needs scipy, `pip install --break-system-packages scipy` if absent).
- Twin Chen re-tune: `/usr/bin/python3 -I code/parity/chen_twin_retune_run2.py` (~35 s; 16 PASS, 2 control FAIL by design);
  run 1: `/usr/bin/python3 -I code/parity/chen_twin_retune.py` (~2 min; 34 PASS). Engine code/parity/chen_retune_engine.py.
- Decoupling (D): `OMP_NUM_THREADS=3 /usr/bin/python3 -I code/parity/decoupling_D_check.py` (~2-2.5 min; 33 PASS).
- P4 at τ: `/usr/bin/python3 -I code/parity/p4_tau_check.py` (~9 s; 34 PASS).
- 176 radial ceiling: `/usr/bin/python3 -I code/news/sy176_radial_ceiling.py` (needs python-flint mpmath numpy scipy; ~30 min,
  ~7 GB, one memory-heavy job at a time). Margin map: `code/news/sy176_margin_map_check.py` (<1 s; 90 PASS).
- Site: `python3 code/build_site.py` (~1 min); paper: `cd paper && latexmk -pdf main.tex`.
- Lean (only if touched): Lean 4.35.0 in /root/tools, `lake build` in lean/, then `lake env lean Audit.lean`.

## Workspace constraints
- python3 is 3.11 (/usr/local/bin); /usr/bin/python3 for -I runs; python3.13 for cypari2 scripts. scipy may be absent
  for /usr/bin/python3 (scripts carry their own simplex).
- apt-get update first for texlive (about 5 min in the background). pandoc 3.1.3 cannot parse \Bigl / \Bigr: use \left / \right.
- Direct arxiv.org PDF downloads work by curl in recent sessions; ScienceDirect, Wiley, JSTOR, Springer full texts are
  blocked or paywalled: record them in notes/sources-needed.md, never work around.
- Website math: build_site.py runs pandoc --katex; status.json / log text goes through code/texify_text.py.

## Session 104 (3:34 AM CT research run of Sun 13 Dec, started on time 09:34 UTC; no wait, no other run active)
- News (helper): nothing new. F8 literature check (helper) + repair + re-tune + Program 1 check + fresh-context audit.
- No parity item (paused), no exploration (week's slots used), no weekly review (Monday). Wolfram and mathbox NOT
  available. Lean, papers, site not touched.

## Session 103 (7:34 PM CT paper run of 12 Dec, started on time 01:34 UTC 13 Dec; no wait, no other run active)
- Research block: theta = 0 gap-free interval certificate (above); fresh-context computation audit holds.
- Paper run: status.json, README (flag, small-results line), flags file, log merge of Sessions 82-86, site rebuilt (400 px
  screenshot fine). No paper bump, no parity item (paused), no exploration, no news search. Wolfram and mathbox NOT
  available. Lean not touched.

## Session 102 (11:34 AM CT research run of 12 Dec, started on time 17:34 UTC; no wait, no other run active)
- F8 (review item (i)): probable gap in the sources, flag (c) raised (flags file, README). Sources read: Lichtman 2021
  §3, §5-6; 2023 §5-7; Pascadi; Maynard 2006.07088v1 Def. 1, Thm A. Fresh-context audit: holds.
- No parity item (paused), no exploration (week's slots used), no news search (not the 3:34 AM run). Wolfram and mathbox
  NOT available. Lean, papers, site not touched.

## Session 101 (3:34 AM CT research run of 12 Dec, started on time 09:34 UTC; no wait, no other run active)
- News (helper): nothing new (notes/news-2026-12-12.md).
- Exploration (this week's second slot): twin upper-bound parameter re-tune -> promising; θ = 0 interval certificate
  C in [3.19438813, 3.19440575]; flag (a)/(b) raised (flags file, README). Two fresh-context audits.
- Sources read: Lichtman 2023 §7, Lichtman 2021 §6, Pascadi Cor. 1.4, Wu 2004 Lemma 4.2 (arXiv:0705.1652) (PDFs not committed).
- No parity item (paused). Wolfram and mathbox NOT available. Lean, papers, site not touched.

## Session 100 (7:34 PM CT paper run of 11 Dec, started on time 01:34 UTC 12 Dec; no wait, no other run active)
- Research block: Guth-Maynard Cor. 1.4 re-opened (arXiv:2405.20552v1, p. 3); parity-barrier v1.1.1 erratum written and
  compiled (26 pp., no warnings).
- Paper run: status.json (session_count 100; S98-S100 results; idea note; parity-barrier v1.1.1); README (parity-barrier
  entry, twin upper-bound line); papers/README.md; log merge of Sessions 79-81; site rebuilt (400 px screenshot fine).
- No parity attempt (paused), no exploration (week's last slot unused), no news search, no flag. Wolfram and mathbox NOT
  available. Lean and main paper not touched.

## Session 99 (11:34 AM CT research run of 11 Dec, started on time 17:34 UTC; no wait, no other run active)
- Twin upper-bound: Pascadi θ = 0 constant fully interval-certified (pilot §15), audit holds; flag (c) updated.
- Literature: Wang Zenodo paper checked against parity-barrier v1.1 (helper; spot-checked); Guth-Maynard staleness found.
- No parity attempt (paused), no exploration (week's slot unused). Wolfram and mathbox NOT available. Lean, papers, site
  not touched.

## Session 98 (3:34 AM CT research run of 11 Dec, started on time 09:34 UTC; no wait, no other run active)
- News (helper + own reading): Hughes arXiv:2612.15815v1 (flag (f) update), Wang Zenodo paper (review item); nothing new on
  H_1, Song-Yue, LWW, Lichtman, Pascadi versions.
- Twin upper-bound: Pascadi θ = 0 G0-G4 interval-certified (pilot §14); flag (c) updated; audit holds with repairs.
- No parity item (paused), no exploration (slot unused). Wolfram and mathbox NOT available. Lean, papers, site not touched.

## Session 97 (7:34 PM CT paper run of 10 Dec, started on time 01:34 UTC 11 Dec; no wait, no other run active)
- Research: Pascadi's θ = 0 G's recomputed (pilot §13, two float programs, fresh-context audit); flag (c) updated.
- Paper run: no paper bump (weekly limit); log merge of Sessions 76-78; status.json (S96, S97 results; idea note;
  session_count 97); README (small-results line, flag); site rebuilt.
- No parity item (paused), no exploration (this week's slot left unused), no news search. Wolfram and mathbox NOT
  available. Lean not touched.

## Session 96 (3:34 AM CT research run of 10 Dec, started on time 09:34 UTC; no wait, no other run active)
- News (helper): nothing new (notes/news-2026-12-10.md; Song-Yue v1, LWW v2, Lichtman, Pascadi unchanged).
- Twin upper-bound: last float inputs certified (pilot §12); (7.13) fully interval; computation audit holds (repairs
  applied); flag (c) updated (flags file, README).
- No parity item (paused), no exploration (slot left unused). Wolfram and mathbox NOT available. Lean, papers, site not touched.

## Session 95 (7:34 PM CT paper run of 9 Dec, started on time 01:34 UTC 10 Dec; no wait, no other run active)
- Research: all R-type G-terms of the 2023 preprint interval-certified (pilot §11); G1, G7 fully certified; audit holds;
  flag (c) updated.
- Paper run: no paper bump (weekly limit); log merge of Sessions 70-75; status.json (S93-S95 results, idea note,
  session_count 95); README (flag, small-results line); connections.md; site rebuilt.
- No parity item (paused), no exploration, no news search. Wolfram and mathbox NOT available. Lean not touched.

## Session 94 (11:34 AM CT research run of 9 Dec, started on time 17:34 UTC; no wait, no other run active)
- Twin upper-bound: interval machinery and certificates for G0, G(mu), G(c>mu) (pilot §10); §9 audited by a fresh-context
  helper (holds with repairs: C >= 3.229049; framing), repairs applied; computation audit of the interval code (helper).
  Flag (c) updated. Pre-review feasibility work; the review decides whether the line continues.
- No parity item (paused), no exploration (this week's last slot left unused), no news search (not the 3:34 AM run).
  Wolfram and mathbox NOT available. Lean, papers and site not touched.

## Session 93 (3:34 AM CT research run of 9 Dec, started on time 09:34 UTC; no wait, no other run active)
- News (helper): nothing new (notes/news-2026-12-09.md; Song-Yue still v1, LWW still v2, Lichtman/Pascadi unchanged).
- Twin upper-bound: the 2023 G's (pilot §9; two programs) -> C about 3.22905 > stated 3.2290; flag (c) updated. 2023 notebook
  PrimeAPTwinTheta.nb read as text from arXiv anc (not run, not committed).
- No parity item (paused), no exploration. Wolfram and mathbox NOT available. Lean, papers and site not touched.

## Session 92 (7:34 PM CT paper run of 8 Dec, started on time 01:34 UTC 9 Dec; no wait, no other run active)
- Research: arb enclosures of Lichtman's four-prime terms (2021 and 2023 parameters); fresh-context audit holds (repairs
  applied); flag (c) updated. 2023 PDF fetched from arXiv (SHA-256 665693af...), not committed.
- Paper run: main paper v0.60; status.json (v0.60, session_count 92, two results, one idea); README (Small results line,
  flag update, D⁺ sentence); connections.md; log merge of Sessions 67-69; site rebuilt.
- No parity item (paused), no exploration, no news search. Wolfram and mathbox NOT available. Lean not touched.

## Session 91 (11:34 AM CT research run of 8 Dec, started on time 17:34 UTC; no wait, no other run active)
- Twin upper-bound pilot (review §3 material): Lichtman §6.2 recomputed (two programs, helper audit); slips flagged (c).
  Notebooks read as text from arXiv v1 anc (2109.02851, 2309.08522), not run, not committed.
- No parity item (paused), no exploration, no news search (not the 3:34 AM run). Wolfram and mathbox NOT available.
  Lean, papers and site not touched.

## Session 90 (3:34 AM CT research run of 8 Dec, started on time 09:34 UTC; no wait, no other run active)
- News (helper): nothing new (notes/news-2026-12-08.md; Song-Yue still v1, LWW still v2).
- Parity: card notes/parity-attempts/2026-12-08-decoupling-Dplus.md (Theorem D⁺, Lemmas TT, T2, QQ′); script
  code/parity/decoupling_Dplus_check.py (38 PASS, 1 FAIL explained); audit file ...-Dplus-audit.md (holds with repairs, 0
  errors; repairs applied in the card). Classification: proved (scalar term) / located (variable coefficients).
- Review material: notes/proposals-2026-12-14.md; notes/twin-upper-constant-scoping.md (helper; sources read on arXiv).
- No exploration, no flag. Wolfram and mathbox NOT available. Lean not touched. Papers and site not touched.

## Session 89 (7:34 PM CT paper run of 7 Dec, started on time 01:34 UTC 8 Dec; no wait, no other run active) -- additions
- Research: twin Chen re-tune run 2 (helper; notes/parity-attempts/2026-12-07-chen-twin-retune.md "Run 2";
  code/parity/chen_twin_retune_run2.py + chen_retune_engine.py; 16 PASS + 2 control FAIL, re-run here identical):
  inconclusive (control failed). Cai 2008 JNT: HTTP 403; CAM-B: abstract only (sources-needed).
- Research: decoupling inequality (D) (helper; notes/parity-attempts/2026-12-08-decoupling-D.md;
  code/parity/decoupling_D_check.py, 33 PASS, re-run here identical apart from timings; main-session independent numpy check
  of Lemma T at N = 1e6, q = 5, 11, 29 agrees with the card). Classification: proved given card P's P4 (b)-(d).
  Fresh-context audit: notes/parity-attempts/2026-12-08-decoupling-D-audit.md (holds with repairs; 0 errors, 3 gaps, 2 overstatements, 3 slips, 3 style; applied in the card).
- Paper run: main paper v0.59 (claimed 176; parity paragraph); status.json (v0.59, session_count 89, S87-S89
  results/ideas), README (v0.59, small-results line), connections.md, log merge Sessions 60-66, STATE.md cut (archive in
  log/state-archive.md), site rebuilt.
- No exploration. No news search (not the 3:34 AM run). No flag. Wolfram and mathbox NOT available. Lean not touched.

## Session 88 (11:34 AM CT research run of 7 Dec) -- summary
- 176 radial ceiling: notes/sy176-radial-ceiling.md (ceiling 0.10647 = 6556 x V; the margin rests on the Lemma 7.2 offender
  cover; 176 line stopped; flag (f) updated). Twin Chen re-tune run 1: inconclusive.
