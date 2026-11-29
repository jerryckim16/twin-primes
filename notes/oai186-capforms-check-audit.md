# Audit of notes/oai186-capforms-check.md and code/oai186_capforms_check.py / _compare.py

Fresh-context adversarial audit, 29 Nov 2026. Nothing committed. The note was not edited.

## Method

- **Source [14].** I copied `code/third_party/openai186/short_gaps_numerics.pdf` into the new empty directory
  `/tmp/claude-0/capforms_audit_src_4261/`. I also fetched it with curl from
  `raw.githubusercontent.com/openai/PrimeGaps186/61340d0b.../short_gaps_numerics.pdf`, the commit that the vendored
  README pins.
  - Both files have SHA-256 `79190b2ca18cb8aca0645a7bf97c1fb48e8984af4785cf18079d9b4f74c90031`. This equals the
    full value recorded in notes/oai186-lemma11-analytic.md. It does **not** match the abbreviation in the note
    under audit (see S1).
  - I read the file with `pdftotext -layout`: p. 1 (ν_c, restriction, E_i), pp. 1-3 (1.1)-(1.10), p. 4 (1.13),
    p. 5 (1.18)-(1.19), p. 8 (1.27)-(1.29), pp. 14-15 (2.10)-(2.15), p. 17 (2.24), Sec. 2.3.1 and the FLINT remark,
    p. 21 (Lemma 2.5).
- **Check program.** I ran `/usr/bin/python3 -I code/oai186_capforms_check.py` from an empty working directory.
  Exit 0, **370 checks, 0 failures, 90.6 s, peak RSS 15 MB**. `diff` against the committed `.out` differs only in
  per-instance timings and the total time. I re-summed the per-seed control counts from my output: 49, 50, 50, 20,
  41, 50, 44, 50, 47, 42. These equal the note's table.
- **Mutation tests** (my script, `/tmp/claude-0/capforms_audit_scripts/mut.py`, run on a scratch copy with
  `--seed 1 --quick`). I applied six further misreadings, none of them among the note's ten. All six are caught by
  the positive identity test, with 12-16 FAIL lines each:
  - (2.13) over distinct sub-multisets instead of labelled subsets;
  - (2.10) over multiset partitions without multiplicity;
  - a strict face mask (cap > b_a);
  - the radial argument shifted by h/2;
  - S in (2.14) over unordered (τ,υ) pairs;
  - χ_s(r) in place of χ_s(r+a) in (2.13).
- **Compare program.** I read `code/oai186_capforms_compare.py` and its `.out`, and the authors' `CapEngine`, lines
  763-866 and 878-1247. I did not re-run it.
  - With my own parser I checked that the authors' `COEFFICIENT_INTEGER_MATRIX` (which the compare program uses)
    equals the Table 1.1 transcription in notes/sources-186-forms.md: True.

Classification as in notes/oai186-lemma11-analytic-audit.md:
- **error**: a wrong mathematical claim or check that matters;
- **gap**: something needed but not argued or checked;
- **overstatement**: a claim stronger than the evidence;
- **slip**: a local inaccuracy that changes nothing;
- **style**: wording or presentation only.

## 1. "Proved here" statements of Sec. 2, line by line

- **P1, restriction: correct.**
  - Poisson independence on (0,b] and (b,c], with P(no point in (b,c]) = b/c, gives ν_c|{max ≤ b} = ν_b.
  - [14] p. 1 states this itself; the note re-proves it.
  - floor(ζ/h) = 68225 is correct: ζ/h = 68225.1032, exact in the script.
  - The fact actually needed is only 68225h ≤ ζ, i.e. floor(ζ/h) ≥ 68225. Equality is stronger than needed. It
    does have value as a consistency check: it shows that 68225 = ⌊ζ/h⌋, as (1.18)-(1.19) imply for the ζ-capped
    rows.
  - P1 uses only Poisson facts. Input (L) enters only to identify the cell mass with ∫ρ_D(t/b). The sentence
    "Everything else follows from it" is slightly loose (style).
- **P2, sufficiency: correct.** F(Y⊕X), the outer indicator and the face indicators depend on each coordinate only
  through (cell index of the total, largest fragment). So the toy pushforward measures are a faithful, and in fact
  more general, model.
