# Route card J: extrapolating Bombieri's Λ_k asymptotics in the exponent (k ≥ 2 → k = 1), a moment problem (2026-12-03, Session 76)

Bounded attempt (about 75 minutes, main session). The twin prime conjecture stays OPEN. Nothing here breaks parity or
proves anything about twin primes. Labels: Literature (opened and read; location given) / Proved here / Computed /
Heuristic / Open. "Proved here" items are elementary and possibly folklore. Audited 3 Dec (fresh context;
2026-12-03-exponent-extrapolation-audit.md: 2 errors, 2 gaps, 3 overstatements, 4 slips, 1 style; all applied, marked
[audit]). A quick literature search found no
treatment of non-integer exponents or of this extrapolation, but the scope was small (one web query plus Ford's paper).

**Mechanism (new for the programme).** Under the Elliott–Halberstam-type hypothesis R(ν) for all ν < 1, Bombieri's
asymptotic sieve gives S_k(x) = Σ_{n≤x} a_n Λ_k(n) ∼ kHA(x)(log x)^{k−1} for every integer k ≥ 2, and nothing for k = 1.
The question is whether an interpolation or extrapolation theorem in the exponent can pass from k ≥ 2 to k = 1:
Carlson-type uniqueness for analytic functions of k, the Müntz–Szász theorem for moment sequences, or analytic
continuation in a real exponent z. Earlier cards used Bombieri's theorem only at a fixed k (S24: the k = 2 prime/P2
split). None treated the dependence on the exponent.

**Classification: located (no-go criterion met).** By an explicit Müntz-type lemma (P3), the k ≥ 2 data of two
sequences a, b determine the difference of their k = 1 values whenever the difference measure σ_x[a] − σ_x[b] has
bounded variation. R(ν) for all ν < 1 cannot force this: Selberg's 1 + λ satisfies it, yet its difference from b_n = 1
has variation ∼ (6/π²)(log x)². [audit] On polynomials, that difference converges to the functional f ↦ −f′(0), a
dipole at the boundary point β = 0 of the moment problem. [audit] This dipole does not register in any moment of order
≥ 2 at the leading order: it changes each S_k only by an order-x term, a relative O(L^{1−k}). First unresolved: S_z(x)
for some z > 1 to absolute precision o(x), the first order at which the parity ambiguity is visible at all (Open). This
is a necessary level, not shown to be sufficient for S_1. [audit] Selberg's example shows that R(ν) for all ν < 1 does
not determine this term.

## Criteria (fixed before computing)
- Success: an extrapolation principle (Carlson, Müntz, analytic continuation in z) whose hypotheses follow from
  sieve-type information on (a_n) and which recovers S_1 from {S_k : k ≥ 2}, or from S_z for z in a set accumulating
  only at points > 1.
