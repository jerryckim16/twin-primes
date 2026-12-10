# Computation audit of the Session 95 change to certify_R_2023.py (fresh-context helper, 10 Dec 2026)

Scope: new regions Rtau1, R7, R8, R5 and the global upper v-limit VUP (u by default, rho' for R5).

Verdict: **holds** (no correctness repair).
- Polygons match `R_triple` arguments in `lichtman2023_Gn.py` JOBS exactly (Rtau1, R7, R8 triangles/rectangle; R5 triangle with v < rho').
- Float reference values `fl` equal the parts2023.jsonl entries.
- Every former use of u as the v-limit now goes through VUP (structure_at, structure_exact, certify coverage/ordering
  checks, event filtering); remaining uses of `U_` are legitimate (components; s-numerator c = alpha - t - u).
  `g_jet` reads breakpoints as affine jets, so the constant last breakpoint rho' is handled correctly.
- `VUP = A(rhop)` in the `__main__` block rebinds the module global before `integrate` runs.
- crude_bound stays valid (never triggered: tiny = 0).
- Experiments: 40 random (t,u) in R5, arb g_jet vs float inner v-integral: worst difference 1.8e-6, inside the arb radius
  (~1e-5); a coarse full R5 run (N = 400, budget 0.1) gave [0.680 +/- 3.91e-4], containing the float 0.6798242237.
- Minor (fixed in S95): stale docstrings saying eps < v < u. Note: the pointwise check shares the theta transcription of
  lichtman2023_Gn.py (audited in Session 94), so it is not independent of that transcription.
