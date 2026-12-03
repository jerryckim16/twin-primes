# Route card K: random multiplicative functions and "derandomization at the vertex λ" (2026-12-03, helper agent)

Bounded attempt (about 75 minutes). The twin prime conjecture stays OPEN. Nothing here breaks parity or proves
anything about twin primes or about λ(n)λ(n+2). Labels: Literature (opened and read; location given) / Proved here /
Computed / Heuristic / Open. "Proved here" items are elementary and possibly folklore. Audited 3 Dec (fresh context;
2026-12-03-random-multiplicative-audit.md: 1 error, 1 gap, 2 overstatements, 6 slips, 6 style; all applied, marked
[audit]).

**Classification: located (no-go criterion met; folklore in substance).** Every input of the random-Chowla theorems
examined ([Naj] for our model, with proofs; [CS], [KSX] proof outlines; [SX], [Py] statements only) [audit] is
either (a) vertex-free: the coefficient array r_x(c) = #{n ≤ x : core(n(n+2)) = c}, its Pell structure and the
resulting second-moment count (identical at every vertex), or (b) a statement about the measure on the cube
(orthogonality, martingale/maximal inequality [audit], moments). Neither is a property of the vertex λ. The vertices +1 and χ₋₄-type have
|P_x| ≍ x (Proved here), so no "almost every vertex" statement can transfer without a criterion that singles out λ.
The criterion available is non-pretentiousness, and "non-pretentious ⇒ o(x)" at shift 2 is the corrected two-point
Elliott conjecture, which at λ *is* two-point Chowla at shift 2. Its log-averaged form is Tao's theorem (card G).
The biased interpolation f(p) = −1 with probability (1+t)/2 gives E P_x(t) = o(x) for every t < 1, but
for a trivial, parity-blind reason (Proved here). An asymptotic at any fixed t < 1 precise enough to see parity was
not found in the sources searched; the precision needed is about x(log x)^{2 log t}, not o(x(log x)^{2t−2}) [audit,
see Q3 Heuristic]. This is the card-J pattern: the data that are available are parity-blind, and the
data that would extrapolate are as hard as the target.

## Criteria (fixed before reading)
- Success: an input of the random theorems that is a property of a single vertex, holds provably at λ, and implies
  Σ_{n≤x} λ(n)λ(n+2) = o(x), or implies it for a nontrivial model sum.
- No-go: every input is either a statement about almost all vertices (measure or moment over the cube), or, at the
  single vertex λ, is equivalent to (or implies) two-point Chowla/Elliott at shift 2 itself.

Notation: ε ∈ {±1}^P; f_ε is the completely multiplicative function with f_ε(p) = ε_p; ε^c := ∏_{p|c} ε_p for squarefree
c; core(m) := ∏_{p : v_p(m) odd} p; P_x(ε) := Σ_{n≤x} f_ε(n)f_ε(n+2). The vertex λ is ε ≡ −1, and the vertex 1 is ε ≡ +1.

## Q1. The core/Pell structure (Proved here; Computed A, B)
**P1.** f_ε(n)f_ε(n+2) = f_ε(n(n+2)) = f_ε(core(n(n+2))) = ε^{core(n(n+2))}. Hence P_x(ε) = Σ_c r_x(c) ε^c.
- Proof: f_ε is completely multiplicative and f_ε(k²) = f_ε(k)² = 1, so f_ε(m) = f_ε(core m) for m = core(m)·k².
  For squarefree c, f_ε(c) = ∏_{p|c} ε_p. ∎
- n(n+2) = (n+1)² − 1, so n(n+2) = c k² ⇔ (n+1)² − c k² = 1, a Pell equation with u = n+1 ≥ 2.
- n² < n(n+2) < (n+1)², so core(n(n+2)) ≠ 1 for n ≥ 1.

**P2 (moments under the uniform measure).** [audit: "Rademacher" in [CS]/[Py] means the squarefree-supported model;
ours is the completely multiplicative one, [CS] §1.4] Under the uniform measure on the cube, E P_x = #{n ≤ x : core = 1} = 0, and
Var P_x = E P_x² = Σ_c r_x(c)².
- Proof: the ε ↦ ε^c are distinct characters of the compact group {±1}^P, one for each squarefree c. They are
  orthonormal, and E ε^c = 0 unless c = 1. ∎

