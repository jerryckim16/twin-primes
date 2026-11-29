# Rung 186: independent check of the cap forms (2.12) and (2.15) of [14]

> **Audit corrections (Session 64, 29 Nov; fresh-context audit notes/oai186-capforms-check-audit.md: 0 errors,
> 5 gaps, 4 overstatements, 6 slips, 4 style).** Read the note with these corrections; they override the text below.
> - G1: the clipping "to [0, cumulative upper bound]" in [14] p. 15 applies to the moment differences ΔM^a (valid since
>   0 <= ΔM^a <= M^{b_a}, using that M^{b_{a-1}} >= 0 coefficientwise), not to the layer terms; the clipping of each
>   layer/role term at 0 is a separate step, valid by the sum-of-squares argument.
> - G2: the brute force confirms the forms only for k <= 5; at k = 40 they rest on the proof (P3) and on agreement with
>   the authors' engine on reduced grids (N = 50, 56, 60).
> - G3: six misreadings that [14] itself flags (labelled subsets in (2.13), labelled partitions in (2.10), strict face
>   masks, an x_r shift, unordered pairs in (2.14), χ_s(r) for χ_s(r+a)) are not among the program's controls; the
>   auditor's own mutation run caught all six, but this is not in the committed program (to add in a later run).
> - G4: the continuous caps z(s) of (1.18) are excluded by [14] p. 2 ("round the fragment cap down"), not by the
>   checks; the filter l(a) > 0 is vacuous for the 7-value set, consistent with B being allowed to be a superset.
> - G5: that the check program was written from the PDF before the authors' code and earlier project programs were
>   opened is self-attested by the helper; no history records the order.
> - O1: "no discrepancy with the earlier reading" means: with the earlier reading as described in STATE.md and the
>   docstring of code/oai186_J.py (not re-run, code not compared this session).
> - O2: masks on the reduced grids were recomputed by (1.19) from the AUTHORS' shell data; at N = 98304 they were
>   checked against the printed (1.5).
> - O3/O4: a breakpoint set missing outer or face caps gives a different value on toys and reduced grids (not
>   evaluated at N = 98304); the content is P5's refinement invariance: every B containing the aligned outer and face
>   caps gives the true value.
> - Slips S1 (SHA) and S2 (radii) are fixed inline; S3-S6 (the authors' fixed-point path did run at small size; the
>   positivity comment in the program covers only I, J_0, J_+, J_t; minor wording) are recorded in the audit file.
>
> **Update (2026-11-29, Session 65): G3 fixed.** `code/oai186_capforms_check.py` now has six further controls
> (`CONTROLS_G3`), the misreadings [14] pp. 14-15 itself flags. Each mutated reading goes through the same four identity
> checks (I_H, J_0, J_+, J_t == brute force) on all 50 instances. Checks failed (of 200), instances caught (of 50):
> - `valuesubsets`, (2.13) summed over distinct value sub-multisets of σ, not labelled subsets: 127, 50.
> - `mergedlabels`, (2.10) with equal entries merged (each distinct multiset partition counted once): 149, 50.
> - `strictface`, face masks [face cap > b_a] instead of >= b_a: 90, 44.
> - `xshift`, x_{r+1} used for x_r (off by one index, in both (2.12) and (2.13)): 177, 50.
> - `unordered14`, unordered pairs (τ, υ) in (2.14): 127, 50.
> - `chi_r`, χ_s(r) instead of χ_s(r+a) in (2.13): 106, 49.
> All six are caught (each also on every seed). The ten original controls and checks are unchanged, with the same
> counts as before. New totals in `code/oai186_capforms_check.out`: **400 checks (370 + 5 seeds x 6), 0 failures,
> 163.8 s, peak RSS 15 MB.** These replace the "370 checks, 92 s" figures below.


