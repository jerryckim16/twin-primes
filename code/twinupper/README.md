# code/twinupper: twin upper-bound (Lichtman / Pascadi) programs and resume commands

Moved here from STATE.md by Session 109 (15 Dec 2026), as decided by the 14 Dec weekly review. All paths are relative to the repo root unless the line says 'from code/twinupper'. The twin upper-bound numerical optimisation is CLOSED (review of 14 Dec); these commands are for re-checking only.

- S106 theta = 0 repair probe: `OMP_NUM_THREADS=1 python3 code/explore/f8_repair_theta0_s106.py grid` (~10 min on 4 cores;
  or `pts '<json list>'`; output runs/s106/theta0_repair_*.jsonl).
- S105 2021 certificate, from code/twinupper: `python3 make_s105.py`; `OMP_NUM_THREADS=1 xargs -P 4 -I{} sh -c "{}" <
  ../../runs/s105/cert/jobs.txt` (~25 min); `python3 certify_2D_s105.py`, `certify_Gbig_s105.py 4000 20000`,
  `certify_repair_s105.py` (outputs to runs/s105/cert/*.out, seconds); then `python3 assemble_2021_s105.py` (~10 s).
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


- S109 (15 Dec): repair table re-run, output stored: `python3 code/explore/f8_repair2021_s104.py > runs/s109/f8_repair2021_s104.out` (<1 min).