- **P3, (2.12) and (2.10): correct.**
  - The sum of the 40 midpoints is (r+20)h, so the radial argument is x_r.
  - The cap mass is ∏A = h^40∏d. Dividing by (hZ)^40 gives ∏K.
  - P_σP_τ = P_{σ⊔τ} gives ordered Q_η.
  - Grouping maps labels→coordinates by their fibre partition gives (40)_{|π|} P_0^{40-|π|}∏P_{ΣB}. Block sums are
    ≥ 2, so they never collide with P_0.
  - The "[reading]" P_{Σ_{v∈B} v} is confirmed.
- **P4, erased marginal: correct.**
  - The outer cap applies to X as well as to Y. The rows are disjoint in r+a. P_σ(t,t_a) = Σ_A t_a^{e(A)}P_{σ\A}(t).
  - The prefix {s : c_s ≥ m(Y)} uses c_1 > c_2 > c_3 (ties are harmless).
  - The erased coordinate carries g_a·h·d_{c_s}(a), with no g² and no 1/Z.
- **P5, layers: correct.**
  - (i) and (ii) both hold because every outer and face cap lies in B. Since caps are compared with ≤, the layer
    (b_{a-1}, b_a] decides each comparison through b_a.
  - (iii): the nested events give ∏A(b_a) − ∏A(b_{a-1}).
  - Normalisation: h²·h^39/(h^40 Z^40) = (h/Z)∏_{39}K, times 40 from symmetry in i.
  - The masks are differences of indicators only under nestedness. Nestedness was checked exhaustively for 7 × 98264
    values of r.
  - Refinement invariance is correct.
  - Not stated: layer 1 uses ν^39(m(Y) = 0) = 0. This holds because Π_c has infinitely many points a.s., so ν_c has
    no atom at the empty configuration (style).
- **P6, positivity: correct.** It contains one misattribution (G1 below).
- **"Exact identities; inequalities only from enclosures/directed rounding": correct.** The integrals (1.9)-(1.10)
  are exactly finite sums once the A_j(c) are fixed. Nothing in (2.12)-(2.15) is an inequality.
- **Sign direction: correct.**
  - a_h + b_h = 4955584887/5·10^9 > 0 > b_h = −843183/10^9 (exact).
  - So J_λ^- = J_0^- + (a_h+b_h)J_+^- + b_h J_t^+, as [14] p. 21 states.
  - I checked the authors' `certify_fixed`: b = (1−m/λ)(1−m)K, and 1−m0 = 1/50000 = κ_def.
- **"Only consistent reading = the 7 caps": correct in substance, worded loosely (O3, G4).** P5 proves that every B
  containing the aligned outer and face caps gives the same value. B = outer ∪ face (7 values) is the minimal such
  set. The authors' code uses these 7 values plus an inactive `None` layer.

## 2. The programs

- **Check program.**
  - Part A tests what the note says. It uses the printed (1.5), not (1.19); the note's Sec. 7 says so.
  - Part B is a genuine brute force. It enumerates configuration tuples, evaluates F directly from power sums, and
    sums explicitly over the erased position i. It does not use (2.10), Q_η or v_{s,τ}.
  - The brute force shares with the forms only the semantic model of the cap domains. That model is P2 plus the
    reading "cap applies to every fragment of every coordinate of the domain", which is [14] p. 5 verbatim.
  - The program has no code in common with the authors' engine. Its structure (Fractions, a recursive set-partition
    generator, no fiber_splits/binomial grouping, no correlation via reversed polynomials) differs from CapEngine.
  - "Written before the authors' script was opened" is self-attested only. The files are untracked (G5).
- **Negative controls.** The ten controls are meaningful: each one implements the misreading it names, and each one
  is caught.
  - Two of them are weak: `noh` (a scale factor) and `g2`.
  - The list omits the subtle readings that [14] itself flags, which are labelled subsets and labelled partitions
    (G3). My mutations show that the identity test already catches those.
- **Compare program: sound.**
  - It feeds the same exact dyadic d, g and Z into the engine and into `Forms`. The test d values are monotone in
    the cap, which the engine's clipping of ΔM needs.
  - Before substituting, it checks that the engine's own g, Z and x_r contain the exact values.
  - It demands that the exact rational value lies inside arb balls of relative radius ≤ 4.5e-14. That is
    unlikely to happen by accident if the logic differed.
  - After the patches there is no stale state: `coordinate_weights` and `normalization` are re-derived, and nothing
    else in `__init__` depends on g or Z.
  - The misreadings fall outside on 3/3 grids.
  - Limitations: the grids are tiny (n = 10, 16, 20; N = 50 has only 6 distinct caps), and the shell data
    (`CAP_SHELL_DATA`) is the authors'. The mask "independence" is the same rule (1.19) applied to the same data
    (O2).
  - Bypassing the FLINT regression test is safe here only because containment held.

