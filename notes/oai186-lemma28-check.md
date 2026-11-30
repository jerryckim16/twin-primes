# Rung 186: independent check of Lemma 2.8 of [14] (mass of the minorant)


**Corrections after the Session 67 audit (see Audit section):** only N5 (drop the alpha5 >= alpha4 constraint) and N6
(product bound) of the 10 negative controls exercise real code paths; the auditor additionally probed `separated()`
(15 overlapping pairs caught) and the Ehrhart routine (wrong dilations caught), so the machinery is sound. "No floating
point in any decision" is wrong as written: one float rank check in §B, confirmed exactly by the 4-subset enumeration.
§3: the minimum of the product is attained only at the five vertices (xi,xi,xi,xi,1-4xi), which lie outside P1 and P2
(some vertices of P1/P2 do lie on the simplex boundary); conclusion unchanged. The swap control's simplex 01456 is
degenerate (volume 0). Classification unchanged.

Source [14]: OpenAI, "Numerical certificate for prime gaps at most 186",
`code/third_party/openai186/short_gaps_numerics.pdf`, §2.6, **Lemma 2.8, printed pp. 22-23**, (2.36). I read it
with `pdftotext -layout` and rendered p. 22 at 110 dpi to confirm the polytopes, vertex tables and volumes.
Definitions come from the main paper [8] (`short_gaps.pdf`, fetched from the URL in the task, sha256
`456f05e0...0b930`): (2.19)-(2.20) on printed p. 11; (2.21)-(2.23) and Prop. 2.21 on p. 12 (p. 12 rendered too).
Status of [14] and [8]: **Claimed**.

Script: `code/oai186_lemma28_check.py` (run `/usr/bin/python3 -I code/oai186_lemma28_check.py`), output
`code/oai186_lemma28_check.out`. It uses exact `Fraction` arithmetic and exact integer lattice-point counts
(numpy int64, all values far below 2^63). It uses no floating point in any decision. **119 checks, 0 failures,
10/10 negative controls fail as expected, 3.3 s, peak RSS 32 MB.**

Independence: I wrote the script from the two PDFs only. I opened the authors' script
`code/third_party/openai186/prime_gap_186_certificate.py` only after my program and its output were final, and
only to grep it. It contains no Lemma 2.8 computation (no 146365385252734375, 125/864 or 3125/576; the only hit
is a* = 40481/100000, used in σ_m). So there is nothing of theirs to compare with. The Lean file named in their
Appendix A is not in the repository.

**Classification: verified as stated (Computed + Proved here) for the finite, rational part. The analytic step
(the limit exists and equals the PNT integral) is standard but is taken from [14]/[8] (Claimed/Literature).**

## 1. Statement (p. 22, verbatim content)

For the exceptional sums b1, b2 of [8, (2.20)-(2.22)], the limiting deficit exists and

    0 <= κ_true <= 146365385252734375 / 15379362287924882625792 < 1/50000.        (2.36)

Proof outline in [14]:
- t = 481/100000 and ξ = 9519/50000. Both sums count five primes >= x^ξ (by [8, Prop. 2.21]).
- By PNT and partial summation the limiting density is 1/(α1···α5) on Σα_i = 1, in four free exponent
  coordinates. Repeated-prime tuples contribute O(x^{1−ξ}(log x)^C).
- Set z_i = (α_i − 1/5)/t and eliminate the last variable. This gives
  - P1 = {z_i >= −2, z1>=z2>=z3>=z4, z5>=z4, z1+z2<=1, z2+z3+z4>=−1, Σ_1^5 z_i = 0};
  - P2 = {z_i >= −2, z2,z4>=z3, z6>=z5, z2+z4<=1, z2+z3+z5>=−1, Σ_2^6 z_i = 0}.
- The remaining upper bounds are redundant.
- The paper gives 7 vertices for each polytope and triangulates each into 3 simplices by coning from vertex 0.
  This gives vol(P1) = 125/864 and vol(P2) = 3125/576.
- For α_i >= ξ with Σα_i = 1, the product satisfies Πα_i >= ξ^4(1 − 4ξ).
- So κ_true <= t^4 (vol P1 + vol P2) / (ξ^4(1 − 4ξ)).

[8], (2.19): a* = 0.40481, b* = 0.59519, c* = 0.33856, ξ* = 0.19038, u* = 0.23848 (exact decimals).
- (2.20): b1 sums over n = p1p2p3p4m5 with ξ* <= α4 < α3 < α2 < α1 < a*, α1+α2 < a*, α2+α3+α4 > b*, and weight
  ψ(m5, p4), i.e. every prime factor of m5 is >= p4.