- No-go: the parity examples (Selberg's 1 ± λ) satisfy every such hypothesis that sieve information can supply. Then
  locate exactly which hypothesis fails, and quantify the failure.

## Notation
Λ_z(n) = Σ_{d|n} μ(d) log^z(n/d) for real z > 0 (Ford (1.2) for integer z = k). λ = Liouville; G(s) = ζ(2s)/ζ(s) =
Σ λ(m)m^{−s}; M_k = Σ_m λ(m) log^k m / m = (−1)^k G^{(k)}(1); L = log x; Q(y) = #{squarefree n ≤ y}.
For a sequence a_n ≥ 0, define the atomic measure on [0,1]
  σ_x[a] = (L/x) Σ_{n≤x} a_n Σ_{dm=n} μ(d) δ_{log m / L},  so that  ∫ β^z dσ_x[a] = S_z(x)/(x L^{z−1}).
(Exact from the definitions.) Bombieri's theorem says that for a_n with A(x) = x, ∫ β^k dσ_x[a] → kH for k ≥ 2.

## P1. Literature (opened and read this run)
- Ford, *On Bombieri's asymptotic sieve*, arXiv:math/0401215v1 (SHA-256 4af579db…86b3), pp. 1–3:
  - the definition (1.2) of Λ_k;
  - Bombieri's (1.3), S_k(x) ∼ kHA(x)(log x)^{k−1} for k ≥ 2 under R(ν) for all ν < 1, as quoted;
  - Selberg's example a_n = 1 + λ(n) (R(ν) holds for all ν < 1, but S_1(x) = O(√x));
  - Bombieri's characterisation: f must give equal weight to even and odd numbers of prime factors.
  Bombieri's originals were not opened (as in the S24 card).
- Ford, p. 3: Theorem 1 says that under R(ν) for a fixed ν < 1, (1.3) can fail for every k ≥ 1. Theorem 2 adds the
  no-global-bias condition (1.6) and gives sequences that fail (1.3) for all k ≥ 2 but satisfy it at k = 1. So for
  fixed ν, k = 1 and k ≥ 2 decouple in both directions. Everything below concerns the full EH range. [audit]
- Ford, p. 2: for twins under R(ν), ν < 1/2, Bombieri obtained 1 − c_k ≤ T_k ≤ 1 + c_k with c_k → 0. This is the
  existing literature on how sieve information improves with k. [audit]

## P2. Selberg's example, exactly and asymptotically
- (a) **Proved here, exact.** Σ_{n≤x} λ(n)Λ_z(n) = Σ_{m≤x} λ(m) (log m)^z Q(x/m) for every real z ≥ 0 (with 0⁰ = 1). [audit]
  Proof: λ is completely multiplicative and λ(d)μ(d) = μ(d)², so λ(dm)μ(d) = μ(d)²λ(m). Sum over d ≤ x/m.
  Computed: this identity agrees with direct divisor sums at x = 30000 for z ∈ {0.5, 1, 1.5, 2, 3} (A1). The control
  with ⌊x/m⌋ in place of Q(x/m) fails (E1).
- (b) **Proved here (standard contour argument; integer k).**
  Σ_{n≤x} λ(n)Λ_k(n) = (6/π²) M_k x + O_k(x exp(−c√(log x))).
  - Proof sketch: λΛ_k = μ² ⋆ (λ log^k), whose Dirichlet series is (ζ(s)/ζ(2s)) · (−1)^k G^{(k)}(s).
  - G^{(k)} is analytic in the classical zero-free region of ζ. So the only singularity near s = 1 is the simple pole
    of ζ, with residue (6/π²)(−1)^k G^{(k)}(1).
  - Truncated Perron with the usual zero-free-region bounds finishes the argument.
  - In particular M_0 = 0 and M_1 = −ζ(2), which give Σλ(n)Λ(n) = −x + o(x).
  - Computed with Stieltjes constants: M_2 = −5.6492, M_3 = −32.935. The partial sums at x = 1e5, 1e6, 1e7 approach
    (6/π²)M_k monotonically (A3, A4). For example, k = 2 gives −3.303, −3.371, −3.410 against −3.434.
- (c) **Consequence.** S_k(1 + λ) − S_k(1) = Σλ(n)Λ_k(n) = (6/π²)M_k x + o(x) exactly at order x. So T_k(1 + λ) → 1
  for k ≥ 2, while T_1(1 + λ) → 0. The parity discrepancy is an **order-x** term for every k, a relative O(L^{1−k}). It
  is smaller than the O(1/L) secondary terms of ΣΛ_k itself. [audit]
- (d) **Real exponents.** Computed for 0.5 ≤ z ≤ 2.5; the asymptotic is Heuristic, by the same contour argument with a
  fractional derivative of G.
  - Σλ(n)Λ_z(n)/x stabilises at x = 1e7. The values are −0.713, −0.824, −0.999, −1.272, −1.697, −3.41, −7.78 for
    z = 0.5, 0.75, 1, 1.25, 1.5, 2, 2.5 (A5).
  - The normalised defect Σ λΛ_z/(zxL^{z−1}) therefore tends to 0 for z > 1, equals −1 at z = 1, and tends to −∞ for
    z < 1. At the leading order (after dividing by L^{z−1}) the limit is **discontinuous at z = 1**, so no
    continuity argument in z at the leading order sees k = 1 from the right.
  - The order-x coefficient c(z) = lim Σλ(n)Λ_z(n)/x passes continuously through z = 1 (A5: −0.824, −0.999, −1.272).
    Continuity of the order-x term is exactly what the first unresolved item below would need. [audit]

## P3. The moment picture (Proved here, elementary)
- (a) **The dipole.** For a_n = λ(n), (P2a) gives σ_x[λ] = (L/x) Σ_m λ(m) Q(x/m) δ_{log m/L}.
  - Pairing with β^k gives Σ λΛ_k/(xL^{k−1}). By P2(b) this is (6/π²)M_k L^{1−k} + o(1): it tends to 0 for k ≥ 2 and
    to −1 for k = 1.
  - So on polynomials, the limit functional is f ↦ −f′(0); ∫1 dσ_x[λ] = (L/x)Σ_{n≤x} λ(n)Σ_{d|n}μ(d) = L/x → 0
    handles the constants.
    This is shown only on polynomials. With variation ∼ L², weak convergence on C¹ test functions does not follow.
    [audit]
  - The atom of σ_x[a] at β = 0 (m = 1) is (L/x)Σ_{n≤x} a_n μ(n) = (L/x)P(x), Ford's global parity bias (1.5).
    [audit]
  - Computed at x = 1e7 (B1): the k = 1 pairing collects −0.62 from m ≤ 100 (β ≤ 0.29) and −0.988 from m ≤ 1e5
    (β ≤ 0.72), out of a total of −0.9992. The dipole sits at small m, i.e. at β → 0, and spreads out slowly at
    finite x.
- (b) **Müntz-type extrapolation lemma.**
  - Let q_N(β) = β − β(1−β)^N = −Σ_{j=1}^{N} C(N,j)(−1)^j β^{j+1}. This lies in span{β², …, β^{N+1}}, with
    sup_{[0,1]}|β − q_N| = N^N/(N+1)^{N+1} < 1/(eN), and its ℓ¹ coefficient norm is 2^N − 1.
  - Hence, for every finite signed Borel measure σ on [0,1]:
    |∫β dσ| ≤ ‖σ‖_TV/(eN) + Σ_{j=1}^{N} C(N,j) |∫β^{j+1} dσ|.
  - Apply this to the difference σ = σ_x[a] − σ_x[b] against a reference b (e.g. b_n = 1). If ‖σ‖_TV stays bounded
    and every moment of order ≥ 2 of σ tends to 0, then the first moments agree in the limit. So bounded variation of
    the difference plus Bombieri's (1.3) would determine S_1(a)/x. [audit]
  - For a single measure the lemma is empty: if (1.3) holds with H > 0, then ‖σ_x[a]‖ → ∞ automatically, since
    |∫β^k dσ| ≤ ‖σ‖ while the moments tend to kH. [audit]
  - Computed (C1): the identity, the exact sup error and the ℓ¹ norm in exact rationals for N up to 60.
- (c) **Where it fails.** In Selberg's example, ‖σ_x[λ]‖_TV = (L/x) Σ_{m≤x} Q(x/m) ∼ (6/π²)L².
  - Computed (B2): the ratio ‖σ‖/L² is 0.693, 0.676, 0.665, 0.657 at x = 1e4 to 1e7, decreasing slowly towards
    6/π² ≈ 0.608.
  - With this q_N, making the lemma bite needs N ≫ L², so moments to precision about 2^{−L²}. [audit]
  - With an optimal approximant from span{β², β³, …} the requirement is plausibly power-saving: an ℓ¹ coefficient
    norm of about x^c (auditor's harmonic-measure heuristic; Heuristic). Either way, this is far beyond sieve error
    terms of size L^{−A}.
  - **Any parity counterexample must make the difference measure have unbounded variation** (contrapositive of (b)).
    In Selberg's example, the k = 1 pairing comes from small m (β → 0; B1). [audit]
  - **The no-go** is Selberg's difference: 1 + λ satisfies R(ν) for all ν < 1, yet ‖σ_x[1+λ] − σ_x[1]‖ ∼ (6/π²)L².
    So R(ν) cannot force bounded variation of the difference. [audit: the earlier argument via a_n = 1 alone was wrong]
  - The single measure σ_x[1] = (L/x) Σ_m M(x/m) δ_{log m/L} (M = Mertens) has ‖σ_x[1]‖_TV/L = 1.014, 1.013, 1.014,
    1.014 at x = 1e4 to 1e7 (B3). This tends to Σ_j |M(j)|/(j(j+1)) ≈ 1.0142, since #{m : ⌊x/m⌋ = j} ≈ x/(j(j+1)).
    [audit: corrected from j²] As noted in (b), this unboundedness is automatic and carries no information.

## P4. Twins (Computed; two independent programs agree)
Here a_n = Λ(n+2), H = 2C₂, and the parity twists are a^±_n = Λ(n+2)(1 ± λ(n)). The twisted sequences are not known
to satisfy R(ν); they serve only as an illustration.

| x | T_1(a) | T_2(a) | T_3(a) | 2D_2/(2HxL) | 2D_3/(3HxL²) | D_2/x | D_3/x |
|---|---|---|---|---|---|---|---|
| 1e6 | 0.9917 | 0.8965 | 0.8040 | −0.197 | −0.0412 | −3.59 | −15.6 |
| 1e7 | 1.0044 | 0.9133 | 0.8316 | −0.185 | −0.0426 | −3.93 | −21.9 |
| 1e8 | 0.9998 | 0.9233 | 0.8517 | −0.155 | −0.0286 | −3.78 | −19.2 |

D_z = Σ λ(n)Λ_z(n)Λ(n+2), and T_z(a^+) − T_z(a^−) = 2D_z/(zHxL^{z−1}).
- For z = 1 the twist removes T_1 completely: T_1(a^+) = 0, up to n = q^{2j}.
- For z = 2, 3 it changes T_z only by D_z, which stays of order x: D_z/x is bounded from 1e6 to 1e8. This is the same
  shape as Selberg's example. T_z(a) creeps towards 1 (slow secondary terms; cf. S24).
- Programs: exponent_extrapolation_check.py (section D, at x = 1e6 and 9999997) and exponent_extrapolation_twins.py (a
  separate factorisation loop, to 1e8). They agree at 1e6 and at 9999997 vs 1e7 to all printed digits. [audit]
- A local model (Cramér–Granville, sieve level y = 30: Λ(n+2) replaced by Π_{q<30} q/(q−1)·1[(n+2, P(30)) = 1]) gives,
  at x = 1e7, twist values −0.182 and −0.0388 and D/x values −3.88 and −20.0, against the true −0.185, −0.0426, −3.93
  and −21.9 (exponent_extrapolation_model.py). At y = 1000 the model gives −0.176, −0.040, −3.74, −20.4, but a worse
  T_1 = 0.964. [audit] So the order-x twisted terms at z ≥ 2 look like local (singular-series)
  effects (Heuristic). Nothing anomalous was seen.

## Classification, first unresolved implication
Located.
- Exponent extrapolation works whenever the difference of the moment measures has bounded variation. Under R(ν)
  alone this cannot be forced: Selberg's difference has variation ≍ L². [audit] The parity ambiguity is the boundary dipole −f′(0) at β = 0, which contributes
  to every S_k only at order x.
- Real z adds nothing at the leading order: the normalised limit is discontinuous at z = 1. The order-x term is
  continuous in z. [audit]
- First unresolved: an asymptotic for S_z(x) = Σ Λ_z(n)Λ(n+2) with absolute error o(x) for some z > 1 (Open). This is
  necessary to see the parity ambiguity; it is not shown to be sufficient for S_1. [audit] Bombieri's
  theorem gives only the leading term kHxL^{k−1}, and Selberg's example shows that R(ν) for all ν < 1 cannot give more.
- This is a precise restatement of where the barrier sits. It is not a new obstacle and not a way around one. Distance
  to twins: unchanged.

## Scripts
- code/parity/exponent_extrapolation_check.py: /usr/bin/python3 -I (or python3.13 -I); numpy and mpmath; about 21 s;
  29 PASS, 0 FAIL, including 4 negative controls.
- code/parity/exponent_extrapolation_twins.py 100000000: about 105 s; second program for section D.
- code/parity/exponent_extrapolation_model.py: about 7 s; the local model.
Each has a .out file.

## Proposed README line
- 2026-12-03 (Session 76) — [Extrapolating Bombieri's Λ_k asymptotics in the exponent: a moment problem](2026-12-03-exponent-extrapolation.md) — **located** — a Müntz-type lemma recovers the k = 1 difference of two sequences from their k ≥ 2 data whenever the difference of the measures σ_x = (L/x)Σ a_n Σ_{dm=n} μ(d) δ_{log m/L} has bounded variation; R(ν) cannot force that (Selberg's 1 + λ vs 1: variation ≍ L²). Selberg's 1 ± λ discrepancy is the boundary dipole −f′(0) at β = 0, an order-x term in every S_k; the real-exponent limit is discontinuous at z = 1. Twins to 1e8 (two programs): the λ-twist moves T_1 by 1 but D_2/x and D_3/x stay bounded (≈ −3.8, −19); a local model reproduces them. First unresolved: S_z with error o(x) for some z > 1 (Open; necessary, not shown sufficient). Fresh-context audit: 2 errors, 2 gaps, 3 overstatements, 4 slips, 1 style; applied. Twins untouched.
