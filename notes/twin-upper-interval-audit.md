# Audit: Session 94 interval enclosures (sieve_arb, G(c>µ), R0, R(µ))

Fresh-context adversarial computation audit, 9 Dec 2026. Scope: rigor of the enclosure methods and code, not the
transcription (that is in notes/twin-upper-2023-G-audit.md). Test scripts: `code/twinupper/audit_interval/`.
About 10 core-minutes of compute in total.

**Verdict: holds with repairs.** F, f, Ψ, Φ (node tables), the invariance lemma and G(ρ), G(τ₂), G(τ₃) hold up to
float-rounding slips. The R0 and R(µ) enclosures, as produced, are **not rigorous**. There are two real code errors (1, 2):
one is a coverage hole that was actually triggered in a test run; the other is an under-enclosure that occurs in most
table queries. Both effects look small: measured or estimated at ≤1e-7–1e-6 each, against margins of 1.67e-4 (G₀ vs the
notebook) and 2.2e-4 (G(µ) vs 5.90044). So the qualitative conclusions very probably survive. But "certified" must not
be claimed until all ten strips are re-run with the fixes, about 3 core-hours.

## Findings

1. **Error: v-coverage hole in certify_R_2023.py.** In `structure_at` (l.153), any v-interval of float length ≤ 1e-13
   at the centroid is dropped. If the *last* interval (event z, u) is the one dropped, Z ends at z, not at u. `certify`
   (l.237–301) only checks that Z[k+1] − Z[k] ≥ 0. It never checks Z[0] = ε or Z[−1] = u. So the program can certify
   and integrate v ∈ [ε, z] where the true range is [ε, u], over-counting where z > u and missing a piece where z < u.
   - `audit_topgap.py` builds 3039 small polygons centred on lines {z = u}; certify accepts all of them with Z[−1] ≠ u.
   - It **happened in a real run.** `audit_R_coverage.py Rmu 500 1e-2 16 15` (the same strip as runs/s94 s15, looser
     budget) hit one polygon with Z[−1] = ½ − t − 3u/2. On that polygon u − Z[−1] ranged over ±6.7e-4 at the vertices.
   - Why it happens: bisection centroids land *exactly* on simple rational event lines such as u = (1−2t)/5.
   - Effect: this polygon's error is ~1e-8 (first-order cancellation, since the gap is linear and vanishes at the
     centroid). The production strips were not instrumented, so the number of hits there is unknown.
   - Repair: in `certify`, raise Fail unless Z[0] == A(eps) and Z[−1] == U_; or never drop the first or last interval.
     Both fallbacks (`structure_exact`) are safe, because they skip only intervals of exactly zero length.
2. **Error: misaligned block hull in sieve_arb.py `range_hull` (l.155–218).** The blocks are built at
   b0 = N + 64k and keyed by b0//64. The lookup uses `j % 64 == 0` with the key j//64. Unless 64 divides N, the block
   returned covers cells j+(N mod 64) … j+(N mod 64)+63 instead of j … j+63. With N = 2000 (N mod 64 = 16), up to 16
   cells drop out of every hull that uses a block.
   - `audit_range_hull.py`: 4589 of 6000 random queries miss part of the true hull. The worst miss is 0.008 in f'.
   - Consumer: `PhiFun._table` (certify_R l.393–397), so Φ, Φ' = 1−f and Φ'' = −f' are all under-enclosed whenever an
     argument ball spans ≥ 64 cells. That is typical for the bounding-box Hessian jets.
   - Effect, measured by `audit_rerun_fixed.py R0 500 1e-2 16 15` (orig vs fixed): the radius grows from 2.809e-6 to
     2.856e-6 and the midpoint moves by 1.5e-8. Small, but every R strip is affected.
   - Repair: test `(j − N) % B == 0` (as in the audit script), or build the blocks at multiples of 64.
   - G(c > µ) is not affected: it uses `eval` / `dF_ball` / `Psi_ball`, which hull cells directly.
3. **Overstatement: pilot notes §10.** The note says the earlier strips "remain valid (every check they passed is also
   required by the later version)". The *relative* argument is right: the gate-off rule and the exact fallbacks only
   relax or repair, and the gate-off equality case is a null set because no line coincides with its threshold on a set
   of positive (t,u) measure. But findings 1 and 2 are in every version since 16590d4, so neither the old strips nor
   the new ones are certified as they stand. "Certified" / "the printed G(µ) ≤ 5.90044 is **false** (certified)" should
   read "interval computation, pending re-run with fixes 1–2".