- (2.21): b2 sums over n = p2···p6 with ξ* <= α_i <= u*, α2, α4 > α3, α2+α4 < a*, α2+α3+α5 > b*, α6 >= α5.
- Prop. 2.21: m5 is prime, and Σ_{x<=n<2x} b = (κ_true + o(1)) x/log x with κ_true = κ1 + κ2.

## 2. What was checked, and how (script sections)

- **A. Constants and substitution.** Checked exactly: b* = 1−a*, ξ* = 1−2a*, u* = 1−4ξ*, ξ = ξ*, and
  t = (1/5 − ξ)/2. The last means α >= ξ is the same as z >= −2.
  - I mapped every defining inequality of (2.20) and (2.21) exactly to z coordinates. The map is
    Σc_iα_i >= r ⟺ Σc_iz_i >= (r − Σc_i/5)/t.
  - The result is exactly the printed constraint lists, with three bookkeeping differences:
    - In P1, the printed z_i >= −2 for i = 1, 2, 3, 5 does not come from (2.20). It is implied by the ordering
      and by z5 >= z4 >= −2.
    - α1 < a* becomes z1 <= 20481/481 ≈ 42.6, which is dropped.
    - In P2, α_i <= u* becomes z_i <= 8, which is dropped.
- **B. Vertices.** I enumerated vertices independently: solve every 4-subset of constraints exactly and keep the
  feasible solutions. I did this for three systems:
  - (i) the system derived from (2.20)/(2.21) with the upper bounds;
  - (ii) the same system without them;
  - (iii) P1/P2 as printed.

  All three give the same 7 vertices per polytope. These equal the printed tables, and each printed vertex is
  feasible with tight constraints of rank 4. Max z_i over the polytope (including the eliminated coordinate) is
  4/3 for P1 and 3 for P2. Both are strictly below 20481/481 and 8, so the upper bounds are redundant (Proved
  here). Boundedness holds without them: z_i >= −2 for all five coordinates and Σz_i = 0 give z_i <= 8.
- **C. Volume, two independent exact methods.**
  - (i) Recursive pulling triangulation with my own face lattice, using every vertex as the top-level apex and
    two recursion rules (14 triangulations per polytope). All give 125/864 and 3125/576.
  - (ii) Ehrhart: the vertex denominators have lcm D = 12, so 12P is a lattice polytope. I counted the lattice
    points of 12kP exactly for k = 0..5 (P2 at k = 5: 73,453,751 points). A degree-4 interpolation through
    k = 0..4 predicts the k = 5 count exactly. Its leading coefficient divided by 12^4 is 125/864 and 3125/576.
- **D. Printed triangulations.**
  - Each of the six simplices has |det|/4! equal to the printed volume.
  - Each contains v0, and its other four vertices lie on a facet of P that misses v0.
  - Within each polytope, each pair of simplices is separated by a facet hyperplane, so their interiors are
    disjoint.
  - The volumes sum to the independent volume. So the printed triangulation is correct.
- **E. Product bound and (2.36).**
  - The vertices of {α_i >= ξ, Σ = 1} are the permutations of (ξ,ξ,ξ,ξ,1−4ξ), and 1−4ξ >= ξ. log Π is concave,
    so the minimum of Π on that simplex is at a vertex, and it equals ξ^4(1−4ξ) (Proved here). This is a
    cleaner argument than the paper's mass-moving argument; I also spot-checked the paper's exchange step.
  - Every vertex of P1 and P2 has all α_i >= ξ and Π >= ξ^4(1−4ξ).
  - t^4(125/864 + 3125/576)/(ξ^4(1−4ξ)) equals 146365385252734375/15379362287924882625792 **exactly**, in lowest
    terms. That is ≈ 9.5170e−6 < 2e−5 = 1/50000 (ratio 0.4759).
