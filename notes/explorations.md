# Exploration log (newest first)

Each entry: date, session, idea, what was tried, outcome (dead end / inconclusive / promising), why.
"Promising" is not a result: it goes to the ideas ledger (origin "exploration") and needs the usual checks.

## 2026-12-12, Session 101 -- re-tuning the parameters of Lichtman's twin upper-bound method (sieve optimisation)
- Idea (cheap, tied to the active twin upper-bound question): both Lichtman (2023 preprint) and Pascadi (2025) reused
  parameters close to Lichtman's 2021 ones under much stronger level-of-distribution functions, and both say they did
  not fully optimise. Is (7.12) locally optimal for C in Lichtman's Prop. 7.1?
- Tried: a parameter-generic driver around the audited float engines (code/explore/twin_upper_retune.py; finite-difference
  gradient, line scans, pattern search; runs/s101/). Independent re-evaluation at the optimum with different engines
  (code/explore/twin_upper_retune_p1.py). The same search in the refereed 2021 setting without the Wu term
  (code/explore/twin_upper_retune2021.py). Fresh-context audit: notes/twin-upper-retune-s101-audit.md (holds with
  repairs).
- Outcome: **promising** (float only).
  - θ = 0 (Pascadi's input; stated 3.203, method 3.20267): C ≈ 3.19438 at (ρ, τ₃, τ₂, µ, τ₁, ρ′) =
    (0.274, 0.2579, 0.203, 0.203, 0.174, 0.12313). Two engines agree to 3e-6.
  - θ = 7/32 (Lichtman 2023; stated 3.2290, method 3.22905): C ≤ 3.22636 (early-stopped search; one engine).
  - 2021 refereed, without Wu: from 3.30029 to 3.29979 only. The 2021 parameters are near-optimal for the 2021 level.
  - Interval certification at a nearby point: see notes/twin-upper-retune-s101.md and the S101 log entry.
- Why: the stronger 2023 and θ = 0 levels move the optimum (larger τ₁ and τ₃, smaller µ). This trades a bigger Γ₆
  for smaller switched sets.
  - Every hypothesis stated in the sources holds at the new points.
  - One well-factorability condition (G₆: τ₃ + 2τ₁ < ϑ(τ₃)) is satisfied with a thin margin. It is now asserted.
  - An inherited gap in the sources (well-factorability in the µ-corner for µ > 1/5) affects the printed constants
    too.
  - This is not a new method, and it is not a result. Flag (a)/(b) for Jerry; needs outside expert review.

## 2026-12-07, Session 87 -- Sato-Tate angles of elliptic curves at twin primes (automorphic forms / Galois representations)
- Idea (risky, cheap; a field not used in explorations before): if the Hecke eigenvalues a_p(E) at the two members of a
  twin pair were correlated beyond the independent Sato-Tate prediction, a GL2 twist of the twin sum would carry
  structure that a parity-blind sieve cannot see. Expected: no correlation (heuristically, Hardy-Littlewood for GL2 x GL2
  shifted sums along prime pairs); only the CM case is structured.
- Tried: code/explore/sato_tate_twins.py (python3.13 -I, cypari2 + numpy; N = 10^8 in about 9 min, one core) ->
  runs/explore/sato_tate_twins_1e8.out. Curves 11a1, 37a1, 5077a1 (non-CM, ranks 0, 1, 2) and the CM control 32a2
  (y^2 = x^3 - x). Statistics <U1(x_p)U1(x_p')> and <U2 U2> (Chebyshev U_j of x_p = a_p/(2 sqrt p), mean 0, variance 1
  under Sato-Tate) over twins (440 310 pairs), (p, p+6), (p, p+4) and consecutive primes (5 761 450 pairs) up to 10^8.
  Sanity: Hasse bound holds; a_p = 1 + p mod 5 for 11a1 (rational 5-torsion) with 0 violations; overall means of U1, U2
  within 5e-4 of 0.
- Outcome: **dead end.** All 24 non-CM statistics are within 2.8 standard errors of 0; the largest are 11a1 at (p, p+6),
  <U1U1> = -0.00292 (se 0.00107, z = -2.73, Bonferroni-adjusted p ~ 0.15 over 24 tests) and 11a1 on twins, -0.00336
  (se 0.00151, z = -2.2). The CM control behaves exactly as predicted: on twins and (p, p+6) one member is 3 mod 4, so
  a = 0 there and U1U1 = 0 identically, U2U2 = -0.998 (the other member has CM measure, <U2> = +1); on (p, p+4)
  U2U2 = +0.9995.
- Why: the only arithmetic link between a_p and a_{p+2} is through Galois representations mod l (congruences such as
  a_p = 1 + p mod 5), which constrain integers of size sqrt p and give no real-valued correlation at this scale.
  Heuristic / exploratory; nothing to promote. (Started before the 7 Dec review; counts as one of this week's at most two
  explorations.)

## 2026-12-06, Session 84 -- Chebyshev-type races of twin primes in residue classes, and whether prime-power pairs explain them (analytic number theory / prime races)
- Idea (risky, cheap): for primes, Chebyshev's bias comes from prime squares (the passage from psi to pi). The twin
  analogue: if the Lambda-weighted sums sum_{n <= x, n = a (q)} Lambda(n)Lambda(n+2) were unbiased across the admissible
  classes a, the prime-only twin counts would carry a bias of size about sqrt(x) from the pairs (p^k, p^k +- 2) with one
  entry a proper prime power, landing in fixed classes (squares mod q). Test whether the observed class deviations are
  explained by these pairs. Not tried before (grep: no "Chebyshev bias"/"prime race" in notes/explorations.md or the cards).
- Tried: code/explore/twin_race.c (segmented sieve, gcc -O2; 10^11 in about 8 min single-threaded; output
  runs/explore/twin_race_1e11.tsv, 300 log-spaced checkpoints, moduli 4, 5, 7, 8, 11, 12, 13) and
  code/explore/twin_race_analyse.py (/usr/bin/python3 -I, sympy/numpy; 35 s; adds the 4235 prime-power pairs n <= 10^11;
  output runs/explore/twin_race_1e11_analysis.out, which also holds an ad hoc null comparison). Check: total twin count
  224 376 047 pairs with p >= 5, plus (3, 5), = 224 376 048 = the known pi_2(10^11) (exact match).
- Outcome: DEAD END for the hypothesis (Computed, exploratory). On the log scale 10^6..10^11 the mean class deviations
  of sum log p log(p+2), in units of sqrt(x), are a few units (e.g. q = 13: class 10 at +5.2 and in the lead at 99% of
  checkpoints, class 2 at -3.4; q = 4: p = 1 (4) ahead at 75%), while the prime-power prediction is only about 0.2-1.7
  units and the Lambda-full sums deviate just as much as the prime-only ones. So no bias is visible beyond the
  fluctuations, and the prime-power mechanism, though present, is about 3 to 15 times smaller than the observed deviations at
  10^11. Side observation (Heuristic, not promising): the rms spread of the counts over classes is about 0.34-0.63 of
  the random-label null sqrt(pi_2/k) (medians over x >= 10^8), i.e. twins split over classes more evenly than random
  labels, as primes do (where the ratio is about 1/sqrt(log x)). Long leads (99%) are expected from the strong
  correlation of the counts across scales; no significance test was made. Nothing here bears on parity or on twin
  primes beyond Hardy-Littlewood equidistribution, which all admissible classes share.

## 2026-12-05, Session 82 -- Sum-product statistics (|T+T|, |T*T|, additive energy) of the twin-prime set (additive combinatorics)

- **Idea.** Sum-product phenomena say a set cannot be both additively and multiplicatively structured. Is the set T of
  lesser twin primes visibly more (or less) structured than random subsets of the primes of the same size? If T carried
  additive structure beyond its local (small-prime) constraints, that would be a handle no sieve sees.
- **Tried.** code/explore/sumproduct_twins.py 200000 20 5 13 47 199 (/usr/bin/python3 -I, numpy; 2 min 42 s; .out).
  T = lesser twins in (3, 2e5], |T| = 2159. Nulls: 20 random subsets of {p ≡ 5 mod 6} of size |T|, weighted 1/log p;
  then the same from the pools {p ≡ 5 mod 6 : p+2 has no prime factor <= z}, z = 5, 13, 47, 199 (local structure matched).
- **Outcome: dead end.** Additive energy E(T)/|T|^3 = 0.0525 vs 0.0439 ± 0.0005 for the plain null (z-score 17), but the
  excess is local: against the z-rough nulls the z-scores are 5.6 (z = 5), −1.1 (13), −3.0 (47), −1.1 (199). The plain null
  misses the mod-5 (and higher) restriction p ≢ 0, 3 (mod 5); once p+2 is sieved by primes up to 13 the excess is gone.
  |T+T|/|T|^2 agrees with every null (|z| <= 1.2). The product statistic carries no information: products of two primes
  are distinct by unique factorisation, so |T*T| = |T|(|T|+1)/2 for every set of primes (its printed "z" is meaningless; the
  script divides by sd = 0 → 1). Control (P5 ∩ 1 mod 5, first |T| elements): energy 0.2249, as an AP-like set should.
- **Why.** Additive statistics of T at this scale are determined by its local densities (singular series), the same
  information the sieve already uses; the multiplicative side is trivial for subsets of primes. Caveats: one X, 20 trials;
  the z = 199 pool (2379) is barely larger than |T|, so its null has little variance. Heuristic / exploratory.

## 2026-12-04, Session 79 -- Linear complexity profiles over F_2 of lambda(p+2) along primes (coding theory / stream-cipher pseudorandomness)
- **Idea.** A field not used before: linear complexity (Berlekamp-Massey) over F_2, the standard pseudorandomness test
  for keystreams. It detects hidden F_2-linear recurrences, which neither block entropy (S43) nor the residue classifier
  (S76) tests. If the bits b_k = (1 - lambda(p_k + 2))/2 along consecutive primes had a linear complexity profile far
  from N/2, that would be a global (non-local) structure in the parity of p + 2.
- **Tried.** code/explore/linear_complexity_lambda.py 30000 (/usr/bin/python3 -I, standard library; 3.7 s; .out) and
  code/explore/linear_complexity_forced2adic.py (controls; .out). Sequences of length 30,000: lambda(p_k+2) along primes,
  lambda(n), lambda(n)lambda(n+2), the twin indicator along primes; negative control i.i.d. bits; positive control the
  quadratic-residue indicator mod 1009 (period 1009).
- **Outcome: dead end (with one side observation).**
  - lambda(p_k+2) along primes: L_N = 15001, max |L_k - k/2| = 6.5, versus 7.5 for i.i.d. bits: random-like. Same for
    the twin indicator (7.0). Positive control detected (L_N = 504, i.e. saturates below the period).
  - Side observation (Computed): lambda(n) and lambda(n)lambda(n+2) along n have an almost perfect profile,
    max |L_k - k/2| = 1.0, with jumps of height <= 2 (random: up to 15). The controls show why: every sequence with
    b_{2n} = b_n + 1 (random bits on odd n) has max deviation 1.0, and so does every random completely multiplicative
    +-1 function with f(2) = -1; with b_{2n} = b_n instead, the deviation is 8-9 (random-like). So the effect is forced by
    the single 2-adic identity lambda(2n) = -lambda(n) (a Wang-Massey-type characterisation; likely folklore in coding
    theory; not proved here, source not found in a short search of Li's survey arXiv:2405.08479v4).
  - lambda(n)lambda(n+2) in bits is b_n XOR b_{n+2}: an F_2-linear filter of b (Proved here, trivial). So every F_2-linear
    test sees the two-point product only through one-point data: linear complexity is blind to the twin correlation.
- **Why.** Parity-blind by construction: over F_2, products of signs become sums, so linear-complexity statistics of
  two-point products reduce to those of lambda itself, which are fixed by local (2-adic) structure. Nothing to promote.

## 2026-12-03, Session 76 -- Can a learned classifier predict lambda(p+2) from the residues of p? (statistical learning)
- **Idea.** A field not used before: supervised learning. A sieve sees only local data, i.e. residues of p. If any function
  of finitely many residues predicted the parity λ(p+2) better than chance, that would be a local parity signal. The
  parity heuristic says that no such signal exists.
- **Tried.** code/explore/lambda_shifted_prime_learn.py (/usr/bin/python3 -I, numpy; 27 s; .out).
  - Data: 664,577 primes 5 ≤ p ≤ 1e7; train on p < 5e6, test on 5e6 < p ≤ 1e7.
  - Features: 357 one-hot residues of p mod q for primes q ≤ 47, and mod 8, 9, 25.
  - Model: L2-regularised logistic regression.
- **Outcome: dead end.**
  - Test accuracy 0.49931 against a majority baseline of 0.50002: a gain of −0.80 s.e.
  - Control C1, the same model on permuted training labels: +0.99 s.e.
  - Positive control C2, the local target "3 | p+2 or 5 | p+2": learned perfectly (accuracy 1.000, +435 s.e.).
  - Conditional means of λ(p+2) by p mod 3, 5, 7, 8: all within 2.5 s.e. of 0. The largest is p ≡ 1 mod 8 at −2.5 s.e.,
    one of 16 cells, so not significant after multiple testing.
- **Why.** Consistent with the parity heuristic, and with the fact that a residue condition on p fixes only the local
  factors of p + 2, not the parity of its large prime factors. Expected; cheap; nothing to promote.

## 2026-12-02, Session 73 -- Integer-valued Beurling generalized primes with prescribed twin counts (Beurling generalized primes)
- **Idea.** A field not used before: Beurling systems. If a set P of integers has pi_P(x) = li(x) + O(1) and its
  multiplicative closure (counted with multiplicity) has N_P(x) = A x + O(x^{1/2}) (an RH-quality "PNT-level" package),
  is the twin count #{p <= x : p, p+2 in P} constrained at all? If not, no argument using only Beurling-type counting
  information (pi and N asymptotics, even with square-root error terms) can reach twins.
- **Tried.** code/explore/beurling_twins.py 1e7 (python3.13 -I with numpy; 13.8 s; .out). Six integer-valued systems
  up to X = 1e7: Z (true primes; sanity check N(x) = floor(x) exactly), greedy "rounding" systems G_all, G_4Z (only
  multiples of 4), G_notwin (all n, skip n if n-2 taken), G_pairs (take n, n+2 together), and a Cramer random system
  R_all (P(n in P) = 1/log n, seed 1). Greedy systems: |pi_P(x) - li(x)| <= 0.7 at all checkpoints; for every system
  max_{1e4 <= x <= 1e7} |N_P(x) - A x|/sqrt(x) <= 1.05 (A fitted: 0.81, 0.34, 0.77, 0.69, 1.14). Twin counts at 1e7, in
  units of x/log^2 x: Z 1.43 (2C_2 = 1.32 with the usual slow convergence), G_all 4 twins total, G_4Z 0, G_notwin 1
  twin total, G_pairs 8.06 and growing like (log x)/2 (twins ~ pi_P/2), R_all 1.08 (Cramer constant 1, no singular
  series). G_notwin and G_pairs are also equidistributed mod every q <= 30 (max |q * share - 1| <= 0.025 on
  (X/100, X]), so even "level of distribution at small moduli" does not constrain them; G_4Z is the congruence-type
  extreme.
- **Outcome: dead end** (Heuristic / exploratory). With matching pi- and N-asymptotics (numerically square-root
  error, not proved here) the twin count can be 0, about 1 (random), or of order x/log x. So the twin conjecture is
  not a consequence of Beurling-type counting data, numerically confirmed but expected: the Beurling axioms use only
  order and multiplication, and "p + 2" is additive structure they never see. Even equidistribution mod small q does
  not help (G_notwin). What distinguishes Z is the additive-multiplicative coupling (sieve local densities, Type I/II
  sums over the same integers), which is exactly where the project already works. No literature claim is made; the
  Diamond-Montgomery-Vorhauer random-Beurling-prime construction was not opened and is not cited.

## 2026-12-01, Session 70 -- Signs of natural permutations of Z/n as parity detectors (combinatorics of permutations / Zolotarev-Frobenius)
- **Idea.** Over F_q[T], Pellet's formula writes mu(f) as the sign of Frobenius permuting the roots of f. Over Z, the
  nearest "sign of a canonical permutation attached to n" is Zolotarev-Frobenius-Lerch: sign(x -> a x on Z/n) is the
  Jacobi symbol (a|n). Is there any natural permutation of Z/n or (Z/n)^* whose sign tracks lambda(n) or mu(n), i.e.
  a "Pellet formula over Z" of permutation type? (Different from S41, which tried base-p digit polynomials.)
- **Tried.** code/explore/permutation_signs.py 20000 (/usr/bin/python3 -I, standard library; 154 s; .out):
  family x -> a x on Z/n (a = 2, 3, 5, -1), inversion and x -> x^k (k = 3, 5, 7, when gcd(k, phi(n)) = 1) on (Z/n)^*,
  odd n < 20000. 55,265 checks, 0 failures: Zolotarev-Lerch sign = Jacobi(a|n) for every n and a; the product rule
  sign(s x t on A x B) = sign(s)^|B| sign(t)^|A| (200 random cases); sign(inversion on (Z/p)^*) = (-1)^((p-3)/2);
  and every unit-group permutation has sign +1 whenever omega(n) >= 2; a negative control ("sign(inv) = mu") fails as it must.
- **Why (Proved here, elementary, possibly folklore).** Under CRT a coordinatewise permutation of
  (Z/n)^* = prod (Z/p^e)^* has sign prod sign(s_p)^(|rest|), and every |(Z/p^e)^*| is even for odd p, so the sign
  is +1 once omega(n) >= 2. On Z/n (odd factor sizes) the sign of x -> a x is multiplicative in n, giving a Dirichlet
  character (Jacobi), so sum lambda(n) sign(n) = o(x) and carries no parity information. The apparent correlations in
  the .out (+0.27 to +0.44 for the unit-group signs on omega >= 2) are just the mean of lambda over the selected n
  (sign is identically +1 there); the a-multiplication rows are character sums (|mean| < 0.02).
- **Outcome: dead end.** Signs of CRT-compatible permutations are either characters or trivial. A permutation sign
  equal to lambda(n) would have to mix the prime factors non-coordinatewise, i.e. "know" the factorisation, which is
  the whole difficulty. The F_q[T] analogue works because Frobenius is a single global permutation of the roots of f;
  Z has no such object (consistent with S41 and with the Session 70 function-field route card).

## 2026-11-30, Session 67 -- Digital sign functions (Thue-Morse, Rudin-Shapiro) along twin primes (combinatorics on words / automatic sequences)
- **Idea.** Mauduit-Rivat-type theorems control digital functions along the primes; a digital sign g with g(p)g(p+2)
  correlated with twin structure would be a parity-type target of a new kind. Is t(p)t(p+2) (Thue-Morse) or
  r(p)r(p+2) (Rudin-Shapiro) along twins anything but a 2-adic local statistic?
- **Tried.** Proved here (elementary): adding 2 to n flips exactly the bits 1..R+1, where R is the number of trailing
  ones of n >> 1, so t(n)t(n+2) = (-1)^{R+1} depends only on n mod 2^{R+2}; likewise r(n)r(n+2) depends only on the bits
  up to the end of the carry chain. Hence both correlations are averages of a function of n mod 2^k (up to a tail of
  mass 2^{-k}), i.e. determined by the distribution of twins in odd classes mod 2^k (a level-of-distribution question,
  parity-insensitive). Local prediction (uniform odd classes): TM = -1/3 exactly in the limit, RS = 0.
  Script code/explore/digital_twins.py 1e8 (python3.13 -I with numpy; 3.7 s; .out): 440,311 twin pairs p <= 1e8:
  TM -0.33380, RS +0.00032; all primes TM -0.33331, RS +0.00007; odd mod 2^20 TM -0.33333, RS 0. Agreement within
  ~1.5 standard errors (1/sqrt(440311) ~ 0.0015). Control t(p)t(3p) (not carry-local): twins -0.0036 vs odd +0.0003
  (about 2.4 standard errors; inconclusive, not pursued).
- **Outcome: dead end.** Digital correlations at a fixed shift reduce to the 2-adic distribution of twins, which is
  local (Type I) information; they carry no parity information. Non-local digital twists (t(p)t(3p)) are a Mauduit-Rivat
  question for twins, as hard as twins. Possibly folklore.

## 2026-11-29, Session 64 -- Genus theory and Redei 4-ranks of Q(sqrt(n^2-1)) as a parity detector (algebraic number theory)
- [Update 5 Dec, Session 81] Followed up as parity route card O (notes/parity-attempts/2026-12-05-class-groups-richaud-degert.md, audited): the identity "2-rank = omega(D) - 1" holds for the wide class group; the narrow 2-rank is omega(d0). Classification unchanged (no route).
- Idea: a field not tried before. Twin primes p, p+2 are the n = p+1 for which the discriminant-type number
  D = n^2 - 1 = (n-1)(n+1) has exactly two prime factors. Genus theory ties omega(D) to the 2-rank of the narrow class
  group of Q(sqrt D), and Fouvry-Kluners-type methods control 4-ranks (Redei symbols) through bilinear sums of
  Legendre symbols (p|q) over factorisations D = D_1 D_2, i.e. through genuinely bilinear (Type II-like) structure.
  Question: could class-group statistics along the family D = n^2 - 1 carry parity information that sieve
  axioms do not?
- Tried (cheap, ~30 min; code/explore/genus_twins.py, /usr/bin/python3 -I, 1.9 s, output .out):
  (1) for squarefree D = n^2 - 1, n even, n < 2e6 (645,306 cases): lambda(D) = (-1)^omega(D) in every case (a
  tautology for squarefree D, run as a sanity check): the genus count 2^(omega(D)-1) carries exactly the parity of
  Omega(D) and nothing more, so the 2-rank IS the parity problem, restated;
  (2) for twin primes p < 2e6 the Redei-relevant symbols ((p|p+2), (p+2|p)) are single-valued on each class p mod 8
  ((1,1) for p = 1, 7; (-1,-1) for p = 3, 5), as reciprocity predicts ((p+2|p) = (2|p)). Control: for (p, p+6) the
  pair is not determined by p mod 8 (it also depends on p mod 3), as expected.
- Outcome: **dead end** (Heuristic / exploratory). The 2-rank is omega(D) - 1 by definition-level genus theory, so it
  repackages the parity question without adding information; the 4-rank on twin discriminants is a congruence
  condition mod 8, so it cannot single out D with omega(D) = 2 among D with omega(D) even. The bilinear structure in
  4-rank theorems lives in sums over all factorisations of D, which presuppose knowing the factors: it is source-side
  structure of D, not a way to detect that D has few factors. Nothing promoted to the ideas ledger.

## 2026-11-27, Session 60 -- Twin primes and the decidability of Presburger arithmetic with primes (mathematical logic)
- Idea: a field not tried before. The twin prime conjecture is a single sentence of FO(N; <, P) (successor is definable
  from <). Bateman-Jockusch-Woods (1993) showed that Dickson's conjecture makes FO(N; <, P) decidable, and Nieuwveld
  (arXiv:2611.32977v1, 24 Nov 2026) has just proved FO(N; +, P) undecidable unconditionally, via Hildebrand-Maier's
  positive-measure set of limit points of normalised consecutive gaps and "arbitrary permutations" of the differences
  p_i - q_i between two blocks of consecutive primes. Question: does the two-block device, or the logic side, give any
  handle on small gaps or on parity?
- Tried: read the abstract, Section 1 and the closing remarks of the PDF (SHA-256 41ad9a8a...ee6bba; pp. 1-2 and the last
  page; Literature at that depth only). Checked where gaps enter: only at scale lambda log p (Hildebrand-Maier), never at
  fixed size; the paper itself says (p. 1) that an unconditional proof of the decidability of FO(N; <, P) "would
  effectively settle the twin prime conjecture", and it expects the existential fragment of FO(N; +, P) to be decidable
  under Dickson.
- Outcome: dead end. Why: (1) the logic gives equivalences, not proofs: a decision procedure would decide the TPC
  sentence but nobody has one, and undecidability of the full theory says nothing about a single Pi_2 sentence;
  (2) the two-block permutation lemma works with normalised gaps, where small gaps (normalised limit point 0) are
  already known from GPY, and it gives no control at a fixed difference 2, which is exactly where parity bites;
  (3) the bounded-gaps theorem is itself a true Pi_2 sentence "for all N there is x > N and d <= 246 with P(x), P(x+d)",
  so the logical form adds no new information. One sentence for connections.md at most. Heuristic / exploratory only.

## 2026-11-26, Session 57 -- Twin primes inside the Friedlander-Iwaniec thin set n = a^2 + b^4 (thin parity-breaking sets)
- Idea. Friedlander-Iwaniec break parity for primes in the thin set {a^2 + b^4} because n = N(a + i b^2) gives
  bilinear structure in Z[i]. Is the pair (n, n+2) special inside this set (a thin set where twins are over- or
  under-represented would suggest a model problem with extra structure)?
- Tried. code/explore/fi_thin_twins.py 1e9 3000 (/usr/bin/python3 -I; 62 s, numpy sieve to 1e9; .out): counted
  (a, b) with a^2 + b^4 <= X and n, n+2 both prime, against a Bateman-Horn-type prediction with the local densities
  of (a, b) mod p (twin singular series 2.2652 over p <= 3000; single-prime 1.2703).
- Outcome: dead end. Ratios actual/predicted: primes 1.0045, 1.0018, 1.0035 and twins 1.018, 0.988, 0.997 at
  X = 1e7, 1e8, 1e9 (29,965 twin values at 1e9). Twins sit in the thin set at exactly the heuristic rate.
- Why. n + 2 = a^2 + b^4 + 2 is not a norm form, so the Z[i] factorisation that gives FI their Type II sums says
  nothing about n + 2. The pair problem in the thin set is no easier than twins in general (it is a twin problem
  on a sparser set). Heuristic / exploratory only; no negative control beyond the single-prime ratio.

## 2026-11-25, Session 54 -- Fixed small q, growing n: is the F_q[T] twin count uniform in n? (function fields)
- Idea: the large-q theorems (Bary-Soroker, Bender-Pollack, Carmon-Rudnick; route card 2026-11-21-large-q-pellet.md) give
  relative errors O_n(q^{-1/2}), non-trivial only for q > (2n-3)^2. Risky question: at fixed q = 3, 5, 7 and growing n, does
  E(q,n) = N_2/HL - 1 behave like q^{-1/2} times something growing in n (a measurable failure of "large q" at fixed q), or
  is it n-uniform; is a threshold near q ~ (2n-3)^2 visible? Same for C(q,n) = q^{-n} sum_{deg f = n} mu(f) mu(f+1).
- Prediction (derived here from local densities, no source opened): HL = S(q) q^n / n^2, S(q) = prod_P (1 - 1/(|P|-1)^2)
  (= 0.396104, 0.709544, 0.812706 for q = 3, 5, 7); also Psi_2 = sum Lambda(f) Lambda(f+1) against S q^n.
- Tried: code/explore/ffq_twin_uniformity.py q nmax nbrute (/usr/bin/python3 -I; numpy sieve by irreducibles of degree
  <= n/2; helper-written). Built-in checks: irreducible counts = (1/n) sum mu(d) q^{n/d}, #squarefree = q^n - q^{n-1},
  sum mu = 0, brute-force factorisation for small n. Ranges q = 3, n <= 16; q = 5, n <= 11; q = 7, n <= 9 (q^n <= 4.9e7),
  plus q = 11, n <= 7 and q = 13, n <= 6; about 50 s, max RSS 1.3 GB; output code/explore/ffq_twin_uniformity.out.
  Coordinator re-check with a separate brute-force script (python-flint factor over all monic f): N_2 and sum mu(f)mu(f+1)
  agree at (q,n) = (3,8), (3,9), (5,8), (7,5) (36/51, 105/-33, 4325/-4265, 560/392).
- Outcome: DEAD END for the question as posed. E shrinks with n at each q: |E| <= 0.016 for q = 3, n >= 13; +0.0087 at
  (5,11); -0.011 at (7,9), far below q^{-1/2} (0.58, 0.45, 0.38); |N_2 - HL| <= 0.73 q^{n/2} for n >= 4, consistent
  with HL plus a square-root error, though not Poisson (z = (N_2-HL)/sqrt(HL) reaches +4.7 at (5,11), -7.2 at (7,9));
  |C| q^{n/2} <= 11 throughout. Nothing changes near q ~ (2n-3)^2.
- Why: at fixed q the twin count follows HL numerically as well as over Z; the difficulty is in the proof (the
  Weil-per-slice step gives no saving at fixed q), not in anything the data can see. Side remark (elementary, not
  pursued): C(q,2) = -1/q and C(q,4) = -1/q^2 for all q tested; C(q,3) = 0 for q = 3, 5, 11 but not for q = 7, 13.
  Heuristic / exploratory only.

## 2026-11-24, Session 51 -- Where do twins sit in Lichtman's typical/exceptional split? (reading-based, cheap)
- Idea: Lichtman (arXiv:2611.28392v1, news of this run) gets savings L^{-(1/2-eps)} for sum mu(p+2) and L^{-(1-eps)} for
  sum mu(n)mu(n+1). Is there a structural reason for these exponents, and does the split say anything new about the parity
  obstruction for twins (e.g. a route to savings that would be in tension with twin counts)?
- Tried: read his Section 2 (pp. 3-4). He splits [exp(L^alpha), exp(L^beta)], 0 < alpha < beta < 1/2, into B ~ (beta-alpha)
  log L/log 2 intervals (y, y^2]; n is typical if >= 3k intervals contain a prime factor of n. The typical parts get
  O(X L^{-A}) by a Vaughan decomposition of mu (his (2.4), (2.6)); the exceptional parts are bounded trivially by a sieve:
  sum E(n) <= X L^{-(beta-alpha)+o(1)}, sum E(n)E(n+1) <= X L^{-2(beta-alpha)+o(1)} ((2.3), p. 4). With beta -> 1/2 these are
  exactly the two exponents. Observation (elementary): if p and p+2 are both prime with p > exp(L^beta)^2, then p+2 has no
  prime factor in the window, so every twin pair lies in the exceptional set, and there mu(p+2) = -1 identically: the twins
  contribute -pi_2(X) ~ -2C_2 pi(X)/L to sum mu(p+2), a signed piece of size L^{-1} relative to pi(X).
- Outcome: dead end (explained). The exponents are the trivial bounds on the exceptional sets, capped by his choice beta < 1/2 (p. 3; we did not
  check where the proof needs it). The twin contribution (relative size L^{-1}) is below the cap
  L^{-1/2}, so the method's structure is not in tension with parity at its current strength. Any saving beyond the
  exceptional density needs cancellation inside the exceptional set with sign, which is where the twin pairs live:
  the parity problem itself. Nothing new; the observation is probably implicit in the paper. Heuristic / exploratory.
- Follow-up for research runs (not an exploration): compare his Prop. 7.1 (Type II with one rough variable) with our
  P1-P3 location of LWW's parity-breaking step.

## 2026-11-23, Session 49 -- Hardy-Littlewood prediction for the twin short-interval variance (follow-up to S48)
- Idea: S48 measured Var/Mean of twin counts in blocks of length H near 1e9 and fitted a slope 0.51 in log H, against a
  rough guess of about 0.19; is the measurement explained by the 4-point singular series S({0,2,h,h+2}), or is the code
  (or something else) off?
- Tried: code/explore/twin_variance_prediction.py (/usr/bin/python3 -I; < 1 s; .out). Model: Var = E + 2 sum_{h<H}
  (H-h)(S4(h) - S2^2)/L^4, E = H S2/L^2, S2 = 2 C_2, S4 = S({0,2,h,h+2}) as an Euler product to 10^6 (S4 = 0 for odd h
  and for h = 2), L = log(0.75e9). Sanity: the mean of S4 over even h <= 2^18 is 1.9997 S2^2 (average S2^2 over all h).
- Result: the predicted ratio matches the S48 measurement to within 3% of the deficit for 64 <= H <= 2^13 (e.g.
  H = 1024: predicted 0.8946, measured 0.8923) and within 15% up to H = 2^18; the same fit as S48 gives slope 0.486
  (measured 0.513). The quantity (1/H) sum_{h<H}(H-h)(S4 - S2^2) behaves like -a(H) log H with a(H) increasing from 3.8
  (H = 2^8) to 6.0 (H = 2^18), so the effective slope is not a constant times 1/L; S48's rough "3 S2" guess was wrong.
- Outcome: dead end (puzzle explained): the measurement is what the Hardy-Littlewood singular series predicts; the code
  of S48 is consistent. Not pursued: the asymptotic of the singular-series average (possibly in the literature; no
  search done). Heuristic / exploratory only; not for a paper.

## 2026-11-23, Session 48 -- Short-interval variance of twin-prime counts (Montgomery-Soundararajan-type statistics)
- Idea: for primes, Montgomery-Soundararajan (heuristic, from Hardy-Littlewood with uniformity) predict that the variance
  of prime counts in intervals of length H near x falls below the Poisson value: Var/Mean ~ 1 - (log H - B)/log x with
  B = 1 - gamma - log(2 pi) = -1.415. Does the twin count show the same deficit, and with which slope? A naive guess is
  "one deficit per linear form" (slope 2). A different slope would say something about how the 4-point singular series
  S({0,2,h,h+2}) average, the input any short-interval twin statement needs.
- Tried: code/explore/twin_short_variance.py [X] (/usr/bin/python3 -I; ~30 s and ~1.5 GB at X = 1e9; .out). Blocks of
  length H = 2^4..2^18 in (X/2, X]; ratio = mean((count - HL expectation)^2)/mean(expectation), with the expectation
  sum 1/log n (primes) and sum 2 C_2/log^2 n (twins); fit (1 - ratio) log x = c log H - c B over 64 <= H <= 2^14.
  (A first version without detrending was wrong for large H: the 1/log n drift dominated. Fixed.)
- Result: primes (control): c = 1.001, B = -1.400 at X = 1e9 (c = 0.958, B = -1.72 at 1e8): M-S reproduced to three
  digits. Twins: c = 0.513, B = 2.45 at 1e9; c = 0.514, B = 2.02 at 1e8. The slope is stable and close to 1/2, not 2;
  the constant B is not stable yet.
- Outcome: inconclusive (curiosity), with a scaling puzzle. A first heuristic: Var = H S_2/log^2 x
  + 2 sum_{h<H} (H-h)(S({0,2,h,h+2}) - S_2^2)/log^4 x with S_2 = 2C_2, so any singular-series deficit of size a H log H
  gives ratio 1 - (2a/S_2) log H/log^2 x, a SECOND-order effect (one more 1/log x than for primes); if, as a rough guess,
  each of the three forms h, h-2, h+2 contributes like the prime case, then 2a/S_2 ~ 3 S_2, i.e. fitted c ~ 3 S_2/log x
  = 0.22 at 1e8 and 0.19 at 1e9. The data give c = 0.51 at both, with no visible 1/log x decay. So either lower-order
  terms of the 2-point densities dominate at this size, or the rough guess is wrong. I have not done the singular-series
  computation properly and have not searched the literature. Unweighted counts, one range, two
  values of X. Nothing here bears on the parity barrier. Possible later test (cheap): derive the predicted slope from
  the singular-series average and compare; if it is not 1/2 that is a red flag for the code, not a discovery.
  Heuristic / exploratory only; not for a paper.

## 2026-11-23, Session 47 -- Fourier uniformity of lambda(p+2) along the primes (harmonic analysis / large sieve)
- Idea: the claimed theorem of Lu-Wang-Wu (arXiv:2610.20242, Claimed) is the zero-frequency statement
  sum_p mu(p+2) = o(pi(x)). Its natural strengthening is uniformity in a twist e(alpha p): is
  S(alpha) = sum_{p<=X} lambda(p+2) e(alpha p) small for every alpha, or does lambda(p+2) have spikes, at rationals a/q
  (biases of lambda(p+2) in classes p mod q) or elsewhere? A spike would be structure a parity-sensitive argument could
  use; its absence is what a Chowla-along-primes heuristic predicts.
- Tried: code/explore/shifted_prime_fourier.py [X] [log2M] (/usr/bin/python3 -I; 50 s at X = 1e8, M = 2^27, ~5 GB; .out).
  One real FFT over the grid alpha = j/M; |S|/sqrt(pi(X)) compared with two controls on the same prime support (i.i.d.
  signs; lambda(p+2) permuted). X = 1e8, 5761454 odd primes: sum lambda(p+2)/pi = -0.000052 (-0.12 sqrt(pi)).
  Max |S|/sqrt(pi) over the grid: target 4.39, i.i.d. 4.12, permuted 4.36 (random-model scale sqrt(log(M/2)) = 4.25);
  medians 0.833 / 0.832 / 0.833; the largest values at a/q, q <= 30, are below 2 for the target (7/15: 1.99) and up to
  2.45 for the controls. The unsigned 1_P has |S(1/2)| = pi(X) and |S(1/3)| = 0.45 pi(X), as it should.
- Outcome: dead end (as a search for structure). At this size lambda(p+2) is Fourier-indistinguishable from random signs
  on the primes, at every frequency of the grid, including the major arcs. This says nothing about o(pi(x)) bounds
  (any sup-norm statement at X = 1e8 is a sqrt-scale observation), and it is no evidence for or against LWW.
  Heuristic / exploratory only; not for a paper.

## 2026-11-23, Session 46 -- The dilation second moment behind the Katai-BSZ route card (probabilistic models / Hardy-Littlewood)
- Idea: the growing-range Katai-Bourgain-Sarnak-Ziegler argument for sum lambda(p+2) (route card
  notes/parity-attempts/2026-11-23-katai-bsz-dilation.md) needs the pair-averaged mean-zero correlations
  C0(p1, p2) = (1/M) sum_m F0(p1 m) F0(p2 m), F0 = Lambda(n-2) minus a W-model, to be small on average over a family of
  dilations. Is there an unexpected bias (structure beyond Hardy-Littlewood) in this average?
- Tried: `code/explore/dilation_second_moment.py [X]` (/usr/bin/python3 -I; ~2 min and ~3 GB at 1e8; output `.out`):
  all 136 pairs of primes in [3, 61], models G_w for w = 13, 31, 61, at X = 1e7 and 1e8.
- Outcome: **inconclusive (consistent with Hardy-Littlewood plus w-truncation)**. At 1e8 the mean C0 is -0.031, -0.0145,
  -0.0075 for w = 13, 31, 61 (sd 0.037, 0.010, 0.009): roughly halving as w doubles, as a truncation bias of order 1/w
  would. It is about 2.5 times the crude prediction -sum_{l > w} 1/(l-1)^2 (-0.018, -0.006, -0.003); the extra part is
  not explained here (finite-X effects of the log weights and, for w = 13, 31, the cross-term factor p/(p-1) for pairs
  with p > w found by the audit of the route card, which this mean mixes in). No unexpected structure. Heuristic /
  exploratory; proves nothing.

## 2026-11-22, Session 45 -- Dispersion of twin primes in residue classes to large moduli (Barban-Davenport-Halberstam / Montgomery-Hooley type)
- Idea: Montgomery-Hooley says that primes are under-dispersed in residue classes mod q (Lambda-weighted variance
  X log q against X log X for independent placement). Do twin primes show the same under-dispersion, a different law, or
  structure (a jump near q ~ X^{1/2})? A level-of-distribution question for the twin set, seen through its variance.
  Cheap, expected to be uninformative.
- Tried: `code/explore/twin_dispersion.py [X]` (/usr/bin/python3 -I; 10 s and ~1 GB at X = 1e8; output `.out`):
  chi-square dispersion ratios D1(q) (primes, q - 1 classes) and D2(q) (twin pairs, the q - 2 admissible classes)
  averaged over up to 40 primes q in [Q, 1.1 Q], Q = 100 ... 1e5, at X = 1e7 and 1e8.
- Outcome: **inconclusive (curiosity)**.
  - Both are under-dispersed and both ratios increase with q. Primes: D1 = 0.13 ... 0.52 at X = 1e8, roughly
    l - 0.1 with l = log q / log X. (A first docstring said 1 - l; the data showed that was backwards; corrected.)
  - Twins are much closer to Poisson: D2 = 0.54 ... 0.86. This is close to the crude guess 1 - (1 - l)^2
    (0.44 ... 0.86 at 1e8; 0.49 ... 0.92 at 1e7), with D2 above the guess at small q.
  - No jump near q ~ X^{1/2} (X^{1/2} = 1e4 at 1e8). Nothing derived: the guess has no derivation, and a
    Hardy-Littlewood computation of the twin variance (four-point correlations at shifts that are multiples of q) was not
    done. Literature on Barban-Davenport-Halberstam for prime k-tuples not searched. No bearing on parity. Heuristic /
    exploratory.

## 2026-11-22, Session 44 -- Is the Liouville bias on the dimension-ladder targets a function of kappa alone? (probabilistic models / Kubilius model)
- Idea: the Session 43 card measured the share of lambda(p+2) = +1 on targets "every prime factor of p+2 in Q_H"
  (H < (Z/q)^* of index m, dimension kappa = 1 - 1/m) for one H per kappa, and read the trend as a function of kappa.
  Test whether the bias depends on kappa only, by realising the same kappa with several (q, H). Cheap, expected to fail.
- Tried: `code/explore/kappa_universality.py [X]` (/usr/bin/python3 -I; ~40 s and ~2 GB at X = 1e8; output `.out`):
  12 cases (m = 2: q = 3, 5, 7, 13; m = 3: q = 7, 13, 19, 31; m = 4: q = 5, 13, 17, 29; H = the m-th powers).
- Outcome: **inconclusive (curiosity; no bearing on twins)**.
  - kappa alone does NOT determine the bias: at kappa = 3/4 the + share runs from 0.284 (q = 17) to 0.445 (q = 13);
    at kappa = 1/2 from 0.418 to 0.478. The spread within one kappa exceeds the gap between kappa's.
  - The dependence on (q, H) is almost entirely local. With the exact local factors e_l = E[(-1)^{v_l(p+2)}] =
    1 - 2l/(l^2 - 1) over the odd allowed primes l <= 1e6, the ratio mean(lambda) (log X)^{2/m} / (prod e_l (log 1e6)^{2/m})
    is -1.03 to -1.19 in all 12 cases (mean about -1.12), across the three values of kappa. A first try with
    exp(-2 sum 1/l), including l = 2 (which never divides p + 2), left 4 cases off by factors 2-3; recorded in the script.
  - So, empirically, mean lambda(p+2) on T_H is about -1.1 times the Kubilius (independent local factors) product up to X,
    with no visible kappa-dependence of the constant at X = 1e8. A Selberg-Delange computation would predict a
    kappa-dependent Gamma-ratio factor (-0.50, -0.66, -0.74 for delta = 1/2, 1/3, 1/4) together with other
    kappa-dependent factors; whether they cancel was not worked out. Not promising for anything twin-related: the twin endpoint has
    no allowed primes and mean exactly -1 by definition. Heuristic / exploratory.

## 2026-11-22, Session 43 -- Block entropy of the signs lambda(p+2) along consecutive primes (ergodic theory / entropy)
- Idea: Tao's entropy-decrement argument and the Frantzikinakis-Host theory of Furstenberg systems describe
  lambda through the entropy of its sign blocks. Along the primes, Chowla-type heuristics predict that
  e_j = lambda(p_j + 2) behaves like fair coin flips. Any deficit in the conditional block entropy h_L at
  some block length L would be unexpected local structure tying consecutive shifted primes together.
  Gaps of 2 are one source of correlation: when p_{j+1} = p_j + 2, e_j = -1. Risky and cheap; expected to fail.
- Tried: `code/explore/shifted_prime_sign_entropy.py [X]` (/usr/bin/python3 -I; 7 s and ~1.5 GB at X = 1e8; output
  `.out`). It computes Miller-Madow corrected h_L for L <= 16 on the 5,761,454 odd primes up to 1e8, with
  three controls: the same sequence shuffled, i.i.d. coin flips with the same mean, and lambda(n) on consecutive integers.
- Outcome: **dead end**. The mean of lambda(p+2) is -0.00005.
  - For L <= 8, h_L - h_L(shuffled) lies within 1e-6.
  - For 9 <= L <= 16 the difference lies between -3.4e-5 and +1e-6. That is the finite-sample bias scale (2^L
    cells out of 5.8e6 samples), and the lambda(n) control drifts by similar amounts (h_14 = 0.999960 for lambda(n) against 1.000019 for i.i.d.).
  - The lag autocorrelations at lags 1-10 are at most 5e-4 in absolute value, against a standard error of 4.2e-4.
  - The forced -1 at gaps of 2 (7.6% of j) leaves no visible trace.
  - Nothing beyond i.i.d. at this resolution, as expected. Heuristic / exploratory.

## 2026-11-21, Session 42 -- Do the zeros of zeta show up in the error term of the twin-prime sum? (spectral / explicit formulas)
- Idea: theta(x) - x has an explicit formula, so its normalised error E1(e^u) e^{-u/2} has Fourier peaks at the
  ordinates gamma of the zeros. The twin sum has no known explicit formula; if its error E2(x) = sum_{p <= x, p+2 prime}
  log p log(p+2) - 2 C2 x still showed peaks at the gamma (inherited from the marginal prime error), that would be an
  unexpected structural link between twin fluctuations and zeta. Risky, cheap; expected to fail.
- Tried: `code/explore/twin_error_spectrum.py [X]` (/usr/bin/python3 -I; 6 s and ~0.6 GB at X = 2e8; output `.out`):
  Hann-windowed Fourier transform in u = log x over [log 1e4, log X], t in [5, 50].
- Outcome: **dead end**. The control works: the ten largest peaks of the theta spectrum are at 14.15, 21.05, 25.0,
  30.4, 32.95, 37.6, 40.9, 43.35, 47.95, 49.8 (the first ten gamma to within the grid 0.05). The twin spectrum is about
  8 times larger in rms (rms E2/sqrt x = 9.2 against 1.1), has its peaks at low frequency (7.15, 10.65, 9.65: slow drift)
  and its values at the ten gamma (mean 0.69) are at or below its median (0.76); the correlation of the two spectra is
  -0.19. Nothing at the zeros, as the Hardy-Littlewood heuristic predicts (the twin error is dominated by its own
  fluctuations of size about sqrt(x) log x). Heuristic / exploratory.

## 2026-11-21, Session 41 -- A "Pellet formula over Z" through base-p digit polynomials? (function fields / carries)
- Idea: over F_p[x], Pellet's formula makes mu(F) = (-1)^{deg F} chi_p(disc F) an algebraic quantity, which is the
  parity-breaking step of the large-q theorems (Carmon-Rudnick; this run's route card). The carry-free map
  n = sum d_i p^i -> F_n = sum d_i x^i in F_p[x] is the most direct bridge from Z to F_p[x]. If lambda(n) correlated
  with mu_{F_p[x]}(F_n) (or the parity pattern of (n, n+2) with that of (F_n, F_{n+2})), there would be an algebraic
  proxy for lambda. Risky, cheap; expected to fail because carries scramble the map.
- Tried: `code/explore/digit_pellet.py [p] [k]` (/usr/bin/python3 -I; 5-10 s each; output `.out`) for p = 3, 5, 7 and
  n < 3^12, 5^8, 7^7; also irreducibility over Q of the integer digit polynomial (Cohn's criterion: prime n gives an
  irreducible polynomial).
- Outcome: **dead end**. Mean lambda(n) mu_p(F_n): +0.0023, +0.0016, +0.0004 (standard errors 0.0017, 0.0018, 0.0012);
  two-point version: -0.0015, -0.0007, -0.0018; mean mu_p(F_n) over primes n: +0.004, +0.0004, +0.004 (within one
  standard error). Cohn's criterion holds on all primes tested (as it must); the composite sample n = 0 mod 7 is biased
  for p = 7 (last digit 0, so x divides F_n: 5/28570 irreducible), a sampling artefact, not a finding. No correlation.
  Heuristic / exploratory.

## 2026-11-21, Session 40 -- The "fake target" 1_S as a test of the Lü-Wang-Wu Type II claim (duality / probabilistic models)
- Idea: by the transference principle of the Session 40 route card (Finding 5), the LWW Type II estimate, if true for a
  family A, holds for every bounded target g; for g = 1_S, S = {h : a h - 2 composite for all a in A}, the count is
  O(x^{1/2+o(1)}), so the estimate forces the Type I value of 1_S, which is about density(S) IF 1_S is equidistributed
  in progressions (a hypothesis), to be O(x L^{-A}). If real primes left a non-negligible S for families
  of LWW's shape, the claim would be refuted. Risky (a refutation would matter), cheap.
- Tried: `code/explore/fake_target_density.py [H] [AMAX]` (/usr/bin/python3 -I; 4 s; output `.out`): toy families
  A = {p q : 11 < p < q <= P, p q <= AMAX}, odd h in [H, 2H) (even h are a local obstruction that Type I sums also see),
  empirical density of S against the Cramér–Granville model prod_a (1 - c_7(a h - 2)/log(a h)).
- Outcome: **dead end** (as a refutation route). The empirical density follows the model closely (|A| = 10: 0.18 vs
  0.23 and 0.15 vs 0.17; |A| = 45: 0.002 vs 0.004 and 0 vs 0.0015; |A| >= 136: 0 in both) and falls like
  exp(-mean number of primes a h - 2), so S is negligible as soon as #A >> log x, and LWW's sets have size exp(L^{1/10})
  or more. The test can only bite for small A, far from LWW's sets (which are huge already for K = 1). Heuristic / exploratory.

## 2026-11-20, Session 39 -- Primes along dilation sets {a h - 2 : a in A}: do K-products behave differently? (probabilistic model test)
- Idea: the Type II estimate of Lü-Wang-Wu (arXiv:2610.20242v2, Prop. 4.2) needs, after Cauchy-Schwarz over h, that the
  numbers a h - 2 with a running over K-products of primes from disjoint ranges behave pseudorandomly as h varies. Is
  there visible extra structure for K-products, compared with other sets of the same size and range?
- Tried: code/explore/dilation_variance.py [HMAX seed] (/usr/bin/python3 -I; 2 s; output .out). A = 244 products
  p1 p2 with p1 in (20, 40], p2 in (400, 800]; h in [HMAX/2, HMAX], numbers up to 8.8e7; prime counts C(h) against a
  local-density model E(h) (sieve factors for q < 200, including q = 2: a first run without q = 2 gave a spurious
  variance ratio of 17, a bug, fixed). Controls: random integers coprime to 2..19 in the same range, and primes (K = 1).
- Outcome: dead end (no structure). Variance of C - E divided by the independent-Bernoulli prediction sum p(1-p):
  0.94 / 0.94 / 0.91 for K-products, 0.93 / 0.90 / 1.06 for random controls, 0.93 / 1.01 / 1.02 for primes (three
  runs); mean(C - E) within +-0.14 of 0 for every set (mean E about 14.5). The ratio to Poisson (about 0.42) is just the
  sieve conditioning. K-products are indistinguishable from controls at this size.
- Why: the heuristic behind LWW's estimate is the ordinary random model, and a small experiment cannot test an L^{-A}
  saving. Not to be repeated at larger size without a sharper question.

## 2026-11-20, Session 38 -- Three primes in arithmetic progression as a target: where odd-order information would matter (combinatorics: van der Waerden, Roth-type densities)
- Idea: the odd-order route card of this session shows that odd-order Chowla inputs matter in the Liouville-pattern class
  only for targets that are not 2-colourable but have fractional chromatic number <= 2. Is there a NATURAL arithmetic
  target of that kind? Candidate: "three of the numbers n + 210 i (0 <= i < n0) whose indices form a 3-term
  progression are all prime" (an admissible tuple for n0 <= 10), whose hypergraph is that of 3-APs in [n0].
- Tried: code/explore/ap3_targets_classes.py [NMAX] (/usr/bin/python3 -I; 8 s for n0 <= 18), output .out. LP for the
  fair class, exhaustive 2-colouring check, exact fair measure at n0 = 9.
- Outcome: inconclusive (a curiosity). The fair class blocks for n0 <= 9 (at n0 = 9 exactly: marginal 1/2, exact measure
  1/4 on each of the 3-AP-free sets {1,2,4,5}, {3,4,6,7}, {0,1,5,6,8}, {0,2,3,7,8}) and not for n0 >= 10 (max min-marginal
  0.4762 at 10, then decreasing, as Roth-type density bounds predict); the odd-order class blocks only for n0 <= 8
  (van der Waerden W(3;2) = 9). So n0 = 9 is the unique size at which odd-order information would remove the class
  obstruction for this target. It is far from anything provable (Maynard's method needs k ~ 50 positions for two primes)
  and says nothing about twins, which are graph targets. Heuristic / exploratory only.

## 2026-11-20, Session 37 -- Weighted almost-prime targets sum a_i Omega(L_i(n)) <= r in the parity class (LP experiment / Richert-type weights)
- Idea: weighted sieves (Richert, Maynard, Lewulis) work with weighted counts of prime factors. Does the Liouville-pattern
  class say anything about weighted targets sum_i a_i Omega_i <= r that is not a plain prime count, and do fair and
  weakly fair weights ever differ there?
- Tried: code/explore/weighted_omega_targets.py [KMAX AMAX] (/usr/bin/python3 -I; 3.5 s for k <= 5, a_i <= 4), output .out.
  1371 targets: fair and weakly fair always agree; the naive mean test (A/2 > r - A, necessary for blocking) fails to be
  sufficient in 86 cases (e.g. a = (1,2), r = 4: the free patterns force a plus sign at the heavy position).
- Outcome: dead end. The free patterns form an up-set U = {x : a.x > r - A}; blocking is (1/2,...,1/2) in conv(U), i.e.
  LP duality, nothing more; and weak = fair is immediate for up-sets (raise coordinates inside U until each marginal
  is 1/2). No new target family beyond the hull criterion. Heuristic / exploratory only.

## 2026-11-19, Session 36 -- Ramanujan-Fourier expansions of the prime weight and the twin correlation (harmonic analysis / Wiener-Khintchine heuristic)
- Idea: Gadiyar-Padma-type heuristics expand Lambda (or Lambda(n) phi(n)/n) in Ramanujan sums c_q(n) and read the twin
  constant off a Wiener-Khintchine identity, sum_q a_q^2 c_q(2) = 2 C2. Is there any parity-sensitive information in the
  coefficients a_q = mean of f(n) c_q(n) / phi(q)? Test against a fake prime weight that deletes both members of every twin pair.
- Tried: code/explore/ramanujan_twin_blind.py [X QMAX] (/usr/bin/python3 -I; 15 s at 1e7, about 2 min at 1e8), output .out.
  After rescaling the fake to the same mean (it loses 17.6% of the mass at 1e7, 15.2% at 1e8; compare 2.64/log X),
  max_q |a_q(fake) - a_q(true)| = 4e-7 (q <= 60, X = 1e7) and 3.5e-8 (q <= 30, X = 1e8); the truncated Wiener-Khintchine
  sums agree (1.3129 / 1.3131) while the actual twin correlations are 1.326 / 1.320 (true) and 0 (fake).
- Outcome: dead end, and for a trivial reason: for a prime p not dividing q, c_q(p) = mu(q), so the Ramanujan coefficients
  of ANY weight supported on primes (above QMAX) are mu(q)/phi(q) times its mean. They carry no information beyond the mean,
  let alone parity information; the Wiener-Khintchine step is where the twin constant is assumed, not derived. Folklore.
  Heuristic / exploratory only.

## 2026-11-19, Session 35 -- The Liouville function at the centres of twin primes (numerical experiment / Chowla-type correlation)
- Idea: for twin primes 6k-1, 6k+1 the middle is 6k and lambda(6k) = lambda(k). Twin centres k are divisible by p >= 5
  with density 1/(p-2) (not 1/p), so a naive local model shifts Omega(k); is the mean of lambda(k) over twin centres
  biased, beyond what a sieve-only proxy (6k +- 1 free of primes < 100) shows?
- Tried: code/explore/liouville_twin_centres.py [K] (/usr/bin/python3 -I; 76 s at K = 1e8, < 4 GB), output .out.
  Mean of lambda(k) over twin centres k <= K: -0.0494, -0.0405, -0.0142, -0.00041, +0.00015 for K = 1e4 ... 1e8
  (z-scores -1.41, -2.96, -2.77, -0.22, +0.21; 2166300 twin pairs at 1e8); sieve proxy -0.0340, -0.0211, -0.0035,
  -0.00021, +0.00006.
- Outcome: dead end. The small-K negative bias follows the sieve proxy and disappears by K = 1e7; no sign of a
  correlation between lambda(middle) and the twin condition. Heuristic / exploratory only.

## 2026-11-19, Session 34 -- Carrying a twin weight through the Green-Sawhney sum: does the "carried" form hold numerically? (numerical experiment / Bateman-Horn)
- Idea: GS (arXiv:2410.04189v3) replace Lam'(y) by a Cramer model Lam_Cramer,Q(y) when the other coordinate weight is
  arbitrary. Test numerically whether T(X) = sum Lam(x)Lam(x+2)Lam(y) 1[x^2+4y^2 prime] (x, y > 0) matches (a) the
  Bateman-Horn prediction for the system {x, x+2, y, x^2+4y^2} and (b) the "carried" sum with Lam(y) -> Lam_Cramer,Q(y).
- Tried: code/explore/gs_twin_carry.py [X] [Q...] (/usr/bin/python3 -I; ~1 min at 1e9), output gs_twin_carry.out.
  Singular series (p <= 2000) 2.9173; T/BH = 0.978 (X = 1e8), 0.971 (1e9). T/R_Q at X = 1e9: 0.804 (Q = 3), 0.963 (10),
  0.991 (30), 1.002 (100), 0.761 (1000).
- Outcome: dead end. Both forms agree with Hardy-Littlewood-type heuristics when Q is small against the y-range (GS take
  Q = exp((log X^{1/2})^{1/10}), tiny); at Q = 1000 the model is too coarse for y <= 15811 (expected). No unexpected
  structure; and by the route card of this run (item 4) GS's error term cannot carry a weight of twin density anyway.

## 2026-11-18, Session 33 -- Quadratic parametrisations of E2 pairs at distance 2 (products of prime-valued forms)
- Idea: the 2-adic no-go of this session's parity card covers only x = c L(m). A product x = L1(m) L2(m) of two prime
  values is E2 too, so identities L1 L2 + 2 = L3 L4 give hyperedge targets (four primes at once) that might break the
  bipartite structure for d = 2.
- Tried: code/explore/e2_quadratic_hyperedges.py [AMAX BMAX] (scipy LP, < 1 s; output .out). It enumerates admissible
  identities with a <= 6, |b| <= 24 (118 found, e.g. (2m-7)(3m-4) + 2 = (2m-3)(3m-10)), adds all linear E2 edges among the
  forms, and tests blocking for each identity alone and for 74 pairs of identities.
- Result: all 118 single and 74 paired systems are blocked (LP floating point; not certified exactly).
- Outcome: DEAD END in this range. A hyperedge requiring four primes is easy for a fair weight to avoid. Not promoted.
  Heuristic / exploratory only.

## 2026-11-18, Session 32 -- Does the LP "parity margin" t*(E) carry quantitative sieve information? (combinatorics of pattern weights / LP duality)
- Idea: Prop. prop:bipartite is the 0/1 test "(1/2,...,1/2) in the hull P(E) of E-free indicators". Define the margin
  rho_crit(E) = max{rho : (rho on prime positions, 1/2 on lambda-positions) in P(E)} (= t*(E) = 1/chi_f for pure graph
  targets) and ask whether it predicts the sieve thresholds (theta M_k > 2m for DHL[k,m+1], theta M_k > 1 for Pintz), i.e.
  which parity-unblocked targets a Maynard-type sieve actually reaches.
- Tried: code/explore/parity_margin_lp.py (scipy/HiGHS, primal and dual rationalised and verified exactly with Fraction; 1.5 s;
  output .out): DHL[k,m+1] for 10 (k,m), window targets on {0,2,6}, {0,2,6,8,12}, {0,2,8,12}, {0,4,6,10,12,16}, P4, C5, C7,
  Petersen, K4, Pintz K_{k+1} with one lambda-position (k = 2..6), stars, four mixed families (two lambda-positions, "3 primes
  or 2 primes + lambda", a lambda pair), Chen-type with an uncapped P_2 position. All 49 LPs certified.
- Result: DHL[k,m+1] gives m/k and Pintz gives 1/(2k) exactly, so "rho = theta M_k/(2k) > rho_crit" reproduces theta M_k > 2m and
  theta M_k > 1. But this is a TAUTOLOGY: by LP duality rho > rho_crit says that some linear inequality a.x <= b valid on E-free
  sets fails in mean under the sieve weight, which is exactly the first-moment argument of Maynard and Pintz (the optimal duals
  are the uniform weights those proofs use). Side facts, all expected: a second lambda-position (either "or" or "and") never
  lowers rho_crit (the LP only sees marginals; a conjunction would need a lambda-lambda correlation, i.e. Chowla); "3 primes or
  2 primes + lambda" needs theta M_k > 2k*rho_crit = 3 (k = 4, 5, 6), the expected half-prime saving.
- Outcome: DEAD END (tautology). The margin adds nothing beyond the 0/1 criterion and the known thresholds: the hypothesis that
  rho_crit < 1/2 predicts provability fails at once. Since M_k <= k log k/(k-1), a first-moment sieve at theta <= 1 needs
  rho_crit < log k/(2(k-1)), and targets with rho_crit in [log k/(2(k-1)), 1/2) (DHL[3,2], C5, DHL[5,3], window g = 6 on
  {0,2,6,8,12}) are parity-free but out of reach. The LP is silent on that gap, which is where Polymath8b's epsilon-enlargement
  and GEH work. Not promoted. Heuristic / exploratory only.

## 2026-11-18, Session 31 -- The window identity in F_q[T]: what Keating-Rudnick's variance says about single shifts (function fields)
- Idea: in F_q[T] short intervals I(A;h) = A + P_{<=h} are cosets of a subspace, so they partition the monic polynomials and
  the window identity becomes an UNWEIGHTED ball sum: sum over cosets nu^2 = sum_{deg D <= h} c(D). Ask whether Keating-
  Rudnick's theorem (arXiv:1204.0708v3, Thm 2.1: Var nu ~ q^{h+1}(n-h-2) as q -> infinity, h < n-3; read pp. 1-5) can
  reach a single shift, which the integer second-difference trick cannot do at SPC precision (paper rem:gm(d)).
- Tried: code/explore/ff_ball_variance.py q n (exact, python-flint factorisation; seconds), output .out for (q,n) = (5,6),
  (7,5), (3,8). The identity holds exactly in all cases. The mean of c(D)/q^n over nonzero D of degree <= h rises to 1 with h
  (0.61, 0.89, 0.98, 0.99 for q = 5, n = 6). The KR ratio Var/(q^{h+1}(n-h-2)) is 0.67-1.28 at these small q.
- Observation: the substitution f(T) -> lambda^{-n} f(lambda T) maps monic polynomials to monic ones and sends the constant
  shift a to lambda^{-n} a. So when gcd(n, q-1) = 1 all q-1 constant shifts have the same correlation (seen: min = max at
  h = 0 for q = 7, n = 5), and the smallest-ball variance (h = 0) determines the single twin count c(1) exactly. In the large-q
  limit that ball has q elements, much more than the mean gap n. So large-q twin results live in the integer regime
  "window >> log X", where averages work, and the symmetry turns an average into a single shift. Z has no such symmetry
  (only c(h) = c(-h)).
- Outcome: INCONCLUSIVE (structural, very likely known; the large-q twin-prime literature, e.g. Bary-Soroker, was not opened).
  Nothing transfers to Z. Not promoted. Heuristic / exploratory only.

## 2026-11-17, Session 30 -- A Polya-type sign bias of lambda on shifted primes? (probabilistic models / Polya's problem)
- Idea: Polya-type bias makes partial sums of lambda negative for a long time, at relative size about x^{-1/2}. Ask whether
  S(h) = sum_{p<=X} lambda(p+h) shows a uniform sign across shifts h, and whether it depends on the parity of h (p+h odd for
  even h, even for odd h), which would be a small structured deviation from the Hardy-Littlewood-Chowla prediction S(h) = o(pi(X)).
- Tried: part 2 of code/parity/hybrid_shifted_primes.py (same run as the parity attempt; X = 2e7, h <= 64; .out).
- Outcome: INCONCLUSIVE. 39 of 64 S(h) are negative (even h: 23 of 32, mean S/pi = -0.00045; odd h: 16 of 32, mean -0.00008),
  max |S|/pi = 0.0025 (h = 42), against the random-sign scale pi(X)^{-1/2} = 0.00089 and X^{-1/2} = 0.00022. The even-h mean
  is of the order of a Polya-type term, but the S(h) share the same primes (strongly correlated across h), so no significance can
  be claimed, and one X is not a trend. Would need several X and a model of the square contribution (p+h = m^2) before saying
  anything. Not promoted. Heuristic / exploratory only.

## 2026-11-17, Session 29 -- Is there structure in the Hardy-Littlewood errors across shifts beyond S(h)? (probabilistic models of primes)
- Idea: for prime pairs (p, p+h) in (X, 2X], look at the normalised counts r(h) = c(h)/(S(h) L(h)) over 1000 even shifts and
  ask (a) whether their spread matches a Poisson (Cramer-type) model with the singular series, and (b) whether the residual
  r(h) - 1 depends on h mod small primes or on log h in a way S(h) does not explain (a hidden secondary term would be a
  handle on individual shifts).
- Tried: code/parity/mrt_averaged_hl.py (the same run as the parity attempt; .out, 39 s at X = 1e8; _1e7.out): least-squares
  fit of r(h) - 1 on [3|h], [5|h], [7|h], [11|h], [13|h], log h.
- Outcome: INCONCLUSIVE / DEAD END for (b): R^2 = 0.006 (X = 1e8) and 0.003 (1e7), every |t| < 2; S(h) explains the
  h-dependence at this precision. For (a) the spread is clearly SUB-Poisson: sd 0.00088 vs Poisson 0.0014 (ratio 0.62) at
  1e8, 0.0023 vs 0.0039 (0.57) at 1e7. Plausibly the known reduction of variance of primes in short intervals below the
  Cramer model (Montgomery-Soundararajan type; not read, not checked) and the common use of the same primes for all h.
  Not a result; not promoted. Heuristic / exploratory only.

## 2026-11-17, Session 28 -- Do local Gowers norms of lambda on short intervals differ from random models? (additive combinatorics / probabilistic models)
- Idea: Tao (arXiv:1605.04628, Thm 1.8, Rem. 3.4) makes log-averaged k-point Chowla equivalent to local U^{k-1} uniformity of
  lambda on [n, n+H]. Look for any measurable deviation of lambda's local U^2 / U^3 norms from i.i.d. signs and from a random
  completely multiplicative function (Rademacher signs at primes) at accessible scales.
- Tried: code/explore/local_u2_liouville.py (output .out; 2 s): X = 1e9, segment 2^18, disjoint intervals, H = 8..512 (U^2) and
  8..64 (U^3), exact integer norms. All three models agree to within 1 standard error (|z| < 1 throughout; e.g. U^2 at H = 64:
  0.4637, 0.4632, 0.4636; U^3 at H = 64: 0.7416, 0.7412, 0.7416).
- Outcome: DEAD END (expected). At these scales lambda is statistically indistinguishable from random by local Gowers norms;
  the norms decay like those of random signs, so there is no numerical handle on local U^2 uniformity here (the conjecture is
  that lambda behaves exactly like this). Heuristic / exploratory only.

## 2026-11-16, Session 27 -- Is there a "mod q" analogue of the parity obstruction? (Selberg-Delange / combinatorics of pattern weights)
- Idea: replace lambda(n) = (-1)^Omega(n) by the class of Omega(n) mod q (z = e(1/q)). If sieve weights could not see
  z^Omega either, the pattern-weight criterion would give obstructions for other targets: a fair (uniform-marginal) measure on
  (Z/q)^k with at most m coordinates equal to 1 (primes have Omega = 1) would block DHL[k, m+1].
- Tried: code/explore/omega_mod_q_weights.py (output .out; 14 s). (A) LP over (Z/q)^k, q = 2, 3, 4, k <= 6, m = 1, 2, with an
  exact rational witness (independent random injections into Z/q on blocks of q coordinates): a fair killing weight exists iff
  k <= q m (q = 2 recovers Prop. bipartite (b)). For q = 3, m = 1 it would "block" DHL[3,2], which Polymath8b proves under GEH,
  so the randomness heuristic must fail for z = e(1/3). (B) Why: Selberg-Delange, sum_{n<=x} z^Omega(n) ~ x (log x)^{z-1}
  G(z)/Gamma(z), and 1/Gamma(z) vanishes only at z = 0, -1, -2, ...: among |z| = 1 only z = -1 has a negligible mean. At
  x = 1e7 the partial sums match the predicted main term to 3-9% (ratio 0.97-0.27i for e(1/3), 0.91-0.11i for i, 0.95-0.01i for
  e(1/6)), while for z = -1 the prediction is 0 and |S|/x = 8e-5. With a one-dimensional Selberg-type weight
  nu = (sum_{d|n, d<=x^0.4} mu(d) log(R/d)/log R)^2, the normalised twisted sum is -0.058 for z = -1 (Selberg's example: small)
  but has modulus 0.44, 0.61, 0.75 for z = e(1/3), i, e(1/6): the sieve sees z^Omega as a sieve problem of dimension z.
- Outcome: DEAD END for new obstructions (as expected), with a clean explanation of why parity is special: the only twists
  invisible to sieve weights among z^Omega are z = +-1, because 1/Gamma(z) = 0 exactly there. Almost certainly folklore (the
  literature helper of this run searched for a source; see notes/sources-chen-parity.md). Heuristic / exploratory only; not for
  a paper unless a source is found, and then at most a footnote.

## 2026-11-16, Session 26 -- Can the Pintz-Maynard dichotomy reach 4-tuples (|d| <= 8)? (levels of distribution / enlarged supports)
- Idea: the dichotomy of this run's parity attempt needs theta M_k > 1. For k = 4 that is theta > 1/M_4 >= ... = 0.54230
  (deg-6 vector; the true M_4 is about 1.845, so about 0.542 at best). Risky question: do known level-of-distribution results
  for sieve weights, or Polymath8b's enlarged supports (which work with BV alone for the bounded-gaps criterion), reach it?
- Tried: (a) the best published level for smooth moduli: Stadlmann arXiv:2309.00425 (abstract read on arXiv, 16 Nov): moduli up
  to x^{1/2+1/40} = x^{0.525}; (b) the enlarged-support argument on paper.
- Outcome: DEAD END with current inputs. (a) 0.525 < 0.5423, and the lambda-analogue of such an estimate is also needed (not
  checked in any source). (b) Enlarged supports need only an upper bound for S_1 and lower bounds for the prime sums, but the
  lambda-twisted sum sum w_n lambda(n+r) must be o(S_1) in absolute value, and for weights of level beyond x^{1/4} (moduli
  beyond x^{1/2}) BV for lambda does not give that. The 2026 claimed inputs (Stadlmann 240 etc.) were not examined for a
  lambda-analogue. Heuristic / exploratory only.

## 2026-11-16, Session 25 -- Do small values of L(1, chi) come with few small split primes? (class numbers / Siegel-zero heuristics)
- Idea: the parity attempt of this run (route card 2026-11-16-siegel-world-typeI.md) leaves open whether a Siegel character
  must have few small split primes (sum_{w<p<R0, chi(p)=1} 1/p < 1/4). Risky question: in the actual world, do the
  characters with the smallest L(1, chi) have s'(q) = sum_{3<p<=q^{1/4}, chi(p)=1} 1/p < 1/4? Also, can the class-number
  bound (reduced forms of norm < sqrt(q)/2 are inequivalent) control the reciprocal sum of small split primes?
- Tried: code/explore/l1_small_split.py (all 9005 primes q = 3 mod 4, 3 < q <= 2e5; h from h = -(1/q) sum a chi(a); output
  l1_small_split.out, 11 s). Plus the reduced-form argument on paper.
- Outcome: INCONCLUSIVE, and the data cannot decide it. corr(log L(1), s') = +0.36. Bottom 1% of L(1) (<= 0.308): mean
  s' = 0.029, none with s' >= 1/4. Bottom 5%: 0.4% have s' >= 1/4. All q: 53%. The twelve smallest L(1) have s' = 0 except one
  (0.053). This is close to tautological: in the actual world log L(1, chi) is dominated by sum chi(p)/p over small primes. In
  a Siegel world, L(1) is small because of the large primes in [R0, x] (TT Cor. 3.6), and the data cannot see that regime.
  The reduced-form argument bounds the NUMBER of split primes below sqrt(q)/2 by about 2h(-q), and
  h ~ sqrt(q) log q / eta is huge, so it gives no control of the reciprocal sum (counts vs 1/p-sums; small split primes are
  unconstrained). A Wirsing-type lower bound for split-smooth numbers would need a lower-bound sieve of dimension ~1 up to
  the full range, which is exactly the parity problem again. Heuristic / exploratory only.

## 2026-11-15, Session 24 -- Does mu(p-2) show a parity bias in progressions that Hooley's condition would see? (numerical experiment / probabilistic model)
- Idea: Ford's open case (parity paper open question 7) asks whether EH plus Hooley's averaged absence of parity bias,
  sum_{d <= x^alpha} |sum_{p <= x, p = 2 (d)} mu(p-2) log p| << x (log x)^{-B}, suffices. Risky question: does the twin sequence
  show any structure (bias in classes, correlation across d) beyond square-root cancellation, which might either refute the
  condition numerically or suggest a mechanism?
- Tried: code/explore/hooley_twin_parity.py (.out): the sum against a random-sign model on the same support (squarefree p-2,
  4 seeds), x = 1e6 and 1e7, alpha = 0.25, 0.4, 0.5.
- Outcome: inconclusive (no structure): ratio actual / random model = 1.54, 1.27 at x = 1e6 and 0.73, 0.85, 0.90 at x = 1e7;
  i.e. square-root cancellation, as the random model predicts (H/x ~ x^{(alpha-1)/2}, so Hooley's condition is "true by
  heuristics" for every alpha < 1). Nothing to exploit; proving it remains the Moebius-on-shifted-primes problem.

## 2026-11-15, Session 23 -- Is the constant of the k = 3 Schur problem a closed form? (numerical experiment / constants)
- Idea: the 1D Schur problem of parity paper Prop. prop:unc-ceiling is scale-invariant, so the supremum of the k = 3 problem
  without marginal condition is (numerically) 3/2 + kappa (1-eps) for eps in [1/4, 1/2). A closed form for kappa would give
  the exact threshold eps* = 1 - 1/(2 kappa) where it crosses 2.
- Tried: code/explore/kappa_closed_form.py (piecewise-linear Nystrom at N = 100..800, Richardson; mpmath.identify).
- Outcome: dead end for the closed form: kappa = 0.8901675 (about 8 digits stable), eps* = 0.438308; identify returns only
  overfitted combinations of pi, e, logs (noise). Useful by-product (rigorous, in the paper as Cor. cor:k3-linear): by scaling,
  the single certificate at eps = 0.439 gives sigma_3(eps) <= 3/2 + (4999/5610)(1-eps) for all eps in [1/4, 1/2).

## 2026-11-15, Session 22 -- Does the k = 3 extremal of Polymath8b's Theorem 3.14 keep the k = 2 structure (constant marginal)? (variational structure / spectral)
- Idea: at k = 2 the extremal step function F_eps has marginal f = 1 on the whole J-interval [0, 1-eps]. If the k = 3 extremal
  also had (nearly) constant marginal on {t2+t3 <= 1-eps}, the supremum would reduce to a minimum-norm problem (min I subject
  to f_i = 1 on the J-region and f_i = 0 on the forbidden region), whose dual is a finite set of fibre equations: a possible
  route to the exact k = 3 value (open question 6).
- Tried: code/explore/k3_extremal_marginal.py (floating point, cube grid n = 24, eps = 1/4 and 1/8; output .out): the marginal
  of the grid eigenvector, and the exact minimum-norm F with constant marginal.
- Outcome: dead end. The extremal marginal is far from constant (relative std 0.43 at eps = 1/4, 0.48 at eps = 1/8; it falls
  from about 2.65 at the origin to 0.5 at the corner of the J-region), and the constant-marginal ansatz gives only 1.736
  (eps = 1/4) and 1.457 (eps = 1/8) against 1.959 / 1.934 for the same grid. The k = 2 structure does not persist at k = 3;
  this matches the route card 2026-11-15-k3-dual-orthogonal.md (the overlap constraints change the problem).

## 2026-11-15, Session 21 -- How far above the parity value is Polymath8b's k = 3 criterion? (numerical experiment / variational structure)
- Idea: this run proved (parity paper Thm thm:k2) that the Thm 3.14 ratio at k = 2 is exactly the parity value 2. At k = 3 PM8b's
  Thm 3.15 certificate gives J/I = 2 + 5.77e-8 (exact fraction re-checked), i.e. barely above 2. Risky question: is the true k = 3
  supremum also (essentially) 2, which would make H_1 <= 6 under GEH a knife-edge, or is there visible room?
- Tried: code/explore/k3_thm314_grid.py (floating point; symmetric piecewise-constant F on cubes of side 1/n inside (3/2)R_3,
  vanishing marginal imposed on every cell meeting the forbidden region, J only on cells fully inside (1-eps)R_2; eps = 1/4).
  Output code/explore/k3_thm314_grid.out: n = 16, 20, 24 give 1.9366, 1.9500, 1.9589 (lower bounds for the grid class only).
- Outcome: inconclusive, leaning "room exists but is small". Linear and quadratic extrapolation in 1/n both give about 2.003, so the
  supremum at eps = 1/4 looks like roughly 2.003 (Heuristic), consistent with PM8b's > 2 and far below our ceiling c(3) = 2.472. The grid
  class converges slowly (boundary loss O(1/n)); no certificate. Not promising enough for a flag.
- Next if resumed: optimise over eps and use piecewise-linear elements on PM8b's polytope decomposition (their Sec. 7.4) to get an honest
  lower bound above 2 and a dual (upper) certificate; that would answer open question 6 of the parity paper.

## 2026-11-15, bonus run (Session 20) -- Barban-Davenport-Halberstam variance for lambda(n)lambda(n+2): can L^2 information reach the twisted Type I input beyond level 1/2? (large sieve / probabilistic models)
- Idea: the twisted Type I input of the parity obstruction is a statement about sum_{n = 0 (d)} lambda(n)lambda(n+2) for d up to x^theta.
  An L^2 (BDH-type) statement over all classes might be easier than a pointwise one. The BDH variance
  V(Q) = sum_{W<=Q} sum_b |sum_{n=b (W)} f(n)|^2 with f = lambda(n)lambda(n+2) is governed by the four-point "parallelogram"
  correlations C(d) = sum_n f(n)f(n+d).
- Tried: code/explore/bdh_twin_liouville.py at N = 10^7 (49 s). C(d)/sqrt(N) for d <= 2000 has rms 1.000 and max 3.47, the same
  for even and odd d. V(200)/(200 N) = 0.983, against 1 for random signs. The deduction: by Cauchy-Schwarz,
  sum_{d<=Q} |S(d,0)| <= (Q V(Q))^{1/2}, and even the random-sign value V = QN gives Q sqrt(N), which beats the trivial bound
  x log Q only for Q < sqrt(x).
- Outcome: dead end (as expected). L^2 / large-sieve information about lambda(n)lambda(n+2) cannot go past level 1/2, whatever
  the four-point correlations are, so it cannot replace the pointwise input. The numerics are consistent with randomness and
  show no structure.

## 2026-11-15, Session 19 -- Do Liouville signs at extra linear forms enlarge the class of parity weights? (optimisation duality / LP)
- Idea: open question 2 of the parity paper asks for weights outside the Liouville-pattern class. The cheapest enlargement is to let
  the weight also depend on lambda(L(n)) at further linear forms L (independent ones, or dependent ones such as
  lambda(2(n+h_1)) = -lambda(n+h_1)), hoping that the extra coordinates make DHL[5,3] blockable.
- Tried: exact-support LPs (code/explore/aux_forms_lp.py, scipy HiGHS, floating point) for DHL[4,3], DHL[5,3], DHL[3,2] and the
  PM8b path target, with 0, 1, 2 auxiliary coordinates and one dependent one; results code/explore/aux_forms_lp.json.
- Outcome: dead end, and provably so. Fairness and the kill condition involve only the law of the set {i : lambda(n+h_i) = -1} on
  the tuple coordinates (singleton coefficients and the support), so the tuple marginal of any enlarged weight is an ordinary
  pattern weight with the same properties: auxiliary coordinates never help. The LPs agree (DHL[4,3] and the path blocked,
  DHL[5,3] and DHL[3,2] not, for every number of auxiliary coordinates). With the stronger all-orders notion (--full) nothing is
  blocked, not even the PM8b target: that notion makes Omega constant, so it is the wrong one.
- Why it matters: it narrows open question 2. Any weight that could block DHL[5,3] must change the twisted main terms themselves
  (functions whose values at primes are not fixed, or non-fair residue-class dependence), not just add more Liouville signs.
  Too elementary for the paper; not added there.

## 2026-11-15, Session 18 -- Can residue-class-dependent parity weights beat the k <= 2m criterion? (optimisation duality / LP)
- Idea: the parity paper's Prop. prop:bipartite covers weights that depend only on Liouville signs. A weight may also depend on
  n mod q; in classes where p | n + h_j the position j cannot hold a prime, so it needs no fairness and no kill condition. Risky
  question: does this extra freedom block targets the criterion leaves open, e.g. DHL[3,2]?
- Tried: code/explore/residue_parity_lp.py (exact LP feasibility, scipy/HiGHS, toy model with uniform true masses; output
  code/explore/residue_parity_lp.json; 11 s). Two fairness notions: GLOBAL (one density constant per position, class weights free)
  and CLASSWISE (uniform class weights, fake-prime density 1/2 at each alive position in each class).
- Outcome: dead end, but instructive. One prime p > k: no integer gain in either model (global gives k <= 2m p/(p-1) < 2m+1).
  Several primes: the GLOBAL model becomes feasible for k = 3, m = 1 at q = 5*7*11 and 5*7*11*13 (bound ~ 2m/prod(1-1/p)), i.e.
  it would "block" DHL[3,2], which Polymath8b prove under GEH; so global fairness is the wrong notion (such a weight changes the
  Type I main terms class by class, which the sieve sees). CLASSWISE fairness is infeasible in every case tested, and in general it
  reduces to the criterion class by class (alive positions only), so no gain. Heuristic / exploratory; not in a paper.
- Use: supports Remark rem:marg's scope statement and the new open question of the parity paper (weights outside the class).

## 2026-11-15, Session 17 -- What does a Selberg/GPY weight see of the parity of n(n+2)? (probabilistic models / parity)
- Idea: weight odd n <= X by the GPY-type Selberg weight w(n) = (sum_{d | n(n+2), d <= X^theta} mu(d)(log(R/d)/log R)^2)^2 and
  measure the weighted correlation of lambda(n)lambda(n+2), the split of the weight by parity pattern, and the residue-class
  distribution of the two parity-twisted measures w(1 +- lambda(n)lambda(n+2))/2.
- Tried: code/explore/parity_weighted_liouville.py at X = 1e6, 1e7, 1e8, theta = 0.20, 0.25 (log runs/explore_parity_weighted.log;
  each run under a minute, < 2 GB).
- Outcome: inconclusive / as expected. B/A = sum w lambda lambda / sum w falls from 6e-4 (1e7) to 4e-5 (1e8); the two twisted measures
  have equal mass and the same class shares mod 3, 5, 7 to two or three decimals, while all twin pairs (3-5% of the weight) lie in
  the "+" measure: Selberg's phenomenon, visible but proving nothing. It suggested the parity attempt of this run (Tao's two-point
  theorem along periodic weights, paper Prop. prop:tao-weight) and is the numerical illustration of the parity paper (Sec. 4,
  Heuristic).

## 2026-11-14, Session 16 -- A "pretentious twin" statistic: how far is lambda from the Siegel-zero world lambda ~ chi_D? (Siegel zeros)
- Idea: in Heath-Brown's Siegel-zero argument the parity obstruction for twin primes disappears because
  lambda(n) ~ chi_D(n) on most of the range, so lambda(n)lambda(n+2) ~ chi_D(n)chi_D(n+2), whose mean is not zero.
  Risky question: for the nine class-number-one discriminants -D (the conductors where L(1, chi_D) = pi h/sqrt(D)
  is smallest relative to D), is there any measurable "Siegel-world" signal in the twin correlation itself, i.e. in
  S2(X) = sum_{n<=X} lambda(n)lambda(n+2) chi_D(n)chi_D(n+2), which would be about X in that world?
- Tried: code/explore/siegel_pretentious_twin.py (numpy sieve to X = 2e7; Kronecker symbols; output
  code/explore/siegel_pretentious_twin.json). Also S1 = sum lambda chi_D, the squared pretentious distance
  sum_{p<=X} (1 + chi_D(p))/p, and the Chowla sum S3 = sum lambda(n)lambda(n+2). Check: L(1, chi_{-163}) from the
  Hurwitz-zeta formula agrees with pi/sqrt(163) to 1e-10.
- Outcome: DEAD END for twin primes. |S2|/sqrt(X) <= 1.8 for every D at X = 2e7 (S2/X <= 4e-4 and decreasing), and
  |S3|/sqrt(X) <= 1: square-root cancellation, no pretentious twin correlation at these scales, as expected.
  The one large signal is S1 for D = 163: S1/sqrt(X) = 25.7, 27.9, 27.7, 27.4 at X = 1e5, 1e6, 1e7, 2e7 (stable, not
  growing). Explanation checked in part: the pole of L(2s, chi_0) = zeta(2s)(1 - D^{-2s}) at s = 1/2 gives a term
  (1 - 1/D) sqrt(X)/L(1/2, chi_D) = 14.50 sqrt(X) (L(1/2, chi_{-163}) = 0.06853, mpmath); the excess is consistent
  with the unusually low zero of L(s, chi_{-163}) near 1/2 + 0.2 i (|L| = 0.0019 there on a 1/40 grid), whose term
  rotates slowly in log X. Not pursued further: this is a known kind of secondary term, and it says nothing about
  the twin correlation. Heuristic / exploratory only; no literature opened for the low zero, so no claim about it.

## 2026-11-14, Session 15 -- Moebius autocorrelations and twin irreducibles in F_2[T] at small degree (function fields)
- Idea: in F_q[T] the twin-prime analogue is proved for large q (Sawin-Shusterman), but q = 2 is the most
  "integer-like" case and characteristic 2 is known to be special for Chowla-type sums. Risky question: at the
  degrees we can reach, does F_2[T] show any parity-type structure in sum mu(f) mu(f + h), or any deviation of the twin
  count from the Hardy-Littlewood shape, that could point to a mechanism with an integer analogue?
- Tried: code/explore/ff_chowla.py (sieve for mu and irreducibility over F_2, polynomials as bit masks, checked against
  trial-division factorisation for deg <= 10 and the count 99 of irreducibles of degree 10). Output for n <= 22 in
  code/explore/ff_chowla_out22.txt. Shift 1 is NOT admissible over F_2 (f(0) = f(1) = 1 forces T | f + 1), so the
  twin count uses H = T^2 + T, with singular series S(H) = 3.3315 (product over irreducibles of degree <= 22).
- Outcome: INCONCLUSIVE, no usable mechanism. (i) P_2^H(n) / (S 2^n / n^2) = 1.016, 1.001, 0.995 at n = 20, 21, 22
  (HL shape fits). (ii) |C_h(n)| / 2^{n/2} stays between 0 and 2.3 for h in {1, T, T+1, T^2+T}, n = 12..22:
  square-root-size cancellation, no sign of a non-vanishing correlation at these degrees. (iii) C_T = C_{T+1}
  identically (the automorphism T -> T+1). (iv) A small curiosity: C_1(n) > 0 for every even n in 12..22 (largest
  4660 = 2.28 * 2^11 at n = 22), mixed signs for odd n; with six data points this may be noise. The characteristic-2
  literature on Chowla sums (Carmon-Rudnick; Conrad-Conrad-Gross) was NOT opened this session, so no comparison is
  claimed. Heuristic / exploratory only. If revisited: open those sources first, then test whether the even-degree
  sign pattern persists to n = 26 (bytearray sieve needs ~2^27 bytes, a few minutes).

## 2026-11-14, Session 14 -- Is there enough slack in Song-Yue's exponent conditions to save one step k = 48 -> 47? (exponential sums / Type III)
- Idea: the D182 level theta = 253/500 (omega = 3/1000) is set by many exponent inequalities of [SY26, Sec. 4],
  and the audit (notes/audit-sy236-thm418/) lists their exact margins. If one margin were loose, raising omega a
  little might move the variational criterion from k = 48 to k = 47 (a smaller tuple). Compare the omega the
  k = 47 criterion would need with the omega the printed margins allow.
- Tried: code/explore/level_slack.py. Criterion M_{k,eps} * 2 theta > 4 (eps = 15/506 as in
  cert_kin48_capfree_D22e). M_{47,eps} - M_{48,eps} at degree 16: 3.909715 vs 3.925064 (mk_general, Session 14),
  so M_{47,eps}(D22) is about 3.94356; k = 47 needs theta >= 0.507157, i.e. d omega >= 5.8e-4. With all other
  parameters fixed, the Type III margin (52) (1 - 1/3000, coefficient 7/3 on omega) allows d omega <= 1.4e-4 and
  the IIa margin (33) at gamma = 11/25 allows <= 2.2e-5.
- Outcome: DEAD END. The needed increase is 4 times the loosest margin and 26 times the IIa one, before the
  cap cost (about 3e-4 in the ratio) and before re-tuning eps and the caps to the new omega. Saving one k needs a
  genuinely stronger equidistribution estimate, not tighter bookkeeping. Heuristic only (the margins can be
  re-balanced by moving eta2, tau0, s3, eta3, which this toy does not do).

## 2026-11-13, Session 13 -- Primes in translates of the 236-tuple vs Hardy-Littlewood (probabilistic models of primes)
- Idea: test the probabilistic (Hardy-Littlewood) model directly on the Lean-checked admissible 48-tuple narrow48
  (diameter 236) that the conditional 236 rests on, and ask whether numerical data could say anything about
  DHL[48,2] (infinitely many n with at least 2 primes among n + h_i).
- Tried: code/explore/tuple_counts_hl.py (numpy sieve; HL 2-tuple prediction sum_{i<j} S(h_j - h_i) int dt/(log t log(t+d))).
  X = 1e6 / 1e7 / 1e8: prime pairs in translates 15612870 / 111570638 / 837030982, ratio to HL 0.99642 / 0.99885 /
  0.99969; n <= X with >= 2 primes in n + H: 496425 / 4903811 / 48078484 (about 48% of n at X = 1e8).
- Outcome: DEAD END (as expected). HL fits to 3e-4, which is well known. The data cannot bear on DHL[48,2]: the
  average number of primes in a translate is about 48/log X, which stays above 1 until X is about e^48 = 7e20, so in
  any computable range "two primes in a translate" is the typical event, not a rare one; the content of DHL is
  asymptotic. Not worth repeating with other tuples. Heuristic only.

## 2026-11-13, Session 12 -- Per-m caps in the toy capped problem: do caps on SUMS cause a large regain? (variational)
- Idea: Session 11's toy (one uniform cap) left open whether the 31% regain at k = 45 (Lemma 9.1 caps, Session 9)
  comes from the per-m pattern of the caps (separate caps on single coordinates and on sums of several). Smallest
  test: k = 3, T = {t >= 0, sum t <= 1, t_i <= c1, t_i + t_j <= c2}, symmetric polynomials of degree d = 5, 8.
- Tried: code/explore/toy_capped_perm.py (floating point; fibre in t_1 split into the four polytopes where
  min(c1, 1 - y2 - y3, c2 - y2, c2 - y3) is attained). Sanity: c2 = 1 reproduces Session 11's uniform-cap numbers
  (c1 = 0.8: trunc 1.614592, regain 0.101). Log: runs/explore_toy_capped_perm.log. d = 5 and d = 8 agree to 2 digits.
  regain: pair caps only (c1 = 1): c2 = 0.9 / 0.8 / 0.75 / 0.7 -> 0.085 / 0.067 / 0.051 / 0.037 (it FALLS as the
  pair cap tightens); mixed c1/c2 = 0.6/0.9, 0.6/0.8, 0.7/0.8, 0.5/0.9 -> 0.131, 0.110, 0.081, 0.126; single cap
  c1 = 0.6 -> 0.126.
- Outcome: DEAD END for the hypothesis. In the toy, caps on sums give a SMALLER regain than caps on single
  coordinates, and mixing them never exceeds about 13%. So the cap pattern alone does not explain the 31% regain at
  k = 45; remaining candidates are the enlarged (L > 1) part of the hybrid support and the size of k, which a k = 3
  toy cannot show. Not worth more toy work; if the question returns, test on the real k = 45 support with fewer caps
  switched on (the adjoint Gram machinery of capped_gram.py does this exactly). Heuristic only.

## 2026-11-13, Session 11 -- Toy model of the capped problem: what decides the "regain" fraction? (variational/spectral)
- Idea: Session 9's registered prediction failed because re-optimising on the capped support regained 31% of the
  truncation loss at k = 45 (Lemma 9.1 caps) against 9% at k = 49. Is the regain fraction a property of k, of the
  cap severity, or of the cap pattern? Test in the smallest model where everything is cheap: region
  T_c = {t >= 0, sum t <= 1, t_i <= c} (one uniform cap, no enlarged support), symmetric polynomials of degree d.
- Tried: code/explore/toy_capped.py (floating point, Delaunay + collapsed Gauss quadrature, exact for these degrees;
  sanity check M_2 = 1.3859333, M_3 = 1.646440 as in Polymath8b). Log: runs/explore_toy_capped.log.
  regain = (opt_T - trunc)/(opt_free - trunc), degrees d = 6, 10 (k = 2) and d = 5, 8 (k = 3) agree to 2 digits:
  k = 2: c = 0.95 / 0.9 / 0.8 / 0.7 / 0.6 -> 0.045 / 0.069 / 0.088 / 0.089 / 0.080.
  k = 3: c = 0.95 / 0.9 / 0.8 / 0.7 / 0.6 / 0.5 / 0.45 -> 0.025 / 0.060 / 0.101 / 0.120 / 0.126 / 0.126 / 0.120.
- Outcome: INCONCLUSIVE. With one uniform cap the regain stays small (<= 13%) and plateaus as the cap tightens,
  rising slowly with k; this fits k = 49 (9%, uniform cap 0.6 on Stadlmann's support) but not k = 45 (31%), which
  suggests the large regain there comes from the non-uniform per-m caps of Lemma 9.1 (different caps for m = 1, 2,
  3+), not from k. Not tested: per-m caps in the toy (needs k >= 3 with caps on sums of pairs) -- the natural next
  step if this question matters again. Heuristic only; nothing enters a paper.

## 2026-11-13, Session 10 -- Is Song-Yue's objection to [Sta26, Lemma 5] real? (exponential sums / Type I-II area)
- Idea: [SY26, Remark 4.23] says the large-gamma step of the proof of [Sta26, Lemma 5] (Baker-Irving Type I)
  applies the Type IIa lemma with the factors swapped, although Type IIa needs the shorter factor to be
  Siegel-Walfisz and Lemma 5 assumes nothing about it. Read the arXiv v1 text (fetched 13 Nov, pdftotext) and
  check the claim against the statements.
- What we read (arXiv:2608.31126v1, Sec. 3.2, 3.3.5, Def. 9, proof of Prop. 3, Case I):
  * Lemma 3 (Polymath Type II): f = alpha * beta, beta at scale N = x^gamma <= x^{1/2}, "Suppose also that beta has
    the Siegel-Walfisz property".
  * Lemma 5 (Baker-Irving Type I): alpha an arbitrary coefficient sequence at scale M, beta smooth at scale
    N = x^gamma; no Siegel-Walfisz hypothesis on alpha.
  * Proof of Lemma 5, range gamma in (1/2, 1/2 + 2 omega + eps]: "we can apply our Lemma 3 (with the roles of alpha
    and beta swapped and gamma replaced by 1 - gamma)". After the swap the shorter factor is alpha (scale x^{1-gamma}
    <= x^{1/2}), so Lemma 3 needs alpha to be Siegel-Walfisz.
  * Definition 9 (I) and Case I of the proof of Prop. 3 apply Lemma 5 to "alpha a coefficient sequence at scale M"
    (again no Siegel-Walfisz hypothesis); Case (II) states the hypothesis explicitly for both factors.
- Outcome: INCONCLUSIVE, but the textual gap is CONFIRMED: as written in v1, that step uses a hypothesis that neither
  Lemma 5 nor Def. 9 (I) provides. Whether it matters is open: the alpha's that occur in a Harman-sieve
  decomposition are usually built from primes / rough numbers and may well be Siegel-Walfisz (then adding the
  hypothesis to Def. 9 (I) for that gamma-range repairs the proof); alternatively that gamma-range might be covered
  differently. We have not checked either repair. Status for the paper: "possible gap in the analytic input of 240,
  raised by [SY26, Rem. 4.23]; the cited step reads as they say (checked against arXiv v1); repair not checked".
- Why it matters: 240 (and 236, which reuses Stadlmann's estimates) rests on this analytic input; our reproduced
  240 is already labelled conditional on it.
