# Class groups of Richaud-Degert fields Q(sqrt(n^2-1)) and twin primes (route card O) (2026-12-05, helper agent)

Bounded attempt (about 70 minutes). The twin prime conjecture stays OPEN. Nothing here gives p+2 prime, and nothing
here gets round parity. Labels: Literature (opened; page given) / Literature (secondhand: quoted in X) / Claimed
(preprint) / Proved here (elementary, possibly folklore) / Computed (script) / Heuristic / Open.
Script: `code/parity/class_group_twins_check.py`, output `code/parity/class_group_twins_check.out` ([audit] 18 PASS, 0 FAIL
after the audit fixes; 4 of the PASS lines are negative controls that fail as required, after one tautological control
was demoted to an info line and an independent one added; B2 now tests ranks directly; new check A7; about 5 s;
deterministic; standard library + numpy). [audit] Independent main-session cross-check with PARI/GP:
`code/parity/class_group_twins_pari_check.py` (`.out`). For all even n in [4, 400] it confirms Δ = 4d₀, d₀ ≡ 3 mod 4,
narrow 2-rank = ω(d₀) and wide 2-rank = ω(d₀) − 1 against PARI's bnfinit/bnfnarrow (0 mismatches; bnfcertify run for
d₀ = 15, 35, 143, 323, 899). The twins p < 200 with class number 2 are exactly p = 3, 5, 11.
Earlier work that this card extends and does not repeat: the exploration log entry "2026-11-29, Session 64 -- Genus
theory and Redei 4-ranks of Q(sqrt(n^2-1)) as a parity detector" (`notes/explorations.md`, dead end, no literature
read), and the E2 cards ([consistency test](2026-11-18-e2-consistency-test.md), [odd cycles](2026-11-18-e2-odd-cycles.md),
[polynomial gauge](2026-11-19-e2-polynomial-gauge.md)), which are about sign patterns of linear forms, not class groups.