**P3 (multiplicity bound).** Let c ≥ 2 be squarefree with r_x(c) ≥ 1, let u₁ be the least u ≥ 2 with u² − c k² = 1,
and let η_c = u₁ + √(u₁² − 1) ≥ 2 + √3.
- Classical Pell theory (not re-proved; checked as Computed B1) says the solutions with u ≥ 2 are
  u_j = T_j(u₁) = (η_c^j + η_c^{−j})/2 for j ≥ 1.
- (a) u_j > η_c^j/2 gives r_x(c) ≤ log(2(x+1))/log η_c ≤ log(2(x+1))/log(2+√3) =: R_x.
- (b) If r_x(c) ≥ 2 then u₂ = 2u₁² − 1 ≤ x+1, so u₁ ≤ √((x+2)/2). Since c = core(u₁² − 1) is determined by u₁,
  #{c : r_x(c) ≥ 2} ≤ √((x+2)/2) − 1 (u₁ ≥ 2) [audit: −1 added; B3 tests the weaker bound with +1].
- (c) Therefore Var P_x = x + Σ_c r(r−1) ≤ x + √((x+2)/2)·R_x² = x + O(√x log² x). ∎
- Computed (B): max r_x(c) is 7, 9 and 11 at x = 10⁴, 10⁵, 10⁶, attained at c = 3 (u₁ = 2). Σ r(r−1) is 234, 664
  and 1900. The number of classes with r ≥ 2 is 64, 211 and 684.