## 3. Issues

### Errors: none

### Gaps (5)

- **G1. P6 justifies the wrong clipping, and half of the justification is missing.**
  - In [14] p. 15, "Enclose each layer difference from both sides and intersect with the interval from zero to its
    cumulative upper bound" refers to the moment differences ΔM^a. The code does exactly this:
    `_cap_positive_difference` acts on moment intervals.
  - P6 attaches the sentence to the layer terms S(·) instead.
  - Clipping ΔM^a to [0, M^{b_a,+}] needs two facts: ΔM^a ≥ 0 (stated) and ΔM^a ≤ M^{b_a}. The second fact needs
    M^{b_{a-1}} ≥ 0 coefficientwise (all P_e[K] have nonnegative coefficients), and it is not stated.
  - Fix: in P6, separate (a) the clipping of ΔM^a, valid by 0 ≤ ΔM^a ≤ M^{b_a}, from (b) the clipping at 0 of each
    layer/role term (the code's `nonnegative`), valid by the sum-of-squares argument. Do the same in the Sec. 5
    bullet on `_cap_positive_difference`.
- **G2. The brute force never reaches the k = 40 combinatorics.**
  - In the toys k ≤ 5, so (k)_{|π|} = 0 for |π| > k. Blocks with |π| = 6 (and |π| = 5 except in the single k = 5
    instance per seed) never contribute.
  - At k = 40 the forms are compared only with the authors' engine, not with the brute force.
  - P3 covers this case by proof.
  - Fix: in the Verdict and in Sec. 4, say "confirmed by brute force for k ≤ 5; at k = 40 by proof and by agreement
    with the authors' engine on reduced grids".
- **G3. The control list omits the misreadings that [14] itself flags as delicate.**
  - [14] warns about labelled subsets in (2.13) ("repeated entries counted by their labelled subsets") and labelled
    partitions in (2.10) ("Equal entries in σ remain distinct labels").
  - Also missing: strict face masks, a shift of x_r, unordered pairs in (2.14), and χ_s(r) instead of χ_s(r+a).
  - My mutation run catches all six (12-16 failures each on seed 1, quick), so the test is stronger than reported.
    But the note and the program do not show this.
  - Fix: add these six as controls in `CONTROLS`, at least the first two, and list them in the Sec. 4 table.
- **G4. "Only consistent reading" leaves two readings undiscussed.**
  - (a) B taken as the continuous caps z(s) of (1.18) instead of the aligned h⌊z/h⌋. That set is not a superset of
    the aligned caps and gives a different value. [14] p. 2 ("Round the fragment cap down") excludes it, but the
    note should say so.
  - (b) The filter "a : l(a) > 0" is vacuous for the 7-value set. It matters only if B contains a value above c_1,
    for example ζ or the code's `None` layer. That is evidence that [14] allows B to be a superset, which fits P5's
    refinement invariance.
  - Fix: add both points to Sec. 6 (i).
- **G5. Independence and ordering are self-attested.** The note and the program say the program was written from
  the PDF only, before the authors' script and the earlier project programs were opened. All four new files are
  untracked, so no history records the order.
  - Fix: state plainly that the claim is self-attested. If possible, commit the check program and its `.out`
    before the compare program.

### Overstatements (4)

- **O1. Verdict: "No discrepancy between text, the authors' code and the project's earlier reading".**
  - The earlier reading was compared only through prose: STATE.md line 659 and the docstring of
    `code/oai186_J.py`.
  - oai186_J.py was not re-run, and its code was not compared, in this session.
  - Fix: write "...and the earlier reading as described in STATE.md and the docstring of oai186_J.py (not
    re-run)".
- **O2. Sec. 5: "Masks: computed independently by (1.19) from the rational shell data".**
  - On the reduced grids, the shell data is the authors' `CAP_SHELL_DATA`. The project's own recomputation,
    code/oai186_support_data.json, is not cross-checked by this program.
  - The rule is (1.19) in both programs.
  - At N = 98304 the engine's masks are checked against the printed (1.5), which is the meaningful check.
  - Fix: write "recomputed by (1.19) from the authors' shell data; at N = 98304 checked against the printed (1.5)".
