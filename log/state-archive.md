# STATE.md archive

Full STATE.md as it stood after Session 88 (7 Dec 2026), moved here by Session 89 when STATE.md was cut to about 20 KB (weekly review of 7 Dec). Older session blocks (Sessions 7-88), the Phase A notes and the old position list are below, unchanged. Newer handoffs live in STATE.md.

# (old handoff, after Session 88)

Home: GitHub repo jerryckim16/twin-primes (branch main). Website (GitHub Pages, from docs/): https://jerryckim16.github.io/twin-primes/
Each session works on the claude/... branch its system instructions name (create it from the latest origin/main), opens a pull request and merges it (squash).

## POSITION (after Session 88, 11:34 AM CT research run of 7 Dec, started on time 17:34 UTC): PHASE B
- Bounds: established 246; claimed 176 (Song-Yue arXiv:2612.03693v1, 2 Dec, k = 38, margin ~6e-8 relative; Claimed; tuple,
  Thm 4.1 arithmetic and Lemma 6.3 checked; FLAG (f)); status.json and README now say 176 (done in S78); project 236
  CONDITIONAL (caveat everywhere), 240 conditional, 246 unconditional.
- Weekly review: notes/reviews/2026-12-07.md (S87; coordinator decisions in its section 8). NEXT REVIEW: the 3:34 AM CT run of
  Monday 14 Dec (09:34 UTC).
- Papers: verification-note v1.0.1 FROZEN; parity-barrier v1.1 FROZEN; lean-reduction v1.3 FROZEN; main paper v0.58
  (1 Dec; second and LAST bump of the week Mon 30 Nov - Sun 6 Dec: no further main-paper bump before Mon 7 Dec). Paused: toolkit
  note (5), H_m, 182, k = 3 GEH.
- DECISION (S72 paper run): the 186 check stays a notes draft (notes/drafts/186-check.md); NO verification-note v1.1, since it
  adds no own result passing rule 3j (only "no error found", misprints, and Prop E, possibly folklore). Revisit only if an error in
  [8] is found or an expert asks.
- 186: every card, script and count listed in notes/drafts/186-check.md. [8] = OpenAI short_gaps.pdf (SHA-256 456f05e0...0b930;
  NOT in the repo; fetch from https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf); [14] = companion
  code/third_party/openai186/short_gaps_numerics.pdf; [15] = Polymath8a arXiv:1402.0811v3 (SHA f4b4556f...); [19] = Stadlmann
  arXiv:2309.00425v3 (SHA d356514b...); [2] = Baker-Irving arXiv:1505.01815v1 (SHA eafa5de7...).
  S72 closed [15] Cor 5.3 / (1.4) as used in [8]'s own text (Shiu replaceable by Prop E; still enters via deep inputs).
  S73 carded [2] Lemma 5 via [8] footnote 4 (not a proof step of [8]; no error). All explicit App. A inputs are now carded:
  the 186 bound share is PAUSED (remaining items are deep inputs, e.g. [15] Cor 4.16 / Prop 4.12, Deligne/Katz, and the
  restoration margin, for an expert).
- LWW: CLOSED (notes/lww-check-report.md). Parity route cards A, B, C, f2-structure, D, E, F (S72: automorphic shifted
  convolutions), G (S73: ergodic dilation invariance / strong stationarity), H (S74: growing-level approximants Λ_R), I (S75: signs of Kloosterman sums at almost-primes), J-N (S76-S80), O (S81: class groups / genus theory of Q(sqrt(n^2-1))) all located.
  Next parity slot needs a genuinely NEW mechanism (not function fields, norm forms, Type I/averaging, Ratios, spectral/automorphic
  shifted convolutions, Linnik ladder, Furstenberg-system dilation invariance / entropy decrement, divisor-sum approximants Λ_R, Kloosterman-sign / exceptional-character models,
  exponent extrapolation of Bombieri's Λ_k / Müntz moment problems (card J, S76), random multiplicative functions /
  derandomization at the vertex λ (card K, S77), Mauduit-Rivat carry propagation / digital functions (card L, S78), Chen quadratic weights (M), Apollonian/affine sieve (N),
  class groups / genus theory (O, S81), polynomial minorants in full-level divisor functions σ, φ (P, S82), Hawkins random sieve /
  stage-wise independence of Eratosthenes (Q, S83), rough twin pairs / Kloosterman-fraction level beyond x (R, S84; model problem),
  model-theoretic transfer / ultraproducts / Ax-Kochen-Ersov (S, S85)).
- S76 literature check for (D1): notes/literature-check-h2-geh-k50.md (PM8b allows ε = 1/(k−1); scan ε = 1/49, not 48/2401;
  no source records a k = 50 GEH attempt). For the review also: whether to open a check of the new 176 claim.
- S77 pilot for (D1): notes/k50-geh-pilot.md: certified M_{50,1/49} >= 3.99402 at D = 27 (all D <= 27 below 4; later
  points fall below both extrapolation models): NO-GO (Heuristic); recommend the review closes (D1).
- S77 176 scoping: notes/sy176-scoping.md (Thm 4.1 arithmetic + Lemma 6.3 check out; recommend at most a one-run
  data-consistency check of the printed 1452 coefficients).
- S83 δ screen for option (A) (H_m): notes/hm-delta-screen.md + code/hm/delta_screen.py code/hm/delta_screen.json (/usr/bin/python3 -I;
  ~3 min): best k_min = 35 262 (Stadlmann 2023 = [8] Cor 2.19 r = 3); Sharifi 44 387 at δ = 1/108; NO GAIN (threshold 34 000).
- Restart proposal for the 7 Dec review: notes/proposals/2026-12-02-restart-options.md (helper; not audited; rank 1: literature
  check then one scan of H_2 under GEH at k = 50 (Heuristic knife edge); rank 2: one-run δ screen for H_m; drop k = 3 GEH window
  and the Lean Maynard programme). The review decides; nothing restarted yet.
- regress_all.py: full run done 30 Nov (S68); next once in late December. Run as python3.13.
- Flags: S72 minor (Harcos thesis +2γ misprint); S71 minor (Stadlmann Lemma 24); S69 minor (Polymath8a Cor. 4.16).
- log/entries.json: 42 entries (S86 merged Sessions 54-59; next paper run merges Sessions 60-62 of 27 Nov).
- S81 (paper run): parity card O (class groups of Q(sqrt(n^2-1)); genus identity; circular) located and audited; PARI/GP
  cross-check (code/parity/class_group_twins_pari_check.py, needs `pip install cypari2 sympy` for python3.13);
  status.json/README now carry S79-S81 (cards M, N, O; 176 eq. (66)); site rebuilt.
- S80: 176 eq. (66) REPRODUCED from the printed coefficients (~18.7 digits; exact 2^-256 grid; audited; data consistency
  only): notes/sy176-eq66-check.md (+ -audit.md). Parity card N (Apollonian twins / affine sieve) located. Minor flag (c)
  (Sarnak letter (21); Fuchs-Sanden 1.646 -> 1.6493).
- S79: parity card M (Chen quadratic weight) located; 176 data pilot notes/sy176-data-pilot.md (cheapest value check = eq. (66),
  1-2 runs, for the review); card M's open twin re-tune (needs the Zenodo supplement doi:10.5281/zenodo.24676274) for the review.

## Next steps (in order; set by the 7 Dec review, section 8; updated S88)
1. 176: DONE for this project (S87 margin map, S88 radial ceiling notes/sy176-radial-ceiling.md). STOPPED; handed to an
   expert via flag (f). Do not reopen unless the authors release data/code or a new version appears (news search).
2. Parity: FIXED QUEUE (no more "new mechanism per run"): item 1 = card M twin re-tune with OUR OWN code (Zenodo
   supplement not downloaded/run unless Jerry clears it), time box 2 runs (RUN 1 DONE S88: inconclusive; run 2 = resume steps
   in notes/parity-attempts/2026-12-07-chen-twin-retune.md: choose inputs (refereed BV+BFI, or preprint levels as a
   conditional result), open Cai 2008 (JNT 128; Chinese Ann. Math. B 29; probable refereed record 1.13), redesign WZS classes), success = certified (two programs) lower bound
   beating Wu 2004's 1.104 Π(x) for p+2 = P_2 with standard inputs; item 2 (P4 at τ) DONE S87: proved. Stop rule: two
   consecutive queue items ending "located" pause the parity share until the 14 Dec review. If the queue empties, the next
   candidate is the decoupling inequality (D) of the P4-at-τ card (Open; 1 run).
