# Route card J: extrapolating Bombieri's Λ_k asymptotics in the exponent (k ≥ 2 → k = 1), a moment problem (2026-12-03, Session 76)

Bounded attempt (about 75 minutes, main session). The twin prime conjecture stays OPEN. Nothing here breaks parity or
proves anything about twin primes. Labels: Literature (opened and read; location given) / Proved here / Computed /
Heuristic / Open. "Proved here" items are elementary and possibly folklore. A quick literature search found no
treatment of non-integer exponents or of this extrapolation, but the scope was small (one web query plus Ford's paper).

**Mechanism (new for the programme).** Under the Elliott–Halberstam-type hypothesis R(ν) for all ν < 1, Bombieri's
asymptotic sieve gives S_k(x) = Σ_{n≤x} a_n Λ_k(n) ∼ kHA(x)(log x)^{k−1} for every integer k ≥ 2, and nothing for k = 1.
The question is whether an interpolation or extrapolation theorem in the exponent can pass from k ≥ 2 to k = 1:
Carlson-type uniqueness for analytic functions of k, the Müntz–Szász theorem for moment sequences, or analytic
continuation in a real exponent z. Earlier cards used Bombieri's theorem only at a fixed k (S24: the k = 2 prime/P2
split). None treated the dependence on the exponent.

**Classification: located (no-go criterion met).** The k ≥ 2 data determine k = 1 under a bounded-variation hypothesis,
by an explicit Müntz-type lemma (P3). Selberg's parity example has total variation ≍ (log x)², and its k = 1
discrepancy is a dipole at the boundary point β = 0 of the moment problem: on polynomials vanishing at 0, the limit
functional is f ↦ −f′(0). That functional is invisible to every moment of order ≥ 2 at the leading order, and it
changes each S_k only by an order-x term, a relative O(L^{1−k}). First unresolved implication: determining S_z(x) for
some z > 1 to absolute precision o(x), i.e. its order-x secondary term (Open). Selberg's example shows that R(ν) for
all ν < 1 does not determine this term.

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
- Ford, p. 3, Theorems 1–2: under R(ν) for fixed ν < 1, (1.3) can fail for every k. So everything below concerns the
  full EH range.

## P2. Selberg's example, exactly and asymptotically
- (a) **Proved here, exact.** Σ_{n≤x} λ(n)Λ_z(n) = Σ_{m≤x} λ(m) (log m)^z Q(x/m) for every real z.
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
- (c) **Consequence.** With T_k = S_k/(kxL^{k−1}), we get T_k(1 + λ) = 1 + (6/π²)M_k/(kL^{k−1}) + o(1). This tends to 1
  for every k ≥ 2, and T_1 = 0. The parity discrepancy is an **order-x** term for every k: a relative O(L^{1−k}).
- (d) **Real exponents.** Computed for 0.5 ≤ z ≤ 2.5; the asymptotic is Heuristic, by the same contour argument with a
  fractional derivative of G.
  - Σλ(n)Λ_z(n)/x stabilises at x = 1e7. The values are −0.713, −0.824, −0.999, −1.272, −1.697, −3.41, −7.78 for
    z = 0.5, 0.75, 1, 1.25, 1.5, 2, 2.5 (A5).
  - The normalised defect Σ λΛ_z/(zxL^{z−1}) therefore tends to 0 for z > 1, equals −1 at z = 1, and tends to −∞ for
    z < 1. The limit function of z is **discontinuous at z = 1**, so no continuity or analyticity argument in z sees
    k = 1 from the right.

## P3. The moment picture (Proved here, elementary)
- (a) **The dipole.** For a_n = λ(n), (P2a) gives σ_x[λ] = (L/x) Σ_m λ(m) Q(x/m) δ_{log m/L}.
  - Pairing with β^k gives Σ λΛ_k/(xL^{k−1}). By P2(b) this is (6/π²)M_k L^{1−k} + o(1): it tends to 0 for k ≥ 2 and
    to −1 for k = 1.
  - So on the polynomials vanishing at 0, the limit functional is f ↦ −f′(0). This is a distribution at the boundary
    point β = 0, not a measure.
  - Computed at x = 1e7 (B1): the k = 1 pairing collects −0.62 from m ≤ 100 (β ≤ 0.29) and −0.988 from m ≤ 1e5
    (β ≤ 0.72), out of a total of −0.9992. The dipole sits at small m, i.e. at β → 0, and spreads out slowly at
    finite x.
