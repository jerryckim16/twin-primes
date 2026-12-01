# Rung 186: the masked q-van der Corput rerun in the proof of [8] Lemma A.3

2026-12-01, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the project's bound.
186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact unless marked float); **[Cl]** claimed in a source, proof not checked
here; **[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

## What is checked

The "next first unresolved implication" of `notes/oai186-mass-A3-check.md`: the body of [8]'s proof of Lemma A.3
(p. 32), i.e. the rerun of [15] Prop 4.12 (both parts) and of the proof of Cor 4.16 for the masked summand
E_{d1}(c1; n+l1) E_{d2}(c2; n+l2), with the expansion 1_{v∉Z} = 1 − Σ_{z∈Z} 1_{v≡z (p)} at zero-phase primes, the
masked complete and translated-difference sums, the off-diagonal bound, and the claim that "the published gcd
summation applies unchanged".

The statement of Lemma A.3, its match with [15] Cor 4.16, the r, s choice, N ≥ d, and the application ranges were
checked in the mass-A3 card and are not redone here.

Not re-proved, and named where they enter: [15] Lemma 4.2 (Weil/Perelmuter: one-variable sums with a rational
phase P/Q are ≪ √p, with a constant depending on the degrees, provided P/Q mod p is not of the Artin-Schreier form
g^p − g + c, (4.1) [corrected in audit: the card said "nonconstant rational phase"; every phase used here has a
simple pole, and a pole of g would give a pole of order ≥ p, so (4.1) cannot hold]) **[Cl]**; [15] Lemma 4.9 (completion of sums)
**[Lit, proof read]**, not re-derived.

## Sources

- [8] OpenAI, "Improved short gaps between primes", fetched with curl on 1 Dec 2026 from
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf into a new empty directory
  `/tmp/claude-0/mqvdc/s8/`. SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (same as
  earlier cards). Pages 32-33 read with `pdftotext -layout`, and p. 32 was also read as an image (`pdftoppm -r 150`).
  **Note on the task's path:** the brief named `code/third_party/openai186/short_gaps_numerics.pdf` as [8]. That
  file (SHA-256 `79190b2c...c90031`, 23 pp., "Numerical certificate for prime gaps at most 186") is [14], not [8],
  and has no Lemma A.3. The CDN file used by all earlier cards was used instead.
- [15] D.H.J. Polymath, arXiv:1402.0811v3, fetched from https://arxiv.org/pdf/1402.0811v3 into
  `/tmp/claude-0/mqvdc/s15/`. SHA-256 `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (same as
  earlier cards). PDF pp. 24-38 read with `pdftotext -layout`, and p. 35 also as an image. Used: p. 24 (e_q on P¹,
  Example 4.1), pp. 24-25 (Lemma 4.2), p. 26 (Lemma 4.4), pp. 27-28 (Prop 4.6, Lemma 4.8), pp. 29-32 (Lemma 4.9 and
  its proof), pp. 32-36 (Prop 4.12 and its proof, (4.18)-(4.24)), pp. 37-38 (Cor 4.16 and its proof).

No source failed to open, so there is no new entry in `notes/sources-needed.md`.

Script: `code/oai186_masked_qvdc_check.py`, run with `/usr/bin/python3 -I` (Python 3.13, standard library only).
Output: `code/oai186_masked_qvdc_check.out`. **63 checks, 0 failures, 7 negative controls. Runtime 21 s.**
Exact checks use integer exponent vectors in Z[ζ_p] (a vector is 0 iff it is constant) or `Fraction`. The four
"max |S|/√p" families (A3a, A4b) and B3 are float. Each sum there has at most 37 terms, so the rounding error is
below 1e-12.

## What [8] says (p. 32, [Lit], image read)

After n = a + dv (X = N/d, m = q/d), primes p | d give constants of modulus ≤ 1. For p | m, CRT leaves
F_p(v) = 1_{v∉Z_p} e_p(f_p(v)), where f_p is proper with at most two simple poles and |Z_p| ≤ 2, and "Z_p retains
all original denominator zeros". Then:
(a) at nonzero-phase primes the masks change complete Fourier sums by ≤ 2 terms and translated-difference sums by
≤ 4 terms;
(b) outside bounded primes, a translated difference vanishes exactly when p | h;
(c) at zero-phase primes, "in the sum and its correlations", expand 1_{v∉Z}. There are ≤ 5^{ω(q)} terms, and the
scale never increases;
(d) for m = rs the surviving phase factors satisfy r0 | r and s0 | s. On s0 the off-diagonal bound is
q^ε(√s0 + Y√((s0,h))/√s0) at scale Y, and "the published gcd summation applies unchanged". Scales below one
contribute O(q^ε);
(e) each active exclusive prime has normalized mean −1/p, the other local means have modulus ≤ 1, and this gives B
in each term;
(f) so |S| ≪ q^ε(√m + XB) and |S| ≪ q^ε(√X(√r + s^{1/4}) + XB).

[15]'s argument being rerun ([Lit], pp. 33-36). It first removes the primes below a fixed bound by splitting n into
a bounded number of classes. It then replaces q by q1 = q/(f,q), which makes (f,q) = 1. (4.18) is completion
((4.14)) plus Prop 4.6 at every frequency. For (4.20), assume N ≤ s (otherwise (4.18)) and r ≤ N (otherwise
trivial). Take K = ⌊N/r⌋, shift by kr, use e_q(f(n+kr)) = e_r(·f(n)) e_s(·f(n+kr)), and apply Cauchy-Schwarz to get
(4.22). The diagonal gives (4.23). Off the diagonal, (s,g) | (s,k−l), so
A(k,l) ≪ q^ε(s^{1/2} + N s^{-1/2}(s,k−l)^{1/2} 1_{N ≥ s/(s,k−l)}). Then
1_{N≥s/(s,k−l)} ≤ √((s,k−l)N/s), and Lemma 1.4 gives Σ_{k≠l}(s,k−l) ≪ K²q^ε.

## Reconstruction of the masked argument (step table)

Write m = m0·m1, where m0 is the product of the zero-phase primes (f_p ≡ 0 in F_p(X)) and m1 the product of the
rest. The masks are the only reason F is not m1-periodic.

| # | Step | Reconstruction | Status |
|---|---|---|---|
| 1 | Reduction to local factors | E_m(c;t) = 1_{(t,m)=1} e(c t̄/m) is m-periodic. Over n = a + dv it factors by CRT into a constant for p \| d (fixed class n ≡ a mod p) times Π_{p\|m} F_p(v), masks included. Exact on 400 random instances, degenerate c, l included [C: B2] | [P + C] |
| 2 | Bounded primes | As in [15]: split v modulo the product of the primes below a fixed bound. On each class those local factors are constant (mask or phase), so the sum is a bounded combination of sums of the same shape without them. The only exceptional prime for (b) is p = 2: f(X+t) − f(X) ≡ 0 with t ≠ 0 forces f ≡ 0 for every p ≥ 3 (exact, partial fractions, p = 3..31 [C: A1]; [corrected in audit: the computation
covers only p ≤ 31, the general case is the proof: f(X+t) = f(X) forces the pole set P to satisfy P − t = P, so P is
a union of cosets of ⟨t⟩ = F_p, impossible for 1 ≤ |P| ≤ 2 < p]), and p = 2 has f = 1/X + 1/(X+1) [C: A1N, NEG] | [P + C]; TERSE in [8] |
| 3 | Zero-phase expansion in the sum | Π_{p\|m0} 1_{v∉Z_p} = Σ_{e\|m0} (−1)^{ω(e)} Σ_{z} 1_{v≡z (e)}, with ≤ 3^{ω(m0)} terms (exact [C: B1]). Term (e,z): v = z + ew gives a sum S_{e,z} at scale Y = X/e ≤ X of G(z+ew), where G = Π_{p\|m1} F_p is m1-periodic and w ↦ z + ew is a bijection mod m1 (e \| m0 is coprime to m1). End-to-end exact identity S = Σ ± S_{e,z} on 60 interval instances, 31 zero-phase primes, 5 of them degenerate shared primes [C: B7]. Dropping the expansion changes S in 18 of 60 [C: B7N, NEG] | [P + C] |
| 4 | Masked local complete sums with linear twist (completion step) | Nonzero-phase p: \|Σ_v F_p(v)e_p(hv)\| ≪ √p for every h, including h ≡ 0. This is Weil ([15] Lem 4.2 [Cl]) applied to [15]'s combined e_p(f_p), plus ≤ 2 masked points: masked and combined values differ only on Z_p, in ≤ 2 points (exact [C: A2c]). Phase f_p + hv is nonconstant because f_p has a pole. Finite instances: max \|S\|/√p = 1.45, 1.70, 2.43, 2.13, 2.73, 2.86, 2.57 for p = 5..23, all configurations [C float: A3a]. Zero-phase p: the sum is p − \|Z_p\| at h = 0 and −Σ_{z} e_p(hz) otherwise (exact [C: A3b]), so √p fails at h = 0 [C: A3N, NEG]. This is why step 3 comes first | [P] relative to Weil [Cl]; [C] |
| 5 | Bound (I): \|S\| ≪ q^ε(√m + XB) | For each (e,z) with Y ≥ 1, use (4.12) of [15] Lem 4.9 with modulus m1. The error is ≪ m1^{1/2}(log)^{O(1)}·sup_{h≢0}\|FT\| ≪ q^ε√m1 by step 4 (CRT product of local bounds, C^{ω} = q^{o(1)}). The main term is (Y/m1)\|Σ_{mod m1} G\| = Y·Π_{p\|m1}\|mean_p\|. For Y < 1 the sum has O(1) terms. Summing the ≤ 3^{ω} terms gives ≪ q^ε(√m + X·Π_{p\|m0}(1+2/p)·Π_{p\|m1}\|mean_p\|). (4.12) needs no M^{-A} tail, unlike (4.14), which [15] uses. Lem 4.9's derivative hypothesis is log^{O(1)}M. Its proof (p. 31, read) uses only \|ψ̂(s)\| ≪ L(1+\|s\|)^{-A}, so derivative bounds (log 2qN)^{O(1)} at the subscale X/e cost (log 2qN)^{O(1)} ≪ q^ε | [P] relative to Lem 4.9 [Lit] and Weil [Cl] |
| 6 | Means give B (item (e)) | Exclusive nonzero-phase p (p \| δ_i', p ∤ c_i): the masked sum is exactly −1 (exact [C: A3c]), so the mean is −1/p, which is the B-factor 1/p. Exclusive zero-phase (p \| c_i): mean (p−1)/p ≤ 1 = B-factor (and in m0 the factor 1/e ≤ 1). Shared p: B-factor 1 and \|mean\| ≤ 1. p \| d: removed by δ_i' and constant. Global \|mean\| ≤ B on 400 instances (max ratio 1.0000, float [C: B3]). With δ_i in place of δ_i' the bound fails [C: B3N, NEG] | [P + C] |
| 7 | q-van der Corput shift with masks | For m1 = r0s0 (r0 = (r,m1), s0 = (s,m1)), G = G_{r0}G_{s0}, with masks factoring by CRT and G_{r0} r0-periodic. So G(z+e(w+kr0)) = G_{r0}(z+ew)·G_{s0}(z+ew+ekr0) (exact for every r \| m, 400 instances [C: B4]). \|G_{r0}\| ≤ 1, so Cauchy-Schwarz goes as in [15]: \|S_{e,z}\|² ≪ (Y/K²)Σ_{k,l}A(k,l), with K = ⌊Y/r0⌋ and the diagonal ≪ KY(log)^{O(1)} | [P + C] |
| 8 | Translated differences (items (a), (b)) | A(k,l) has local function F_p(v+t1)·conj F_p(v+t2) at p \| s0, with t1 − t2 = e(k−l)r0. If p ∤ (k−l), then p ∤ t1 − t2 (e, r0 are prime to p), and the difference is a nonzero rational function [C: A1]. It differs from [15]'s e_p(g) only on Z_p ∪ (Z_p − t), in at most 2 points observed (bound 4) [C: A4a]. Twisted sums: max \|·\|/√p = 1.12, 1.40, 1.96, 2.23 for p = 5..13, all t ≠ 0, all twists [C float: A4b]. If p \| (k−l), the two masks coincide and the phase cancels, leaving the mask 1_{v∉Z_p'} (exact sums [C: A4c]) | [P + C] relative to Weil [Cl] |
| 9 | Zero-phase expansion in the correlation; off-diagonal bound (item (d)) | Expand the masks at p \| (s0, k−l) (≤ 3 terms each, since the two shifted copies coincide; exact [C: B1]. [corrected in audit: the card added "≤ 5 if zero-phase primes of f were carried into the correlation instead of step 3". 5 = 1 + 4 is only the term count for expanding a union of two shifted mask sets [C: B1, B1N]. That route is not a valid alternative: a zero-phase prime of s0 left in the correlation has frequency-0 local sum ≍ p, not ≪ √p (A3N), so the off-diagonal bound would lose a factor √e0, e0 = zero-phase part of s0. Step 3 must come first.]). Each term is periodic mod s'' = s0/(s0,k−l) at scale ≤ Y. Completion with step 8 gives ≪ q^ε(√s'' + (Y/s'')·C^{ω}√s''), since every local complete sum at p \| s'' is ≪ √p, including frequency 0. That is ≤ q^ε(√s0 + Y√((s0,k−l))/√s0), exactly [8]'s bound. It is [15]'s per-(k,l) bound with the indicator 1_{N≥s/(s,k−l)} dropped [Lit + P] | [P] relative to Lem 4.9, Weil |
| 10 | gcd summation ("applies unchanged") | Σ_{k≠l} Y s0^{-1/2}(s0,k−l)^{1/2} ≤ Y s0^{-1/2}Σ(s0,k−l) ≤ 2Y s0^{-1/2}K²τ(s0), by Σ_{h≤H}(s,h) = Σ_{t\|s} t⌊H/t⌋ ≤ Hτ(s) (exact, 86870 cases [C: B5]). With Y ≤ s0 this is ≪ q^εK²√s0, which is [15]'s conclusion after (4.24). [15]'s extra step 1_{N≥s/(s,h)} ≤ √((s,h)N/s) is not needed without the indicator; both reduce to the same divisor sum [C: B5b] | [P + C]; FORM |
| 11 | Per-term case split | (i) Y ≥ s0: use bound (I) for the term, with √m1 ≤ √(Yr0). (ii) r0 > Y: trivially Y ≤ √(Yr0). (iii) otherwise K ≥ 1 and Y/K < 2r0, so \|S_{e,z}\|² ≪ q^ε(Yr0 + Y√s0) (exact grid [C: B6]). Y/K ≤ r0 is false (floor loss) [C: B6N, NEG], and Y > s0 breaks step 10 [C: B6N2, NEG]. So \|S_{e,z}\| ≪ q^ε(√Y(√r0 + s0^{1/4}) + Y·means) ≤ q^ε(√X(√r + s^{1/4}) + XB) | [P + C]; TERSE in [8] |
| 12 | Assembly | Summing ≤ 3^{ω(q)} terms (q^{o(1)}) gives (f). Choosing r (mass-A3 card, step 2) then gives (A.4) and (A.5) | [P] |

## Findings

**No ERROR and no GAP in [8].**

1. **GAP (minor) in [15]'s proof of Cor 4.16, repairable by the same zero-phase expansion that [8] uses** [corrected
   in audit: the card said "closed by [8]'s masked formulation". [8]'s Lemma A.3 bounds the E_m summand, which differs
   from [15]'s summand at p | c_i, so it does not literally cover [15]'s sum. See the audit for the wording and the
   repair.] [15] p. 37 writes
   e_{d1}(c1/(n+l1)) e_{d2}(c2/(n+l2)) = e_q(f(n)) "by the Chinese Remainder Theorem", for one rational function f,
   and then applies Prop 4.12, which reduces f mod p as a rational function (p. 24). At a shared prime p | (d1,d2)
   with l1 ≡ l2 and α1 + α2 ≡ 0 ≢ α1 (the local coefficients after CRT), the reduced f_p is 0, so e_p(f_p) = 1
   everywhere. The factor product is 0·0 = 0 at n ≡ −l1 (p). The identity therefore fails on a whole residue class,
   not at O(1) points. Exhaustively, for p = 5, 7, 11, 13 these are the only failing configurations, each fails at
   exactly one point [C: A2b], and an integer instance gives sums 800 vs 1000 over n ≤ 1000 [C: A2d]. The bound of
   Cor 4.16 is not contradicted. The discrepancy is a masked sum of the same shape, and [8]'s expansion handles it
   (step 3; "Z_p retains all original denominator zeros" is exactly this point). [corrected in audit: "harmless" is
   **[P, sketch]**, not checked line by line. The repair is inclusion-exclusion over the degenerate primes D, giving
   sums of e_q(f(n)) over n ≡ −l1 (e), e | D, which are handled as in [15]'s d > 1 case with δ_i' unchanged, because
   degenerate primes are shared. The main term is untouched, since [15] Lemma 4.8 bounds the true product directly.
   The failure under [15]'s conventions: if l1 = l2 in Z, then f = 0 in Q(X) and it fails under every reading. If
   only l1 ≡ l2 (p), it fails under the rational-function reduction of p. 24, which Prop 4.12 forces through
   q → q/(f,q). Reading f(n) as a number in P¹(Q) (lowest terms) can agree with the left side: d1 = d2 = 5,
   c = (1, −1), l = (0, 5) gives 800, 800 against 1000 for the function reading (audit recomputation). That reading
   is not the one Prop 4.12 sums.] Not checked: whether the degenerate
   configuration can occur in [15]'s own uses of Cor 4.16 (pp. 53-56).
2. **FORM ([15] p. 24 convention).** For x ∈ P¹(Q), e_p(x) is defined through lowest terms. Read that way,
   n ↦ e_p(c/(n+l)) with p | c is not p-periodic: e_7(7/n) at n = 7, 14, 49 gives e(1/7), e(4/7), 0 [C: A2e]. The
   rational-function reading, used in Example 4.1 and in Prop 4.12, gives 1 at all three. [8]'s E_m(c;t) = 1_{(t,m)=1}
   e(c t̄/m) is periodic and unambiguous, and steps 1-12 use only it.
3. **TERSE ([8] p. 32).** The order of operations is left implicit: zero-phase primes are expanded *before*
   differencing (step 3, needed because of A3N) [corrected in audit: not fully implicit. [8]'s "the *surviving*
   phase factors satisfy r0 | r, s0 | s" signals that zero-phase primes are gone before differencing. This order is
   also the only one that gives [8]'s stated off-diagonal bound (step 9 correction)], and the zero-phase primes *of the correlation*, p | (s0,h), are
   expanded again after it (step 9). Also implicit: the per-term case split Y vs s0, r0 vs Y (step 11, as in [15]'s
   "assume N ≤ s", "r ≤ N"), and the bounded-prime splitting (step 2). All were reconstructed without new ideas.
4. **FORM ([8], counts).** "At most 5^{ω(q)} terms" is a valid upper bound. With the order of step 3, 3^{ω} per
   expansion suffices; 5^{ω} is the count if zero-phase masks are carried into the correlation (union of two shifts,
   ≤ 4 points) [C: B1]. [corrected in audit: 5^{ω} is the term count for expanding a union of two shifted mask
   sets. Carrying f's zero-phase masks into the correlation does not give [8]'s off-diagonal bound (see step 9), so
   this is not an alternative order.] "At most four terms" for translated differences is also a valid upper bound; at most 2 were
   observed for p ≤ 13 [C: A4a].
5. **FORM ([8], off-diagonal).** [8]'s bound drops [15]'s indicator 1_{N≥s/(s,k−l)}. The gcd summation then needs
   only the divisor sum and Y ≤ s0 (steps 10-11). "Applies unchanged" holds up to this simplification [P + C].
6. **FORM (this task's brief).** It named `short_gaps_numerics.pdf` ([14]) as [8]. The correct file was used (see
   Sources).

## Classification

**Proved relative to named inputs.** The masked rerun in [8]'s proof of Lemma A.3 reconstructs step by step
([P + C], steps 1-12). Its bounds |S| ≪ q^ε(√m + XB) and |S| ≪ q^ε(√X(√r + s^{1/4}) + XB) follow from:
- [15] Lemma 4.2 (Weil: ≪ √p for a nonconstant rational phase with boundedly many poles) **[Cl]** (finite instances
  [C]: A3a, A4b);
- [15] Lemma 4.9 (4.12), completion of sums **[Lit, proof read]**;
- elementary facts proved or computed here (partial fractions, CRT with masks, the expansion identity, the divisor
  sum Σ_{h≤H}(s,h) ≤ Hτ(s), the case-split arithmetic).
No ERROR or GAP in [8]. [8]'s masked formulation also closes a small gap in [15]'s own proof of Cor 4.16
(finding 1). [corrected in audit: the gap in [15] is repairable by the same expansion, [P, sketch], but [8]'s lemma
does not literally cover [15]'s summand (finding 1). Lemma 4.2 enters through the Artin-Schreier exclusion (4.1),
which is automatic for the phases here.] With this card, Lemma A.3 of [8] is checked in statement (mass-A3 card) and in proof (this card),
relative to Weil and Lemma 4.9.

Counts: 12 steps. 6 findings: 0 ERROR, 0 GAP in [8], 1 GAP (minor) in [15] repaired by [8], 1 TERSE, 4 FORM.
[corrected in audit: "repaired by [8]" → "repairable by [8]'s expansion technique".]
Script: 63 checks, 7 negative controls, 0 failures, 21 s.

**Next first unresolved implication.** No card has checked [8] §A.3, "Hyper-Kloosterman correlations" (p. 33):
- Lemma A.4's second estimate (A.6), Σ_t K2(A/t;p)K2(B/(t+1);p) ≤ 8p√p, obtained via u ↦ u^{-1} in [5, Prop. 2]
  and a normalization change;
- the unit-masked correlation C_p(a,b;h), with the orthogonality formula C_p(a,b;0) = p1_{a=b} − 1 − p^{-1} − p^{-2}
  and the bound |C_p| ≤ 9√p for h ≠ 0;
- Lemma A.5 (A.7) via [15] Lem 6.25 / Lem 4.9.
The orthogonality identity, the normalizations, and the masked-point corrections (|Kl3(0;p)|² = p^{-2}) are finite
claims that can be checked exactly for small p. The Deligne/Katz bounds themselves are literature inputs ([10], [5]).

## Audit (fresh-context, Session 69)

Auditor: a fresh-context agent. Sources re-hashed: [8] `456f05e0…0930`, [15] `f4b4556f…b65c` (both match). I read [8]
pp. 32-33 (`pdftotext -layout`, plus an image of p. 32). In [15] I read §4.1 (pp. 23-24: e_q on P¹, the
rational-function convention, Example 4.1), Lemma 4.2, Lemma 4.4, Lemma 4.8, Lemma 4.9 and its proof, Prop 4.12
and its full proof (pp. 32-36), and Cor 4.16 and its proof (pp. 37-38). PDF pages equal printed pages. I re-ran the
script: 63 checks, 0 failures, 7 negative controls, 22.4 s. The output matches the committed `.out` apart from the
runtime line. The script is not buggy and was not changed.

**Question 1: does the [15] GAP survive? Yes, with sharper wording.**
- [15] p. 24 says that for a rational function f and prime q, one writes f^(q) = P1/Q1 coprime in F_p[X] (reduce the
  function, then evaluate). Example 4.1 confirms this. Prop 4.12's first reduction, q → q1 = q/(f,q) with
  e_q(f(n)) = e_{q1}(P(n)/(q2Q(n))), only makes sense under this reading.
- Degenerate shared p (l1 ≡ l2, A1 + A2 ≡ 0 ≢ A1, with A_i = c_i q/d_i): the numerator A1(X+l2) + A2(X+l1) ≡ 0
  mod p, so p | (f,q). Prop 4.12 drops p, and its p-component is 1. The left side is 0·0 at n ≡ −l1 (p).
- So the identity used on p. 37 fails on that residue class. A2b confirms exhaustively for p ≤ 13 that this is the
  only failure.
- If l1 = l2 in Z (the card's A2d instance), then f = 0 in Q(X), and the failure holds under every reading of e_q.
- The P¹(Q) "lowest terms number" reading of f(n) can match the left side when only l1 ≡ l2 (p). My recomputation
  for d1 = d2 = 5, c = (1, −1), l = (0, 5) gives 800 (left side), 800 (number reading) and 1000 (function reading).
  But that reading is neither q-periodic nor what Prop 4.12 sums.
- The worked example (800 vs 1000) is correct. I recomputed it independently with lowest-terms evaluation. The
  Cor 4.16 bound is not violated there (B = 1).

**Is it harmless?** Yes, but only at sketch level **[P, sketch]**.
- The true sum equals Σ_{e | D} (−1)^{ω(e)} Σ_{n ≡ −l1 (e)} ψ e_q(f(n)), where D is the product of the degenerate
  primes.
- Each piece is a progression sum with e | q. It is treated like [15]'s d > 1 case: apply Prop 4.12 to the
  substituted function. δ_i' is unchanged because degenerate primes are shared, and the bound is monotone under
  r → r/(r,e) and s → s/(s,e).
- The main term is unaffected. [15] bounds it with Lemma 4.8, which bounds the true product.
- The repair is not literally "[8]'s Lemma A.3", because [8]'s E_m summand differs from [15]'s at p | c_i.

**Recommended wording:** "GAP (minor) in [15] Cor 4.16 proof. Under [15]'s own convention (p. 24: reduce f mod p as
a rational function, forced by Prop 4.12's q → q/(f,q) step), the CRT identity e_{d1}(c1/(n+l1)) e_{d2}(c2/(n+l2))
= e_q(f(n)) fails on n ≡ −l1 (p) for each shared p with l1 ≡ l2 (p) and c1q/d1 + c2q/d2 ≡ 0 ≢ c1q/d1 (p). The
statement of Cor 4.16 is unaffected [P, sketch]: the true sum is an inclusion-exclusion of progression sums handled
as in the d > 1 case. Whether the configuration occurs in [15]'s applications was not checked."

**Findings of this audit**

| # | Class | Where | Finding | Fix |
|---|---|---|---|---|
| 1 | OVERSTATEMENT | Finding 1, Classification, Counts | "closed / repaired by [8]'s masked formulation". [8]'s Lemma A.3 covers the E_m summand, not [15]'s (which differs at p \| c_i). The repair uses the same expansion technique, and its harmlessness is a sketch | Corrected in place; wording above |
| 2 | OVERSTATEMENT | Step 9, Finding 4 (and Finding 3) | The card presented "carry zero-phase masks into the correlation, ≤ 5 terms" as an alternative order explaining [8]'s 5^{ω}. It is not one: a zero-phase prime of s0 left in A(k,l) has frequency-0 local sum ≍ p (A3N, A3b), so the off-diagonal bound loses √e0. Step 3's order is required, and [8] signals it ("surviving phase factors"). 5^{ω} is a valid but loose count (union of two shifted sets) | Corrected in place |
| 3 | SLIP | "Not re-proved" | [15] Lemma 4.2 was paraphrased as "nonconstant rational phase". Its hypothesis is the exclusion of g^p − g + c. This is automatic here, since every phase has a simple pole | Corrected in place |
| 4 | SLIP | Step 2 | "for every p ≥ 3" was supported only by computation for p ≤ 31 | One-line coset proof added in place |
| 5 | SLIP | Finding 1 | The convention point was not made precise. The failure holds under every reading only when l1 = l2 exactly. Otherwise it holds under the function reading, which Prop 4.12 requires | Corrected in place |
| 6 | STYLE | Script A2d | The left-hand count is hand-coded (`0 if n % p == 0 else 1`), not evaluated through the e_p conventions, so the check is close to tautological. I recomputed it independently with lowest-terms evaluation: same 800/1000. Not a bug | None (script unchanged) |

**Checked and found sound:**
- The quotation of [8] p. 32 (image-checked).
- The summary of [15]'s Prop 4.12 proof, including the K = ⌊N/r⌋ shift, (4.22)-(4.24), and the indicator step.
- Steps 1, 3, 5-8 and 10-12. This includes the use of (4.12) rather than (4.14), and the subscale derivative-bound
  remark against the Lemma 4.9 proof.
- The B-factor bookkeeping: exclusive nonzero-phase mean −1/p; zero-phase and shared primes have B-factor 1.
- Σ_{k≠l}(s0,k−l) ≤ 2K²τ(s0).
- The observation that [15]'s indicator step is unnecessary given N ≤ s.
- The case split Y vs s0 and r0 vs Y.

**Question 3: is the classification justified?** "Proved relative to named inputs (Weil [Cl], Lemma 4.9 [Lit]);
0 ERROR, 0 GAP in [8]" is justified. I found no ERROR or GAP in [8]'s proof of Lemma A.3. "Proved" means a
step-by-step reconstruction at the level of detail of [15]'s own proof. The dense-divisibility and r-choice step is
covered by the mass-A3 card, not here.

**Verdict: card stands, with corrections.** Audit counts: 0 ERROR, 0 GAP, 2 OVERSTATEMENT, 3 SLIP, 1 STYLE. The
[15] GAP finding survives as worded above. Nothing changes the project's status: 186 not adopted, DHL[40,2] not
verified, twin prime conjecture open.