3. Exploration: at most 2 per week, tied to an active question (S87's Sato-Tate exploration counts as one for 7-13 Dec).
4. News search in each 3:34 AM run.
5. PAPER RUN OF 7 DEC (7:34 PM CT): (i) cut overhead: rewrite STATE.md to about 20 KB (position, next steps, last 3
   sessions; older session blocks move to log/state-archive.md); (ii) main-paper bump allowed (new week; at most 2 a week):
   fold cards G-T and P4-at-τ into "Related results" as one sentence pointing to notes/parity-attempts/README.md;
   (iii) records for S87 (status.json results/ideas: P4-at-τ Thm A "own", proved, possibly folklore; 176 margin map;
   Sato-Tate exploration), README, one-line connections.md update for LWW and 176; (iv) log merge of the oldest non-summary
   day (next: Sessions 60-62 of 27 Nov); site rebuild.
6. regress_all.py: one full run in the week of 21-28 Dec (python3.13).
7. Closed: (D1) k = 50 GEH, (A) H_m (restart only if a source gives explicit δ >= 0.0136). Dropped: k = 3 GEH window, Lean
   Maynard programme, mechanism surveys. Paused: (D2) floor, the 186 share (expert-only items), rung 182, toolkit note.

## Session 88 (11:34 AM CT research run of 7 Dec, started on time 17:34 UTC; no wait, no other run active) -- additions
- 176 part (a): notes/sy176-radial-ceiling.md + code/news/sy176_radial_ceiling.py (/usr/bin/python3 -I; needs `pip install
  --break-system-packages python-flint mpmath numpy scipy`; ~30 min products, ~7 GB, cache /tmp/claude-sy176/run/moments_ext_P256.pkl;
  12 PASS). Ceiling 0.10647 = 6556 x V. 176 line stopped. Flag (f) updated.
- Parity queue item 1 run 1: notes/parity-attempts/2026-12-07-chen-twin-retune.md + code/parity/chen_twin_retune.py
  (/usr/bin/python3 -I; ~2 min; 34 PASS). Inconclusive. Own idea status: open.
- No exploration. No news search. Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 87 (3:34 AM CT research run of 7 Dec, started on time 09:34 UTC; no wait, no other run active) -- additions
- Weekly review notes/reviews/2026-12-07.md (fresh-context helper; coordinator decisions in section 8).
- News: notes/news-2026-12-07.md (nothing new; LWW v2; SY 176 v1).
- 176 part (b): notes/sy176-margin-map.md + code/news/sy176_margin_map_check.py (/usr/bin/python3 -I; < 1 s; 90 PASS).
  Main-session independent re-addition of the five Lemma 4.2 rows from the PDF text (least ratio - 1 = 5.9357e-8; row-5
  slack 1.07e-6 at v = V; v-bar/V = 11.6). Flag (f) updated.
- Parity queue item 2: notes/parity-attempts/2026-12-07-p4-at-tau.md (helper; fresh-context audit in its correction block:
  0 errors, 0 gaps, 3 overstatements, 3 slips) + code/parity/p4_tau_check.py (/usr/bin/python3 -I, numpy; ~9 s; 34 PASS).
  Main-session independent check (ad hoc, not committed): S(N) > 0 only at N = 3 up to 10^6; exact k = 1 hull certificate at
  10^6 has nonnegative weights; mod-4 covariances ~ (log N)/2 - O(1). Proved (elementary, possibly folklore). Own idea.
- Exploration: code/explore/sato_tate_twins.py 100000000 (python3.13 -I; needs `python3.13 -m pip install
  --break-system-packages cypari2 numpy`; ~9 min) -> runs/explore/sato_tate_twins_1e8.out. Dead end.
- Wolfram and mathbox NOT available. Lean/LaTeX not touched. No new flag; flag (f) updated.

## Session 86 (7:34 PM CT paper run of 6 Dec, started on time 01:34 UTC 7 Dec; no wait, no other run active) -- additions
- Parity: route card T notes/parity-attempts/2026-12-07-liouville-shifted-primes.md (helper) + -audit.md (fresh context:
  2 errors (side lemma T5), 4 gaps, 5 overstatements, 7 slips, 4 style; applied, marked [audit]) +
  code/parity/liouville_shifted_primes_check.py (/usr/bin/python3 -I, numpy; ~12 s; 33 PASS; re-run here identical).
  Main-session independent sign counts (ad hoc numpy, not committed): exact agreement at 1e6, 1e7, 1e8. Located; conditional
  liminf δ_± >= A₂/2 = 0.37396 if LWW Thm 1 holds (no new flag: a one-line corollary of the flagged LWW result).
- Records: status.json (S82-S86 results/ideas; session_count 86; no version bump), README (cards P-T), log merge Sessions
  54-59 -> log/archive-2026-11-25.json, log/archive-2026-11-26.json; site rebuilt.
- Sources needed (low priority): AIM Sarnak Problem 5.2; Hildebrand 1989.
- No exploration. No news search. No flag. Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 85 (11:34 AM CT research run of 6 Dec, started on time 17:34 UTC; no wait, no other run active) -- additions
- Parity: route card S notes/parity-attempts/2026-12-06-logic-transfer.md (helper) + -audit.md (fresh context: 4 errors,
  3 gaps, 5 overstatements, 7 slips, 5 style; applied, marked [audit]) + code/parity/logic_transfer_check.py
  (/usr/bin/python3 -I; ~7 s; 19 PASS, 1 informative FAIL C3). Main-session independent multiplicative-sieve count of
  (f, f+1) twin irreducibles (ad hoc, not committed): exact agreement on 22 prime-q cases; exhaustive check of the audit's
  E4 (no monic cubic over F_3, F_5, F_7 with f, f+2, f+4 irreducible; 22 over F_11). Located (narrowed: prenex classes
  and twin-shape family). Card S is the first logic card; the review should treat it with cards G-R ("located, folklore").
- Sources needed (low priority): Robinson 1951; Ax 1968 / Ax-Kochen 1965.
- No exploration (6 Dec CT used by S84). No news search. No bound-share work. No flag. Wolfram and mathbox NOT available.
  Lean/LaTeX not touched.

## Session 84 (3:34 AM CT research run of 6 Dec, started on time 09:34 UTC; no wait) -- additions
- The 5 Dec PAPER RUN (claude/zen-curie-38tvmq, started 01:34 UTC 6 Dec) DIED after its heartbeat commit; nothing to rescue.
  So status.json/README still lack S82-S84 and the log merge of Sessions 54-56 is still pending: tonight's paper run does them.
- News: notes/news-2026-12-06.md (nothing new; LWW v2; SY 176 v1).
- Parity: route card R notes/parity-attempts/2026-12-06-rough-twins-kloosterman-level.md (helper) + -audit.md (fresh context:
  2 errors, 6 gaps, 6 overstatements, 7 slips, 4 style; applied in the card's [audit] block) + code/parity/rough_twins_check.py
  (/usr/bin/python3 -I; ~53 s; 31 PASS, 1 informative FAIL (pairs (p, q^2) at the c = 1/2 endpoint)). Main-session independent
  check of R1/R2 (ad hoc, not committed): 0 mismatches. Located (no-go met). Benchmark for rough twins: c >= 2/7 - eps via the
  prime route (BFI level 4/7); a separable sieve on the DFI/Bettin-Chandee region would have to beat 2/7 (Open).
- Exploration (6 Dec CT): twin-prime races mod q <= 13 up to 10^11: code/explore/twin_race.c (gcc -O2 -o twin_race twin_race.c -lm;
  ./twin_race 100000000000 300 > runs/explore/twin_race_1e11.tsv; ~8 min) + code/explore/twin_race_analyse.py <tsv>
  (/usr/bin/python3 -I, sympy/numpy; 35 s) -> runs/explore/twin_race_1e11_analysis.out. pi_2(1e11) reproduced exactly. Dead end.
- Sources needed (low priority): Iwaniec 1978, DFI 1995, DHR 1988. No bound-share work. No flag. Wolfram and mathbox NOT available.
  Lean/LaTeX not touched.

## Session 83 (11:34 AM CT research run of 5 Dec, started on time 17:34 UTC; no wait, no other run active) -- additions
- Parity: route card Q notes/parity-attempts/2026-12-05-hawkins-random-sieve.md (helper) + -audit.md (fresh context: 2 errors,
  5 gaps, 4 overstatements, 5 slips, 3 style; applied, marked [audit]) + code/parity/hawkins_sieve_check.py (/usr/bin/python3 -I,
  numpy; ~3 s; 36 PASS, 2 genuine FAILs (E3 at 1e5: test-design + HL error; P1 at x^{1/5}: parity-blindness only for z = x^{o(1)})).
  Main-session independent check of the top-stage ratios 0.978/0.940/0.921 (ad hoc, not committed). Located (re-encoding).
- Bound share: H_m δ screen (review input; see POSITION). Re-run here identical. pip-installed python-flint 0.9.0, mpmath,
  numpy for /usr/bin/python3.
- Sources needed (low priority): seven Hawkins-sieve papers (notes/sources-needed.md).
- No exploration (5 Dec CT used by S82). No news search. No flag. Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 82 (3:34 AM CT research run of 5 Dec, started on time 09:34 UTC; no wait, no other run active) -- additions
- News: notes/news-2026-12-05.md (nothing new; LWW v2; SY 176 v1).
- Parity: route card P notes/parity-attempts/2026-12-05-divisor-characterisation.md (helper) + -audit.md (fresh context:
  4 errors, 4 gaps, 4 overstatements, 7 slips, 3 style; applied, marked [audit]; P4 verified) +
  code/parity/divisor_characterisation_check.py (/usr/bin/python3 -I, numpy; ~4 s; 37 PASS) + auditor's
  divisor_characterisation_audit_check.py (~26 s). Both re-run here. Main-session independent check of the 15/16 constant
  (ad hoc numpy, not committed). Located. P4 (polynomial minorants in n, σ, φ at n, n+2 have sum <= 0) is a clean
  elementary lemma, possibly folklore: candidate for one sentence in the parity paper only if the review wants it (rule 3j).
- Exploration: code/explore/sumproduct_twins.py 200000 20 5 13 47 199 (/usr/bin/python3 -I; 2 min 42 s): dead end.
- Bound share: none (186 paused; 176 at data consistency; restarts await the review). Zenodo supplement scoping for card M
  was refused by the permission layer (running downloaded code); the review decides.
- Wolfram and mathbox NOT available. Lean/LaTeX not touched. No flag.

## Session 81 (7:34 PM CT paper run of 4 Dec, started on time 01:34 UTC 5 Dec; no wait, no other run active) -- additions
- Parity: route card O notes/parity-attempts/2026-12-05-class-groups-richaud-degert.md (helper) + -audit.md (fresh context:
  3 errors, 4 gaps, 3 overstatements, 4 slips, 3 style; applied, marked [audit]) + code/parity/class_group_twins_check.py
  (/usr/bin/python3 -I, numpy; ~5 s; 18 PASS; re-run here identical). Independent main-session check with PARI/GP:
  code/parity/class_group_twins_pari_check.py (python3.13 with cypari2 + sympy; ~3 s; 0 mismatches). Located, circular.
- Paper run without paper bump: status.json (S79-S81 results/ideas; session_count 81), README (claimed-176 cell with eq. (66);
  cards M, N, O), log merge Sessions 50-53 -> log/archive-2026-11-24.json, site rebuilt.
- Sources needed (low priority): Biro 2003 (two Acta Arith. papers), Fouvry-Kluners 2007.
- No exploration (4 Dec CT used by S79). No news search. No new flag. Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 80 (11:34 AM CT research run of 4 Dec, started on time 17:34 UTC; no wait, no other run active) -- additions
- Bound share: 176 eq. (66) check (helper): code/news/sy176_eq66_check.py (/usr/bin/python3 -I; python-flint, mpmath, numpy;
  needs the v1 PDF at /tmp/claude-sy176/pdf/ (SHA 6a1682b7...e46b0, not in repo); --recompute: 22 min wall on 4 processes,
  ~7 GB, caches products in /tmp/claude-sy176/run (SY176_SCRATCH); cached re-run ~2 min; --no-controls, --no-f64).
  Value 4.79865959806248310655e-11 vs printed L: rel -2.1e-19. Audit (fresh context): notes/sy176-eq66-check-audit.md,
  code/news/sy176_eq66_audit_indep.py (~4 min; cap 141720 ingredients agree to 1.03e-18). Both re-run here, identical.
- Parity: route card N notes/parity-attempts/2026-12-04-apollonian-twins-affine-sieve.md (helper) + -audit.md (1 error, 4 gaps,
  4 overstatements, 6 slips, 1 style; applied) + code/parity/apollonian_twins_check.py (/usr/bin/python3 -I; ~40 s; 62 PASS;
  re-run here identical). Packing counts recomputed by an independent main-session program (exact match). Located.
- No exploration (4 Dec CT used by S79; 5 Dec CT free). No news search. Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 79 (3:34 AM CT research run of 4 Dec, started on time 09:34 UTC; no wait, no other run active) -- additions
- News: notes/news-2026-12-04.md (no new H_1 claim; LWW v2; SY 176 v1; Chen-type Goldbach preprints 2612.04863, 2612.04463).
- Parity: route card M notes/parity-attempts/2026-12-04-chen-quadratic-weight.md (helper) + -audit.md (fresh context: 2 errors,
  4 gaps, 2 overstatements, 8 slips, 2 style; applied) + code/parity/chen_weight_check.py (/usr/bin/python3 -I, numpy/mpmath;
  ~8 s; 39 PASS after the audit's script fixes, applied here). Located.
- Bound share: 176 pilot notes/sy176-data-pilot.md + code/news/sy176_coeff_parse.py <pdftotext -layout file> (~21 s; needs the
  v1 PDF, SHA 6a1682b7...e46b0, not in repo) + code/news/sy176_coeffs.json. Re-run here identical; 4 entries hand-checked. Flag (f) updated.
- Exploration: code/explore/linear_complexity_lambda.py 30000 (3.7 s) + linear_complexity_forced2adic.py: dead end.
- Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 78 (7:34 PM CT paper run of 3 Dec, started on time 01:34 UTC 4 Dec; no wait, no other run active) -- additions
- Parity: route card L notes/parity-attempts/2026-12-04-carry-propagation.md (helper) + -audit.md (fresh context: 2 errors,
  5 gaps, 2 overstatements, 7 slips, 2 style; applied, marked [audit]) + code/parity/carry_propagation_check.py
  (/usr/bin/python3 -I, numpy; ~20 s; 22 PASS, 8 negative controls FAIL as designed). Located. Thue-Morse sums
  (K = 4..20) and sum_p t(p)t(p+2)/pi(1e7) = -0.33322 recomputed independently here.
- Paper run without paper bump: status.json (claimed 176 + claimed_note; results/ideas J, K, L, k50 pilot, 176 checks;
  session_count 78), README (Three numbers: 176 Claimed; cards J-L line), site rebuilt (400 px screenshot fine);
  log Sessions 46-49 -> log/archive-2026-11-23.json.
- No exploration (S76 had the 3 Dec CT exploration; 4 Dec CT still free). No news search. No new flag.
  Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 77 (11:34 AM CT research run of 3 Dec, started on time 17:34 UTC; no wait, no other run active) -- additions
- Parity: route card K notes/parity-attempts/2026-12-03-random-multiplicative.md (helper) + -audit.md (fresh context: 1 error,
  1 gap, 2 overstatements, 6 slips, 6 style; applied, marked [audit]) + code/parity/random_mult_check.py (/usr/bin/python3 -I,
  numpy; ~41 s; 20 PASS). λ sums and χ₋₄/χ₋₈ vertices recomputed independently here. Located.
- Bound share: k = 50 GEH pilot (code/scan_eps.py 50 D 1/49, D = 20..27; runs/scan_k50_geh_D*.jsonl; ~1 h on 3 cores;
  python-flint installed for /usr/bin/python3 via pip). Note notes/k50-geh-pilot.md. No-go (Heuristic).
- 176: code/news/sy176_lemma63_check.py (~33 s, mpmath; 12 PASS + controls); notes/sy176-scoping.md; flag (f) updated.
- No exploration (S76 had the Central day's). No news search. Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 76 (3:34 AM CT research run of 3 Dec, started on time 09:35 UTC; no wait, no other run active) -- additions
- News: notes/news-2026-12-03.md. NEW CLAIM H_1 ≤ 176 (Song-Yue arXiv:2612.03693v1). code/news/sy176_tuple_check.py
  (/usr/bin/python3 -I; tuple admissible, diameter 176; PASS). FLAG (f) in notes/flags-for-jerry.md and README. LWW still v2.
- Parity: route card J notes/parity-attempts/2026-12-03-exponent-extrapolation.md (main session) + -audit.md (fresh context:
  2 errors, 2 gaps, 3 overstatements, 4 slips, 1 style; applied in place, marked [audit]). Scripts (all /usr/bin/python3 -I,
  numpy + mpmath): code/parity/exponent_extrapolation_check.py (~25-30 s; 29 PASS), exponent_extrapolation_twins.py 100000000
  (~105 s; second program, to 1e8), exponent_extrapolation_model.py (~7 s). Located.
- Bound share: notes/literature-check-h2-geh-k50.md (PM8b arXiv:1407.4897v4 read: Thm 1.4, 3.12 + remark, 3.13, §8).
- Exploration: code/explore/lambda_shifted_prime_learn.py (27 s): dead end.
- Wolfram connector and mathbox skills NOT available. Lean/LaTeX not touched. python3 (pip) has no numpy; use /usr/bin/python3.

## Session 75 (7:34 PM CT paper run of 2 Dec, started on time 01:34 UTC 3 Dec; no wait, no other run active) -- additions
- Parity: notes/parity-attempts/2026-12-03-kloosterman-signs.md (route card I; helper) + -audit.md (fresh-context: 2 errors,
  3 gaps, 3 overstatements, 6 slips, 3 style; applied) + code/parity/kloosterman_signs_check.py (python3 -I, standard library;
  ~13 s; 21 PASS, 6 negative controls; re-run here identical apart from timing). Located. Sato-Tate moments recomputed
  independently here (scratch code; 3244 odd primes < 3e4: 1.017, 2.020, 4.997).
- Paper run: no paper bump (weekly rule); status.json (S73-75 results, ideas; session_count 75), README (cards D-I, Baker-Irving
  L5), site rebuilt; log Sessions 43-45 -> log/archive-2026-11-22.json. Heath-Brown 1983 still 403 (sources-needed updated).
- No exploration (S73 had the Central day's). No news search. No flag. Wolfram and mathbox NOT available. Lean/LaTeX not touched.

## Session 74 (11:34 AM CT research run of 2 Dec, started on time 17:34 UTC; no wait, no other run active) -- additions
- Parity: notes/parity-attempts/2026-12-02-growing-level.md (route card H; helper) + -audit.md (fresh-context: 2 errors, 4 gaps,
  5 overstatements, 7 slips, 4 style; applied) + code/parity/growing_level_check.py (/usr/bin/python3 -I or python3.13 -I, numpy;
  ~6 s; 58 PASS; re-run here identical). Located. H1 re-checked independently here (R = 50, n < 20000).
- Bound share: notes/proposals/2026-12-02-restart-options.md (helper; for the review).
- No exploration (S73 had the Central day's). No news search. No flag. Wolfram and mathbox NOT available. Lean not touched.

## Session 73 (3:34 AM CT research run of 2 Dec, started on time 09:34 UTC; no wait, no other run active) -- additions
- News search: notes/news-2026-12-02.md (nothing new; LWW still v2; arXiv export API 403, abs pages used).
- Bound share: notes/oai186-baker-irving-L5-check.md + code/oai186_baker_irving_L5_check.py (helper card; /usr/bin/python3 -I,
  ~9 s; 24 checks, 8 controls, 0 failures; re-run here identical); fresh-context audit 0 errors, 1 gap (support technicality,
  closed as minor finding F5), 2 overstatements, 1 slip, 5 style; applied. notes/drafts/186-check.md updated. 186 share paused.
- Parity: notes/parity-attempts/2026-12-02-strong-stationarity.md (route card G; helper) + code/parity/strong_stationarity_check.py
  (/usr/bin/python3 -I, ~15-25 s; 27 PASS; re-run here identical apart from timing); audit 1 minor error (P5), 2 gaps,
  5 overstatements, 6 slips, 2 style; applied (D1 replaced by a z-test against the exact null). Located.
- Exploration: Beurling generalized primes (code/explore/beurling_twins.py; python3.13 -I with numpy; ~15 s; re-run here
  identical): dead end.
- No flag. Wolfram connector and mathbox skills NOT available (fresh-context helper audits instead). Lean not touched.

## Session 72 (7:34 PM CT paper run of 1 Dec, started on time 01:35 UTC 2 Dec; no wait, no other run active) -- additions
- Bound share: notes/oai186-pm-cor53-check.md + code/oai186_pm_cor53_check.py (helper card; /usr/bin/python3 -I, 9 s; 26 checks,
  7 controls, 0 failures; re-run here identical); fresh-context audit 0 errors, 1 gap (closed: R13 for A.5), 1 overstatement (U1:
  Shiu still enters through deep inputs), 4 slips, 3 style; applied. notes/drafts/186-check.md updated.
- Parity: notes/parity-attempts/2026-12-02-shifted-convolutions.md (route card F; helper) + code/parity/shifted_conv_check.py
  (~10 s; 56 PASS; re-run here identical apart from timing); audit 1 minor error, 3 gaps (1 closed), 4 overstatements, 5 slips,
  3 style; applied. Located. Minor flag (c): Harcos thesis Thm 1.3 +2γ misprint.
- Paper run: main paper v0.58 (36 pp.; rem:186-status, sec:related, history); status.json 0.58 (lean-reduction marked frozen);
  README (186 line, flag, v0.58); site rebuilt; log Sessions 40-42 -> log/archive-2026-11-21.json.
- No exploration (S70 had the Central day's). Lean not touched. Wolfram connector and mathbox skills NOT available.

## Session 71 (11:34 AM CT research run of 1 Dec, started on time 17:34 UTC; no wait, no other run active) -- additions
- Bound share (three helper cards, each with a fresh-context audit applied in place; every script re-run here, identical; all
  /usr/bin/python3 -I, standard library):
  notes/oai186-pm53-setup-check.md + code/oai186_pm53_setup_check.py (~15 s; 45 checks, 14 controls; audit 0 errors, 0 gaps,
  2 overstatements, 4 slips, 2 style); notes/oai186-stadlmann-L23-24-check.md + code/oai186_stadlmann_L23_24_check.py (3 s;
  26 checks, 8 controls; audit 0/0/2/2/2); notes/oai186-baker-irving-L3-check.md + code/oai186_baker_irving_L3_check.py (1 s;
  29 checks, 11 controls; audit 0/0/2/3/4).
- Parity: notes/parity-attempts/2026-12-01-gaussian-twins-norm-form.md (route card E; helper) + code/parity/gaussian_twins_check.py
  (~30 s for 1e5..3e6; stored .out made with x = 1e4, 1e5, 1e6, 4e6; re-run here at 1e5, identical); audit 1 error (V1
  "right-order", repaired), 2 gaps, 3 overstatements, 3 slips, 2 style; applied. Located.
- Flag (minor, c): Stadlmann Lemma 24. No exploration (S70 had the Central day's). No news search.
- Wolfram connector and mathbox skills NOT available (fresh-context helper audits instead). Lean not touched.

## Session 70 (3:34 AM CT research run of 1 Dec, started on time 09:35 UTC; no wait, no other run active) -- additions
- News search: notes/news-2026-12-01.md (nothing new; LWW still v2).
- Bound share (three helper cards, each with a fresh-context audit applied in place; every script re-run here, identical apart
  from timing; all /usr/bin/python3 -I, standard library):
  notes/oai186-hyperkloosterman-check.md + code/oai186_hyperkloosterman_check.py (21 s; 33 checks, 0 failures; audit 0 errors,
  1 gap (p = 2, closed by the auditor's own run), 2 overstatements, 3 slips, 1 style);
  notes/oai186-lemmaA6-check.md + code/oai186_lemmaA6_check.py (49 s; 15 checks, 7 controls; audit 0 errors, 1 gap in the card,
  1 overstatement, 3 slips, 2 style);
  notes/oai186-lemmasA1-A2-check.md + code/oai186_lemmasA1_A2_check.py (10 s; 26 checks) + auditor's
  code/oai186_lemmasA1_A2_audit_check.py (4 s; Step 1 on 17,700 cases, Prop E on 105 intervals); audit 0 errors, 1 gap (card
  coverage), 1 overstatement, 1 slip, 1 style. Prop E (elementary replacement for Shiu, possibly folklore) re-derived here too.
- Parity: notes/parity-attempts/2026-12-01-function-field-model.md (route card D; helper) + code/parity/function_field_check.py
  (11 s; 16 PASS); audit 1 error (in the card's GRH remark), 2 gaps, 4 overstatements, 3 slips, 2 style; applied. Located.
- Exploration: permutation signs (code/explore/permutation_signs.py 20000; 154 s; 55,265 checks): dead end.
- sources-needed: Katz 1988 added (low priority; Deligne/Katz stays Claimed).
- Wolfram connector and mathbox skills NOT available (fresh-context helper audits instead). Lean not touched.

## Session 69 (7:34 PM CT paper run of 30 Nov, started on time 01:34 UTC 1 Dec; no wait, no other run active) -- additions
- Bound share: notes/oai186-masked-qvdc-check.md (helper card; fresh-context audit 0 errors, 0 gaps in [8], 2 overstatements,
  3 slips, 1 style; applied) + code/oai186_masked_qvdc_check.py (/usr/bin/python3 -I; 22 s; 63 checks, 0 failures, 7 controls;
  re-run here identical). Minor GAP in Polymath8a Cor. 4.16's proof (flag).
- Parity: notes/parity-attempts/2026-12-01-f2-structure.md (helper card; audit 0 errors, 2 gaps, 2 overstatements, 5 slips,
  1 style; applied) + code/parity/f2_structure_check.py (/usr/bin/python3 -I; 2 s; 34 PASS; re-run here identical). Located.
- Paper run: main paper v0.57 (rem:186-status shortened; sec:related updated); notes/drafts/186-check.md; status.json 0.57;
  README; site rebuilt; log Sessions 34-39 -> log/archive-2026-11-19.json, log/archive-2026-11-20.json.
- No exploration (S67 had the Central day's). Lean not touched. Wolfram and mathbox NOT available. No news search.

## Session 68 (11:34 AM CT research run of 30 Nov, started on time 17:34 UTC; no wait, no other run active) -- additions
- Parity: notes/parity-attempts/2026-11-30-ratios-route.md (attempt B; helper card; audit 1 error, 1 gap, 4 overstatements,
  3 slips, applied; script code/parity/ratios_route_check.py, /usr/bin/python3 -I, 2 s, re-run here identical);
  notes/parity-attempts/2026-11-30-openai-two-point-chowla.md (attempt C; preprint located at github.com/openai/math item 007,
  SHA ccb6f339...; audit 0 errors, 1 gap, 3 overstatements, 4 slips, applied). Both located (no-go).
- 186: seven cards listed above, each helper-written, fresh-context audited (0 errors in [8] in all seven; audit fixes applied
  in place), each script re-run here by the main session with identical output (python3.13 -I): lemma38 50 checks, prop35 47,
  dense_div 52, distinputs 83, appA4 54, appA6 88, mass 44 - all 0 failures.
- regress_all full run (see POSITION). sources-needed: OpenAI Chowla received; Sarajian-Weingartner journal version and
  Baker-Weingartner 2014 added (low priority).
- No exploration (S67 had the Central day's). Lean not touched. Wolfram connector and mathbox skills NOT available.

## Session 67 (3:34 AM CT research run of 30 Nov, started on time 09:34 UTC; no wait, no other run active) -- additions
- Weekly review notes/reviews/2026-11-30.md (helper draft, coordinator section 8).
- News search notes/news-2026-11-30.md (nothing new; LWW still v2).
- Parity: notes/lww-check-report.md (helper; consolidated); notes/parity-attempts/2026-11-30-lww-minimal-K.md (helper card;
  fresh-context audit: 1 error (4201 -> 4601), 2 gaps, 2 overstatements, 4 slips, 2 style; applied in a correction
  block); code/parity/lww_K0_check.py (/usr/bin/python3 -I; <0.1 s; .out; re-run here).
- Bound share: notes/oai186-finite-band.md + code/oai186_finite_band_check.py (/usr/bin/python3 -I; 3 s; 53 checks,
  0 failures; audit 0 errors, 1 gap (card's own smoothing step), 3 overstatements, 5 slips, 4 style; correction block);
  notes/oai186-lemma28-check.md + code/oai186_lemma28_check.py (/usr/bin/python3 -I; 3.4 s, 32 MB; 119 checks, 0
  failures; audit 0 errors, 1 gap closed, 1 overstatement, 2 slips; correction block). Scripts re-run here, identical.
- Exploration: digital signs (Thue-Morse, Rudin-Shapiro) along twins (code/explore/digital_twins.py; python3.13 -I with
  numpy; 3.7 s): dead end (2-adically local).
- papers/README.md lean-reduction row fixed (v1.3, frozen). sources-needed: Koukoulopoulos added.
- Wolfram connector and mathbox skills NOT available (fresh-context helper audits instead). Lean not touched.

## Session 66 (7:34 PM CT paper run of 29 Nov, started on time 01:34 UTC 30 Nov; no wait) -- additions
- Parity: notes/parity-attempts/2026-11-30-lww-s6-thm2.md (+ -audit.md; helper card; audit 0 errors in LWW or card,
  1 overstatement, 3 slips, applied), code/parity/lww_s6_thm2_check.py (/usr/bin/python3 -I; 3 s).
- Paper run: main paper v0.56; lean-reduction v1.3 (referee notes/audit-lean-note-v13.md, applied); status.json 0.56;
  README; site rebuilt; log Sessions 31-33 -> log/archive-2026-11-18.json.
- Lean 4.35.0 in /root/tools; lake build + Audit.lean re-run (unchanged tree). No exploration. Wolfram/mathbox NOT available.

## Session 65 (11:34 AM CT research run of 29 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity (LWW v2, SHA 7ac34131...2423d000 re-checked; no v3): route cards + fresh-context audits (all applied):
  notes/parity-attempts/2026-11-29-lww-s51-lemmas51-52.md (+ -audit.md; helper card; 2 errors in the card, 0 in LWW),
  code/parity/lww_s51_check.py (/usr/bin/python3 -I; 0.5 s);
  2026-11-29-lww-s52-prop53.md (+ -audit.md; helper card), code/parity/lww_s52_check.py (/usr/bin/python3 -I; ~4 s;
  hard-coded control removed after audit);
  2026-11-29-lww-s53-prop23.md (+ -audit.md; main session), code/parity/lww_s53_prop23_check.py (/usr/bin/python3 -I; ~10 s);
  2026-11-29-lww-prop22.md (+ -audit.md; main session; MSTT arXiv:2204.03754v4 Lemma 3.9(ii) read, SHA 57b39066...),
  code/parity/lww_prop22_check.py (/usr/bin/python3 -I; ~4 s);
  2026-11-29-lww-prop31.md (+ -audit.md; helper card), code/parity/lww_prop31_check.py (/usr/bin/python3 -I; 3.3 s).
- Bound share: G3 controls in code/oai186_capforms_check.py (/usr/bin/python3; 162 s, 15 MB; 400 checks, 0 failures;
  helper-written, diff reviewed and re-run here identical); notes/oai186-capforms-check.md update block.
- Flag updated (notes/flags-for-jerry.md, README). Sources needed: MV 1974, IK, Murty-Vatwani 2018 added.
- No exploration (S64 had the day's). Lean not touched. Wolfram and mathbox NOT available. No news search.

## Session 64 (3:34 AM CT research run of 29 Nov, started on time 09:34 UTC; no wait) -- additions
- News search: notes/news-2026-11-29.md (nothing new; LWW v2, Lichtman v1, Gou-Wang-Xu v1).
- Parity: notes/parity-attempts/2026-11-29-lww-p45-46-prop45ii.md (conditional) + -audit.md (fresh-context; 0 errors,
  1 gap, 2 overstatements, 5 slips, 4 style; applied). Script code/parity/lww_p45_46_check.py (/usr/bin/python3 -I;
  ~38 s; .out; re-run here identical). Update block added to 2026-11-26-lww-p37-47-prop45.md (U3-U7 confirmed).
- Bound share: code/oai186_capforms_check.py (/usr/bin/python3; 89 s, 15 MB; 370 checks, 0 failures; re-run here
  identical apart from timings); code/oai186_capforms_compare.py (venv with python-flint 0.9.0 and the authors'
  engine; 654 s, 98 MB; 89 checks, 0 failures; NOT re-run here); notes/oai186-capforms-check.md + -audit.md
  (0 errors, 5 gaps, 4 overstatements, 6 slips, 4 style; corrections block at the top of the note).
- Lean: TwinPrimes/MaynardS2Coprime.lean (helper agent; key statements read here); notes/lean-s2-coprime.md;
  lake build + Audit.lean re-run here. Lean 4.35.0 in /root/tools.
- Exploration: genus theory on n^2 - 1 (code/explore/genus_twins.py; 1.9 s; .out): dead end.
- Wolfram and mathbox NOT available.

## Session 63 (7:34 PM CT paper run of 28 Nov, started on time 01:34 UTC 29 Nov; no wait) -- additions
- Parity: notes/parity-attempts/2026-11-29-lww-divisor-bound.md (proved here, elementary) + -audit.md (fresh-context;
  0 errors, 0 gaps, 1 overstatement, 2 slips, 3 style; applied). Script code/parity/lww_divisor_bound_check.py
  (/usr/bin/python3 -I; ~8 s; .out; 0 failures, 6/6 controls). LWW v2 re-downloaded (SHA 7ac34131...2423d000 matches).
- Paper run: main paper v0.55 (sec:related sentence + history line; 0 overfull, 0 undefined); status.json 0.55;
  README (Small results: LWW line); site rebuilt; log: Sessions 28-30 -> daily summary (log/archive-2026-11-17.json).
- No exploration. Lean not touched. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 62 (7:34 PM CT paper run of 27 Nov, started on time 01:34 UTC 28 Nov; no wait) -- additions
- Paper run: lean-reduction v1.2 (7 pp., no overfull boxes); main paper v0.54 (36 pp.); fresh-context audit
  notes/audit-lean-note-v12.md (1 error, 2 gaps, 3 overstatements, 6 slips, 2 style; all applied); status.json 0.54;
  README; site rebuilt; log: Sessions 25-27 -> daily summary (log/archive-2026-11-16.json).
- Parity: notes/parity-attempts/2026-11-28-lww-p15-16-reduction.md + -audit.md; code/parity/lww_p15_16_check.py
  (/usr/bin/python3 -I; ~17 s; .out).
- Lean: TwinPrimes/MaynardS2Lemma53.lean (520 lines, 36 decls; helper agent; statements checked here);
  notes/lean-s2-lemma53.md; lake build (29 jobs), Audit.lean 337 entries (204/78/22/33; three standard axioms only),
  re-run here. Lean 4.35.0 in /root/tools.
- No exploration (paper run; the day's budget went to S60). Wolfram and mathbox NOT available. No news search.

## Session 61 (11:34 AM CT research run of 27 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity (helper agents; fresh-context audits; fixes applied; scripts re-run here, identical apart from timing):
  notes/parity-attempts/2026-11-27-lww-p23-27-reduction.md (conditional on I1, I2) + -audit.md (0 errors, 2 gaps,
  3 overstatements, 4 slips); code/parity/lww_p23_27_check.py (/usr/bin/python3 -I; ~36 s; .out).
  notes/parity-attempts/2026-11-27-lww-s48-second-sum.md (conditional) + -audit.md (1 error in the card's step-12 motivation, not in LWW; 2 gaps, 1 overstatement, 4 slips; applied);
  code/parity/lww_s48_check.py (/usr/bin/python3 -I; ~3.5 s; .out). LWW v2 SHA matches.
- Bound share: notes/oai186-lemma11-analytic.md + -audit.md (0 errors, 3 gaps, 2 overstatements, 5 slips; applied);
  code/oai186_lemma11_check.py (/usr/bin/python3 -I, fractions; 1.8 s; .out; 196 checks, 0 failures, 17 negative
  controls caught; re-run here identical). Hypothesis side of Lemma 1.1 verified as stated; [8]'s theorems unverified.
- Lean: TwinPrimes/MaynardS2Mult.lean (501 lines, 29 decls; helper agent; key statements and definitions checked here):
  totient_lcm_mul_gcd (all a, b), totient_mul_coprime, gM_mul_coprime_sqf, hg_of_odd, maynard_S2_diag_lcm_all,
  maynard_S2_lam_of_y_odd / _W; notes/lean-s2-mult.md. lake build (28 jobs) and Audit.lean (301 entries: 172/75/21/33;
  propext / Quot.sound / Classical.choice only) re-run here. Lean 4.35.0 in /root/tools.
- No exploration (Central day 27 Nov already had one, S60). Wolfram and mathbox NOT available. No news search.

## Session 60 (3:34 AM CT research run of 27 Nov, started on time 09:34 UTC; no wait) -- additions
- News search: notes/news-2026-11-27.md (nothing new; LWW v2, Lichtman v1, Gou-Wang-Xu v1).
- Parity: notes/parity-attempts/2026-11-27-lww-prop43.md (proved here relative to LWW's definitions) + -audit.md
  (fresh-context; 0 errors, 3 gaps, 3 overstatements, 5 slips; applied). Script code/parity/lww_prop43_check.py
  (/usr/bin/python3 -I; ~8 s; .out; re-run here, identical apart from timing).
- Bound share: code/oai186_directed_check.py (/usr/bin/python3 + python-flint; 54 s, 48 MB; .out; 31 checks, 0 failures,
  19 controls caught; helper-written from the PDF, authors' code opened only afterwards; re-run here identical);
  notes/oai186-directed-check.md (+ main-session exact spot check of (2.26): threshold r* = 94,906,265).
- Lean: TwinPrimes/MaynardS2Y.lean (510 lines, 33 decls; helper agent; key statements checked here); notes/lean-s2-y.md;
  lake build (27 jobs) and Audit.lean pass (272 entries: 154/67/21/30; propext / Quot.sound / Classical.choice only).
  Lean 4.35.0 in /root/tools.
- Exploration: Presburger arithmetic with primes (Nieuwveld arXiv:2611.32977) vs twins: dead end (notes/explorations.md).
- Wolfram and mathbox NOT available.

## Session 59 (7:34 PM CT paper run of 26 Nov, started on time 01:35 UTC 27 Nov; no wait) -- additions
- Paper run: papers/lean-reduction v1.1 (Section 4 = finite S2; audit notes/audit-lean-note-v11.md applied; 6 pp., no
  overfull boxes); main paper v0.53 (thm:lean item 21, rem:186-status contractions, sec:related, Axiom author list
  corrected to 42 authors from https://primegaps.axiommath.ai/); status.json 0.53; README; site rebuilt.
- Lean not changed; lake build (26 jobs) and Audit.lean (239 entries; propext / Quot.sound / Classical.choice only) re-run.
  Lean 4.35.0 in /root/tools.
- Parity: notes/parity-attempts/2026-11-27-lww-prop44.md (proved from LWW's definitions) + -audit.md (fresh-context;
  1 error, 2 gaps, 4 overstatements, 4 slips; applied). Script code/parity/lww_prop44_check.py (/usr/bin/python3 -I;
  ~18 s; .out; re-run here, identical apart from timing).
- No exploration (Central day 26 Nov already had one). Wolfram and mathbox NOT available. No news search.

## Session 58 (11:34 AM CT research run of 26 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity: notes/parity-attempts/2026-11-26-lww-lemmaA1.md (proved relative to standard inputs) + -audit.md (fresh-context;
  0 errors, 3 gaps, 2 overstatements, 9 slips; all applied). Script code/parity/lww_lemmaA1_check.py (/usr/bin/python3 -I;
  ~9 s; .out; re-run here, identical apart from timing). LWW v2 SHA matches; no v3.
- Bound share: code/oai186_contractions_check2.py (/usr/bin/python3; 88 s, 64 MB; .out; 1,999 checks, 0 failures, 284
  negative-control runs caught; helper-written from the PDF + authors' data, first program opened only afterwards; re-run
  here, identical apart from timings); notes/oai186-contractions-check2.md. Full agreement with S57.
- Lean: TwinPrimes/MaynardS2Hpw.lean (233 lines, 14 decls; helper agent; statements checked here); notes/lean-s2-hpw.md;
  lake build (26 jobs) and Audit.lean pass (239 entries; propext / Quot.sound / Classical.choice only). Lean in /root/tools.
- No exploration (Central day 26 Nov already had one, S57). Wolfram and mathbox NOT available. No news search.

## Session 57 (3:34 AM CT research run of 26 Nov, started on time 09:35 UTC; no wait) -- additions
- News search: notes/news-2026-11-26.md (nothing new; LWW v2, Lichtman v1, Gou-Wang-Xu v1).
- Parity: notes/parity-attempts/2026-11-26-lww-p37-47-prop45.md (conditional) + -audit.md (fresh-context; fixes applied).
  Script code/parity/lww_p37_47_check.py (/usr/bin/python3 -I; ~17 s; .out; re-run here, same summary).
- Bound share: code/oai186_contractions_check.py (/usr/bin/python3 + sympy; 174 s, 80 MB; .out; 127 checks, 0 failures;
  helper-written from the PDF only, authors' script compared afterwards, no discrepancy; re-run here, identical apart
  from timings); notes/oai186-contractions-check.md.
- Lean: TwinPrimes/MaynardS2.lean (339 lines; helper agent; statements checked here); notes/lean-s2-expansion.md;
  lake build (25 jobs) and Audit.lean pass (225 entries: 123/59/15/28; propext / Quot.sound / Classical.choice only).
  Lean 4.35.0 in /root/tools.
- Exploration: code/explore/fi_thin_twins.py 1e9 3000 (/usr/bin/python3 -I; 62 s; .out): dead end.
- Wolfram and mathbox NOT available.

## Session 56 (7:34 PM CT paper run of 25 Nov, started on time 01:34 UTC 26 Nov; no wait) -- additions
- Paper run: papers/lean-reduction/main.tex v1.0 (5 pp., no overfull boxes; Maynard arXiv:1311.4600v3 read, SHA-256
  dce1a7a0...d63cda9; Axiom PrimeGapsLib site read; Polymath8b abstract read); fresh-context audit applied.
  Main paper v0.52 (rem:186-status, footnote, thm:lean item 20, sec:related, history). status.json 0.52, README,
  papers/README.md, site rebuilt.
- Lean: MaynardHpw.lean: ShiftsCop (weaker shift hypothesis) + shiftsCop_of_shiftsDvd; all bad-pair theorems use it;
  stale docstrings fixed (MaynardS1, MaynardS1Diag, MaynardInv). lake build + Audit.lean pass (209 decls; 116/54/11/28;
  propext / Quot.sound / Classical.choice only). Lean 4.35.0 in /root/tools.
- Bound share: code/oai186_lemma22_check.py (/usr/bin/python3 + python-flint; 200 s, 2.48 GB; .out; 2,736 checks,
  0 failures; helper-written, re-run here identical apart from timing); notes/oai186-lemma22-check.md. Caps for the low
  bins / Lemma 2.4 read from the authors' build_inputs (not re-derived). Key proof steps re-checked by hand here.
- Parity: notes/parity-attempts/2026-11-26-lww-p48-53-norms.md (conditional) + audit file; script
  code/parity/lww_p48_53_norms_check.py (/usr/bin/python3 -I; ~50 s; .out; re-run here).
- No exploration (Central day 25 Nov had one). Wolfram and mathbox NOT available. No news search.

## Session 55 (11:34 AM CT research run of 25 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity attempt (helper agent; fresh-context adversarial audit notes/parity-attempts/2026-11-25-lww-p55-58-emem-audit.md,
  fixes applied): notes/parity-attempts/2026-11-25-lww-p55-58-emem.md (conditional). Script code/parity/lww_p55_58_check.py
  (/usr/bin/python3 -I; ~6 s; .out; re-run here, identical). LWW v2 SHA matches; no v3 (17:36 UTC).
- Bound share (helper agents, independence rule: first programs opened only after finishing; all re-run here, identical
  apart from timings): code/oai186_lemma16_check2.py (/usr/bin/python3; 3.4 s, 20 MB; 180,016 checks),
  code/oai186_lemma17_check2.py (/usr/bin/python3 + python-flint; 88 s, 93 MB; 22,295,188 checks),
  code/oai186_lemma23_check2.py (/usr/bin/python3 + python-flint; 170 s, 508 MB; 3,798,432 checks),
  code/oai186_lemma24_check2.py (/usr/bin/python3 + sympy + python-flint; 63 s, 135 MB; 1,940,407 checks); 0 failures
  each; notes/oai186-lemma{16,17,23,24}-check2.md. Not covered: Lemma 2.3 real-parameter checks on prefixes only; 2.4 cells
  sampled; the weights w.
- No exploration (Central day 25 Nov already had one, S54). Lean not touched. Wolfram and mathbox NOT available. No news search.

## Session 54 (3:34 AM CT research run of 25 Nov, started on time 09:35 UTC; no wait) -- additions
- News search: notes/news-2026-11-25.md (nothing new since 24 Nov; LWW v2, Lichtman v1).
- Parity attempt (helper agent; fresh-context adversarial audit notes/parity-attempts/2026-11-25-lww-p54-identity-audit.md,
  fixes applied): notes/parity-attempts/2026-11-25-lww-p54-identity.md (proved under reading R1). Script
  code/parity/lww_p54_identity_check.py (/usr/bin/python3 -I; ~30 s; .out; re-run here, identical).
- Bound share: 186 Lemma 1.4 second independent program code/oai186_lemma14_check2.py (/usr/bin/python3; ~70 s; .out;
  1,457,740 checks, 0 failures; re-run here, identical apart from timing); notes/oai186-lemma14-check2.md. Agrees with S47.
  Lemma 1.5 second program code/oai186_lemma15_check2.py (/usr/bin/python3 + sympy + python-flint; ~60 s, ~64 MB; .out;
  510,802 checks, 0 failures; re-run here, identical); notes/oai186-lemma15-check2.md. Agrees with S48. Side note: its
  exponent maximum 69.26 (superset of cells, no c_G cut-off) vs the first program's 13.77; both < 700, not a disagreement.
- Exploration: code/explore/ffq_twin_uniformity.py q nmax [nbrute] (/usr/bin/python3 -I; ~50 s total, 1.3 GB; .out):
  dead end. Counts cross-checked by an ad hoc brute-force script (not committed; flint factor over all monic f).
- Lean not touched. Wolfram and mathbox NOT available.

## Session 53 (7:34 PM CT paper run of 24 Nov, started on time 01:34 UTC 25 Nov; no wait) -- additions
- Parity attempt (helper agent; fresh-context audit appended): notes/parity-attempts/2026-11-25-lww-prop42-thinning.md
  (conditional): Prop. 4.2 (pp. 18-61) read line by line for every use of P_i, V_i; all survive P'_i subset of P_i with
  V'_i >= c_0. Source LWW v2 re-fetched (SHA-256 matches; no v3). No script.
- Paper run: main paper v0.51 (rem:186-status Lemmas 2.3, 2.4; prop:oai186-budget restoration threshold; thm:lean item 20
  = MaynardDiag/S1Diag/Hpw; sec:related news of 24 Nov; table footnote); 35 pp., no overfull boxes, no undefined refs.
  Chowla wording updated in notes/connections.md and the large-q Pellet card. status.json 0.51 (results, ideas);
  README (186 lemmas); log: the 15 Nov entries merged into a daily summary (log/archive-2026-11-15.json). Site rebuilt.
- Lean not changed; lake build and Audit.lean re-run and pass (propext / Quot.sound / Classical.choice only).
- No exploration (Central day 24 Nov already had one, S51). Wolfram and mathbox NOT available. No news search.

## Session 52 (11:34 AM CT research run of 24 Nov, started on time 17:34 UTC; no wait) -- additions
- Bound share: 186 Lemma 2.4 verified as stated (code/oai186_lemma24_check.py, /usr/bin/python3 + python-flint; ~32 s,
  777 MB; .out; 36 checks, 0 failures; helper-written, re-run here, identical apart from timings;
  notes/oai186-lemma24-check.md). Restoration threshold settled by reading [8, Prop. 4.6]: > 0 suffices
  (notes/oai186-restoration-threshold.md; main 186 PDF re-fetched, SHA-256 456f05e0...0b30, not committed).
- Parity attempt: notes/parity-attempts/2026-11-24-lichtman-prop71-target.md (located; audited; fixes applied).
  Script code/parity/lichtman_ramare_check.py (/usr/bin/python3 -I; ~1 s at 1e5; .out). Flag update (downgrade of the
  S51 news flag) in notes/flags-for-jerry.md and README; correction line in notes/news-2026-11-24.md.
- Lean: TwinPrimes/MaynardHpw.lean (369 lines; helper agent, statements checked here; 11 Audit.lean entries);
  lake build and Audit.lean pass (propext / Quot.sound / Classical.choice only). Lean 4.35.0 in /root/tools.
- No exploration (the Central day 24 Nov already had one). Wolfram and mathbox NOT available. No news search.

## Session 51 (3:34 AM CT research run of 24 Nov, started on time 09:34 UTC; no wait) -- additions
- News search: notes/news-2026-11-24.md (Lichtman 2611.28392v1; Gou-Wang-Xu 2611.18825v1; Lee 2610.32672v2 abstract);
  new flag entry; README flag line. No new bound; LWW still v2.
- Bound share: 186 Lemma 2.3 verified as stated (code/oai186_lemma23_check.py, /usr/bin/python3 + python-flint; ~30 s,
  136 MB; .out; 41 checks, 0 failures; helper-written, re-run here, identical apart from timings).
- Lean: TwinPrimes/MaynardDiag.lean (244 lines: tgcd_eq_sum, maynard_diag, maynard_diag_lcm, maynard_diag_y(_sqfree)),
  TwinPrimes/MaynardS1Diag.lean (208 lines: maynard_S1_diag, box_hpw_fails, satisfiable example); MaynardS1 docstring
  updated; helper agents, statements checked here; lake build and Audit.lean pass (propext / Quot.sound /
  Classical.choice only).
- Parity attempt: notes/parity-attempts/2026-11-24-lww-prop53-twist.md (conditional for mu*chi in outline; located for
  general f); fresh-context audit appended (0 errors, 1 gap, 1 overstatement, 2 slips; fixed).
- Exploration: Lichtman's typical/exceptional split vs twins (dead end, explained; notes/explorations.md).
- Wolfram and mathbox NOT available.

## Session 50 (7:34 PM CT paper run of 23 Nov, started on time 01:35 UTC 24 Nov; no wait) -- additions
- Bound share: 186 Lemma 1.7 (feasible logarithmic mass, 30 rank-two bins) verified as stated:
  code/oai186_lemma17_check.py (/usr/bin/python3, python-flint; ~7 s, ~40 MB; .out), 36 checks, 0 failures; helper-written,
  re-run here with flint, identical apart from the placeholder note; notes/oai186-lemma17-check.md. One program.
- Lean: TwinPrimes/MuTuple.lean (107 lines; mu_prod_coprime, tmu_eq_mu_prod, mu_prod_lcm, tmu_lcm_left/right and helpers;
  helper agent, statements checked here; 11 Audit.lean entries); lake build and Audit.lean pass (propext / Quot.sound /
  Classical.choice only).
- Parity attempt: route card notes/parity-attempts/2026-11-24-lww-mu-vs-lambda.md (located). Source: LWW arXiv:2610.20242v2
  (SHA-256 matches notes/sources-lww26.md; PDF not committed). Script code/parity/lww_mu_vs_lambda.py (/usr/bin/python3 -I;
  ~2 min; .out). Fresh-context adversarial audit: 1 error (q = 1 Type I term of the fake target), 2 gaps (mu*chi repair,
  definition of Lambda^flat), 4 overstatements, 3 slips; all applied (recorded in the card).
- No exploration (the Central day 23 Nov already had three). Main paper v0.50. Wolfram and mathbox NOT available.
  No news search (not the 3:34 AM run).

## Session 49 (manual run requested by Jerry, started 19:44 UTC 23 Nov; no wait) -- additions
- Parity v1.1 released (Jerry's priority): Section 6.4 (subsec:lww-transfer) in papers/parity-barrier/main.tex; literature
  check (LWW still v2; Li 2508.18285v3, Ding-Wang 2510.04026v2, Wang Zenodo v1.3 Remark 6.17 re-read; hashes in
  notes/sources-lww26.md); fresh-context adversarial audit, 12 findings, all applied (notes/audit-parity-v11.md);
  cosmetic referee items done (MR16/GT10/GT12 pages from Crossref; rem:tao-weight, rem:maynard-logc; Cit26 -> Can26).
  26 pp., no overfull boxes.
- Bound share: code/oai186_lemma16_check.py (/usr/bin/python3; 6.5 s, 42 MB; .out): Lemma 1.6 verified as stated,
  42 checks, 0 failures; helper-written, re-run here with identical output; (1.12) p. 4 settles phi(p) = (m-1)p.
- Lean: TwinPrimes/MuMult.lean (352 lines; helper agent, statements checked here; 25 Audit.lean entries); lake build
  and Audit.lean pass (propext / Quot.sound / Classical.choice only).
- Exploration: code/explore/twin_variance_prediction.py (/usr/bin/python3 -I; < 1 s; .out): S48 puzzle explained.
- Main paper v0.49. Wolfram and mathbox NOT available. No news search (manual run, not the 3:34 AM run).

## Session 48 (11:34 AM CT slot of 23 Nov, started on time 17:35 UTC; no wait) -- additions
- Bound share: 186 Lemma 1.5 (full-radius factor W_r) verified as stated: code/oai186_lemma15_check.py (/usr/bin/python3;
  ~20 s, ~35 MB; .out), 44 exact checks, 0 failures; our four loss programs and the authors' script use the same factor;
  notes/oai186-lemma15-check.md. Helper-written; re-run here, identical output. One program.
- Lean: TwinPrimes/MaynardInv.lean (box, tdvd, tmuq, upSum, mobInv, tuple_mobius_lower/upper, mobInv_upSum, upSum_mobInv,
  maynardY, maynardLam, maynard_lam_of_y(_sqfree), maynard_y_of_lam(_sqfree), signOK_of_entries, muSignCheck_31,
  maynard_inversion_R30('), examples incl. a failing non-squarefree case; helper agent, statements checked here; in
  Audit.lean, 18 lines); lake build and Audit.lean pass (propext / Quot.sound / Classical.choice only).
- Parity attempt: route card notes/parity-attempts/2026-11-23-merikoski-large-sieve.md (located: this route does not help).
  Sources (PDFs not committed): Merikoski arXiv:2112.03617v3 (SHA-256 d7555c65...ae819), Green-Sawhney arXiv:2410.04189v3
  (741b8ebc...4e5a4e), Grimmelt-Merikoski-Pandey-Pascadi arXiv:2610.41356v1 (Sect. 1 only). Script
  code/parity/merikoski_root_large_sieve.py (/usr/bin/python3 -I; ~3 s; .out). Fresh-context adversarial audit: 5 errors
  (incl. a wrong quantification of the root-sieve defect and a misidentification of FI98's (B)) and several overstatements,
  all fixed in the card.
- Parity v1.1: literature check (a) done (notes/sources-lww26.md, Session 48 section: SHA-256 of LWW v2 corrected to
  ...2423d000 (our earlier records had a transcription slip); HAL v1 hal-05793028; three citing works opened; 12 web
  searches + arXiv API + OpenAlex; Semantic Scholar 429 and Google Scholar 403, not needed). Subsection (b) staged in
  papers/parity-barrier/v11/lww-transfer.tex.
- Exploration: code/explore/twin_short_variance.py [X] (/usr/bin/python3 -I; ~30 s, ~1.5 GB at 1e9; .out): inconclusive.
- Main paper v0.48 (Theorem 1 item 17; rem:186-status Lemma 1.5). Wolfram and mathbox NOT available. No news search
  (not the 3:34 AM run).

## Session 47 (3:34 AM CT slot of 23 Nov, started on time 09:35 UTC; no wait) -- additions
- Weekly review notes/reviews/2026-11-23.md (fresh-context helper; facts checked; coordinator decisions in section 8).
- News search: nothing changes the numbers. LWW still v2. Secondhand mention (163.com, 4 Sep 2026, Machine Heart) of a
  "188" formal proof by an Anthropic team: no primary source, not recorded as a claim. Sharifi's page unchanged (182 bundle).
  Yang arXiv:2609.24347, 2608.13299 (densities of P^+(p-1) >= p^c) do not affect the 0.677 comparison.
- Parity attempt: notes/parity-attempts/2026-11-23-granville-shao-level-half.md (located; audited: 3 errors incl. a
  sieve-size miscount, fixed). Sources: Green arXiv:1604.04481v4, Granville-Shao arXiv:1703.06865v2 (SHA-256 in the card;
  PDFs not committed). Script code/parity/green_example_check.py (.out). Minor flag: Green p. 2 example misprinted.
- Exploration: code/explore/shifted_prime_fourier.py [X] [log2M] (/usr/bin/python3 -I; 50 s at 1e8, 2^27; ~5 GB; .out): dead end.
- Bound share: 186 Lemma 1.4 verified as stated (code/oai186_lemma14_check.py, 18 s, exact; notes/oai186-lemma14-check.md;
  re-run by the coordinator, identical output). Last regression batch: code/cap6/compare_loss_inner_regen_s47.json
  (one Arb radius differs, explained there). code/cap6/regress_all.py written (240 / 236 / 17 inner jobs; untested end to end).
- Lean: TwinPrimes/MaynardS1.lean (tupleDvd, mSieveSum, maynard_S1_expand(_W), tupleDvd_lcm, crt_tuple_residue,
  crt_tuple_count_bounds, maynard_S1_error, example; helper agent, checked here); in Audit.lean; build and audit pass.
- Main paper v0.47. Log: the 14 Nov entries merged into one daily summary (log/archive-2026-11-14.json).
- Wolfram and mathbox NOT available.

## Session 46 (7:34 PM CT slot of 22 Nov, started on time 01:35 UTC 23 Nov; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-23-katai-bsz-dilation.md (refuted as a route in the classical
  form; located in the growing-range form). Source read: Bourgain-Sarnak-Ziegler arXiv:1110.0992v1, Thm 2, Sect. 2 and
  p. 13 (SHA-256 dee51b51...c44a; PDF not committed). Script code/parity/katai_dilation.py [X] (/usr/bin/python3 -I;
  ~40 s at 1e8, ~4 GB; .out). One web search (literature scope recorded in the card). Fresh-context adversarial audit:
  2 errors (no-go argued from a fixed pair; cross-term equivalence wrong for p > w), 2 gaps, 4 slips; all fixed.
- Exploration: code/explore/dilation_second_moment.py [X] (/usr/bin/python3 -I; ~2 min at 1e8, ~3 GB; .out): inconclusive.
- Lean: TwinPrimes/SelbergEq.lean (selbergEqY/T/Lam, selbergEqT_sum, selbergEq_Y, selbergG_pos, selbergEq_lam_one,
  selbergEq_LHS, selberg_lower_eq, selberg_lower_attained, selbergEq_D6; helper agent, statements checked here; in
  Audit.lean); lake build and Audit.lean pass. Selberg.lean docstring updated.
- Bound share: from-scratch regression of 3 more of the 17 inner-loss parts of 186 (I2new L1,L2,L3; I2new L4,L5,L6;
  I5/2old L4,L5,L6): /usr/bin/python3 code/oai186_loss_inner.py --group G --comp C --part code/cap6/loss_inner_regen_s46/<part>.json
  (one core each, ~20 min, ~1.4-1.6 GB, python-flint); identical to the committed code/cap6/loss_inner/ parts
  (code/cap6/compare_loss_inner_regen_s46.py -> .json). One program only. 6 of the 17 inner parts now re-run (S45 + S46).
- Main paper v0.46. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 45 (11:34 AM CT slot of 22 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-22-switching-rung3.md (refuted at level 1/2; located for a common
  level, theta* = 0.5692 for kappa = 2/3). Script code/parity/switch_ladder.py [X] (/usr/bin/python3 -I; ~3 min at 1e8,
  ~1.5 GB, scipy; .out). No new source opened. Fresh-context adversarial audit: 2 errors (one-sided level comparison;
  "parity-blocked whatever the level"), 1 slip (V(z) excludes l = 2), 4 gaps; fixed / recorded in the card.
- Exploration: code/explore/twin_dispersion.py [X] (/usr/bin/python3 -I; 10 s at 1e8, ~1 GB; .out): inconclusive (curiosity).
- Lean: TwinPrimes/Cosets.lean (cnt, A/B recursion, cnt_eq_AB, AB_closed, coset_count_zero, coset_count_nonzero,
  coset_prob_two, coset_count_three, small decide checks; helper agent, statements checked here; in Audit.lean);
  lake build and Audit.lean pass.
- Bound share: from-scratch regression of 3 of the 17 inner-loss parts of 186 (I2old L2,L3; I5/2old L1,L2,L3;
  I5/2new L7,L8,L9): python3 code/oai186_loss_inner.py --group G --comp C --part code/cap6/loss_inner_regen_s45/<part>.json
  (one core each, ~16 min, ~1.5 GB, python-flint); identical to the committed code/cap6/loss_inner/ parts
  (code/cap6/compare_loss_inner_regen_s45.py -> .json). One program only. The other 14 inner parts and the outer ones
  were not re-run.
- Main paper v0.45. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 44 (3:34 AM CT slot of 22 Nov, started on time 09:34 UTC; no wait) -- additions
- News search (3:34 AM run): nothing new; LWW still v2 (19 Nov); no report on 240/236/186/182 verification found.
- Parity attempt: route card notes/parity-attempts/2026-11-22-level-ladder.md (located). Script code/parity/level_ladder.py [X]
  (/usr/bin/python3 -I; ~85 s at 1e8, ~1.2 GB; .out). Sources read with pdftotext (PDFs not committed): Lichtman
  arXiv:2309.08522v1 (SHA-256 665693af...98c55b5), Maynard arXiv:2006.07088v1 (04516b14...4bb4), Gaudet arXiv:2408.01610v1
  (d5bfce37...0d04e1). Fresh-context adversarial audit: 5 errors, 4 gaps, all fixed (recorded in the card); the
  conclusion is narrowed to the pure beta-sieve at z = x^{1/2}; switching at z = x^{1/3} is the first unresolved step.
- Exploration: code/explore/kappa_universality.py [X] (/usr/bin/python3 -I; ~40 s at 1e8, ~2 GB; .out): inconclusive (curiosity).
- Lean: TwinPrimes/SelbergOpt.lean (mu, mu_divisor_sum, mu_upto_12, weighted_cauchy_schwarz, mu_y_sum, selberg_lower,
  selberg_lower_D6_consts; helper agent, statements checked here; in Audit.lean); lake build and Audit.lean pass.
- Bound share: from-scratch regression of the 186 main terms: code/oai186_IH.py and code/oai186_J.py re-run (one core each,
  355 s and 1141 s; need gmpy2: python3 -m pip install --break-system-packages gmpy2): identical to the committed
  code/oai186_IH.json and code/oai186_J.json in every field (code/cap6/compare_oai186_regen_s44.json; outputs
  code/cap6/oai186_*_regen_s44.json). One program only (program 1 of the two); the loss bound L+ was not re-run.
- Log: the four 13 Nov entries merged into one daily summary (log/archive-2026-11-13.json).
- Main paper v0.44. Wolfram and mathbox NOT available.

## Session 43 (7:34 PM CT slot of 21 Nov, started on time 01:35 UTC 22 Nov; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-22-dimension-ladder.md (located; conditional on EH and the
  beta-sieve theorem as quoted). Script code/parity/dim_ladder.py [X] (/usr/bin/python3 -I; ~80 s at 1e8, ~1 GB; .out).
  Sources (helper, PDFs not committed): Gaudet arXiv:2408.01610v1, Blight thesis (Rutgers 2010), Ford sieve notes 2023,
  Teräväinen arXiv:1611.08585v2, Shute arXiv:2209.08949v2, Campbell arXiv:2603.10356v2 (SHA-256 in the card).
  Fresh-context adversarial audit: 3 errors, 5 gaps, fixed (recorded in the card).
- Exploration: code/explore/shifted_prime_sign_entropy.py [X] (/usr/bin/python3 -I; 7 s at 1e8, ~1.5 GB; .out): dead end.
- Lean: TwinPrimes/Gauss.lean (gauss_totient for all n >= 1; selberg_diag for all D; helper agent, statements checked
  here; in Audit.lean); lake build and Audit.lean pass. Selberg.lean docstring updated.
- Bound share: regression of the 236 evaluation: capped_check.py re-run from scratch on code/cap6/P_sy236_u.json (3464 s,
  3 procs, ~2 GB/worker, /usr/bin/python3 with python-flint) equals the committed check_sy236.json exactly (I_T, J_T;
  48 J_T/I_T = 4.0030988048); code/cap6/compare_sy236_regen_s43.json, check_sy236_regen_s43.json. One program only.
- Main paper v0.43. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 42 (11:34 AM CT slot of 21 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-21-linnik-ladder.md (located; no-go inside the paper's class).
  Script code/parity/linnik_ladder.py (/usr/bin/python3 -I; 46 s, ~1 GB; .out). Sources read: MRT arXiv:1707.01315v3
  pp. 2-7 (SHA-256 e93924c5...9a493a1), Ford-Maynard arXiv:2407.14368v1 pp. 1-4, 19-22 (SHA-256 3ca80785...76d2301).
  Fresh-context adversarial audit (recorded in the card). Helper-written; findings checked here.
- Exploration: code/explore/twin_error_spectrum.py [X] (/usr/bin/python3 -I; 6 s at 2e8, ~0.6 GB; .out): dead end.
- Lean: TwinPrimes/Linnik.lean (stirling2, linnik_stirling for ALL r by telescoping, orderedFact_squarefree_check;
  helper agent, statements checked here and values checked in Python); in Audit.lean; lake build and Audit.lean pass.
- Bound share: regression of the 240 certificate: capped_check.py re-run from scratch on code/cap6/P_capfree_D20_u.json
  (250 s, 3 procs; needs python-flint: /usr/bin/python3 -m pip install --break-system-packages python-flint) equals the
  committed check_capfree_D20.json and res_capfree_D20.json exactly (code/cap6/compare_capfree_D20_regen_s42.json).
  Note: code/stadlmann_caps.py (the superseded union-bound method) gives a negative lower bound by design; not a regression.
- Main paper v0.42. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 41 (3:34 AM CT slot of 21 Nov, started on time 09:34 UTC; no wait) -- additions
- News search: nothing new; LWW arXiv:2610.20242 still v2, no public comment found.
- Parity attempt: route card notes/parity-attempts/2026-11-21-large-q-pellet.md (located). Sources read (PDFs not
  committed): Carmon-Rudnick arXiv:1205.1599v3 (SHA-256 8148dcfa...4b86), Bary-Soroker arXiv:1206.3930v3 (aed115a8...b1c0),
  Rudnick arXiv:1501.01769v1 (cc59f8c9...c994). Script code/parity/large_q_pellet.py [X] (/usr/bin/python3 -I; 3 s; .out).
  Fresh-context adversarial audit (3 errors, gaps; fixed; recorded in the card).
- Exploration: code/explore/digit_pellet.py [p k] (/usr/bin/python3 -I; 5-10 s; .out): dead end.
- Lean: Selberg.lean + selberg_sos_D6, selberg_opt_D6, selberg_opt_D6_eq, selberg_opt_D6_eq_iff (helper agent; numbers
  checked here in Python; in Audit.lean); lake build and Audit.lean pass.
- Main paper v0.41 (thm:lean item 13 extended; Related results sentence; 186 account condensed). Wolfram and mathbox NOT available.

## Session 40 (7:34 PM CT slot of 20 Nov, started on time 01:35 UTC 21 Nov; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-21-lww-main-term.md (located; conditional implication
  complete in outline). Source read: LWW arXiv:2610.20242v2 pp. 4-5, 7-18, 61, 63, 69-70 (same SHA-256). Fresh-context
  adversarial audit (recorded in the card; Findings 1-3 hold, count and wording corrected, side remark rewritten).
- Exploration: code/explore/fake_target_density.py [H AMAX] (/usr/bin/python3 -I; 4 s; .out): dead end.
- Lean: TwinPrimes/Selberg.lean (gauss_totient_upto, selberg_diag_D6, selberg_diag_example; helper agent, statements
  checked here; in Audit.lean); lake build and Audit.lean pass.
- Main paper v0.40. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 39 (11:34 AM CT slot of 20 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-20-lww-orbit-test.md (located; conditional implication, one gap).
  Sources read: LWW arXiv:2610.20242v2 pp. 4-11, 14-19 (audit helper: also pp. 61-71); R. Li arXiv:2508.18285v3
  (SHA-256 8e892c00...7003), Ding arXiv:2510.04026v2 (SHA-256 192e0b23...0af9), introductions only. Fresh-context audit
  (recorded in the card). Baker-Harman 1998 not opened (notes/sources-needed.md).
- Exploration: code/explore/dilation_variance.py [HMAX seed] (/usr/bin/python3 -I; 2 s; .out): dead end.
- Lean: TwinPrimes/Orbit.lean (orbit_sign, orbit_two_step, orbit_example_*; helper agent, statements checked here; in
  Audit.lean); lake build and Audit.lean pass.
- Main paper v0.39. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 38 (3:34 AM CT slot of 20 Nov, started on time 09:34 UTC; no wait) -- additions
- News: LWW26 (above). Script code/parity/lww_numerics.py [X] (/usr/bin/python3 -I; ~3 min at 1e9, < 1 GB; .out).
  Source read: arXiv:2610.20242v2 (SHA-256 7ac34131...2d423000), Sections 1, 2.2-2.3, 4.1, Prop. 4.2 statement.
- Parity attempt: route card notes/parity-attempts/2026-11-20-odd-order-chowla.md (located). Script
  code/parity/odd_chowla_class.py (/usr/bin/python3 -I; 7 s; .out). Sources: TT arXiv:1708.02610v2, 1710.02112v1.
  Fresh-context adversarial audit (recorded in the card).
- Exploration: code/explore/ap3_targets_classes.py [NMAX] (8 s; .out): inconclusive (curiosity).
- Lean: TwinPrimes/Fano.lean (4 theorems, decide, maxRecDepth 20000), in Audit.lean; lake build and Audit.lean pass.
- Parity paper v1.0.1 (status note only); main paper v0.38. Wolfram and mathbox NOT available.

## Session 37 (7:34 PM CT slot of 19 Nov, started on time 01:34 UTC 20 Nov; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-20-almost-prime-tuples.md (located; consistency test).
  Script code/parity/almost_prime_tuples.py (/usr/bin/python3 -I; 2 s; .out). Sources (arXiv PDFs, not committed):
  Lewulis 2203.09432v1, 1806.09034v3; Maynard 1205.4610, 1205.5021; Franze 1111.2003. Fresh-context audit (in the card).
- Exploration: code/explore/weighted_omega_targets.py [KMAX AMAX] (3.5 s; .out): dead end.
- Lean: Counting.lean s2Count, s2_expand, s2_error, s2_expand_example (helper agent; statements checked here);
  Parity.lean omega4_no_weakly_fair_weight, omega3_weight. All in Audit.lean; lake build and Audit.lean pass.
- Main paper v0.37 (thm:lean item 10). Log: 12 Nov entries merged into one daily summary (log/archive-2026-11-12.json).
  Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 36 (11:34 AM CT slot of 19 Nov, started on time 17:34 UTC; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-19-e2-polynomial-gauge.md (proved (located), model-restricted).
  Scripts: code/parity/e2_poly_gauge.py [cert.json] (/usr/bin/python3 -I; ~10 min, sympy + scipy; .out; writes
  code/parity/e2_poly_gauge_cert.json), code/parity/e2_poly_gauge_check.py [cert.json] (independent exact check, 0.5 s; .out).
  Fresh-context adversarial audit (recorded in the card).
- Exploration: code/explore/ramanujan_twin_blind.py [X QMAX] (15 s at 1e7; .out): dead end (Ramanujan coefficients of
  prime-supported weights only see the mean).
- Lean: TwinPrimes/Counting.lean crt_* (11 theorems, in Audit.lean; written by a helper agent, statements checked here);
  lake build and Audit.lean pass.
- Main paper v0.36 (thm:lean item 9; Kintali account condensed). Wolfram and mathbox NOT available. No news search
  (not the 3:34 AM run).

## Session 35 (3:34 AM CT slot of 19 Nov, started on time 09:34 UTC; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-19-smooth-middle-bilinear.md (located). Script
  code/parity/middle_bilinear.py [X A seed] (/usr/bin/python3 -I; ~5 min and ~2 GB at X = 1e8, A = 3000; .out).
  Source read: Kontorovich math/0507569v3 pp. 1-6. Fresh-context audit (recorded in the card).
- Exploration: code/explore/liouville_twin_centres.py [K] (76 s at 1e8; .out): dead end.
- Lean: TwinPrimes/Counting.lean (countDvd_bounds, countDvd_eq, countRes_bounds, selberg_expand, selberg_error + list-sum
  helpers; in Audit.lean); lake build and Audit.lean pass. Written by a helper agent, statements checked here.
- Main paper v0.35 (thm:lean item 8; Song-Yue recomputation account shortened). News search: nothing new.
  Wolfram and mathbox NOT available.

## Session 34 (7:34 PM CT slot of 18 Nov, started on time 01:35 UTC 19 Nov; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-19-green-sawhney-gowers-type-ii.md (located). Script
  code/parity/gs_norm_form_check.py [X] [PKAPPA] (/usr/bin/python3 -I; < 1 min at 1e9, ~0.7 GB; .out). Fresh-context audit:
  3 errors in the draft, fixed (recorded in the card).
- Exploration: code/explore/gs_twin_carry.py [X] [Q...] (~1 min at 1e9; .out): dead end.
- Lean: Reduction.lean + lt_of_two_sided, good_m, eventually_lt_of_asymptotics, sieveInequality_of_asymptotics,
  boundedGaps_246_of_asymptotics_50 (in Audit.lean; `grind` used for two polynomial identities). lake build and Audit pass.
- Main paper v0.34. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).
- Setup note: /usr/bin/python3 is 3.13 here and needed `/usr/bin/python3 -m pip install --break-system-packages scipy ...`.

## Session 33 (11:34 AM CT slot of 18 Nov, started on time 17:35 UTC; no wait) -- additions
- Parity attempt: route card notes/parity-attempts/2026-11-18-e2-odd-cycles.md (proved (located), model-restricted).
  Scripts: code/parity/e2_odd_cycles.py [d maxlen A0 mults] (seconds; .out), code/parity/e2_cycle_cert.py (exact, 0.3 s; .out).
  Fresh-context audit: no errors, gaps fixed.
- Exploration: code/explore/e2_quadratic_hyperedges.py [AMAX BMAX] (< 1 s; .out): dead end.
- Lean: TwinPrimes/Reduction.lean (6 theorems, in Audit.lean); lake build and Audit.lean pass.
- Main paper v0.33. Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 32 (3:34 AM CT slot of 18 Nov, started on time 09:34 UTC; no wait) -- additions
- Parity paper v1.0 (frozen): restructured from 33 to 24 pages (see notes/parity-programme.md, Session 32), five-lane referee
  pass referee/2026-11-18-parity-barrier-v1/ (report.md + lane files) applied, plus a sixth helper checking the fixes.
- Parity attempt: route card notes/parity-attempts/2026-11-18-e2-consistency-test.md (consistent); script
  code/parity/e2_consistency.py (/usr/bin/python3, ~2 min), output .out.
- Exploration: code/explore/parity_margin_lp.py (1.5 s), output .out: parity-margin LP is a tautology (dead end).
- Main paper v0.32 (Related results: parity paper frozen, entry shortened). News search (3:34 AM run): nothing new.
- Lean: lake build and Audit.lean pass (no Lean changes). Wolfram and mathbox NOT available.

## Session 31 (7:34 PM CT slot of 17 Nov, started on time 01:35 UTC 18 Nov; no wait) -- additions
- Parity paper v0.16: Remark rem:gm (Fejér averages, pair correlation, scale log X), open question oq:mrtcond relabelled and
  partly answered, bib Mer16, Gol04, MS04, KS19; changelog order fixed. Fresh-context audit (3 errors, 4 gaps; all fixed).
  Route card notes/parity-attempts/2026-11-18-pair-correlation-variance.md.
- Scripts: code/parity/variance_fejer.py [X KMAX] (/usr/bin/python3 -I; 2 min at 1e8, < 2 GB), output .out;
  exploration code/explore/ff_ball_variance.py q n (python-flint; seconds for q^n <= 2e4; q = 13, n = 5 is too slow), output .out.
- Sources: hashes in notes/parity-programme.md (Session 31 section).
- Main paper v0.31: rem:oai186 condensed; Related results item for rem:gm; history item.
- Lean: lake build and Audit.lean pass (no Lean changes). Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 30 (11:34 AM CT slot of 17 Nov, started on time 17:35 UTC; no wait) -- additions
- Parity paper v0.15: Remark rem:lt22 (LT22 arXiv:2111.08912v3 read in full, SHA-256 87410676...68464014; bib LT22),
  rem:ford-twin updated; referee items 2.6, 2.7, three labelling items. Audit notes/audit-parity-v015.md (5 errors, 3 gaps in
  the first draft, all fixed). Route card notes/parity-attempts/2026-11-17-hybrid-averages-mean-gap.md.
- Script: code/parity/hybrid_shifted_primes.py [X HMAX] (/usr/bin/python3 -I; ~2 min at 2e7, < 2 GB); output .out
  (also the exploration: Polya-type bias across shifts, inconclusive).
- H_m scoping: code/hm/mpz_region_check.py (exact, seconds; .out); notes/hm-programme.md section 6. Sources read: Stadlmann
  2309.00425v3 pp. 8-9, PM8a 1402.0811 Def. 2.6 / Lemma 2.7 / Thm 2.8 / Remark 3.2, Stadlmann 2608.31126v1 Lemmas 3-7.
- Main paper v0.30 (Related results, history item). Lean: lake build and Audit.lean pass (no Lean changes).
- Wolfram and mathbox NOT available. No news search (not the 3:34 AM run).

## Session 29 (3:34 AM CT slot of 17 Nov, started on time 09:34 UTC; no wait) -- additions
- Parity paper v0.14: subsec:mrt17 (Literature: MRT17 Thm 1.3(i), footnote 4, p. 5; MRT15 and MRT17b abstracts), Remark
  rem:mrt17 (window identity, second difference, location), open question on conditional ranges; bib MRT17, MRT17b; FI98b and HB01
  digests halved. Audit notes/audit-parity-v014.md (3 errors, 5 gaps, fixed). Route card
  notes/parity-attempts/2026-11-17-mrt-averaged-hardy-littlewood.md.
- Script: code/parity/mrt_averaged_hl.py [X H] (/usr/bin/python3 -I; 39 s at 1e8, < 1 GB); outputs .out and _1e7.out.
  Exploration (same script, part 4): residual structure across shifts -- dead end; sub-Poisson spread noted.
- Source read: MRT17 arXiv:1707.01315v3 (SHA-256 e93924c5...9a493a1), pp. 1-11.
- Main paper v0.29 (cleanup, see Next steps 3); verification note v1.0.1 (erratum).
- News search (3:34 AM run): nothing new (three searches). Lean: lake build and Audit.lean pass (no Lean changes).
- Wolfram and mathbox NOT available.

## Session 28 (7:34 PM CT slot of 16 Nov, started on time 01:35 UTC 17 Nov; no wait) -- additions
- Parity paper v0.13: subsec:gowers (Prop. prop:gowers-blind, Remark rem:gowers), bib GT10, GT12, Tao16b; rem:mr16-transfer
  corrected (MRT15 builds on MR16); rem:pm65 and rem:debouzy shortened; abstract one clause longer (\enlargethispage{4pt} after
  the TOC keeps page 1 clean). Audit notes/audit-parity-v013.md (3 errors, 5 gaps in the first draft of the remark, all fixed).
  Route card notes/parity-attempts/2026-11-17-gowers-infinite-complexity.md.
- Scripts: code/parity/gowers_twin_blocks.py [N L seed] (/usr/bin/python3 -I; 19 s; output .out); exploration
  code/explore/local_u2_liouville.py [X M seed] (2 s; .out; dead end).
- Sources read: GT10 arXiv:math/0606088v2, GT12 arXiv:0807.1736v4, Tao arXiv:1509.05422v4, arXiv:1605.04628v1 (hashes in
  notes/parity-programme.md). GTZ inverse theorem not opened.
- Main paper v0.28. Lean: lake build and Audit.lean pass (no Lean changes). Wolfram and mathbox NOT available.
- No news search (not the 3:34 AM run).

## Session 27 (11:34 AM CT slot of 16 Nov, started on time 17:34 UTC; no wait) -- additions
- Verification note v1.0 (frozen): Section sec:basis (per-number basis), Appendix app:facts, abstract 204 words; internal referee
  pass referee/2026-11-16-verification-note-v1/report.md (8 errors, 8 gaps, all fixed; minor items partly deferred, see above).
- Parity paper v0.12: Remark rem:chen; cuts (see Next steps 2); bib Tao07, Tao15c. Audit of the rewrites by a fresh-context helper
  (see the log entry). Route card notes/parity-attempts/2026-11-16-chen-consistency-test.md.
- Lean: chen_no_weakly_fair_weight, chen_twin_half_weight, chen_semiprime_half_weight (Parity.lean; in Audit.lean).
- Literature: notes/sources-chen-parity.md (Chen constants: Wu 1.104, R. Li 1.2759 (preprint); twin upper bound Lichtman 3.29956;
  Tao 2007 / 2015 / 2016 blog posts; Pintz 2010; Selberg-Delange only via Klazar's notes (Tenenbaum's book not opened)).
- Exploration: code/explore/omega_mod_q_weights.py [x] (/usr/bin/python3 -I; 14 s at 1e7), output .out: dead end (mod-q analogue).
- Main paper v0.27. Wolfram and mathbox NOT available.

## Session 26 (3:34 AM CT slot of 16 Nov, started on time; no wait) -- additions
- Weekly review notes/reviews/2026-11-16.md (fresh-context helper review, checked against the files).
- Parity paper v0.11: Section subsec:pintz (Thm thm:pintz-maynard, Cor cor:pintz12, Rem rem:pintz-parity), bib Pi10
  (arXiv:1004.1065v1, SHA-256 45d7a850...69d693) and May15 (arXiv:1311.4600v3, SHA-256 dce1a7a0...63cda9); first review
  cuts; abstract 174 words; audit notes/audit-parity-v011.md (no errors, 11 fixes applied). Route card
  notes/parity-attempts/2026-11-16-pintz-dichotomy-maynard.md. Flag (minor) in notes/flags-for-jerry.md.
- Scripts: code/parity/pintz_maynard.py [maynard5 | opt K DEG] (seconds; /usr/bin/python3 has scipy), vectors in
  code/parity/pintz_maynard_vectors.json; second program code/parity/pintz_maynard_check2.py (~3.5 min), output .out.
- Verification note v0.12 (wording of the Lemma 9.1 ceiling); main paper v0.26 (version tags out of headings, Related results).
- Exploration: 4-tuple version of the dichotomy needs level 0.5423 (dead end with current inputs).
- News search (3:34 AM run): nothing new found on the 2026 claims or on parity (three searches); status table unchanged.
- Lean: lake build and Audit.lean pass (no Lean changes). Wolfram and mathbox NOT available.
- Note: /usr/local/bin/python3 lacks scipy/flint; use /usr/bin/python3 for the scripts.

## Session 25 (7:34 PM CT slot of 15 Nov, started on time 01:34 UTC 16 Nov; no wait) -- additions
- Parity paper v0.10: new Section sec:siegel (Prop. prop:siegel-bias, Cor. cor:siegel-typeI, Remarks rem:siegel-locates,
  rem:siegel-num, eq. eq:tt-exc), open question 8, bib TT22 (arXiv:2109.06291v2, SHA-256 d0b968ce...08956) and HB83
  (quoted only). Route card notes/parity-attempts/2026-11-16-siegel-world-typeI.md. Audit notes/audit-parity-v010.md
  (3 errors, 3 gaps, all fixed). Full referee pass referee/2026-11-16-parity-barrier/report.md (+ checks/), framing fixes
  applied, cuts deferred to the review. Abstract 197 words (TeX source count).
- Scripts: code/parity/siegel_class_bias.py [x q w seed] (/usr/bin/python3 -I; ~1 min at 5e7, < 2 GB), output .out.
  Exploration code/explore/l1_small_split.py [QMAX] (.out; 11 s).
- Sources: Matomaki-Merikoski arXiv:2112.11412 downloaded (SHA-256 2e664b17...521ff), not read. Heath-Brown 1983 needed
  (Cloudflare 403).
- Main paper v0.25 (Related results, history item). Lean: lake build and Audit.lean pass (no Lean changes).
- Wolfram and mathbox NOT available.

## Session 24 (11:34 AM CT slot, started on time 17:35 UTC 15 Nov; no wait) -- additions
- Parity paper v0.9: new Section sec:bomb (Prop. prop:bomb-twin, Remarks rem:ford-twin, rem:debouzy), second table in sec:num,
  open question 7; abstract rewritten (173 words). Route card notes/parity-attempts/2026-11-15-bombieri-level-alone.md.
  Audits: notes/audit-parity-v09.md (two fresh-context agents; 5 errors fixed, incl. p+2 vs p-2).
- Sources read (hashes in notes/parity-programme.md): Ford arXiv:math/0401215v1; Debouzy arXiv:1907.06393v1; Lichtman 2009.08969v2.
- FLAG (minor): Debouzy's constant 2 S_2 should apparently be 4 S_2 (notes/flags-for-jerry.md, README).
- Scripts: code/parity/bombieri_twin_split.py [x] (numpy, ~4 GB at 3e7; 1e8 is OOM-killed at 13 GB: do not run it), output .out;
  code/explore/hooley_twin_parity.py [x] [alpha...] (.out).
- k = 45 Schwartz-Zippel (capped_exact on code/cap6/P_rand45_lemma91_u.json) resumed from 74/273 pieces with 3 procs, /usr/bin/python3
  (python-flint is installed for /usr/bin/python3, not for /usr/local/bin/python3). DONE (~72 min): I_T, J_T equal check_rand45_lemma91.json
  exactly (code/cap6/res_rand45_lemma91.json, compare_rand45_lemma91.out). Verification note v0.11, main paper v0.24 Prop. prop:cha-ceiling.
- Wolfram and mathbox NOT available.

## Session 23 (back-to-back run 2 of 3, continued in the same conversation as Session 22 at Jerry's request; no wait) -- additions
- Parity paper v0.8: subsec:window (Prop. prop:unc-ceiling, Thm. thm:k3-window, Cor. cor:k3-linear, Remark rem:k3-window);
  open question 6 partly answered. Route card notes/parity-attempts/2026-11-15-k3-window.md. Audit notes/audit-parity-v08.md.
- Scripts (code/parity/, /usr/bin/python3 -I): k3_unc_1d.py eps [N] and k3_unc_kernel.py eps n... (Heuristic 1D/2D values);
  k3_unc_cert.py eps_p eps_q C_p C_q [N] [delta] (arb certificate -> k3_unc_cert_<p>_<q>.json) and k3_unc_verify.py <json>
  (independent mpmath iv check; ~5 min for the 439/1000 file); arrangement certificates k3_arrangement_cert_2_9_n18.json,
  k3_arrangement_cert_7_24_n24.json (verified by k3_arrangement_verify.py; output k3_arrangement_verify_eps.out);
  eps sweep output k3_arrangement_eps2.out (runs/k3_eps2_jobs.sh).
- Exploration: code/explore/kappa_closed_form.py (kappa = 0.8901675, no closed form; dead end).
- Wolfram and mathbox NOT available.

## Session 22 (back-to-back bonus run 1 of 3 at Jerry's request, 15:51 UTC 15 Nov; no wait) -- additions
- Parity paper v0.7: subsec:dual (Lemma lem:dual, Prop. prop:overlap, Prop. prop:orth-relax, Prop. prop:k3-step, Remark rem:k3-eps),
  Remark rem:tao14b (credit to Tao's 2014 blog post for the core of prop:bipartite; bib Tao14b, Ake25), open question 6 sharpened.
  Audit notes/audit-parity-v07.md (fixes applied). Route card notes/parity-attempts/2026-11-15-k3-dual-orthogonal.md.
- Scripts (all in code/parity/, run with /usr/bin/python3 -I): k3_thm314_dual.py eps mode n... (cube grids; modes full/disj/none;
  output .out), k3_extrapolate.py, k3_orth_relax_cert.py p q n (+ data/orth_relax_*.json) and k3_orth_relax_verify.py,
  k3_arrangement_exact.py [--eps p/q] [--cert-each] n... (helper-written; exact arrangement class; cert k3_arrangement_cert.json,
  eps runs in k3_arrangement_eps.out) and k3_arrangement_verify.py (independent fibre-wise exact check).
- Exploration: code/explore/k3_extremal_marginal.py (dead end).
- Sources: notes/sources-tao14b.md (Tao blog 2014, Akeno arXiv:2508.02769v3). New 'needed': 182 restoration data.
- Wolfram and mathbox NOT available.

## Session 21 (bonus run at Jerry's request, 14:54 UTC 15 Nov; no wait) -- additions
- Parity paper v0.6: Section sec:ceil (Prop. prop:ceil, Cor. cor:ceil, Remark rem:ceil-locates, Thm thm:k2, Remark rem:k2,
  Cor. cor:consistent, Remark rem:pm65), subsec:mr16 + Remark rem:mr16-transfer; open question 2 partly answered, new open
  question 6. Scripts: code/parity/geh_ceiling.py (/usr/bin/python3 -I; arb), code/parity/k2_thm314_numeric.py (/usr/bin/python3,
  floating point; output .out). Audit notes/audit-parity-v06.md (no errors; gaps fixed). Route card
  notes/parity-attempts/2026-11-15-geh-ceilings-k2.md. Sources: notes/sources-mr16.md.
- Rung 182: code/sharifi182_arith.py (86 PASS), code/sharifi182_rows.py (30 PASS), notes/arith-182-report.md, notes/sources-182.md
  section 11 (T0 exact from the rows). Verification note v0.10, main paper v0.21.
- Exploration: code/explore/k3_thm314_grid.py (+ .out): k = 3 grid lower bounds, extrapolating to ~2.003 (inconclusive).
- Minor flag: PM8b Prop 6.5 proof step (notes/flags-for-jerry.md).
- Wolfram and mathbox NOT available. numpy/scipy/flint are installed for /usr/bin/python3 only (pip install went elsewhere).

## Session 20 (bonus run at Jerry's request, 11:37 UTC 15 Nov; no wait) -- additions
- Parity paper v0.5: Section sec:ss (Sawin-Shusterman read in arXiv:1808.04001v2, notes/sources-sawin-shusterman.md),
  Prop. prop:ss-split (over Z, unconditionally: twin asymptotic iff T_D(x) = o(x); compare Murty-Vatwani, known to us only via
  Cantarini arXiv:2607.09110v1), Remark rem:ss-transfer; Cor. cor:maynard-logc (two-variable weights, conditional on TT25);
  open question 3 answered from the literature (notes/sources-oq3-level.md). Audit notes/audit-parity-v05.md (all fixed).
- Rung 182: code/sharifi182_kappa.py (run with /usr/bin/python3 -I; python-flint is installed only there), result
  code/data182/kappa_result.json, notes/kappa-182-report.md, notes/sources-182-kappa.md. Verification note v0.9, main paper v0.20.
- Exploration: code/explore/bdh_twin_liouville.py (dead end, notes/explorations.md).
- Minor flag: Sawin-Shusterman Thm 4.5 saving exponent beta/p vs beta/(2p) (notes/flags-for-jerry.md).
- Sources needed: Murty-Vatwani (JNT 2017), BFI (Acta 1986).
- Wolfram and mathbox NOT available.

## Session 19 follow-up (15 Nov, after the merge of PR #39)
- Jerry uploaded Heath-Brown's x^3+2y^3 (journal scan, SHA-256 in notes/sources-hb-x3-2y3.md; not committed). Parity paper v0.4:
  Section subsec:hb-x3, Remark rem:hb-transfer. Source request marked received.

## Session 19 (3:34 AM CT slot, started on time 09:34 UTC 15 Nov; no wait) -- additions
- News search (WebSearch, standard, 3 queries; Science News article of 11 Sep opened): nothing new.
- RUNG 182 TAIL second program DONE: code/sharifi182_tail2.py (--selftest; --cap b,...; --combine), results code/data182/tail2_result.json
  and tail2_cap_<b>.json (+ precision check tail2_cap_196608_P192B160.json), report notes/tail2-182-report.md. T ball radius 1.4e-45
  inside program 1's ball; nominal r_max gives T above trialTailUpper (5e-7 rel), so r_max = n0 - 1 is forced. 2 workers x 1.5 GB,
  14 min. Spot-checked here: selftest re-run PASSED; nesting of the two balls and T_upper <= trialTailUpper checked exactly.
- PARITY ATTEMPT: notes/parity-attempts/2026-11-15-tt25-level-logc.md + audit 2026-11-15-tt25-audit.md (sound; fixes applied);
  paper v0.3 Prop. prop:tao-weight-logc, Remark rem:tao-weight-logc, open questions 1 and 5, bib MRT15.
- Exploration: code/explore/aux_forms_lp.py (dead end, notes/explorations.md).
- Heath-Brown x^3+2y^3: blocked; notes/sources-hb-x3-2y3.md (secondary only).
- Verification note v0.8 (Remark rem:182, TOC, abstract); main paper v0.19 (rem:sha182 paragraph, Related results, history list).
- Wolfram and mathbox NOT available.

## Session 18 (3:34 AM CT slot started early at Jerry's request, 04:23 UTC 15 Nov; no wait, Session 17 merged as PR #36) -- additions
- News search (WebSearch, standard): nothing new since the last entry.
- PARITY ATTEMPT: notes/parity-attempts/2026-11-15-bipartite-criterion.md, paper v0.2 Section sec:bip (Prop. prop:bipartite,
  Cor. cor:six, Remark rem:marg, subsec:rem81). Code code/parity/bipartite_obstruction.py; Lean lean/TwinPrimes/Parity.lean
  (triangle_no_fair_weight, pm8b_path_weight_*, narrow5/7_admissible). Audit notes/audit-parity-v02.md (2 errors, all fixed).
- FLAG (minor): Polymath8b Remark 8.1 printed weight identically zero (notes/flags-for-jerry.md); journal version blocked by a
  bot challenge (notes/sources-needed.md, 'needed', low priority).
- Parity paper thread 2: FI a^2+b^4 (notes/sources-fi-x2y4.md; subsec:fi-x2y4, Remark rem:fi-transfer).
- Literature for open question 1: notes/sources-chowla-quantitative.md (HR, Pilatte, Tao-Teravainen, Guo, Hughes).
- 3g: notes/hm-programme.md, code/hm/pm8b_mk_lower.py (PM8b Thm 6.7 reproduced: k = 35410 MPZ, 41588 BV-only).
- Exploration: code/explore/residue_parity_lp.py (dead end; global fairness is the wrong notion).
- RUNG 182 J second program DONE: code/sharifi182_check2_J.py (--cap b, --combine, --selftest), results code/data182/check2_J_result.json and check2_J_cap_<b>.json; J0, J+ balls above the published lower bounds; vs program 1 rel 2e-23 (J0), 2e-32 (J+). Report notes/check2-J-182-report.md. 2 workers x 3.7 GB, ~107 min.
- RUNG 182 TAIL (one program): code/sharifi182_tail.py (imports check2_J and check2), results code/data182/tail_result.json and tail_cap_<b>.json, report notes/tail-182-report.md; source notes notes/sources-182-tail.md. T = 5.286348805928e-13 +- 1e-40 <= published trialTailUpper (rel gap 8e-12); q_H - 1 = 2.767059e-4 >= mu- = 2.766919e-4. Kernel K exact in fmpq; (5.7) needs r_max = n0-1 (nominal block end violates it). 2 workers x 3.6 GB, 66 min. NEXT for 182: an independent second program for the tail (different contraction), then the restoration losses (2.115e-4 claimed).
- Wolfram and mathbox NOT available.

## Session 17 (7:34 PM CT slot, 14 Nov; started 01:34 UTC 15 Nov; no wait) -- additions
- 186 program 1: the 19 remaining outer components. NOTE: at --prec 128 the 15 smallest bins (O2 L1, L2; O5/2 L1-L13) abort with
  "renewal: nonpositive lower endpoint" (the paper's own rejection rule): use runs/oai186_outer_job256.sh (256 bits, ~14 min each,
  2 in parallel). Combined: code/cap6/oai186_loss_outer.json, summary code/cap6/oai186_loss_summary.json (97/97, all <= table).
- 186 program 2: code/oai186_loss_outer2.py (--comp X --out f; --selftest; --ihcheck), results code/cap6/loss_outer2/part_*.json
  (P1-P12, H, L19-L22 of O5/2), ~12 min per P, 18 min H, 6 min L, 1.3 GB. No renewal branch: L18 and below abort (assertion in the
  delay recurrence). runs/loss_outer2_cache/ is a regenerable 31 MB pickle (gitignored).
- Parity paper v0.1 + route card 2026-11-15; exploration code/explore/parity_weighted_liouville.py.
- Wolfram and mathbox NOT available.

## RELAYED DECISION (Jerry Kim via the coordinator session, 14 Nov 15:26 UTC; received by Session 16 after its merge)
- SWITCH TO PHASE B AS SOON AS RUNG 186 IS FINISHED: its variational step INCLUDING the loss bound L^+ reproduced by two independent programs, or shown to fail as stated, or blocked. Do not wait for rung 182 (it continues inside Phase B's ~20% bound share). When the switch happens, record it in STATE.md, status.json (phase "B") and the log; Phase B top priority is the parity-barrier programme (papers/parity-barrier/, notes/parity-programme.md, one bounded attempt per run in notes/parity-attempts/), ~35%.
- Status after Session 16: NOT yet finished. L^+ has been re-evaluated by ONE program for 78 of 97 components (all but 1.2e-6 of L^+). Still needed: the 19 small outer components, and a second, independent program (at least for the decisive group O_{5/2}). Until then, prioritise 186's loss bound.

## Session 16 (started early at Jerry's request, 9:23 AM CT, 14 Nov; no wait, no other run active) -- additions
- POSITION unchanged: bounds.project = 236 CONDITIONAL (caveat everywhere), 240 conditional, 246 unconditional. Phase A. No news search (not the 3:34 AM run).
- The 186 companion PDF and the authors' script are now committed (code/third_party/openai186/, Apache-2.0, PR #30). The script was NOT used (not read) this session.
- RUNG 186 LOSS: two new evaluators written from the PDF:
  - code/oai186_loss_inner.py (45 inner components, (2.19)); ALL 45 DONE (code/cap6/loss_inner/part_*.json, combined code/cap6/oai186_loss_inner.json): every value <= table, within 5e-10 for most; ceil + (2.31) reproduces the four inner group totals of Table 2.7 EXACTLY.
  - code/oai186_loss_outer.py (52 outer components, R (2.17) and V (2.20)-(2.21)); run in decreasing order of table E, 128 bits, one component per job (~60 min wall each with 4 in parallel, ~1.6 GB each). Done: see code/cap6/oai186_loss_outer.json (33 of 52 done, all but 1.2e-6 of L^+ together with the inner ones; every value <= table).
  - Group data now read in the PDF: radial intervals (1.23)-(1.24); delay recurrence only if M >= 64 and the acceptance tests after (2.1) pass (implemented as stated; it confirms Session 15's inferred renewal choice); clipping (1.26) with core/threshold b_t, C_t (inner rows) and a_t, A_t (outer rows); the schedule reproduces Lemma 1.6's counts.
  - Small bins use the closed form T_e = (exp Q - X^{e+1} exp(XQ))/(1-X) (arb series exp), essential for L = 3 cells.
  - Fresh-context audit of both programs vs the PDF: notes/audit-186-loss/report.md, no discrepancy.
  - RESUME the outer queue (skips finished parts):  cat runs/oai186_outer_queue.txt | xargs -P 4 -L 1 sh runs/oai186_outer_job.sh   then   python3 code/oai186_loss_outer.py --combine code/cap6/loss_outer/part_*.json
- OWN IDEA: margin budget (code/oai186_margin_budget.py, paper Prop. prop:oai186-budget): O_{5/2} = 89.5% of L^+, may be at most 2.06% too small (margin > 1/50000) or 14.3% (margin > 0); the inner groups barely matter.
- Exploration: pretentious twin statistic for class-number-one discriminants (code/explore/siegel_pretentious_twin.py) -- dead end.
- Wolfram and mathbox NOT available.

## Session 15 (3:34 AM CT slot, 14 Nov; waited 62 min for Session 14 follow-up 3's branch to go quiet, work 4:37 AM CT on) -- additions
- POSITION unchanged: bounds.project = 236 CONDITIONAL (caveat everywhere), 240 conditional, 246 unconditional. Phase A. News search: nothing new.
- RUNG 182: second program for I(F) DONE: code/sharifi182_check2.py (arb; own Lean parser, own Dickman form, Cox-de Boor in fmpq, A(y)^39 moments). Result code/data182/check2_I_result.json: ball [1.48963410081137215290e-11 +/- 5.2e-40], inside the published enclosure; vs program 1 rel 1.7e-22 (program 1's 2^-224 rounding; at 400 bits the gap is 3e-34 on a test grid). Per-cap files code/data182/check2_I_cap_<b>.json. 2 workers x 2.9 GB, 67 min. Shared with program 1: reading of F and the layered cap decomposition.
- RUNG 186: code/oai186_loss_I2old.py -> code/cap6/oai186_loss_I2old.json: all 7 I2old raw bounds at or just below Table 2.3 (readings: radial interval = old-ladder rows 12-23 (chi_A); renewal majorant for L2, L3 and delay recurrence for the rest, INFERRED from the numbers; clipping (1.26) inactive for this group). Each bin ~8 min, P1/H ~17 min, < 1.6 GB. NOTE: gmpy2 is not installed for python3.11 by default (pip install --break-system-packages gmpy2 if oai186_IH.py / oai186_J.py are needed).
- OWN IDEA (FC3) SETTLED: paper Prop. prop:psi-weight (Proved here; equalisation lemma) + certificates code/psi_weight_cert.py 10373 10000 41463 10000 (arb) and code/explore/psi_scratch_certify.py 10373 10000 4.14631 (mpmath.iv): M_{50,1/25} < 4.1463. Two-zone weight certifies 4.1459 (code/twozone_50_cert.py), so psi does NOT improve the best upper bound. Helper notes notes/psi-weight/ (attempt-helper.md, audit.md).
- Exploration: F_2[T] Moebius autocorrelation / twin irreducibles (code/explore/ff_chowla.py), inconclusive.
- Wolfram and mathbox NOT available.

## Session 14 (7:34 PM CT slot, 13 Nov; no wait, Session 13 had merged at 7:18 PM CT) -- additions
- POSITION unchanged: bounds.project = 236 CONDITIONAL (caveat everywhere), 240 conditional, 246 unconditional.
- Audit of SY Thm 4.18 (PR #19) integrated: paper Remark rem:sy-audit (label "Literature, audited", not peer review), status-table footnote, status.json project_note, verification note Remark lemma5. Kl3 check re-run (1.03 vs 29.97).
- capped_exact.py: new --split (Corr2 = Q(R)^2 part - Q(U)^2 part; exact, same totals, tested k = 12) and --bonf (one-sided: Icorr j<=1, Corr1 j<=2, R parts j<=2, U parts j<=1). New assert L - g <= tau (true for all our inputs). Paper Prop prop:bonf2 (Proved here). 240 vector: 4.012038868083 > 4 from 98 pieces, 3.5e-8 below exact (code/cap6/compare_capfree_D20_bonf.json).
- RUNG 186, big step: code/oai186_IH.py and code/oai186_J.py (GMP Kronecker products, directed rounding; rho_D closed forms at 110 digits) give I_H = 2.36853178533e-14 (inside Lemma 2.5 enclosure) and J_lambda = 9.0248755655e-14 (5.9e-9 above its lower bound), rho* J/I_H = 1.000206087 > 500103/500000. Own reading of layered (2.15): layers over all 7 cap values {35265, 35419, 44781, 44976, 46580, 49152, 68225}, erased coordinate in outer shells with cap >= b_a, face masks cap >= b_a. Paper Prop prop:oai186-main. 7 + 23 min on one core. Fresh-context audit: no defect.
  Second program code/oai186_check2.py (arb balls, y-series A(y)^d instead of set partitions): I-mode run plus J workers `--jcap b` (one per layer cap; linearity: each worker returns S(v^{l(a)}, M^b; chi_a) - S(v^{l(a+1)}, M^b; chi_{a+1}) into code/cap6/oai186_check2_J_b<b>.json). MEMORY: each worker ~3 GB, at most 3 at a time (one OOM kill at 4). Queue: runs/oai186_check2_queue.sh. Combined with code/oai186_check2_combine.py "$(cat code/cap6/oai186_check2_IH.txt)" --out code/oai186_check2.json: agrees with program 1 to 7e-17 (DONE).
  Remaining for 186: the loss bound L^+ (97 components, their Sec. 2.4, Tables 2.1-2.7) -- the PDF is in the GitHub repo openai/PrimeGaps186, outside this session's GitHub scope; requested from Jerry (notes/sources-needed.md).
- RUNG 182: notes/sources-182.md (helper transcription of the bundle; k = 39; 726 coefficients NOT in the bundle, only in GitHub repo romyar1/prime-gaps-lean -> requested from Jerry). Lean: sharifi39 / boundedGaps_182_of_DHL_39'. Paper Remark rem:sha182.
- k = 45 Schwartz-Zippel run was STOPPED at 74/273 pieces to free cores (checkpoint code/cap6/pieces_rand45_lemma91.jsonl). Resume (alone, 3-4 procs, several hours):
      nohup python3 code/capped_exact.py code/cap6/P_rand45_lemma91_u.json --procs 4 --ckpt code/cap6/pieces_rand45_lemma91.jsonl --out code/cap6/res_rand45_lemma91.json > runs/exact_rand45.log 2>&1 &
  NOTE: it was started without --split; resume it the same way (same piece keys). Low priority.
- Exploration: code/explore/level_slack.py (level slack in SY's exponent margins vs the omega needed for k = 47) -- dead end.
- Wolfram and mathbox NOT available.

## Session 13 (11:34 AM CT slot, 13 Nov; waited 3 h 30 min for Session 12, stood down, resumed at Jerry's request 3:10 PM CT after PR #18 merged; finished ~7:30 PM CT) -- additions
- POSITION unchanged: bounds.project = 236 CONDITIONAL (caveat everywhere), 240 conditional, 246 unconditional.
- DONE: second program for our own k = 48 D22 vector: capped_exact.py --ckpt, all 176 pieces (code/cap6/pieces_kin48_D22r.jsonl, result code/cap6/res_kin48_D22r.json, 15.5 core-hours). I_T and J_T equal check_kin48_D22r.json exactly (code/compare_two_programs.py -> code/cap6/compare_kin48_D22r.json). 4.0060814208 > 4 by two programs. Paper Prop kin-capped and verification note Prop kin-own now say two programs.
- NEW Prop bonf (paper v0.12, Proved here): Bonferroni -> one-sided certificate J_T >= J - (S0 - S1 + S2) - Corr2, I_T <= I - S'0 + S'1; drops Corr1 j = 3 and Icorr j >= 2. k = 48: one-sided 4.006081420807 (loss 3.5e-12), saves 28% of time. compare_two_programs.py prints the one-sided value from a pieces file.
- code/thin_bound.py: crude a priori bound (|P| <= sum |c| L^deg times region volume): Corr1 j = 3 <= 1.4e-14 J (SY witness), useless for Corr2 (6e32 J). Volume formulas cross-checked against capped_exact.T1/T2 (--volcheck, 30 pieces, 0 failures; slow, ~1 h). Output code/cap6/thin_bound_sy236.json.
- Rung 186: code/oai186_dickman_cells.py (closed-form Dickman cell masses; all 7 caps inside the transcribed enclosures (2.1)-(2.2)); notes/sources-186-forms.md has a Session 13 section.
- Exploration: code/explore/tuple_counts_hl.py (HL vs prime pairs in narrow48 translates) -- dead end.
- Wolfram and mathbox NOT available.
- NOTE: a worker restart killed the background job once (77/176); restarting with the same command resumed from the checkpoint. Commit checkpoint files often.

## Session 12 (7:34 AM CT slot, 13 Nov; started by hand 7:44 AM CT; Sessions 10 and 11 had died unmerged at ~4:15 AM CT) -- additions
- POSITION NOW: bounds.project = 236 CONDITIONAL (Song-Yue's equidistribution Thm 4.18, via Thm 4.33; NOT verified). Caveat is in the paper (Cor. cor:236), status.json, README, bound-history "how". Keep it everywhere 236 appears. 240 remains conditional on Stadlmann; 246 unconditional.
- Rescued: Session 11's branch (claude/zen-curie-gstgp2) and Session 10's last two commits (claude/zen-curie-b426c3; not ancestors of each other). Both died while running concurrently (Session 11 thought Session 10 was dead).
- DONE: capped_exact.py --jonly --ckpt on code/cap6/P_sy236_u.json, all 126 pieces (code/cap6/pieces_sy236_jonly.jsonl, result code/cap6/res_sy236_jonly.json; 26542 s wall this session + 5 pieces from Session 10). J_T == capped_check J_T exactly (code/songyue_compare2.py -> code/cap6/compare2_sy236.json); songyue_compare.py on it -> Jref equality (code/cap6/compare_sy236_exact.json); its cap-free I, J == monomial I0, J0.
- Timing per piece (4 procs): Corr1 j=3 50-55 min each (10 pieces), Corr2b/Corr2c j=3 7-38 min, j=2 6-45 min, j<=1 2-30 min. The j=3 pieces are <= 1.0e-24 J in absolute value (own idea in the ledger: rigorous a priori bound for them).
- Rung 186: notes/sources-186.md (Session 11) and notes/sources-186-forms.md (Session 12 helper transcription of [14]: nu_c, trial F, forms (2.10)-(2.15), the 77 coefficients as JSON, Lemma 2.5, L^+). Reproduction needs interval arithmetic (Dickman masses transcendental); (2.15) layered cap convolution underspecified; avoid FLINT for independence.
- Exploration: per-m caps toy (code/explore/toy_capped_perm.py) -- dead end.
- Wolfram and mathbox NOT available again.
- Paper v0.11 (Prop sy-exact two programs; Cor cor:236; Remark oai186 extended).

## Session 10 (scheduled 11:34 PM CT, 12 Nov; work started about 1:25 AM CT, 13 Nov, after waiting ~1 h 50 min for Session 9 to merge) -- additions
- Heartbeat protocol in use: runs/heartbeat.json (section 0 of the task). Session 9 had no heartbeat (older prompt); it was treated as active while it kept pushing.
- RUNG 236 via Song-Yue's witness: DONE with one program, second running.
  - code/songyue_convert.py: witness -> u-format (z = (520/521) u; augmented monomials -> even power sums), integer coefficients with "scale" (code/cap6/P_sy236_u.json, 1311 terms, degree 25). code/songyue_pointcheck.py: exact at random rational points.
  - code/songyue_I0.py (monomial basis, partial-matching DP, 25 s): (98!)^2 10^192 5^150 521^50 I0 == Iref EXACTLY. code/songyue_J0.py: cap-free J0, 48 J0/I0 = 4.0036348167 (= Kintali's claimed uncapped value).
  - capped_check.py on P_sy236_u.json (56 min, 4 procs, ~1.9 GB/worker): code/cap6/check_sy236.json. code/songyue_compare.py: (99!)^2 (26!)^2 10^196 5^150 521^50 J_T == Jref EXACTLY; 48 J_T/I0 = 1.000664921591 > 2001/2000 (4.0026596864 Polymath); 48 J_T/I_T = 4.0030988047 (= Kintali's claimed capped value). Fresh-context audit of the four scripts found no errors (sympy toy checks at k = 2-4).
  - Second program: capped_exact.py --jonly (new option: skip I corrections) with --ckpt (new: exact value of each finished piece in a JSONL; restart skips them). 126 pieces; the j = 3 pieces take 28-47 min each on 4 procs. Cap-free part agrees (4.0036348167). RESUME (alone on the machine):
      nohup python3 code/capped_exact.py code/cap6/P_sy236_u.json --procs 4 --jonly --ckpt code/cap6/pieces_sy236_jonly.jsonl --out code/cap6/res_sy236_jonly.json > runs/exact_sy236_jonly.log 2>&1 &
    then compare J_T in res_sy236_jonly.json with check_sy236.json (exact string equality of the rationals). If equal: the variational step of 236 is reproduced by two programs; the project bound may move to 236 CONDITIONALLY (analytic input: [SY26] Thm 4.18 / Stadlmann's estimates as amended by [Kin26], Claimed; caveat everywhere; Lean tuple boundedGaps_236_of_DHL_48 exists).
- Exploration: [SY26, Remark 4.23] on [Sta26, Lemma 5] read against arXiv v1 (notes/explorations.md): the step does use a Siegel-Walfisz hypothesis on alpha that Lemma 5 / Def. 9 (I) do not provide. Repair not checked. Paper Remark rem:sta-lemma5 and the status-table footnote.
- Paper v0.10: Prop sy-exact, Remark rem:sta-lemma5 (inserted after Prop kin-capped, before the hybrid floor).
- Wolfram connector and mathbox skills NOT available in this session.

## Session 9 (11:34 PM CT slot, 2026-11-12/13) -- additions
- NOTE: the sandbox clock (date) ran about 50 minutes behind real time in sessions 8-9; budget the merge by elapsed time, not by `date`.
- k = 45 Lemma 9.1 (from the saved weights, `--load`): ceiling re-certified for sigma = 4 at 6500 bits with block split 1/3, and sigma = 3.99 also certified (paper Prop 33 now says < 3.99). Optimum in the 846-dim space 3.98555 (Gram float; vector code/cap6/P_opt45_lemma91_D21r_u.json, not re-certified exactly). The registered prediction 3.977-3.981 FAILED (Remark 34): regain is 31% of the truncation loss at k = 45 vs 9% at k = 49.
- Schwartz-Zippel check: random integer vector code/cap6/P_rand45_lemma91_u.json (seed 20261113, entries in [-2^31, 2^31]); capped_check gives code/cap6/check_rand45_lemma91.json; weights reproduce both exactly (runs/gram45_rand_selftest.log), and the ball Gram forms contain them (--gramcheck). capped_exact on the same vector was stopped after 138 pieces (~4 h needed on 2 procs). Resume: `python3 code/capped_exact.py code/cap6/P_rand45_lemma91_u.json --procs 4 --out code/cap6/res_rand45_lemma91.json` and compare I_T, J_T with check_rand45_lemma91.json.
- capped_gram.py: new options --split p/q (PD block split), --gramcheck, --maxit.
- Rung 236 (Kintali): k = 48 cap-free degree 22 (1041 coeffs, cert_kin48_capfree_D22e.json): M = 3.9589046383, ratio x 253/250 = 4.0064115 > 4 (build 7 min, solve 33 min, ~7.5 GB: run it alone). On Kintali's support (P_kin48_D22r_u.json, 400-bit rounding): capped_check gives 48 J_T/I_T = 4.0060814208 > 4 (check_kin48_D22r.json, 22 min on 4 procs); caps cost 0.00033. Second program capped_exact.py was started and stopped (several hours: first correction piece 9 min on 4 procs). Resume: `python3 code/capped_exact.py code/cap6/P_kin48_D22r_u.json --procs 4 --out code/cap6/res_kin48_D22r.json` and compare I_T, J_T with check_kin48_D22r.json. Project bound NOT lowered (analytic input Claimed).
- Memory: mk_general at D22 needs ~7.5 GB; capped_gram main at 6500 bits ~10 GB during the PD test. Never run two of these together (four OOM kills in sessions 8-9).
## NEW 13 Nov, 11:30 PM CT (coordination session): Song-Yue's 236 paper obtained -- top priority for rung 236
- Read `notes/sources-236-song-yue.md` first. Its support is the same D182 support as Kintali's. The full 1295-row witness (degree 25) is in `code/cap6/songyue236_witness.json` and their reference integers are in `code/cap6/songyue236_appC.json`.
- Their criterion uses the CAP-FREE denominator: 48 J_T / I0 > 2001/2000, with reference ratio 1.00066492. So only the cap-free I0 and the capped numerator J are needed.
- The authors say fresh regeneration of the capped numerator is still PENDING. Recomputing J exactly and matching Jref is the next concrete step on 236 (see §6 of the note).
- Their Remark 4.23 claims a missing hypothesis in the proof of [Sta26, Lemma 5]. We have not checked it; add it to the status table as an unverified possible gap in the analytic input for 240.

## Session 8 (bonus run, 5:51 PM CT, 2026-11-12; the trigger called it Session 7) -- additions
- code/capped_gram.py: exact reverse-mode weights of capped_check.py -> Gram matrices G_I (exact), G_J (fixed point, explicit error bound); options --check (exact self-test vs a capped_check result), --save/--load (pickle of weights), --out (top eigenvector on T, written in u-format), --ceiling s1,s2 (rigorous: sigma G_I - k G_J positive definite by recursive Schur complements in arb), env GRAM_CHUNKS=n (n chunks per worker; bounds worker memory).
  Self-test passed exactly at k = 12 and k = 49 (D20). Memory: workers grow to ~5 GB at k = 45 (rational denominators accumulate); with other jobs running this OOM-killed two runs. Fix next: put each group's gradients over a common denominator / reduce before accumulating.
- k = 49 Stadlmann, optimised on T (D20, 707 coeffs): 4.0124198475 > 4; capped_check (check_opt49_D20r.json) and capped_exact (res_opt49_D20r.json) agree exactly. Vector code/cap6/P_opt49_D20r_u.json (400 significant bits per coefficient; the unrounded P_opt49_D20_u.json gives the same 12 digits but makes the evaluators 8x slower: always round). Paper v0.8 Props 31 (adjoint), 32 (4.0124).
- Rung 236: notes/sources-236.md (Kintali read and checked against the PDF; Song-Yue PDF blocked, 403). Kintali: k = 48, L = 521/500, tau = 491/500, g = 91/1250, all caps 1899/2500; `to_ucoords.py --params kintali` (and --support-scale --k 48 to transport a k = 50 eps = 1/25 certificate the way he does: code/cap6/P_kin48_M50D25_u.json from our cert_M50e25_D25e, not evaluated, degree 25 is heavy). Our k = 48 cap-free D20: 3.952004 x 253/250 = 3.9994 < 4 (cert_kin48_capfree_D20e.json). Lean: kintali_large_count, kintali_extra_le_three.
- Registered prediction (notes/session8-prediction.md): Lemma 9.1 caps at k = 45, D21 optimum about 3.977-3.981 < 4.
- DONE in session 8 (04:36 UTC): k = 45 Lemma 9.1 self-test exact; CEILING sigma = 4 certified PD (no P in the 846-dim space reaches 4); sigma = 3.985 NOT certified; the optimiser was still running at merge time (no optimum recorded). Paper Prop 33.
- To redo / get the optimum (run ALONE on the machine, ~100 min adjoint on 2 procs + gram + ceilings):
  GRAM_CHUNKS=4 python3 code/capped_gram.py code/cap6/P_ax45_D21_u_lemma91caps.json --procs 2 --check code/cap6/check_ax45_D21_lemma91caps.json --prec 5000 --sigma 4.3 --save /tmp/w45.pkl --ceiling 4/1,3985/1000 --out code/cap6/P_opt45_lemma91_D21_u.json > runs/gram45_lemma91_D21.log
  then round the vector (400 bits, as in session 8) and certify with capped_check.py.

## Session 7 (bonus run, 4:39 PM CT, 2026-11-12) -- additions
- Both evaluators now take per-m caps (JSON caps {"1":..,"2":..,...,"11+":..}); code/to_ucoords.py --params charton.
- Charton et al. (k = 45, Table 3 caps): our cap-free D21 vector truncated to T gives 4.0027351 > 4; capped_check.py and capped_exact.py agree exactly (code/cap6/check_ax45_D21.json, res_ax45_D21.json). Lemma 9.1 caps (31/50, 31/50, 17/25...): 3.9736870 < 4 (code/cap6/check_ax45_D21_lemma91caps.json). bounds.project NOT lowered to 212 (cap discrepancy in the draft; analytic input Claimed). Paper v0.7: Prop. 29 (k = 45), Remark 30 (ceiling <= 4.126); Thm 31 is now the hybrid floor.
- Lean: charton_caps_valid, charton_large_count, charton_extra_le_six.
- Next steps 1-2 below are updated: (1) optimise P on a capped support: build the correction Gram matrices (capped_check's contraction structure is fastest; capped_exact took 108 min for one vector at k = 45) and settle whether Lemma 9.1's caps can reach 4; (2) rung 236.

## Position (after session 6, 2026-11-12, 12:39 PM CT run started by hand in place of the 3:34 PM slot)
- Established in the literature: H1 <= 246 (Polymath8b 2014; Lean-formalised by Axiom given Bombieri-Vinogradov).
- Claimed in 2026 preprints: 240 (Stadlmann), 236 (Kintali; Song-Yue), 212 (Charton et al.), 186 (OpenAI, Lean conditional on 3 axioms), 182 (GPT-6 Astra prompted by R. Sharifi). No news search this session (arXiv:2608.31126 still v1, no erratum, checked 12 Nov).
- (superseded in Session 12: project bound now 236 conditional) Reproduced by this project: 240 CONDITIONAL (variational step of [Sta26] reproduced exactly; rests on his equidistribution estimates, NOT verified by us); 246 unconditional (given BV). bounds.project = 240 with project_note; bound-history entry for 240 carries the caveat. Keep the caveat everywhere 240 appears.
- Session 6 results (paper v0.6, Section 5):
  - Prop. 25 (Proved here): fibre of T over u' is [0, min(R, max(g, C_{m+1}-s))] (needs C_{m+1} <= C_m + g); I_T = I - int_V P^2, J_T = J - Corr1 - Corr2 (non-admissible base; U = g; U = C_{m+1}-s), each an inclusion-exclusion sum (m <= 9, j <= 3) of polygon integrals in (r_A, rho).
  - Thm 26 (Computed, exact, two independent programs): F = P 1_T, P = cap-free D20 optimiser: k J_T/I_T = 4.0120389035 > 4 (cap-free 4.0161761). code/capped_exact.py (mine, 46 min on 3 cores) and code/capped_check.py (helper, independent, 6 min on 4 cores) agree on I_T, J_T exactly. Files: code/cap6/P_capfree_D20_u.json, res_capfree_D20.json, check_capfree_D20.json.
  - Degree trend (capped vs cap-free): D8 3.789068/3.789069, D12 3.923849/3.923943, D16 3.985976/3.987180, D20 4.012039/4.016176.
  - Cor. 27: variational step reproduced; H1 <= 240 follows from [Sta26] Prop. 1 + his equidistribution theorem (unverified). Lean tuple narrow49 / boundedGaps_240_of_DHL_49 already existed.
  - Remark 28 (own): ceiling 4.14 (two-zone weight, certify_box, 337 pieces); cap-aware cut at 0.6 moves the float sup only 4.13785 -> 4.13753.
  - Prop. 24 (3.9597) is superseded (Cauchy-Schwarz artefact).
  - Lean: stadlmann_coord_le (coordinates <= 600/1000), stadlmann_extra_le_three.
- The twin prime conjecture itself is OPEN. Sieve methods of this kind stop at 6 even under GEH (parity).

## Paper numbering (v0.9: Prop 33 Lemma 9.1 ceiling < 3.99, Remark 34 failed prediction; hybrid floor Thm 35)
## Paper numbering (v0.8: Section 5 adds Prop 31 adjoint Gram, Prop 32 optimised 4.0124; Prop 33 Lemma 9.1 ceiling; hybrid floor is now Thm 34)
## Paper numbering (v0.6)
Thm 1 Lean; Thm 2, 4 certificates; Lemma 3 EGF; Cor 5 (270); Thm 6; Cor 7 (246); Props 8, 10; Lemma 13; Prop 14; Thm 15 floor k<=29; Remarks 16-18; Prop 19; Remarks 20, 21. Section 5: Prop 22 cap-free, Prop 23 cap bound, Prop 24 capped 3.9597 (superseded), Prop 25 exact reduction, Thm 26 capped 4.0120, Cor 27 (240 conditional), Remark 28 ceiling, Thm 29 hybrid floor, Remark 30. Section 6 Programme (label sec:prog).

## What exists
- code/capped_exact.py P_u.json [--procs N] [--out f] [--direct]: exact I_T, J_T (cap-free minus corrections). code/capped_check.py P_u.json [--procs N] [--out f]: independent exact evaluator (direct sum over large sets); tests code/capped_check_tests.py [--slow]; code/cap6/mc_test.py (Monte Carlo, k=12). Input format: code/to_ucoords.py (converts mk_general eps-certificates; caps given as "1","2","3+" only -- extend for per-m caps before Charton et al.).
- code/mk_general.py: `python3 code/mk_general.py k D --even [--eps p/q] [--cert out.json]`. code/verify_cert.py re-checks certificates.
- code/caps_exact.py (shape densities over shifted groups; used by capped_exact.py), code/stadlmann_caps_opt.py (session-5 penalty method, superseded).
- code/floor_hybrid.py, dual_eps_cert.py (certify_box), check_floor_cert.py, dual_lp.py, scan_eps.py / extrapolate_eps.py.
- Certificates: cert_M50e25_D25e/D27e (246), cert_stad49_capfree_D20e (+ cap6/P_capfree_D20_u.json: the 240 variational certificate), cert_ax45_capfree_D21e, cert_floor_*.

## Bound history
- log/bound-history.json: 578 -> 330 -> 288 -> 278 -> 272 -> 270 -> 246 -> 240 (session 6, conditional on [Sta26]'s equidistribution input; stated in the "how" field).

## Older next-step notes (Phase A; superseded by the list at the top)
- Resume commands for old jobs are in the session sections above.

## Rotation of areas to explore (one per session, about half the effort)
variational/spectral methods; convex duality and LP/SDP bounds; exponential sums and l-adic methods (Type III); automorphic methods and large moduli (Maynard, Lichtman); zero-density and large values (Guth-Maynard); function fields (Sawin-Shusterman); Siegel zeros; multiplicative functions and entropy (Tao, Matomaki-Radziwill); additive combinatorics; probabilistic models of primes.
Done so far: session 1 combinatorics/polyhedral; session 2 enlarged supports + generating functions; session 3 convex duality (Theorem 15); session 4 variational/spectral (convex program over dual-weight families, Collatz-Wielandt view, degree extrapolation); session 5 convex duality again, applied to the 2026 hybrid supports (Theorem 25) plus exact integration over cap regions. Session 6: exact integration / inclusion-exclusion over capped regions (verification focus). Next: exponential sums / Type III (which constraint on omega is binding, cf. the helper's omega <= 0.0032), or Siegel zeros for Track B.

## Workspace constraints
- Lean: curl -sSL -o lean.zip https://github.com/leanprover/lean4/releases/download/v4.35.0/lean-4.35.0-linux.zip, unzip in /root/tools, add bin/ to PATH. `lake build` in lean/ (about 25 s), then `lake env lean Audit.lean`.
- python3 is 3.11 at /usr/local/bin: install with `python3 -m pip install ...` (plain `pip` installed into python3.13 this session). Packages: mpmath sympy numpy scipy python-flint cvxpy.
- apt needs `apt-get update` first for texlive. pdftotext is available (used to read the Polymath8b PDF fetched through WebFetch).
- Mathlib cache host, releases.lean-lang.org and direct arxiv.org downloads are blocked (403). Core Lean only. WebFetch of arxiv.org/pdf/... saves the PDF; read it with pdftotext. Do not work around blocked hosts.
- Website math: the paper is typeset with KaTeX (build_site.py runs pandoc --katex). Text in status.json and log/*.json is shown through code/texify_text.py, which typesets plain notation (M_{k,eps}, H1, DHL[k,2], eps, <=, ...) at build time; you may also write TeX inside $...$ there. Never put a literal $ in that text for anything but math.
- pandoc 3.1.3 cannot parse \Bigl / \Bigr: use \left / \right in main.tex.
- Helper agents may be used for reading and for testing ideas; check their proofs line by line before anything enters the paper.

# Moved by Session 109 (15 Dec 2026): STATE.md cut to about 20 KB (weekly review of 14 Dec)

## POSITION (older)
- S106 (paper run): S104 follow-up 0a(ii) DONE: at theta = 0 the F8 repair + re-tune (tau2, mu moved only) gives at best
  C = 3.1935688 (tau2 = mu = 0.2012; float), only 8.7e-5 below the certified gap-free 3.1936554 -> negligible; not certified
  (notes/twin-upper-f8-repair-theta0-s106.md; code/explore/f8_repair_theta0_s106.py; runs/s106/). Records: status.json
  (S104-S106, session_count 106), log merge Sessions 87-89 (log/archive-2026-12-07.json; 43 entries now), site rebuilt.
  No paper bump (week's limit used; main-paper bump allowed again from Mon 14 Dec, after the review).
- S105 (research run): S104 follow-up 0a(i) DONE. The repaired 2021 point is interval-certified: C in [3.29957545, 3.29957831]
  < 3.3 (notes/twin-upper-2021-cert-s105.md; certifiers code/twinupper/*_s105.py generated by make_s105.py from the S103
  ones, mu := 1/5, 2021 level, Wu for t >= 1/4; certify_repair_s105.py; assemble_2021_s105.py; runs/s105/cert/; ~25 min
  on 4 cores). Audit notes/twin-upper-2021-cert-audit-s105.md: holds (no errors). Flag (c) updated (flags file, README).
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


## Next steps (superseded, before S107)
0a. S104 follow-ups for the review: (ii) DONE S106 (theta = 0 gain only 8.7e-5, float; gap-free point suffices); (i) DONE S105 (C in [3.29957545, 3.29957831]); was: an interval certificate of the repaired 2021 point (needs 2021 versions of the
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
8. Next paper run (14 Dec, 7:34 PM CT): records; next log merge Sessions 90-92 (8 Dec) when entries pass ~40 (S106 merged 87-89). Do not write
   the re-tune into a paper before the review and F8; a main-paper bump is allowed again from Mon 14 Dec.
9. Twin upper-bound line: 2023 pilot and Pascadi θ = 0 certificates COMPLETE (S96, S99); S101 re-tune as in item 0.


## Session 105 (11:34 AM CT research run of Sun 13 Dec, started on time 17:34 UTC; no wait, no other run active)
- 2021 repaired point interval-certified + fresh-context computation audit (holds). No parity item (paused), no
  exploration (week's slots used), no news search, no weekly review (Monday). Wolfram and mathbox NOT available. Lean,
  papers, site not touched.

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