4. **Slip: float rounding into a radius.**
   - certify_Gbig_2023.py l.118: `arb(0, float(abs(tb_).upper()))` rounds to nearest, so it can under-round by
     1 ulp (~1e-27 absolute here). Use `abs(tb_).upper()` directly, or add a relative margin.
   - The other float() conversions carry adequate factors: certify_R l.374 (×1.0000001), l.543 (×1.000001),
     l.562 (×(1+2⁻¹⁰)), assemble l.21 (×1.000001; this also absorbs the discarded `+/-` of the printed midpoint).
5. **Slip: node guard in sieve_arb.py `Psi_ball` (l.193–195) and certify_R `_table` (l.388–390).**
   `while arb(j)/N > x` stops when the comparison is undecided. So j/N can exceed the left end by less than one ball
   radius (≲1e-38), giving d < 0 with ξ in cell j−1, which the hull leaves out. The effect is O(1e-76). Repair: step j
   down while `not (arb(j)/N <= lo)`, or always take j−1.
6. **Slip: silent clipping in sieve_arb.py `_cells` / `eval` (l.171–179, 220).** Arguments outside [1, SMAX] are
   clipped silently instead of raising. The current callers stay inside (G arguments ≤ ~4), but a future caller would
   get a wrong enclosure without warning.
7. **Style: stale docstrings.**
   - sieve_arb.py says it is "NOT USED by any certificate yet".
   - certify_R docstring step 2 says the structure is "read off exactly (Fractions)"; it is now a float proposal, with
     the exact form only as a fallback.

## Checked and found sound

- **sieve_arb.py.** The DDE derivative and second-derivative formulas and their index bookkeeping (dF/df on
  [1,2), [2,3), [3,4); the march schedule never reads an unfilled cell). The trapezoid remainder signs: −h³/12·g'' for
  F, f, Ψ and +h³/12·f'' for Φ. The Peano-kernel form only needs g' absolutely continuous on each closed cell, and all
  kinks are at integers, which are cell boundaries. The cell-range enclosures numerator-range/denominator-range and
  the mean-value intersections are valid.
- **Invariance lemma.** The first-exit proof is correct, and so is its use: δ is taken on [22, 23] with S = 23. The
  tail Φ'' bound 2δ/s is correct.
- **certify_Gbig_2023.py.** The u-substitution; the midpoint remainder +L³/24·g''; g'' = P''Q + 2P'Q' + PQ'' with the
  correct Q''; the kinks (the min-piece order is constant between all pairwise crossings); Ψ closed form on (0,3];
  the F' hull across s = 3 (F' is continuous there).
- **certify_R_2023.py.**
  - The exact v-formula (Φ(s_a) − Φ(s_b))/c and its sign.
  - The "lin" rule: s is monotone in v, β ≤ ½ < 3, and f = 0 for s ≤ 2 including s ≤ 0, as in Program 1.
  - The structure checks: active line ≤ its component, ≥ its gate threshold, ≥ 0; every other component has a line
    ≤ active, or a line ≤ its threshold.
  - The float fast path in `check_nonneg`: the rounding error is ≤ ~1e-15·Σ|c| because |t|, |u| < 1, against a
    1e-12 margin.
  - Exact polygon moments and centroid. `cut` and the strips cover the domain exactly; the assembled strip fractions
    are contiguous.
  - The centroid-Taylor remainder: ½[H_tt]M_tt + ½[H_uu]M_uu + max|H_tu|·√(M_tt M_uu) (Cauchy–Schwarz, factor 2·½).
    This is valid for convex P and C^{1,1} g, since Φ'' jumps only on the line s = 2. The bounding-box Hessian is a
    valid superset, and when c ∋ 0 on the box the result is infinite, which forces a bisection.
  - `crude_bound` (never used: tiny = 0).
  - Transcription against `theta3` / `theta_segments` / JOBS "R0", "R(µ)": the components, gates (< vs ≥) and
    regions match.
- **Cross-checks.** At 34 + 23 + 161 sampled certified centroids, g from the arb formula contains Program 1's float
  `inner_v` (using the accurate Chebyshev f; the Hermite `f_fast` is accurate to 7e-14). The strip totals at N = 500
  reproduce the production strips.

## Not checked

- The production runs were not re-run, so the number of finding-1 hits in them is unknown.
- python-flint's own correctness (`lower()`/`upper()` rounding direction was taken as documented).
- `sieve_mp_check.py` and `sieve_arb_vs_indep.py` were not re-read.
- G₁, G₅–G₈, H₂^Wu (still float only).
- The paper-side transcription (already audited).