**Classification: located (no-go met).** Write K_n = Q(sqrt(n²−1)) and d₀(n) for the squarefree part of n² − 1. For
n ≥ 2 even ([audit] was n ≥ 4; n = 2 gives d₀ = 3, narrow rank 1, wide rank 0), genus theory gives an exact identity: rank₂ Cl⁺(K_n) = ω(d₀) and rank₂ Cl(K_n) = ω(d₀) − 1 (§1, Proved here,
from Gauss's theorem as stated in [KP] p. 1). So "p, p+2 twin primes" means exactly "n = p+1 even, n² − 1 squarefree and
rank₂ Cl(K_n) = 1". That is a translation, not new information (no-go (i)). Every other class-group input I found falls
under (ii) or (iii). The 4-, 8- and 2^∞-rank theorems (Fouvry–Klüners, Smith) are averages over all discriminants,
not along the family ([audit] "they condition on the genus data instead of producing it" is my reading, Heuristic). The size results (Siegel/Hua, Biró-type class
number problems, the class number formula h·log ε = √d₀·L(1,χ)) are statements about L(1,χ) or about finitely many
exceptional fields. Along this family, all of them point in the upper-bound direction. Kopp–Lagarias prove
(ineffectively) that only finitely many **orders** Z[√(n²−1)] have a 2-torsion class group. [audit] This is about
orders, not fields: a field recurs for infinitely many n (Pell), e.g. K_n = Q(√3) with h = 1 for n = 2, 26, 362, 5042, …
(n² − 1 = 3f²). Cl(O_K) is a quotient of Cl(Z[√(n²−1)]), so finiteness does not transfer to the fields. When n² − 1 is
squarefree (in particular for twins) the order is O_{K_n}. Their table lists just three twin fields, p = 3, 5, 11
(Claimed (preprint), [audit]). **First unresolved implication** (Open), [audit] restricted to the lower bound:
#{n ≤ x : n even, μ²(n²−1) = 1, rank₂ Cl(K_n) = 1} → ∞, or ≫ x/(log x)². By §1 this *is* the twin prime conjecture
(resp. its Hardy–Littlewood lower bound), so the route is circular. Reaching it would need a theorem on the distribution
of rank₂ Cl along a polynomial family, and none exists in the sources read. The one along-family average proposed in the
literature ([KL] p. 23: the mean of |Cl[2]|) is, [audit] for the orders, of type Σ 2^{ω(n²−1)−1} and, for the fields
K_n, Σ 2^{ω(d₀)−1}. Both are divisor-type sums and parity-blind. Remark [audit]: (−1)^{ω(d₀(n))} = λ(n²−1) =
λ(n−1)λ(n+1) exactly (§1.6), so Σ_{n even}(−1)^{rank₂ Cl(K_n)} = −Σ_k λ(2k−1)λ(2k+1) is a two-point Chowla sum. Its
logarithmically averaged version is a theorem (Tao, arXiv:1509.05422 Thm 1.2, p. 2; Literature, secondhand: quoted in
`notes/sources-chowla-quantitative.md` §1). The Cesàro version is the open two-point Chowla conjecture. Neither gives twins.

## Criteria (fixed before reading)
- Success: a proved class-group statement along d = n² − 1 (or a positive-proportion subfamily) that implies a lower
  bound for #{n ≤ x : ω(n²−1) ≤ 2} or a non-trivial bound for Σ(−1)^{ω(n²−1)} (or a λ analogue) not already
  obtainable by sieve.
- No-go: every class-group input is (i) equivalent by genus theory to an ω statement, (ii) an average over all
  discriminants rather than along the family, or (iii) controlled by Euler-product quantities (L(1,χ_d)), which are
  parity-blind.
- Cheapest decisive check: state the exact genus identity for Q(sqrt(n²−1)) (squarefree part, powers of 2, n odd or
  even), then read what the Biró-type and Fouvry–Klüners-type theorems say. Outcome: the identity is exact (§1, checked
  for all 2 ≤ n ≤ 400 [audit]). Biró-type results are finiteness classifications for h = 1 in other Richaud–Degert families.
  For this family h = 1 is excluded by genus theory itself ([KL] Thm 4.5). Fouvry–Klüners and Smith are averages over all d.
  No-go met.

## Sources (fetched today with curl into /tmp/claude-cardO/, `pdftotext -layout`; pages = PDF pages)
- [KL] G. S. Kopp, J. C. Lagarias, arXiv:2512.11311v3, "Unit-generated orders of real quadratic fields I. Class number
  bounds" (sha256 1d044f87…). Preprint: its statements are Claimed (preprint) [audit]. The short proof of Thm 1.5
  (p. 21) was read. The Table 3 computation (SageMath, p. 21) was not checked beyond our range. This is the closest source: Δ = m² − 4 with m = 2n gives 4(n² − 1).
- [KP] P. Koymans, C. Pagano, arXiv:1909.13871v2, "Higher genus theory" (sha256 97d2a548…).
- [Sm] A. Smith, arXiv:1702.02325v2, "2^∞-Selmer groups, 2^∞-class groups, and Goldfeld's conjecture" (sha256
  e768b5ad…). Only pp. 1–7 were read.
- [BL] A. Biró, K. Lapkova, arXiv:1508.05644v1, "The class number one problem for the real quadratic fields
  Q(√((an)²+4a))" (sha256 1b96149d…). Only pp. 1–2 were read.
- [Mi] M. Mishra, arXiv:1906.09718v2, "Lower bound for class number of certain real quadratic fields" (sha256
  1496f4a4…). Only pp. 1–5 were read.
- [CHM] K. Chakraborty, A. Hoque, M. Mishra, arXiv:1812.02488v3, "A note on certain real quadratic fields with class
  number up to three" (sha256 f8a98f5a…). Only pp. 1–5 were read.
- [Be] R. Bernardini, arXiv:2412.06351v2, "Class number of real quadratic fields of explicit discriminant" (sha256
  1cc3c959…). Only pp. 1–2 were read. Preprint [audit].
- [audit] Tao, arXiv:1509.05422 (two-point logarithmic Chowla), Thm 1.2 p. 2: not opened for this card; secondhand, as
  quoted in `notes/sources-chowla-quantitative.md` §1.
- **Not opened.** A. Biró, "Yokoi's conjecture", Acta Arith. 106 (2003), and "Chowla's conjecture", Acta Arith. 107
  (2003). I found no arXiv version (arXiv full-text searches "Yokoi conjecture", "Biro class number"). A guessed URL,
  matwbn.icm.edu.pl/ksiazki/aa/aa106/aa10616.pdf, returned HTTP 404. A guessed impan.pl article URL returned an
  unrelated article. Content is used only secondhand ([KL] p. 13, p. 15; [Mi] p. 2; [BL] p. 1).
  É. Fouvry, J. Klüners, "On the 4-rank of class groups of quadratic number fields", Invent. Math. (2007): an arXiv
  title search returned only Pagano–Sofos arXiv:1710.07587 (not read), and an author listing for Klüners showed no
  such paper. A guessed Springer URL (link.springer.com/article/10.1007/s00222-007-0043-2) returned HTTP 404. [audit] The real
  DOI is 10.1007/s00222-006-0021-2, Invent. Math. 167 (2007) 455–513 (per the audit, via Crossref). Still not opened. The paper is used only secondhand ([Sm] pp. 4–5, 7; [KP] p. 3).
  Analytic class number formula and Rédei's matrix criterion: not taken from any opened source. Both are used as
  standard and checked numerically (Computed, A1 and A6). Halter-Koch's book, cited in [KL] Prop. 4.3 and Prop. 5.1, was
  not opened.

## 1. The genus identity along d = n² − 1 (Proved here, elementary, folklore; Computed A3–A5)
Gauss: dim_F₂ Cl⁺(K)[2] = ω(Δ_K) − 1 ([KP] p. 1; also [KL] Prop. 5.1, p. 20, for orders). Let n ≥ 2 [audit] be even and
n² − 1 = f²d₀ with d₀ squarefree.
1. n² − 1 ≡ 3 (mod 4) and f is odd, so d₀ ≡ 3 (mod 4), Δ_K = 4d₀ and ω(Δ_K) = ω(d₀) + 1. Hence **rank₂ Cl⁺(K_n) =
   ω(d₀)**. [audit] (The former control "ω(d₀) − 1" was implied by this and is now an info line. The new control
   "narrow rank = ω(n² − 1)" fails for 56 even n ≤ 400.)
2. d₀ ≡ 3 (mod 4) has a prime factor ℓ ≡ 3 (mod 4), so N(ε) = +1, h⁺ = 2h, and Cl = Cl⁺/⟨c⟩, where c is the narrow
   class of (√d₀). Take α with N(α) = −m < 0 and [audit] ℓ ∤ m (e.g. α = k + √d₀ with
   ℓ ∤ k, so −m = k² − d₀). Then −m = x² − d₀y² ≡ x² ≢ 0 (mod ℓ), so (−m/ℓ) = 1, and the genus character attached to
   ℓ* takes the value (m/ℓ) = (−1/ℓ) = −1 on c, so c is not a square in Cl⁺. Hence **rank₂ Cl(K_n) = ω(d₀) − 1** (Proved here, a standard
   genus argument; Computed A4 for all n ≤ 400, odd n included, against the general rule "ω(Δ) − 2 if some prime
   ≡ 3 mod 4 divides d₀, else ω(Δ) − 1"). [audit] For even n the relevant clause is [KL] Prop. 4.3(3)(b), p. 13 (Δ = 4p, p ≡ 3 mod 4: h odd), i.e.
   ω(d₀) = 1, wide rank 0. Clause (3)(c) (Δ = pq odd) only concerns the general rule A4.
3. Richaud–Degert unit: if n² − 1 is squarefree, ε = n + √(n²−1) ([CHM] p. 5, Degert's formula, |r| = 1:
   N(ε) = −sgn r = +1; Computed for all even n ≤ 400). So log ε ≈ log 2n and h ≍ n·L(1,χ)/log n.
4. The identity sees d₀, not n² − 1. With ω(n² − 1) in place of ω(d₀) it fails for 56 of the 72 non-squarefree even
   n ≤ 400 (control). The prime factors that occur to an even power vanish. So rank₂ Cl(K_n) = 1 also holds for
   n² − 1 = pqm², m > 1, which is not a twin pair.
5. Twins: for n = p+1 with p, p+2 prime, Δ = 4p(p+2), Cl⁺[2] ≅ (Z/2)², Cl[2] ≅ Z/2 (Computed B2, [audit] now testing
   the ranks directly). The narrow 4-rank is 1 for p ≡ 1, 7 (mod 8) and 0 for p ≡ 3, 5 (mod 8). [audit] Proof (Proved
   here): with q = p + 2, Δ = p*·q*·(−4) (exactly one of p, q is ≡ 3 mod 4). Every Rédei-matrix entry is one of
   (q*/p) = (±2/p), (p*/q) = (∓2/q), (−4/p), (−4/q), and the Kronecker symbols (p*/2), (q*/2). All of these are
   functions of p mod 8, so the matrix and hence the 4-rank are too. Computed B3 checks this for all 8,168 twin pairs
   5 ≤ p < 10⁶; the Rédei formula itself was checked against a direct computation for all n ≤ 400 (A6). Control: for
   ω(n²−1) = 3 the 4-rank is not a function of n mod 8. [audit] B3 repeats Session 64 item (2) with the full Rédei
   matrix. What is new relative to Session 64 is the rank bookkeeping: its "2-rank = ω(D) − 1" is the wide rank for
   squarefree D; the narrow rank is ω(D), and in general d₀ replaces D.
6. [audit] Parity. λ(f²d₀) = λ(d₀) = (−1)^{ω(d₀)}, so (−1)^{ω(d₀(n))} = λ(n²−1) = λ(n−1)λ(n+1) and
   (−1)^{rank₂ Cl(K_n)} = −λ(n−1)λ(n+1) for even n (Proved here; Computed A7 for even n ≤ 400; the audit checked even
   n ≤ 10⁵).
For odd n, n² − 1 = 8·m(m+1)/2 (n = 2m+1), and d₀ can be ≡ 1, 2 or 3 (mod 4). The general rule (A3, A4) still holds,
but this case is irrelevant for twins.

## 2. What the class-group theorems say, and in which direction (Literature, opened unless marked)
1. **Ranks beyond 2 (no-go (ii)).** [Sm] Thm 1.4, p. 4: the 2^k-class-rank distribution of Q(√−d) over squarefree
   d ≤ N (imaginary fields, all d) is a Markov chain, consistent with Cohen–Lenstra–Gerth. Fouvry–Klüners
   (secondhand: [Sm] p. 4) give the 4-rank distribution by "modifying the strategy used by Heath-Brown". [Sm] p. 7:
   these moment methods "are difficult to use for more specialized sets of integers". [KP] p. 2: Gerth's refinement
   had to "isolate the 'random part' from the 'explicit part', that is Cl⁺(K)[2], where Gauss's genus theory applies".
   [audit] Heuristic (my reading, not stated in the sources): the higher-rank analysis builds on the 2-torsion
   (genus) data, so it takes ω as input and does not output it. The sourced point is only (ii): these are averages
   over all d, not along the family.
   [KP] p. 3: "For the 4-rank, Gauss's genus theory is enough to obtain Rédei's criterion employed by Fouvry and
   Klüners". On the twin family the 4-rank is a congruence condition mod 8 (§1.5), which is local (Type I) information.
2. **Class number one / Biró's method (no-go (i) and wrong direction).** Biró proved Yokoi's (d = m² + 4) and Chowla's
   (d = 4m² + 1) conjectures (secondhand: [KL] Thm 4.1, p. 13, and p. 15; [Mi] p. 2). [BL] p. 1 extends this to
   d = (an)² + 4a, using "the method developed by Biró" and partial zeta values at s = 0 ([BL] p. 2: the Biró–Granville
   formula). These are effective finiteness statements: h = 1 only for an explicit finite list. For d = n² − 1 with n
   even no such method is needed. [KL] Thm 4.5(1), p. 14 (their Δ = m² − 4 with m = 2n even, maximal order) gives
   h = 1 only for Δ ∈ {−4, 12}, by genus theory. By §1, ω(d₀) ≥ 2 already forces 2 | h for every even n ≥ 4 (their
   Thm 4.5(2), about m ≡ 2 mod 4, is our odd-n case). The criteria of Rabinowitsch type ([Mi] Thm 1.3, p. 2: h(m² + 1) = 1 iff m = 2p and
   p² − t(t+1) is prime for all 1 ≤ t ≤ p − 1) run from **small class number to primes**. Small class number occurs
   only finitely often (Siegel). Such criteria can produce primes only inside a finite set. [CHM] p. 3 explicitly
   excludes the case n² − 1 ≡ 3 (mod 4), our twin case, from its class-number-3 criteria.
3. **The twin analogue of the class-number-one problem is a finiteness theorem.** [KL] Thm 1.5, p. 4 (Claimed
   (preprint); proof on p. 21 read [audit]): only finitely many unit-generated **orders** have Cl = Cl[2] (ineffective,
   via Hua's Siegel-type theorem, [KL] Thm 3.2, p. 10). [audit] For the fields K_n this does not follow in general
   (Q(√3) recurs), but for twins Z[√(p(p+2))] is the maximal order, and Cl[2] ≅ Z/2, so h(4p(p+2)) = 2 only for
   finitely many twin pairs. [KL] Table 3, p. 22 (Claimed (preprint): SageMath computation, complete for Δ < 10¹⁰, i.e.
   [audit] p < 50,000) lists the twin fields Δ = 60, 140, 572, i.e. p = 3, 5, 11. Computed B1: within p ≤ 399 these are exactly
   the twin fields with h = 2. The next twin fields have h = 4, 6, 4, 10, …. This is an upper bound on a thin subset of
   twins and says nothing about how many twins exist.
4. **Size of h (no-go (iii)).** [KL] Thm 1.2/3.3, pp. 2, 10: log|Cl(Δ⁺_m)| = log m + o(log m) (ineffective). With
   §1, 2^{ω(d₀)−1} | h gives ω(d₀) ≤ 1 + log₂ h ≈ log₂ n, which is weaker than the trivial ω ≪ log n/log log n.
   [Be] (1.1), p. 1: h ≫_ε D^{1/2−ε}/log ξ_D "from the class number formula and … Siegel". The class number formula
   h·log ε = √d₀·L(1,χ_{4d₀}) (standard, Computed A1 for all n ≤ 400 by counting ρ-cycles) turns every size statement
   into a statement about L(1,χ) = ∏_ℓ(1 − χ(ℓ)/ℓ)^{−1}. For odd ℓ ∤ n² − 1 ([audit] was ℓ ∤ d₀,
   wrong when ℓ divides the square part f), χ(ℓ) = ((n²−1)/ℓ) depends only on n mod ℓ.
5. **Along-family averages.** [KL] p. 23: the mean of |Cl(O_{Δ±_n})[2]| over n ≤ X "reduces by genus theory to a
   statistic on the number of distinct prime divisors of Δ±_n, which seems approachable". [audit] For the orders
   (even n, Δ = 4(n²−1) ≡ 12 mod 16, [KL] Prop. 5.1) this is of type Σ 2^{ω(n²−1)−1}; for the fields K_n it is
   Σ 2^{ω(d₀)−1}. Both are non-negative divisor-type sums (e.g. Σ_n 2^{ω(n²−1)} = Σ_d μ²(d)·#{n : d | n² − 1}; standard,
   not written out here [audit]). The parity-sensitive statistic Σ(−1)^{rank₂ Cl(K_n)} = −Σ_k λ(2k−1)λ(2k+1) (§1.6)
   is a two-point Chowla sum. [audit] Its log-averaged form is Tao's theorem (secondhand, see Sources), the Cesàro form
   is open, and neither is the twin problem.

## 3. L(1,χ) along the family is parity-blind (Heuristic; Computed, Part C)
Here n ≤ 4·10⁶ is even, n² − 1 is squarefree, n ± 1 have no prime factor ≤ 30, and log L_P(1,χ) is the Euler product
truncated at primes < 3000. The means of log L_P are −0.3730 (ω = 2, twins; 26,855 values), −0.3722 (ω = 3, λ = −1;
56,685) and −0.3738 (ω = 4; 38,268), all with sd ≈ 0.294. The two-sample KS distances are 0.0045 (ω = 2 vs 3) and
0.0041 (ω = 2 vs 4), below the 1% critical values 0.0121 and 0.0130. Control: against the unsieved family (n² − 1
squarefree, no small-prime condition) KS = 0.2549 and the mean shifts by 0.188. So L(1,χ) responds strongly to the local
sieve condition and not at all, at this resolution, to the parity of ω. This illustrates (iii). It proves nothing: L(1,χ)
also depends on χ(ℓ) for large ℓ, which a truncated product does not see.

## 4. Computation (code/parity/class_group_twins_check.py; [audit] 18 PASS / 0 FAIL, about 5 s)
- A (2 ≤ n ≤ 400 [audit], 382 distinct fields, h⁺ up to 192): narrow classes computed as ρ-cycles of reduced indefinite forms,
  independently of genus theory; squaring by Dirichlet duplication on a representative whose first coefficient is
  prime to Δ. Checks: h⁺ against the class number formula (log-sine sum; ε from the continued fraction, with a cube-root
  test for d₀ ≡ 1 mod 4); N(ε) two ways; #Cl⁺[2] = 2^{ω(Δ)−1} and = the number of self-inverse cycles; the wide 2-rank
  rule; the even-n identity (§1) with 2 controls ([audit] ω(n²−1) in place of ω(d₀), wide and narrow); [audit] A7, the
  λ identity of §1.6; the narrow 4-rank against the Rédei-matrix formula; the
  Richaud–Degert unit.
- B: twin class numbers; the [KL] Table 3 cross-check; the 4-rank as a function of p mod 8 (twins < 10⁶) with a control.
- C: as in §3 (2 Heuristic PASS lines, 1 control).

## Summary
Located (no-go met). Genus theory makes "p, p+2 prime" exactly equivalent to "n = p+1 even, n² − 1 squarefree,
rank₂ Cl(Q(√(n²−1))) = 1". The narrow rank is ω(d₀), the wide rank ω(d₀) − 1, and d₀ is the squarefree part. This is a
translation (i). The literature read gives three kinds of result. Distributional results for higher ranks are averages
over all discriminants, not along the family (ii) ([audit] "they condition on the genus data" is Heuristic).
Class-number-one and 2-torsion classifications (Biró's method for other Richaud–Degert families; Kopp–Lagarias for this
one, [audit] about orders) are finiteness theorems. Only p = 3, 5, 11 give h = 2 for Δ = 4p(p+2) < 10¹⁰, i.e.
p < 50,000 ([audit] Claimed (preprint); confirmed within p ≤ 399 by the script and p < 200 by the PARI cross-check), and
finiteness holds ineffectively. Size results reduce to L(1,χ), which tracks local data and not ω-parity (iii;
Heuristic, Part C). The success criterion is not met. First unresolved implication (Open; [audit] restricted to the
lower bound): #{n ≤ x : n even, μ²(n²−1) = 1, rank₂ Cl(K_n) = 1} → ∞. By §1 this is the twin prime conjecture itself,
so the class-group route is circular. Remark [audit]: Σ_n (−1)^{rank₂ Cl(K_n)} = −Σ_k λ(2k−1)λ(2k+1) is a two-point
Chowla sum. It is proved in log-averaged form (Tao 2016, secondhand) and open in Cesàro form, and it is not on the route to twins.
