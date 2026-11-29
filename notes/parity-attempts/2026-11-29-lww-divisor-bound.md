# Route card: an elementary replacement for LWW's divisor bound (4.9) (input I1) (2026-11-29)

Session 63 (7:34 PM CT paper run of 28 Nov, started 01:34 UTC 29 Nov). Source: Lü-Wang-Wu, arXiv:2610.20242v2
(SHA-256 7ac34131...2423d000, re-downloaded and matched this run), p. 17, (4.9), and its two uses (4.10) (p. 17) and
(4.50) (p. 26), read in the source this run.

**Classification: proved here (elementary; the pointwise step is of a well-known type, possibly folklore; inequalities of this shape are commonly
attributed to Landreau (1989), which we did not open, so no attribution is claimed).** Input (I1) of the LWW cards is discharged in the weaker
form that the uses need. Audit: see the end of this card.

## Goal, success and no-go criteria
- Goal: avoid Shiu 1980 (not obtainable, notes/sources-needed.md) by proving a bound for
  S(ℓ, H) := Σ_{1≤h≤H, ℓh>2} τ(ℓh − 2)² that is strong enough for every place LWW use (4.9).
- Success: S(ℓ, H) ≪ H·L^{O(1)} uniformly in the ranges of (4.9), and both uses tolerate L^{O(1)} in place of L³.
- No-go: a use of (4.9) that needs the exact power L³ (e.g. against a fixed L^{-A} saving).

## What LWW state and use (read p. 17 and pp. 26-27)
- (4.9): for every odd ℓ ≍ Y = x^{o(1)}, Σ_{h≪X/Y, ℓh>2} τ(ℓh − 2)² ≤ (X/Y)Σ_{d≪X^{3/4}} τ_3(d)/d ≪ XL³/Y.
- (4.10) (Lemma 4.1): Cauchy-Schwarz and (4.9) with ℓ = a and ℓ = b give ≪ L^{4C+3}X/Y per pair (a, b); it is then
  multiplied by the pair count Y²exp(−L^{1/10}) of (4.11). The saving is exp(−L^{1/10}); any L^{O(1)} is absorbed.
- (4.50): the target there is stated as ≪ XY L^{O(1)} ((4.49)), and (4.48) then gets its saving from the factor
  J² exp(−L^{0.1}) (checked in the 2026-11-27-lww-p23-27-reduction card, R6). Any L^{O(1)} is absorbed.
- A text search of the whole v2 text for "(4.9)" finds only these two uses (pdftotext lines 1077 = label, 1082,
  1823). The auditor also searched for τ-sums and Cauchy-Schwarz steps that do not cite the label: (4.51) uses the
  classical Σ_{k≤4X}τ(k)² ≪ XL³ (no AP; not (4.9)); the τ-sums of Section 3 (pdftotext lines 823, 931) are of other
  types. In the project's cards, (I1) enters only through R1 (Lemma 4.1) and R6(a) ((4.50)).
- So the no-go criterion is not triggered: both uses need only L^{O(1)}.

## Statement proved here
**Proposition.** For all integers ℓ ≥ 1 and H ≥ 1 with ℓ ≤ H,
  S(ℓ, H) = Σ_{1≤h≤H, ℓh>2} τ(ℓh − 2)² ≤ 192·H·(1 + log H)^{256}.
Neither oddness of ℓ nor ℓ ≍ Y is needed. In LWW's setting take H = ⌊(4X + 2)/Y⌋ (ah = mn + 2 ≤ 4X + 2 and a ≥ Y,
as in R1 of the p23-27 card; S is monotone in H). Since ℓ ≤ 4Y, X = MN ≍ x and Y = x^{o(1)}, ℓ ≤ H once Y² ≤ X/2, i.e. for x large, and 1 + log H ≪ L, and the proposition gives S ≪ (X/Y)L^{256}, which replaces XL³/Y in (4.10) and (4.50) (the L-power in
the proof of Lemma 4.1 becomes 4C + 256; in (4.50) it is inside L^{O(1)}).

## Proof
**Step 1 (pointwise).** Let n ≥ 1 and k ≥ 1. Then τ(n) ≤ 2^{2k−1}·τ(d*)^{2k} for some d* | n with d* ≤ n^{1/k}.
- Put t = n^{1/(2k)} and write n = n_1 n_2, where n_1 is the product (with multiplicity) of the prime factors > t and
  n_2 that of those ≤ t.
- n_1 has r < 2k prime factors counted with multiplicity: otherwise n ≥ n_1 > t^{2k} = n. As τ is submultiplicative
  (τ(ab) ≤ τ(a)τ(b)) and τ(p) = 2, τ(n_1) ≤ 2^r ≤ 2^{2k−1}.
- List the prime factors of n_2 (with multiplicity) in any order and cut the list greedily: close a block as soon as
  its product exceeds t. Each closed block has product in (t, t²], because its product before the last prime was ≤ t
  and that prime is ≤ t. If c blocks are closed, then t^c < n_2 ≤ n = t^{2k} (when c ≥ 1), so c ≤ 2k − 1. With the
  final open block (product ≤ t; possibly empty, product 1) there are at most 2k blocks b_1, ..., b_s, each dividing
  n and each ≤ t² = n^{1/k}.
- τ(n_2) ≤ ∏τ(b_i) ≤ (max_i τ(b_i))^{2k}, since τ ≥ 1. Take d* the block with the largest τ (d* = 1 if n_2 = 1).
- So τ(n) ≤ τ(n_1)τ(n_2) ≤ 2^{2k−1}τ(d*)^{2k}. ∎
- Consequently τ(n)² ≤ 2^{4k−2}·Σ_{d|n, d≤n^{1/k}} τ(d)^{4k}. We use k = 2: τ(n)² ≤ 64·Σ_{d|n, d≤√n} τ(d)^8.