- **F. Extra (Computed): enclosure of the true constants.** κ_j = t^4 ∫_{P_j} dz/Πα (Jacobian t^4).
  - Method: longest-edge bisection of my triangulation, 11 levels, 6144 simplices each.
  - Per simplex, the lower bound on Π is the minimum over its vertices (log-concavity), and the upper bound is
    Π_i max_v α_i.
  - Results:
    - κ1 ∈ [2.3878e−7, 2.4210e−7] (lemma's part 2.4719e−7);
    - κ2 ∈ [8.7716e−6, 9.0978e−6] (lemma's part 9.2698e−6);
    - κ1+κ2 ∈ [9.010e−6, 9.340e−6].
  - So (2.36) is tight to within about 2-6%. Using the vertex minimum of Π on each polytope instead of ξ^4(1−4ξ)
    gives 9.3956e−6, a slightly better rational bound that the lemma does not claim.
- **N. Negative controls (all fail as required).** Each of these breaks the check:
  - t = 482/100000;
  - the product bound ξ^5;
  - a perturbed vertex v3 of P1;
  - simplex volume 126/5184;
  - dropping α5 >= α4. vol(P1) then becomes 625/3456, so the ψ(m5, p4) constraint matters.
  - Π >= (1/5)^5 on P1. This false claim is detected at a vertex.
  - a* = 0.4049. The bound z1+z2 <= 1 is then lost.
  - Bound < 1/200000. This fails.
  - Swapping simplex 01356 for 01456. The sum is then wrong.
  - A coarse (level-2) enclosure being disjoint from the fine one. This fails, as it should.

## 3. Differences between my formulation and theirs

- They triangulate by coning facets from v0. I use recursive pulling from every apex and also Ehrhart counting.
  The volumes agree, and their triangulation is also checked directly.
- They justify the product bound by moving mass between entries. I use log-concavity and vertex evaluation. Both
  are valid. Mine also shows the bound is attained only on the boundary of the α-simplex. That boundary is not in
  P1 or P2: their vertex minima are 3.195e−4 and 3.173e−4, against 3.133e−4.
- I closed strict inequalities. Boundaries have 4-dimensional measure zero. This matches the paper's "strict
  faces have measure zero".
- Reading: b1's weight ψ(m5,p4) with m5 prime (Prop. 2.21) gives α5 >= α4. Equality (p5 = p4) is a repeated prime
  and has measure zero. The paper's P1 uses z5 >= z4, which agrees.

## 4. What remains unchecked

- **The analytic step**, not checked numerically. It says that Σ_{x<=n<2x} b_j(n) = (κ_j + o(1)) x/log x with
  κ_j = ∫ dα1···dα4/(α1···α5) over the closed region on Σα = 1. This needs:
  - PNT with partial summation;
  - Σα_i = 1 + O(1/log x);
  - repeated primes being negligible;
  - multiplicity (b counts ordered configurations, with no symmetry factor; I take the density per configuration
    as written).

  This is standard (Literature), and the k = 2 analogue Σ_{p1} π(x/p1) gives the same normalization. I did not
  write out a proof here.
- Whether b1, b2 as transcribed in [8] match Stadlmann [19, Prop. 2] (and the p2 ↔ p4 swap with [19, Lem. 22]).
  Not checked; I used [8]'s (2.20)-(2.21) as written.
- Prop. 2.21's structural claims (m5 prime, five prime factors) are used as stated. I re-derived the 6ξ* > 1 and
  2a* < 1 arithmetic in my head only; it is not in the script.
- How the main paper uses (2.36) downstream. The hybrid form uses κ_def = 1/50000 >= κ_true, and (2.36) gives
  that independently of Stadlmann's numerical bound.

## 5. Findings

- Every rational in Lemma 2.8 is reproduced exactly: t, ξ, both constraint systems, the 14 vertices, the 6 simplex
  volumes, vol(P1) = 125/864, vol(P2) = 3125/576, the product bound and the final fraction. The inequality
  "< 1/50000" holds with a factor of about 2.1 to spare.
- Nothing looks wrong. Minor presentation points:
  - The P1 list includes implied constraints (z_i >= −2 for i ≠ 4). These are harmless.
  - "The remaining upper bounds" covers α1 < a* (b1) and α_i <= u* (b2). Both are confirmed redundant.
- This lemma is a bound on a constant of the minorant. It says nothing about the twin prime conjecture, which
  remains open, and it is not a record claim.

## Audit (fresh-context, Session 67)

**Verdict: classification survives. No ERROR. The finite rational content of Lemma 2.8 is confirmed exactly by an
independent method. There is 1 GAP (weak negative controls, closed during this audit), 1 OVERSTATEMENT and
2 SLIPs.**

What I did:
- Re-ran the script with `/usr/bin/python3 -I`: rc 0, 119/0, 10/10, 3.3 s. Its output is byte-identical to the
  committed `.out`.
- Re-read [14] pp. 22-23 with `pdftotext -layout`.
- Downloaded [8] into a new directory. Its sha256 `456f05e0...0b930` matches the card. I read (2.19)-(2.23) and
  Prop. 2.21 (pp. 11-12).
- Checked against the source: all constants, the polytopes P1 and P2, the 14 vertices in their printed order, the
  6 simplex codes and volumes (including 125/5184), and the final fraction.
- Checked the mapping α = 1/5 + t z by hand:
  - ξ = 1/5 − 2t;
  - a* gives z1 + z2 <= 1;
  - b* gives z2 + z3 + z4 >= −1;
  - u* gives z <= 8;
  - α1 < a* gives z1 <= 20481/481.
- Checked the normalization by hand. Σ_{p1..p4} π(2x/Πp) − π(x/Πp) ~ (x/log x)∫dα1..dα4/(α1···α5). The Jacobian
  is t^4.
- Independent recomputation: my own script in /tmp/claude-0/aud67/, not committed.
  - It transcribes (2.20)/(2.21) of [8] afresh.
  - It computes volumes by a third exact method: recursive slicing, where each slice volume is a piecewise
    polynomial in the cut coordinate. Breakpoints come from the slice's own vertices, and each piece is integrated
    exactly by Lagrange interpolation at interior points.
  - Results: vol(P1) = 125/864, vol(P2) = 3125/576, 7 + 7 vertices.
  - t^4(vol P1 + vol P2)/(ξ^4(1−4ξ)) = 146365385252734375/15379362287924882625792 exactly. That is ≈ 9.5170e−6,
    which is < 1/50000.
  - Dropping α5 >= α4 gives 625/3456, matching control N5.
- The log-concavity argument is correct. log Πα_i is concave on {α_i >= ξ, Σ = 1}. The vertices of that set are
  the permutations of (ξ,ξ,ξ,ξ,1−4ξ), and 1 − 4ξ = 0.23848 >= ξ. α5 >= α4 >= ξ (b1) and α6 >= α5 >= ξ (b2)
  put P1 and P2 inside that set. The paper's exchange argument is also valid, in the direction it uses.
- Two volume methods. The algorithms are genuinely independent: pulling triangulation versus Ehrhart lattice
  counting. Both read the same derived constraint list (`cons`), and Ehrhart takes D from the enumerated vertices.
  A mapping error would therefore reach both. §A/§B partly guard against this by comparing the derived list with
  the printed P1/P2, and my separate transcription guards against it fully.

Findings:
- **GAP (closed here): the negative controls barely test the checking machinery.**
  - 4 of 10 are one-line arithmetic: t = 482/10^5, ξ^5, < 1/200000, and a* = 0.4049.
  - The perturbed vertex is only a list comparison.
  - "Coarse vs fine enclosure disjoint" is a consistency check, not an injected fault.
  - The swap control uses simplex 01456, which is **degenerate (volume 0)**. So it shows only that a zero-volume
    set does not fill the gap.
  - No control injects a fault into `separated()`, `ehrhart_count`, or the feasibility filter of `vertices()`.
  - I probed these by executing the script's own functions:
    - Among the 12 non-degenerate 5-subsets of P1's vertices, 15 pairs genuinely overlap (one simplex's centroid is
      strictly inside the other). `separated()` returns False on all 15, so it is not vacuous.
    - Ehrhart with a wrong dilation (D = 6 or 4) fails the k = 5 prediction and gives wrong volumes.
  - So the machinery is sound, but the card's "10/10 negative controls" overstates how much they prove. Only N5
    (drop ψ) and N6 (Π >= 5^−5) exercise real code paths.
- **OVERSTATEMENT: "It uses no floating point in any decision" (header) is false as written.** §B decides "rank 4"
  for each printed vertex with `np.linalg.matrix_rank` on floats. This is harmless: the vertices are also confirmed
  exactly by the 4-subset enumeration, and the matrices have small rational entries. Still, the sentence should
  say "except one float rank check that is confirmed exactly elsewhere".
- **SLIP (§3): "That boundary is not in P1 or P2" is wrong.** P1 vertex v4 = (1/2,1/2,1/2,−2) and P2 vertices
  w0, w2, w3, w5, w6 have some z = −2, so α = ξ. They lie on the boundary of the α-simplex. What is outside P1 and P2
  is the five minimizing *vertices* (ξ,ξ,ξ,ξ,1−4ξ). By strict concavity of log along non-constant directions, the
  minimum is attained only there, not "on the boundary". The conclusion (vertex minima 3.195e−4 and 3.173e−4 >
  3.133e−4) is unaffected.
- **SLIP (§2 N): the card describes "Swapping simplex 01356 for 01456" without saying that 01456 is degenerate.**
  See the GAP above.
- No ERROR was found. The following are all correct:
  - the statement, page numbers, and (2.36);
  - t, ξ and the [8] constants;
  - the P1/P2 constraint lists, including the implied z_i >= −2 and the dropped upper bounds;
  - both vertex tables in printed order;
  - the six simplex volumes, the two polytope volumes and the final fraction (lowest terms, ratio 0.4759 to
    1/50000);
  - the §F enclosure, which is valid: vertex minimum by log-concavity, and Π_i max_v α_i for the upper bound.

Not re-audited: the analytic step (PNT/partial summation, repeated primes, multiplicity), which the card already
lists as unchecked, and whether [8] transcribes Stadlmann correctly. The twin prime conjecture remains open. This
lemma bounds one constant of a claimed preprint and supports no record claim.