Source [14]: OpenAI, "Numerical certificate for prime gaps at most 186", 30 Aug 2026,
`code/third_party/openai186/short_gaps_numerics.pdf` (SHA-256 79190b2ca18cb8aca0645a7bf97c1fb48e8984af4785cf18079d9b4f74c90031, the committed copy; copied unchanged
to the new directory /tmp/claude-0/capforms_src/ and read there with `pdftotext -layout`). Printed pp. 1-3 (Sec. 1.1),
p. 12 (Sec. 2.1), pp. 14-15 (Sec. 2.2), p. 17 (Sec. 2.3.1), p. 21 (Lemma 2.5). Nothing was downloaded from the web
except the python-flint 0.9.0 wheel from PyPI (SHA-256 2a0d8db1...b29b, installed in a venv in /tmp/claude-0/pfenv
only, used only for the comparison with the authors' code in Sec. 5).

Programs:
- `code/oai186_capforms_check.py` (/usr/bin/python3 -I, Python fractions, no third-party modules), output
  `code/oai186_capforms_check.out`: **370 checks, 0 failures, 92 s, peak RSS 15 MB.** It was written from the PDF
  only. I did not open the authors' script, `code/oai186_IH.py`, `code/oai186_J.py` or `code/oai186_check2.py`
  (apart from a grep of the docstring/comment header lines of oai186_IH.py and the STATE.md summary of the earlier reading) before it had run.
- `code/oai186_capforms_compare.py` (venv python with numpy 2.5.5 + python-flint 0.9.0), output
  `code/oai186_capforms_compare.out`: the authors' `CapEngine` against the forms of the first program at k = 40.
  Written after the first program had run. **89 checks, 0 failures, 654 s, peak RSS 98 MB.**

Labels: **Proved here** (argument below), **Computed** (script), **Literature** (cited by [14], not re-proved),
**unchecked**.

**Verdict.** (2.12) and (2.15) are not upper or lower bounds. They are exact identities for the normalised
integrals (1.9)-(1.10), given the exact cell masses A_j(c). The bounds come only from enclosing the inputs and from
directed arithmetic, outside the scope of this note. The identities hold as printed (Proved here, and confirmed exactly on
50 toy models by brute force). The one underspecified phrase ("all distinct positive cap values") has a reading that
is forced: any set of breakpoints that contains all outer caps and all face caps gives the same value. The authors'
code uses exactly that set (7 values), and so does the earlier project program. No discrepancy between text, the
authors' code and the project's earlier reading was found.

---------------------------------------------------------------------------------------------------------------
## 1. The forms as printed (p. 15) and the quantities they stand for (pp. 2-3)

Notation of [14]: t_j = (j+1/2)h, x_r = (r+20)h - 9/10, p_sigma(r) = sum_d c_{sigma,d} x_r^d,
d_c(j) = A_j(c)/h, A_j(c) = int_{C_j} rho_D(t/c) dt, g_j = g(t_j), Z = sum_{j<n} g_j^2, K_j(c) = g_j^2 d_c(j)/Z,
P_e[K] = sum_{j<n} K_j t_j^e X^j, M_{d,sigma}[K] = sum_{pi in Part(sigma)} (d)_{|pi|} P_0^{d-|pi|} prod_{B in pi}
P_{sum B}[K] (mod X^n), M^c_{d,eta} = M_{d,eta}[K(c)], Q_eta(r) = sum over ORDERED pairs (sigma,tau), sigma ⊔ tau = eta
of p_sigma(r) p_tau(r).

(2.12)  I_H = sum_{s=1}^{3} sum_{r<n} chi_s(r) sum_eta Q_eta(r) [X^r] M^{c_s}_{40,eta},
        where c_1 > c_2 > c_3 are the outer caps (68225, 49152, 46580)h and chi_s their radial rows in (1.5).

(2.13)  v_{s,tau}(r) = sum_{sigma, d, A ⊆ {1..|sigma|}, sigma\A = tau} c_{sigma,d} sum_{a=0}^{n-1-r}
        chi_s(r+a) x_{r+a}^d g_a d_{c_s}(a) t_a^{e(A)},   v^(l) = sum_{s<=l} v_s,  c_4 := 0.
(2.14)  S(v, M; A) = sum_{r<n} A(r) sum_{tau,ups} v_tau(r) v_ups(r) M_{tau ⊔ ups}(r).
(2.15)  b_1 < ... < b_t "all distinct positive cap values", M^{b_0} := 0, Delta M^a := M^{b_a}_{39} - M^{b_{a-1}}_{39},
        l(a) := #{s : c_s >= b_a}, chi_{0,a}, chi_{1,a}, chi_{f,a} "the three face masks in layer a";
        J_0 = (40h/Z) sum_{a: l(a)>0} S(v^(l(a)), Delta M^a; chi_{0,a}),  J_+ the same with chi_{1,a} - chi_{0,a},
        J_t with chi_{f,a} - chi_{1,a}.

The true quantities ((1.8)-(1.10), p. 2-3; all divided by (hZ)^40):
  I_H = ||F||^2 = int |F|^2 dnu^40, F the step function of Ftilde = 1_{H_O} prod g(t_i) sum c_{sigma,d}(s-9/10)^d P_sigma,
  J_0 = sum_i int_{H_0} |E_i F|^2 dnu^39, J_+ over H_1 \ H_0, J_t over H_f \ H_1, E_i F(Y) = int F(Y ⊕_i X) dnu(X).
Here nu = nu_zeta, nu_c = e^gamma c L(Pi_c). A cap domain {rows (j-range, z)} consists of the configurations whose
cell-index sum r lies in a row and whose fragments (in every coordinate of that domain) are all <= that row's cap z.

---------------------------------------------------------------------------------------------------------------
## 2. Proof that (2.12) and (2.15) equal (1.9)-(1.10) (Proved here)

Inputs. (L) Literature: the total-size pushforward of nu_c is rho_D(t/c) dt ([14] cites Arratia-Barbour-Tavare
(2.4)-(2.6)). Everything else follows from it.

P1 (restriction). For b <= c, P(Pi_c has no point in (b,c]) = exp(-int_b^c dv/v) = b/c, and Pi_c restricted to (0,b] is
Pi_b, independent of the rest. So nu_c restricted to {max X <= b} is e^gamma c (b/c) L(Pi_b) = nu_b. All grid caps are
<= c_1 = 68225h <= zeta, because floor(zeta/h) = 68225 (Computed, Part A). Hence nu(|X| in C_j, max X <= b) = A_j(b) for every
cap b used.

P2 (sufficiency). F(Y ⊕ X), the outer indicator, and every face indicator depend on a coordinate configuration only
through the pair (cell index of its total, its largest fragment). So every integral in (1.9)-(1.10) is an integral
against the pushforward of nu^k to these pairs. The only facts about that pushforward used below are product structure
and the values A_j(b). This is why the finite toy models in Sec. 4 are faithful.

P3 ((2.12)). The outer rows are disjoint in r, so 1_{H_O} = sum_s chi_s(r) 1{all 40 largest fragments <= c_s}. On a
40-cell (j_1..j_40) with r = sum j_i, F^2 is the constant prod g_{j_i}^2 (sum_sigma p_sigma(r) P_sigma(t))^2, because the
radial argument of the step function is sum_i t_{j_i} - 9/10 = x_r. By P1 and the product structure, the nu^40-mass of
the cell intersected with the cap event is prod A_{j_i}(c_s) = h^40 prod d_{c_s}(j_i). Then
(sum_sigma p_sigma P_sigma)^2 = sum_eta Q_eta P_eta, with ordered pairs, because P_sigma P_tau = P_{sigma ⊔ tau}. Dividing by
(hZ)^40 turns prod g^2 d into prod K_j(c_s). It remains to show sum_{j_1+..+j_40 = r} prod K_{j_i} P_eta(t) = [X^r] M_{40,eta}[K].
Expand prod_{e in eta} (sum_i t_i^e) as a sum over maps from the labels of eta to coordinates. Group the maps by their
fibres, which form a set partition pi of the labels. The injective placements of the |pi| blocks number (40)_{|pi|}.
A coordinate carrying block B contributes P_{sum B}, the other 40-|pi| coordinates contribute P_0. This is (2.10)
with the reading P_{sum_{v in B} v} (the pdftotext doubt in notes/sources-186-forms.md is resolved). ∎

P4 (erased marginal). Fix Y (39 coordinates, index sum r, largest fragment m(Y)). F(Y ⊕_i X) != 0 needs r + a < n
(a = cell of |X|), the outer row s of r + a, and all fragments of Y and of X <= c_s. Integrating X over cell a under the
cap gives A_a(c_s) = h d_{c_s}(a) (P1), times g_a and the polynomial at (t_Y, t_a). By
P_j(t, t_a) = P_j(t) + t_a^j, P_sigma(t, t_a) = sum_{A ⊆ labels} t_a^{e(A)} P_{sigma \ A}(t). So
E_i F(Y) = h prod_{Y} g · sum_tau P_tau(t_Y) sum_{s: c_s >= m(Y)} v_{s,tau}(r). Since c_1 > c_2 > c_3, the set
{s : c_s >= m(Y)} is the prefix {1..l} with m(Y) in (c_{l+1}, c_l]. The marginal is the signed prefix sum v^(l), which
must be formed before squaring. The erased coordinate carries g_a, not g_a^2/Z. ∎

P5 (layers, (2.15)). Let B be any finite set of positive values that contains every outer cap and every face cap, and
order it b_1 < ... < b_t. Split the Y-integral by the layer m(Y) in (b_{a-1}, b_a] (b_0 := 0), together with
m(Y) > b_t, where every face indicator vanishes because the face caps are <= b_t. Inside layer a:
(i) c_s >= m(Y) iff c_s >= b_a, since each c_s lies in B, so the prefix is l(a) = #{s : c_s >= b_a};
(ii) the face condition "m(Y) <= cap of the face row of r" holds iff that cap is >= b_a, which defines chi_{F,a};
(iii) the nu^39-mass of (cells) ∩ {m(Y) in (b_{a-1}, b_a]} is prod A(b_a) - prod A(b_{a-1}), because the events are
nested (P1 and the product structure), so the layer measure is Delta M^a >= 0 coefficientwise.
|E_i F|^2 is the square of P4. The factors are h^2 prod g^2 from the square and h^39 prod d from the measure, divided by
(hZ)^40. This leaves (h/Z) prod K, and the 40 equal values of i give the factor 40h/Z. Moments of the layer measure
again satisfy (2.10) (with 39). The masks chi_{1,a} - chi_{0,a} and chi_{f,a} - chi_{1,a} are indicators of
H_1 \ H_0 and H_f \ H_1 only because the domains are nested in every layer (Computed for the real masks, Part A). If
B misses a needed value, (i) or (ii) can fail inside a layer. If B has extra values, the layer splits into pieces with the
same l and masks, and S is linear in M, so the value does not change. ∎

P6 (positivity, used by the enclosures). For each r, sum_{tau,ups} v_tau v_ups [X^r] Delta M^a_{tau ⊔ ups} =
int (sum_tau v_tau P_tau)^2 d mu_{a,r} >= 0, where mu_{a,r} is a positive measure. So every layer term of (2.15) is >= 0.
Clipping a layer enclosure at 0, as in "intersect with the interval from zero to its cumulative upper bound", is valid.
Delta M^a >= 0 coefficientwise because D_c(t) = rho_D(t/c) increases in c (rho_D is nonincreasing; Lemma 2.2 note P1(c)).

Direction (Lemma 2.5, p. 21). J_{lambda,H} = J_0 + (a_h+b_h) J_+ + b_h J_t with a_h + b_h = 4955584887/5e9 > 0 >
b_h = -843183/1e9 (Computed). A lower bound for J_{lambda,H} therefore needs lower bounds for J_0, J_+ and an upper
bound for J_t, as stated. The two-sided enclosure of I_H gives I_H^+ for the quotient.

---------------------------------------------------------------------------------------------------------------
## 3. Part A: real data (Computed, exact)

floor(zeta/h) = 68225 (zeta/h = 68225.103). The outer rows partition 0..98263, with c_1 > c_2 > c_3. The base,
enlarged and full rows are contiguous. Nestedness chi_{0,a} <= chi_{1,a} <= chi_{f,a} holds for all 7 layers and all
98264 r, checked exhaustively.
Layer table, with B = {35265, 35419, 44781, 44976, 46580, 49152, 68225} (units h), the union of the outer and face caps:

| a | b_a   | l(a) | chi_0,a = 1 on   | chi_1,a = 1 on   | chi_f,a = 1 on |
|---|-------|------|------------------|------------------|----------------|
| 1 | 35265 | 3    | 0..89524         | 0..89914         | 0..98263       |
| 2 | 35419 | 3    | 0..87194         | 0..89914         | 0..98263       |
| 3 | 44781 | 3    | 0..87194         | 0..87249         | 0..98263       |
| 4 | 44976 | 3    | 0..84930         | 0..87249         | 0..98263       |
| 5 | 46580 | 3    | 0..84930         | 0..85161         | 0..98263       |
| 6 | 49152 | 2    | 0..84930         | 0..85161         | 0..98263       |
| 7 | 68225 | 1    | 0..84930         | 0..85161         | 0..98263       |

Every layer has l(a) >= 1, so the condition "a : l(a) > 0" excludes no layer.

---------------------------------------------------------------------------------------------------------------
## 4. Part B/C: exact toy-model identity tests and negative controls (Computed)

For each of 50 random instances (5 seeds x 10 specs) the program builds:
- k in {2,3,4,5} and n in 4..8;
- a finite positive measure on configurations (cell j, largest fragment m, weight). Its m values include every cap value
  exactly, cap + 1, a value below all caps and one above all caps;
- random g_j, random h and random coefficients on all 77 slots (11 signatures x degrees 0..6);
- three outer rows, sometimes with caps increasing in r and sometimes with tied caps;
- nested base/enlarged/full masks with their own caps.
It then evaluates the true integrals (1.9)-(1.10) by brute force over configuration tuples, with an explicit sum over the
erased position i. It also evaluates (2.12) and (2.13)-(2.15) from their printed definitions, with 40 -> k, 39 -> k-1
and x_r = (r+k/2)h - 9/10. **All 50 x 4 values agree exactly.** Adding four extra breakpoints to B never changes (2.15)
(50/50), which confirms the refinement invariance of P5.

Each of the ten negative controls (misreadings) must disagree with the brute force on at least one instance per seed.
Numbers are over the 50 instances (from the .out):
| control | misreading | caught on (of 50) |
|---|---|---|
| onecap | I_H with the single cap c_1 on every outer row | 49 |
| unordered | Q_eta over unordered pairs (off-diagonal products once) | 50 |
| nofalling | d^\|pi\| instead of the falling factorial (d)_\|pi\| | 50 |
| layers_outer_only | layers b_a over the outer caps only | 20 |
| layers_face_only | layers b_a over the face caps only | 41 |
| strict | l(a) = #{s : c_s > b_a} (strict) | 50 |
| pershell | sum of per-shell squares instead of the signed prefix sum v^(l) | 44 |
| g2 | erased coordinate weighted g_a^2/Z instead of g_a | 50 |
| cumulative | cumulative M^{b_a} instead of layer differences Delta M^a | 47 |
| noh | prefactor 40/Z instead of 40h/Z | 42 |
| valuesubsets (G3) | (2.13) over distinct value sub-multisets, not labelled subsets | 50 (127/200 checks) |
| mergedlabels (G3) | (2.10) equal entries merged, each multiset partition once | 50 (149/200 checks) |
| strictface (G3) | face masks with face cap > b_a instead of >= b_a | 44 (90/200 checks) |
| xshift (G3) | x_{r+1} used for x_r | 50 (177/200 checks) |
| unordered14 (G3) | unordered pairs (τ, υ) in (2.14) | 50 (127/200 checks) |
| chi_r (G3) | χ_s(r) instead of χ_s(r+a) in (2.13) | 49 (106/200 checks) |

All ten are caught, and so are the six G3 controls (added Session 65; for them the table also gives the number of
failed identity checks, of 4 per instance). "outer caps only" and "face caps only" are the two incomplete breakpoint sets. They are caught on
fewer instances, because a toy with few distinct caps sometimes makes the omitted values irrelevant.

---------------------------------------------------------------------------------------------------------------
## 5. Comparison with the authors' code (read after the first program ran; Computed for the numbers)

Reading of `prime_gap_186_certificate.py` (class CapEngine, lines 878-1247):
- Layer caps: `self.caps` = sorted distinct aligned ceilings h*floor(z/h) of the outer shells and of the base,
  enlarged and full shells, plus None (uncapped). `active_layers` = 1 + the index of the largest outer cap, so the None
  layer is never used. At N = 98304 this gives exactly B above (Computed).
- Face mask in layer a: `inner_allowed[role, layer]` = union of the face shells (grid rule (1.19) via `shell_mask`
  with count 39) whose ceiling is >= b_a. This is P5(ii). Nestedness is asserted, and the run aborts if it fails.
- v^(l(a)): the affine rows of the outer shells with ceiling >= b_a (`cap_leq(cap, shell.ceiling)`) are summed
  before squaring. This is P4/P5(i).
- Affine rows: `fiber_splits` groups labelled subsets A by (sigma \ A, e(A)) with multiplicity binomial(count, selected),
  the erased coordinate uses `root_values` g_a (not g^2/Z) times `survival(shell.ceiling)` = d_{c_s}(a), and the
  correlation sum_a chi_s(r+a) x_{r+a}^d f_a is taken as coefficient n-1+r of R(X) * reversed(f)(X). This is (2.13) with
  (2.24).
- Moments: `moment_terms` implements (2.10) with multiset block partitions and the multiplicity times the falling
  factorial. `_square_polynomials` uses unordered pairs with weight 2 off the diagonal, which equals ordered Q_eta.
- Layer differences: `_cap_positive_difference` = [max(0, low_a - up_{a-1}), min(up_a, up_a - low_{a-1})]. This is the
  printed "intersect with [0, cumulative upper bound]", valid by P6.
- Prefactor `normalization` = 40h/Z. Each layer region is clipped at 0 (`nonnegative`), valid by P6.
- Hybrid: b = (1 - m/lambda)(1-m)K, while the text has b_h = (1 - m0/lambda) kappa_def K_ex. The two are equal because
  kappa_def = 1/50000 = 1 - m0. This is a notational difference only. The numerator J_0 + (a+b)J_+ + bJ_t is evaluated in
  arb, which picks the correct endpoints automatically.
So the code computes (2.12) and (2.15) with B = union of outer and face caps, which is the reading proved in Sec. 2.

Numerical comparison (`code/oai186_capforms_compare.py`). The authors' `CapEngine` and `Forms` from the first program
are both run at k = 40 on the reduced grids N = 50, 56, 60 (n = 10, 16, 20):
- Masks: computed independently by (1.19) from the rational shell data. Caps: aligned independently. Both agree with the
  engine's.
- Substituted inputs, the same in both programs: the Dickman masses d_c(j) are replaced by dyadic test values (monotone
  in c, in (0,1], so that every layer has mass on a small grid), and g_j, Z are replaced by dyadic roundings. Before
  that, the engine's own g_j, Z and x_r are checked to contain the exact values of (1.7), p. 2 and p. 14.
- The exact rational I_H, J_0, J_+, J_t of the independent forms must lie in the engine's arb intervals, and the ten
  misreadings must not.
Results (from the .out). On all three grids, all 12 values (I_H, J_0, J_+, J_t) of the independent exact forms
lie inside the engine's intervals, whose relative radii are about 7e-15 to 5e-14 (0 for J_+ at N = 56). On N = 56 the base and enlarged masks
coincide, so J_+ = 0 exactly in both programs. Every one of the ten misreadings falls outside the engine's interval for
at least one form on every grid (3/3 each). The engine's caps and layer masks agree with the independently computed
ones on every grid.
At the production grid N = 98304 the engine's 7 layer caps, its 3 outer masks and its 21 layer face masks equal (1.5)
and the table of Sec. 3 (Computed; constructing the engine takes 0.6 s and evaluates no integral).

FLINT caveat: the PyPI python-flint 0.9.0 wheel FAILS the authors' own signed-FFT regression test
(`check_flint_signed_fft`, RuntimeError). This is consistent with [14] p. 17, which says a corrected FLINT build was
used. For the comparison the test is bypassed. A wrong signed product would show up as a containment failure, and none
occurred. The production run cannot be reproduced with this wheel.

---------------------------------------------------------------------------------------------------------------
## 6. Differences between the earlier project reading and the text / code

- STATE.md (Session 14, line ~659) and the docstring of `code/oai186_J.py`: layers over the 7 values, erased coordinate in
  outer shells with cap >= b_a, face masks cap >= b_a. **Same as the text (P5) and the authors' code.** No difference.
- notes/sources-186-forms.md Sec. 3 "UNCLEAR (i), (ii)". (i) Which caps enter B: the text says "all distinct positive
  cap values". By P5, any B containing all outer and face caps gives the same value, and one missing either set is wrong
  (controls). The code uses outer ∪ face. So the phrase is underspecified, but only one value of the forms is possible
  under any reading that makes them equal to (1.9)-(1.10). (ii) "Face mask in layer a": the face row's cap >= b_a,
  fixed by P5(ii) and the code. Both doubts are now resolved.
- notes/sources-186-forms.md Sec. 3 "[reading]" P_{sum_{v in B} v}: confirmed by P3, by the toy brute force and by
  `_cap_block_partitions`.
- `code/oai186_J.py` itself says it is "NOT a rigorous enclosure of the whole sum". Its agreement with Lemma 2.5 was
  at 1e-9 (unchanged; not re-run here).

---------------------------------------------------------------------------------------------------------------
## 7. What is NOT covered

- The production values of I_H, J_0, J_+, J_t and Lemma 2.5 at N = 98304. They were not recomputed here. Earlier:
  oai186_IH.py / oai186_J.py and oai186_check2.py, not directed end to end.
- The enclosures that turn the identities into bounds: Lemma 2.2 (checked separately, notes/oai186-lemma22-check.md),
  the fixed-point rules (2.22)-(2.23), the binary64 reductions (2.25)-(2.26) (Sec. 2.3; one program,
  notes/oai186-directed-check.md), and whether the authors' code applies them correctly at full size.
- The Literature input (L) (Dickman pushforward of nu_c). Not re-proved.
- The link from (1.9)-(1.10) to the quantities of [8] Thm 4.5 (I, J_{0,i} = ||1_{L_0} V_i||^2, J_{+,i}, E_{0,i}): the
  difference between H-domains and L-domains is carried by the loss L^+ (Sec. 2.4 of [14]) and is not part of this
  check. [8] itself was not opened in this session.
- The masks (1.5) from (1.18)-(1.19): taken from the printed table here (earlier recomputed in
  code/oai186_support_data.py).
- The authors' code was run only on reduced grids with substituted d, g, Z. Its Dickman, fixed-point and production
  paths were not exercised.