**Step 2 (τ^m ≤ τ_{2^m}).** For m ≥ 1 and every d, τ(d)^m ≤ τ_{2^m}(d), where τ_r(d) is the number of ordered
factorisations of d into r factors.
- Both sides are multiplicative; at p^j they are (j + 1)^m and C(j + M − 1, M − 1) with M = 2^m.
- For j = 0 both are 1. For j ≥ 1: (j + 1)^m = ∏_{i=1}^{j}(1 + 1/i)^m and C(j + M − 1, M − 1) = ∏_{i=1}^{j}(1 + (M − 1)/i).
- For 0 < u ≤ 1, convexity of u ↦ (1 + u)^m gives (1 + u)^m ≤ 1 + u(2^m − 1) (the chord from u = 0 to u = 1).
  Apply this with u = 1/i and take the product. ∎
- Hence Σ_{d≤y} τ(d)^m/d ≤ Σ_{d≤y} τ_{M}(d)/d ≤ (Σ_{e≤y} 1/e)^M ≤ (1 + log y)^M, because τ_M(d)/d is the sum of
  ∏ 1/e_i over factorisations d = e_1···e_M, and every e_i ≤ y.

**Step 3 (counting h).** For d ≥ 1, #{1 ≤ h ≤ H : d | ℓh − 2} ≤ 2H/d + 1.
- If g = gcd(ℓ, d), a solution needs g | 2. Then ℓh ≡ 2 (mod d) is equivalent to (ℓ/g)h ≡ 2/g (mod d/g), one residue
  class mod d/g, so the count is ≤ gH/d + 1 ≤ 2H/d + 1. (For odd ℓ, g = 1.)

**Step 4 (sum).** Let N = ℓH; every n = ℓh − 2 in S satisfies 1 ≤ n < N. By Step 1 (k = 2), with d ≤ √n ≤ √N ≤ H
(as ℓ ≤ H):
  S ≤ 64·Σ_{d≤H} τ(d)^8·#{h ≤ H : d | ℓh − 2} ≤ 64·Σ_{d≤H} τ(d)^8(2H/d + 1) ≤ 192·H·Σ_{d≤H} τ(d)^8/d,
using 1 ≤ H/d for d ≤ H. By Step 2 with m = 8, M = 256: S ≤ 192·H·(1 + log H)^{256}. ∎

## Checks (Computed)
Script code/parity/lww_divisor_bound_check.py (/usr/bin/python3 -I; ~8 s; output .out; exact integer arithmetic):
- (A) Step 1 for all n ≤ 300,000 and k = 1..4 (max ratio τ(n)/bound: 0.5, 0.25, 0.125, 0.0625). Negative control
  "τ(n) ≤ max τ(d)" (constant 1) fails for k = 2, 3, 4 (for k = 1 it is vacuous, since d = n is allowed; not
  counted). Caveat (audit): at n ≤ 3·10^5, (A) cannot distinguish the exponent 2k from 2k − 1 or k, nor the range
  n^{1/k} from n^{1/(2k)}; it is a sanity check, the proof carries the weight.
- (B) Step 2 at prime powers, j ≤ 300, m ≤ 8; control with 2^m − 1 in place of 2^m fails.
- (C) Step 3 (count ≤ gH/d + 1, and no solutions unless g | 2), and S ≤ 64·Σ_{d≤√(ℓH)}τ(d)^8·#{h : d | ℓh − 2}
  (sharper than, and implying, the Step 4 sum over d ≤ H), exactly, for 27 pairs (ℓ, H) with ℓ ≤ H, ℓH ≤ 300,000;
  controls "count ≤ H/d" and "count ≤ H/d + 1" (g dropped; fails for even ℓ) both fail. 6 of 6 applicable controls caught. Ratios S/(H log³H) are 0.11-2.4 (consistent
  with LWW's L³, which we do not prove); the intermediate bound is loose by factors 8.8·10^5 to 3.0·10^8 at these sizes.
- These checks test the algebra only; no asymptotic statement can be tested numerically.

## What this does and does not do
- Discharges (I1) for the LWW chain in the form used: (4.10) and (4.50) hold with L^{4C+256} (resp. L^{O(1)}).
  The Prop. 4.2 chain no longer rests on Shiu or on (I1). It remains conditional on the inputs listed in the earlier
  cards: for example I2 (Mertens), Weil/Estermann (A.2), U2-U7 of the 2026-11-26 Prop. 4.5(i) card, the Prop. 4.6
  inputs (I1-I11 of the p55-58 card, of which I7 is discharged under R1) and U1-U11 of the p48-53 card.
- It does not prove LWW's L³ (that needs Shiu-type or other finer arguments), and nothing needs it.
- It does not check Section 5 or the paper as a whole. No error in LWW found (T1 of the p23-27 card, the middle
  inequality of (4.9), remains unreconstructed as printed; it is not needed now).
- Twins (K = 0) are untouched. There is no parity-breaking content, and nothing here bears on the twin prime
  conjecture.
- First unresolved implication of the LWW check: U2-U7 of the 2026-11-26 Prop. 4.5(i) card, then Section 5.

## Audit
notes/parity-attempts/2026-11-29-lww-divisor-bound-audit.md (fresh-context, adversarial; 0 errors, 0 gaps,
1 overstatement, 2 slips, 3 style; all applied: the dependency list (#1), H fixed (#2), check (C) wording and loss
factors (#3), new controls and the (A) caveat (#4), the semantic search for other uses (#5), the Landreau pointer
(#6)). Verdict: "proved here" justified; (I1) discharged for the LWW chain. Script re-run after the control changes:
0 failures, 6/6 applicable controls caught.