- (b) **Müntz-type extrapolation lemma.**
  - Let q_N(β) = β − β(1−β)^N = −Σ_{j=1}^{N} C(N,j)(−1)^j β^{j+1}. This lies in span{β², …, β^{N+1}}, with
    sup_{[0,1]}|β − q_N| = N^N/(N+1)^{N+1} < 1/(eN), and its ℓ¹ coefficient norm is 2^N − 1.
  - Hence, for every finite signed Borel measure σ on [0,1]:
    |∫β dσ| ≤ ‖σ‖_TV/(eN) + Σ_{j=1}^{N} C(N,j) |∫β^{j+1} dσ|.
  - So if ‖σ_x‖_TV stays bounded and every moment of order ≥ 2 of σ_x[a] − σ_x[b] tends to 0, then the first moments
    agree in the limit. Bounded variation plus Bombieri's (1.3) would therefore determine S_1.
  - Computed (C1): the identity, the exact sup error and the ℓ¹ norm in exact rationals for N up to 60.
- (c) **Where it fails.** In Selberg's example, ‖σ_x[λ]‖_TV = (L/x) Σ_{m≤x} Q(x/m) ∼ (6/π²)L².
  - Computed (B2): the ratio ‖σ‖/L² is 0.693, 0.676, 0.665, 0.657 at x = 1e4 to 1e7, decreasing slowly towards
    6/π² ≈ 0.608.
  - Making the lemma bite needs N ≫ L², so moments known to precision about 2^{−L²}. That is absurd against sieve
    error terms of size L^{−A}.
  - **Any parity counterexample must have unbounded variation** (contrapositive of (b)), and the variation comes from
    the divisor structure near β = 0 (small m).
  - The bounded-variation hypothesis already fails for a_n = 1: σ_x[1] = (L/x) Σ_m M(x/m) δ_{log m/L}, with M the
    Mertens function. Computed (B3): ‖σ_x[1]‖_TV/L = 1.014, 1.013, 1.014, 1.014 at x = 1e4 to 1e7; Heuristic: it
    tends to Σ_j |M(j)|/j². So the variation is not something extra sieve information could supply. This is the
    no-go.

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
- Programs: exponent_extrapolation_check.py (section D, to 1e7) and exponent_extrapolation_twins.py (a separate
  factorisation loop, to 1e8). They agree at 1e6 and 1e7 to all printed digits.
- A local model (Cramér–Granville, sieve level y = 30: Λ(n+2) replaced by Π_{q<30} q/(q−1)·1[(n+2, P(30)) = 1]) gives,
  at x = 1e7, twist values −0.182 and −0.0388 and D/x values −3.88 and −20.0, against the true −0.185, −0.0426, −3.93
  and −21.9 (exponent_extrapolation_model.py). So the order-x twisted terms at z ≥ 2 look like local (singular-series)
  effects (Heuristic). Nothing anomalous was seen.

## Classification, first unresolved implication
Located.
- Exponent extrapolation works exactly when the moment measures have bounded variation, and they never do: the
  variation is ≍ L already for a_n = 1, and ≍ L² for Selberg's difference. The parity ambiguity is the boundary dipole −f′(0) at β = 0, which contributes
  to every S_k only at order x.
- Real z adds nothing: the limit is discontinuous at z = 1.
- First unresolved: an asymptotic for S_z(x) = Σ Λ_z(n)Λ(n+2) with absolute error o(x) for some z > 1 (Open). Bombieri's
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
- 2026-12-03 (Session 76) — [Extrapolating Bombieri's Λ_k asymptotics in the exponent: a moment problem](2026-12-03-exponent-extrapolation.md) — **located** — a Müntz-type lemma recovers S_1 from {S_k}_{k≥2} whenever the measures σ_x = (L/x)Σ a_n Σ_{dm=n} μ(d) δ_{log m/L} have bounded variation; they never do (≍ L for a_n = 1, ≍ L² for Selberg's λ). Selberg's 1 ± λ discrepancy is the boundary dipole −f′(0) at β = 0, an order-x term in every S_k; the real-exponent limit is discontinuous at z = 1. Twins to 1e8 (two programs): the λ-twist moves T_1 by 1 but D_2/x and D_3/x stay bounded (≈ −3.8, −19); a local model reproduces them. First unresolved: S_z with error o(x) for some z > 1 (Open). Twins untouched.