- **O3. Sec. 6: "one missing either set is wrong (controls)".**
  - The controls show this on toys (20/50 and 41/50) and on the three reduced grids. It is not evaluated at
    N = 98304.
  - Fix: write "gives a different value on toys and on the reduced grids, so it is not a valid reading in general".
- **O4. Sec. 6 (i): "only one value of the forms is possible under any reading that makes them equal to
  (1.9)-(1.10)".** This is a tautology. The non-trivial content is P5's refinement invariance.
  - Fix: write "every B containing the aligned outer and face caps gives the true value; dropping any of them can
    change it".

None of these touches the scope statements. Sec. 7 correctly says the following:
- the 186 bound is not reproduced end to end;
- the production values and Lemma 2.5 at N = 98304 were not recomputed;
- (L), [8] Thm 4.5 and [8]'s analytic theorems are unverified;
- the link between the H-domains and the L-domains (L^+) is outside the check.

I found no claim in the note that contradicts these.

### Slips (6)

- **S1. Header: SHA-256 "79190b2c...0ab4".** The actual hash ends in `...74c90031`.
  - Fix: write the full value `79190b2ca18cb8aca0645a7bf97c1fb48e8984af4785cf18079d9b4f74c90031`.
- **S2. Sec. 5: "relative radii are 1e-14 to 5e-14".** The `.out` gives 6.5e-15 (N = 50, I) up to 4.5e-14, and 0
  for J_+ at N = 56.
  - Fix: write "7e-15 to 5e-14".
- **S3. Sec. 7: "Its Dickman, fixed-point and production paths were not exercised".** This is wrong in the
  conservative direction.
  - `CapEngine.moment` runs on reduced grids through `PositiveFixedPolynomial` at fixed_bits = 224, then
    `binary64_intervals` and `outward_sum`. So the fixed-point and binary64 reduction code was exercised, at small
    n.
  - Only the Dickman path (`survival` was replaced) and production size were not exercised.
  - Fix: write "its Dickman path and the production size were not exercised; its fixed-point/binary64 path ran
    only at n ≤ 20".
- **S4. Sec. 4: "Its m values include every cap value exactly, cap + 1, a value below all caps and one above".**
  - These form the candidate set. Each cell draws only nm ∈ {2,...,5} of them.
  - Fix: write "drawn from a set that includes...".
- **S5. Program comment "# positivity of layer measures and of each S term".** The code only checks I, J_0, J_+,
  J_t ≥ 0.
  - Fix: trim the comment, or add the per-layer checks ΔM^a ≥ 0 and S ≥ 0.
- **S6. Sec. 5: `_cap_positive_difference` = [max(0, low_a − up_{a-1}), min(up_a, up_a − low_{a-1})].** The code
  has min(up_a, max(0, up_a − low_{a-1})), with outward `nextafter`.
  - Fix: add the inner max(0, ·).

### Style (4)

- P1 is labelled "Proved here", but [14] p. 1 states it. Write "stated in [14] p. 1; proof recalled".
- P5: add one line saying ν^39(m(Y) = 0) = 0, which makes the first layer (0, b_1] with M^{b_0} = 0 exact.
- P1: say that 68225h ≤ ζ is what is needed. floor(ζ/h) = 68225 additionally matches (1.19).
- Running the compare program wrote `code/third_party/openai186/__pycache__/` into the vendored directory. The
  directory is gitignored, but the vendored README asks that the authors' script be treated as a reference.
  Running it with `sys.dont_write_bytecode = True` avoids this.

## 4. Verdict

The central claim holds, and I re-derived it line by line from the PDF:
- (2.12) and (2.13)-(2.15) are exact identities for the normalised integrals (1.9)-(1.10), given the cell masses
  A_j(c);
- B = outer ∪ face caps (7 values) is the minimal correct breakpoint set, and every superset gives the same value;
- the lower-bound direction for J_λ is correct.

The check program reproduces: 370/0. Six extra mutations are all caught. The comparison with the authors' engine
is sound within its small-grid scope.

Counts: **0 errors, 5 gaps** (G1 P6 clipping attribution; G2 k ≤ 5 brute force; G3 missing labelled-subset and
partition controls; G4 unaligned-cap reading and the l(a) > 0 filter; G5 self-attested ordering), **4
overstatements, 6 slips, 4 style**. None of them changes the conclusion.

Status of the 186 bound is unchanged: Claimed. It is not reproduced end to end. The production values of
I_H and J_λ, the enclosures, L^+ and [8]'s analytic theorems remain unverified here.