**What the random proofs use (Literature).**
- [Naj] Najnudel, arXiv:1702.01470v2. Model: completely multiplicative, (X_p) i.i.d. with common law that of X₂
  (abstract's wording), uniform on U_q in §6 (p. 18); q = 2 is exactly our cube. [audit]
  - Prop. 6.1, p. 18: E|Σ_{N′<n≤N} ∏ X_{n+j}^{m_j}|² ≤ C_{q,k,ε}(N − N′)N^ε. The proof (pp. 19–21) reduces to counting pairs
    (n₁, n₂) whose products have q-th-power ratio, which for shift 2 is exactly Σ r² (P2 above); it then bounds
    this via the k-rough parts ♯_k and a Mertens product, not via Pell, so P3 is an elementary alternative for
    shift 2 rather than the step [Naj] uses. [audit]
  - Prop. 6.3, p. 21: almost surely each sign pattern of (X_{n+1}, …, X_{n+k}) has frequency
    q^{−k} + O(N^{−1/2+ε}). The proof is Prop. 6.1 plus Lemma 4.3 (p. 12), a dyadic maximal inequality (Chebyshev
    plus binary chaining; not literally Borel–Cantelli) [audit]. Taking k = 3 and
    the pattern product X_{n+1}X_{n+3}, this gives P_x(ε) = O(x^{1/2+ε}) for almost every ε.
  - Prop. 5.1/5.4, pp. 14–17: in the Steinhaus case, the 4th moment is computed and a CLT holds conditional on
    paucity for n₁(n₁+1)⋯ = n_{q+1}(n_{q+1}+1)⋯.
- [CS] Chinis–Shala, arXiv:2409.05952v2.
  - Thm 1.2, p. 3: a CLT for *Rademacher* random f (supported on squarefrees) at P(n) a product of ≥ 2 distinct linear
    factors, or an irreducible quadratic, with P admissible (no p² divides all P(n)) [audit]. The proof is McLeish's martingale CLT (Lemma 2.1, p. 6) with 2nd/4th-moment
    counts (1.2)–(1.3), p. 4.
  - §1.4, p. 5 treats our completely multiplicative model. The second moment is Σ_d (#{x ≤ N : P(x) = d□})², solved
    for deg 2 via Hooley's Pell work. For the fourth moment, "for starters, one would like to know that almost all twists of
    y² = P(x₁)P(x₂) have at most one integral point" (a desideratum, not a proved necessity [audit]); Gaussianity is
    "a subject of ongoing investigation". So a CLT for our model at shift 2 is not
    proved in [CS].
- [KSX] Klurman–Shkredov–Xu, arXiv:2202.08767v2.
  - Thm 1.1, p. 2 is the Steinhaus CLT for f(P(n)).
  - The inputs (pp. 4–8): the martingale filtration by the largest prime factor P⁺(P(n)), McLeish, and the energy
    E×(P([N])) = 2N² + O(N^{5/3+o(1)}) for deg 2 (Prop. 1.4, pp. 4–5, via Bombieri–Pila).
- [Py] Pylaiev, arXiv:2611.14579v1, abstract and pp. 1–3: a Rademacher CLT for squarefree-supported f by moments. The
  completely multiplicative model is set aside in footnote 2, p. 2.
- [SX] Soundararajan–Xu, arXiv:2212.06098v2, Thm 1.1, p. 2: a Steinhaus CLT for Σ_{n∈A} f(n) under the energy
  condition (1.2). Only pp. 1–3 were read.

**Same structure at every vertex (Proved here).**
- r_x(c), the Pell orbits, the energy counts and the filtration by P⁺ are defined without reference to ε. At a single
  vertex they say nothing: P_x(ε) = Σ r_x(c)ε^c is a tautology.
- The orthogonality, McLeish and maximal-inequality (Lemma 4.3) steps are integrals over the cube. [audit] In each proof the only ε-dependent
  object is the sum itself.
- The martingale structure gives, by conditional expectations, an explicit vertex ε^{(x)} with P_x(ε^{(x)})² ≤ Σ r²
  for each x. This is trivial, since the average of P_x² is Σ r². That vertex depends on x and is not λ.

## Q2. The vertex λ and pretentious vertices
**P4 (Proved here).** P_x(λ) = Σ_{n≤x} λ(n(n+2)) = Σ_{2≤m≤x+1} λ(m² − 1). This is Chowla for the reducible quadratic
m² − 1, which is the same as two-point Chowla at shift 2.

**P5 (Proved here).** The vertex ε ≡ +1 has P_x = x.

**P6 (Proved here).** Let f₋₄ be given by f(2) = +1 and f(p) = χ₋₄(p) for odd p. Then
P_x = −⌈x/2⌉ + S(⌊x/2⌋), where S(y) = 0 for y even and S(y) = f(y)f(y+1) for y odd. In particular P_x = −x/2 + O(1).
- Proof, odd n: f(n)f(n+2) = χ₋₄(n)χ₋₄(n+2) = −1, since n and n+2 are 1 and 3 mod 4 in some order.
- Even n = 2a: f(2a)f(2a+2) = f(a)f(a+1). Set S(y) = Σ_{a≤y} f(a)f(a+1). For each even e ≤ y, the terms a = e−1
  and a = e add up to f(e)(χ₋₄(e−1) + χ₋₄(e+1)) = 0, because e ± 1 are odd and 1 and 3 mod 4 in some order.
- The only unpaired term is a = y when y is odd. ∎
- Computed D2: the formula holds for every x ≤ 10⁶.

So "true for almost every vertex" fails at explicit vertices, with constants 1 and −1/2. Every single vertex has
measure 0, so Najnudel's Prop. 6.3 says nothing about any named vertex, λ included.

**Computed (D; numerics only).** Values of P_x/x at x = 10⁶ for real-character vertices χ_d (f(p) = (d/p), and +1 at
p | d):

| vertex | P_x/x at x = 10⁶ |
|---|---|
| χ₋₃ | −0.33333 |
| χ₅ | −0.20000 |
| χ₋₇ | −0.14286 |
| χ₁₃ | −0.07692 |
| χ₁₂ | +0.16671 |
| χ₋₈ | 0 exactly at 10⁴, 10⁵, 10⁶ |
| χ₈ | 4, 0, 8 (values of P_x) |

- The pattern ≈ −1/|d| for prime |d| is Heuristic and not proved.
- Pretentious vertices can also have P = o(x): for χ₋₈, |P_x| ≤ 4 for every x (Proved here [audit]; before the
  audit this rested on three numerical values). Proof: f(2) = 1 and f = χ₋₈ on odd numbers, so f(n) = χ₋₈(odd part
  of n). Odd n: χ₋₈(n)χ₋₈(n+2) = +1, −1, +1, −1 for n ≡ 1, 3, 5, 7 mod 8, so these partial sums lie in {0, 1}.
  Even n = 2a: the term is f(a)f(a+1). Pair a = e−1, e for even e as in P6: the pair sum is
  f(e)(χ₋₈(e−1) + χ₋₈(e+1)). It is 0 when 4 | e, and 2χ₋₈(m)χ₋₄(m) = 2χ₈(m) when e = 2m with m odd. Partial sums of
  χ₈ over odd m lie in {−1, 0, 1}, and the unpaired term is ±1. Hence |P_x| ≤ 1 + 2 + 1 = 4. ∎ Computed [audit]:
  max_{x≤10⁶} |P_x| = 4 exactly. (χ₈: max_{x≤10⁶} |P_x| = 23; not proved bounded.) Pretentiousness is relevant only
  as a hypothesis, not as a dividing line.
- λ: P_x = 12, 258, 68. The three random vertices: |P_x| ≤ 1.6√x.

**A transfer must use a property of λ, namely non-pretentiousness (Literature).**
- [Tao] arXiv:1509.05422v4, Thm 1.3 (p. 5) and Cor. 1.5 (pp. 5–6). For multiplicative g₁, g₂ with |g_i| ≤ 1,
  a₁b₂ − a₂b₁ ≠ 0, and g₁ non-pretentious in the sense (1.8), Cor. 1.5 gives (1.9):
  Σ_{x/ω<n≤x} g₁(a₁n+b₁)g₂(a₂n+b₂)/n = o(log ω). Thm 1.3 is the non-asymptotic form: under (1.6) with A large
  in terms of ε, the sum is ≤ ε log ω (1.7). [audit] Tao says on p. 5 that the arguments "do not appear to have any
  bearing as yet on twin prime-type sums".
- p. 6: λ satisfies (1.8) via Vinogradov–Korobov. With a₁ = a₂ = 1, b₁ = 0, b₂ = 2 this gives the log-averaged
  shift-2 statement for λ.
- Remark 1.6, p. 6: the non-log version (1.10) is "the k = 2 version of the corrected Elliott conjecture". The
  example g₁ = χ(n)n^{it} shows some non-pretentiousness hypothesis is necessary.
- Its mechanism (entropy decrement plus Matomäki–Radziwiłł–Tao; pp. 3–4) is card G's (2026-12-02-strong-stationarity.md).
- [TT] Tao–Teräväinen arXiv:2512.01739v2, Thm 3.1(ii) and Remark 3.2 (pp. 24–25): a natural-density bound
  (1/N)Σ λ(a₁n+b₁)λ(a₂n+b₂) ≪ (log N)^{−c} for N outside a set E of logarithmic density ≪ (log X)^{−c}.
- This replaces "almost every vertex" by "almost every scale". It is again an exceptional-set statement, already used
  in the project (2026-11-15-tt25-level-logc.md).
- So the only vertex-specific input is "λ is non-pretentious", and the step to o(x) is the corrected Elliott
  conjecture at shift 2. Specialised to λ, that step is the target. The no-go criterion holds.

## Q3. The biased-random interpolation
Let f(p) = −1 with probability (1+t)/2, independently, for 0 ≤ t ≤ 1. Then E f(p) = −t and, by P1,
E P_x(t) = Σ_{n≤x} (−t)^{w_n} with w_n := ω(core(n(n+2))).

**P7 (Proved here).** g_t(m) := (−t)^{ω(core m)} is multiplicative, with g_t(p^a) = (−t)^{a mod 2}. The n-th term of
E P_x(t) is g_t(n)g_t(n+2) for odd n, because (n, n+2) = 1. For n = 2a it is g_t(a)g_t(a+1), because
core(4a(a+1)) = core(a)core(a+1).
So E P_x(t) is a deterministic two-point correlation of g_t, and at t = 1 it equals P_x(λ) (Computed E1: 68 = 68).

**P8 (Proved here: trivial and parity-blind).** For every fixed t ∈ [0,1), Σ_{n≤x} t^{w_n} = o(x). Hence |E P_x(t)| = o(x).
- Proof: for an odd prime p, p ∥ n implies p ∤ n+2, so v_p(n(n+2)) = 1. Hence w_n ≥ Y_y(n) := #{3 ≤ p ≤ y : p ∥ n}.
- The events {p ∥ n} for p ≤ y are jointly periodic mod ∏p², and by CRT they are independent in density, with
  densities δ_p = (1/p)(1 − 1/p).
- So (1/x)#{n ≤ x : Y_y < K} → P(Σ Bernoulli(δ_p) < K) ≤ μ_y/(μ_y − K)² (Chebyshev; variance ≤ mean
  μ_y = Σ_{3≤p≤y} δ_p).
- Hence limsup (1/x) Σ t^{w_n} ≤ t^K + μ_y/(μ_y − K)² for all K and y. Here μ_y → ∞ by Euler (Σ 1/p = ∞). Let
  y → ∞, then K → ∞. ∎
- Parity-blindness: let w′_n := w_n + 1_{w_n odd}. Then Σ t^{w′_n} ≤ Σ t^{w_n} = o(x) for every t < 1, yet
  Σ (−1)^{w′_n} = x.
- So any family of statements "E P_x(t) = o(x), t < 1" (even uniform on compacts) cannot decide t = 1. The family
  {E P_x(t)}_{t<1} is the polynomial Σ_k (−1)^k a_k t^k [audit: sign], with a_k = #{n ≤ x : w_n = k}, whose mass
  a_k/x escapes to k → ∞.

**Computed (E, x = 10⁶).**
- E P_x(t)/x is +4.0·10⁻⁴, +3.1·10⁻⁴, +1.5·10⁻⁴ and +6.8·10⁻⁵ for t = 0.25, 0.5, 0.75, 1.
- A_x(t)/x := (1/x)Σ t^{w_n} is 0.0055, 0.054 and 0.27 for t = 0.25, 0.5, 0.75. It decreases in x (E2).
- A Monte Carlo check of the exact formula at x = 10⁵, t = 0.5 gives z = 0.73 (E3). The same test with ω(n(n+2)) in
  place of ω(core) fails, z = 7.6.

**Heuristic.** A_x(t) ≈ C(t)·x(log x)^{2(t−1)}. A_x(0.75)·(log x)^{0.5}/x is 1.046, 1.031, 1.020 at
x = 10⁴, 10⁵, 10⁶, and the t = 0.5 analogue drifts (0.83, 0.78, 0.75).
- A Selberg–Delange-type guess is E P_x(t) ≈ c(t)·x(log x)^{−2−2t}. The computed ratios (0.21 → 0.28 at t = 0.25;
  1.44 → 0.81 at t = 0.5) are not stable at these heights: inconclusive.
- If such asymptotics hold, the crude parity fake w′ (all w even) changes E P_x(t) from order x(log x)^{−2−2t} to
  order x(log x)^{2t−2}.
- [audit: corrected; the card concluded that error o(x(log x)^{2t−2}) at a fixed t would already be
  parity-sensitive. It only excludes the all-even fake.] Flip parity only on S = {n : w_n odd, w_n ≥ median}. This
  set has density ≍ 1, so Σ(−1)^w changes by ≍ x. Each fixed-t sum changes by at most
  (1+t)Σ_S t^{w_n} ≤ 2x·t^{median} = x(log x)^{2 log t + o(1)}, using the normal order w_n ~ 2 log log x
  (Turán–Kubilius type, not written out: Heuristic). Since log t < t − 1, this is o(x(log x)^{2t−2}) for every
  t ∈ (0,1), simultaneously. So data that could see parity at typical n need precision of order x(log x)^{2 log t − δ},
  below the contribution of typical n.
- Computed [audit], x = 10⁶, median w = 5. S = {w odd, w ≥ 5} has 363116 elements (Σ(−1)^w moves by 726232). It
  moves the t = 0.25 sum by 369 (A = 5474). With w ≥ 7 (65230 elements) the moves are 5, 757 and 15147 at
  t = 0.25, 0.5, 0.75 (A = 5474, 54480, 274603).
- The heuristic main term c(t)x(log x)^{−2−2t} lies below the typical-n scale exactly when log t > −1 − t, i.e.
  t > t₀ ≈ 0.2785. So a genuine asymptotic at such t would already have to resolve parity at typical n, which is
  as hard as the target (Heuristic).

**Literature search (brief).**
- Searches: "Klurman Shkredov Xu random Chowla"; "Soundararajan Xu central limit theorems"; "Najnudel consecutive
  values random completely multiplicative"; and "asymptotic correlation z^{Ω(n)} z^{Ω(n+1)} multiplicative
  Selberg–Delange two-point".
- The last search returned arXiv:2412.17583 (log-averaged independence of Ω(n), Ω(n+1); abstract-level search snippet
  only, not opened beyond the version stamp v3) and [TT] above.
- [TT] Thm 1.7 (p. 8) gives P(ω(n) = ω(n+1)) asymptotics for almost all x via Thm 3.1, the non-pretentious case for
  e(αω) with α away from integers. This is again an exceptional-set statement. (Observation, not from [TT]: at
  α = 1/2, e(αΩ(n)) = λ(n), so the parity frequency is the non-pretentious λ case.)
- No asymptotic for Σ_n (−t)^{w_n}, or for Σ g_t(n)g_t(n+2), at any fixed t ∈ (0,1) with parity-sensitive precision was
  found in the sources searched.

**Relation to card J** (2026-12-03-exponent-extrapolation.md) [audit: file named]. Card J extrapolated Bombieri's S_k from k ≥ 2 to k = 1. There, the available data (R(ν))
cannot see a boundary dipole, and the first unresolved step is S_z at precision o(x) for some z > 1. Here the
parameter is t. The available data (t < 1, o(x)) are parity-blind for the absolute-value reason in P8. The first data
that could see parity are an asymptotic at fixed t < 1 with precision about x(log x)^{2 log t − δ}, the
typical-n scale (Open; corrected in audit from o(x(log x)^{2t−2}), see the Q3 Heuristic). Even then the
implication to t = 1 is not established.

## Q4. Computation
code/parity/random_mult_check.py (`/usr/bin/python3 -I`, numpy 2.5.3, seeds fixed; 41 s), output
code/parity/random_mult_check.out: **20 PASS, 0 FAIL**, including 5 negative controls that fail as expected.
- A1–A3: core/Pell identity exhaustive for n ≤ 10⁵, checked with an independent squarefree sieve and exact integers.
  - Negative control: core(n)core(n+2) for even n is wrong at 16668 of 50000 even n.
- B1: every class at x = 10⁶ is exactly a truncated Pell orbit (684 classes with r ≥ 2).
- B2: r ≤ ⌊log(2(x+1))/log η_c⌋, attained with equality somewhere. The control with η_c² fails.
- B3: the P3(b, c) bounds hold.
- C1–C3: at x = 10⁵, Σ r² = 100664 (diagonal 100000).
  - 2000 uniform-cube vertices [audit: not "Rademacher"] give mean square 92150 (z = −2.89 with the empirically estimated 4th moment).
  - Three further seeds give z = 0.17, −0.62, −0.82; pooled over 8000 vertices, z = −1.99, E P⁴/V² = 2.90.
  - Control: Var = 2x is rejected, z = −36.6.
  - Gaussianity is not tested (not proved for this model, see [CS] §1.4).
- D1–D3 and E1–E3: as quoted above. Numerics are never proof.
- [audit] Re-run unchanged: output identical to the stored `.out` apart from timings (40.9 s). The controls B2-neg,
  C2-neg and D2-neg fail by wide or structural margins, so they test only gross errors. D3 (|P| < 0.05x) does not
  discriminate, since the random vertices also pass it. It is a record, not evidence.

## Classification and first unresolved implication
**Located (no-go met; folklore in substance).** The random theorems examined ([Naj] Prop. 6.1/6.3 for our model; [KSX], [CS],
[SX] for related models; [SX] statement only) [audit] use the vertex-free count Σ r_x(c)² (P2, P3) and measure-theoretic steps. The structure is the
same at the vertices 1 and f₋₄, where |P_x| ≍ x (P5, P6). The biased interpolation is o(x) for t < 1 only for a
parity-blind reason (P8).

**First unresolved implication (Open):** for g₁ = g₂ = λ, non-pretentiousness (1.8) of [Tao], which is known, implies
Σ_{n≤x} λ(n)λ(n+2) = o(x). This is the k = 2, shift-2 case of the corrected Elliott conjecture ([Tao] Remark 1.6,
(1.10)), i.e. the target itself. Its log-averaged form is [Tao] Cor. 1.5, card G's mechanism.

Secondary (Open): an asymptotic for Σ_{n≤x} (−t)^{ω(core(n(n+2)))} at some fixed t ∈ (0,1) with error
O(x(log x)^{2 log t − δ}) for some δ > 0, below the typical-n scale. [audit: corrected. The card had
o(x(log x)^{2t−2}), which only excludes the all-even fake.] Only at that precision could it be parity-sensitive
(Heuristic). For t > t₀ ≈ 0.2785 that is finer than the conjectured main term itself. Its implication to t = 1 is not
established (card J pattern).

## Audit corrections [audit]
These are the fixes from 2026-12-03-random-multiplicative-audit.md, each marked [audit] in place.
- **Error.** The parity-sensitivity threshold in the Q3 Heuristic, the Relation to card J and the Secondary Open item
  was o(x(log x)^{2t−2}). That threshold excludes only the all-even fake. The corrected threshold is about
  x(log x)^{2 log t − δ}, the typical-n scale.
- **Gap.** χ₋₈ now has a proof that |P_x| ≤ 4.
- **Overstatements.** The scope "every input of the random-Chowla theorems" is now limited to the theorems examined.
  [CS]'s fourth-moment remark is a desideratum, not a necessity.
- **Slips.** The [SX] hash suffix. The forms of [Tao] Thm 1.3 and Cor. 1.5. The page range and route of the [Naj]
  Prop. 6.1 proof. [Naj] Lemma 4.3 is a maximal inequality. The sign of the polynomial in P8. The admissibility
  condition in [CS] Thm 1.2.
- **Style.** "Rademacher" terminology, the [Naj] model wording, the −1 in P3(b), the weak script controls, the card J
  file name and the audit status.
The classification is unchanged.

## Sources
Opened and read (PDFs from arxiv.org/pdf, saved to the scratchpad, text via pdftotext, not in the repo):
- [Naj] arXiv:1702.01470v2: pp. 1–3, 12 (Lemma 4.3 statement), 14–21 (Props 5.1, 5.4, 6.1 with proof start, 6.3).
  SHA-256 746c2c0d…a12ed9d.
- [CS] arXiv:2409.05952v2: pp. 1–6. SHA-256 0c5c52fa…651bb2.
- [KSX] arXiv:2202.08767v2: pp. 1–8. SHA-256 8e6e46cb…2d2571.
- [Tao] arXiv:1509.05422v4: pp. 1–8. SHA-256 467329ae…6722e9 (same file as card G).
- [TT] arXiv:2512.01739v2: pp. 1–2, 8 (Thm 1.7), 24–25 (Thm 3.1, Remarks 3.2). SHA-256 ce10e83b…25d7b41e.
- [SX] arXiv:2212.06098v2: pp. 1–3. SHA-256 544e297e…1c6e75a [audit: suffix was mistyped as 6c1e75a].
- [Py] arXiv:2611.14579v1: pp. 1–3 (recent preprint; statements read, proofs not checked). SHA-256 577d8673…cb07a3.

Version stamp only: arXiv:2412.17583v3 (downloaded, not read; content known only from a search snippet, not used).

Not opened (no access attempted; cited secondhand only as stated in the sources above):
- Hooley 1984 (Pell; via [CS] p. 5); Wang–Xu [WX24] and de la Bretèche–Wang–Xu [BWX26] (via [CS] p. 3, [Py] p. 2).
- Harper's papers, McLeish 1974, and Klurman's pretentious-correlation paper (via [Tao] p. 6).

Sources not accessed (attempted and failed): none.

## Proposed README line
- [audit] 2026-12-03 — [Random multiplicative functions and derandomization at the vertex λ (route card K)](2026-12-03-random-multiplicative.md) — **located (no-go met; folklore in substance; helper card, audited 3 Dec: 1 error fixed)** — P_x(ε) = Σ_c r_x(c)ε^c with r_x(c) = #{n ≤ x : core(n(n+2)) = c}, a truncated Pell orbit (r ≤ log(2x+2)/log η_c, Var = x + O(√x log²x)); random-Chowla proofs examined (Najnudel 1702.01470v2 Prop. 6.1/6.3 for completely multiplicative ±1; KSX, Chinis–Shala for other models) use only this vertex-free count plus measure steps; vertices +1 and f₋₄ have P_x = x and −x/2 + O(1), while the pretentious χ₋₈ vertex has |P_x| ≤ 4; singling out λ needs the corrected two-point Elliott conjecture at shift 2 (= target; log form is Tao 1509.05422v4, card G); biased interpolation E P_x(t) = Σ(−t)^{ω(core n(n+2))} is o(x) for t < 1 for a parity-blind reason. Seeing parity would need precision about x(log x)^{2 log t} at fixed t, the typical-n scale (card J pattern). Script: 20 PASS, 0 FAIL.
