# Audit of route card I (signs of Kloosterman sums at almost-primes), 2026-12-03

This is a fresh-context adversarial audit of `notes/parity-attempts/2026-12-03-kloosterman-signs.md` and
`code/parity/kloosterman_signs_check.py` (+ `.out`). The twin prime conjecture stays OPEN, and nothing in the card or in
this audit bears on it.

**Verdict.** The classification **located (no-go met)** stands. DM's parity break really is exceptional-character
input: the Siegel-world approximation (2.1) on p. 3 feeds the χ-twisted Type I bound of Prop. 3.1. Several points
hold:
- The model M = −μ2^ω (squarefree n) has Type I at every level < 1 and attains the Weil bound.
- M(p) = +2, and M = −4 on ω = 2.
- The consequences drawn from M are valid as stated.

Two quotations were wrong: Xi's sieve level and DM's κ normalisation. The M proof was a sketch with a q-parity slip.
The M* part claimed one "Proved here" it did not have. The scope of M was understated: M also covers all
absolute-value lower bounds. Two of the script's controls are tautological.

**Counts:** 2 errors, 3 gaps, 3 overstatements, 6 slips, 3 style (17 in total). All are fixed in the card (marked
[corrected in audit] / [added in audit], listed in its "Audit corrections" block). Where relevant, they are also fixed in
the script, which was re-run with the `.out` regenerated.

## Sources checked
Every source was downloaded afresh into the scratchpad.

**[FM07] Ann. Math. 165 (2007).** The PDF from annals.math.princeton.edu has SHA-256 02290f1b…f4e9458, which matches
the card. pp. 675–685 were read. The following are all accurate:
- (1.1)–(1.4), pp. 675–676: (1.4) is 2^{ν(n)}(a,b,n)^{1/2}n^{1/2} for 2⁵ ∤ n.
- The second moment p(p−1)−1, p. 676.
- Thm 1.1 (p. 677) and Thm 1.2 (p. 678).
- Thm 1.3, u₀ = 23.9, and the "µ²(n) = 1, ν(n) ≤ 23" consequence (p. 679).
- Remark 1.1 (p. 679): Chen variant, at most four prime factors, no negative values.
- "il n'existe pour l'instant aucune théorie" for Type II (p. 680).
- The crible étrange and the 2-dimensional Selberg sieve (p. 680).
- (1.12) via n = p₁p₂p₃, the large sieve and vertical Sato–Tate (p. 681).
- Conjecture 2.1 ⇒ u₀ = 11.1 (p. 682).
- Prop. 2.1 (p. 683) and Conjecture 2.1 (p. 684).
- The individual-q bound "(voir (2.3))" (p. 684).
- Kuznetsov via [DI] and [LRS] (pp. 684–685).

There are two slips. The individual bound holds only for q ≤ √X(log 2X)^{−B}. a±_n is defined for odd n and carries
g(n/X).

**[DM] arXiv:1802.10278v1.** SHA-256 60d9609a…0a705a62 matches. The following are accurate:
- Kl normalisation (p. 1): Kl(a,n) = S(1,a;n)/√n.
- Xi ω ≤ 7, cited secondhand (p. 1).
- Thm 1.1, Thm 1.2, Cor. 1.3 (ω = 2 exactly; [x,2x] ⊂ [D^A, D^{100A}]; η_χ ≤ c) and (1.1) (p. 2).
- (2.1) Λ ≈ χ∗log, the "fundamental parity problem" sentence (about Bombieri's setting), 8/3π, and FKM14 Prop. 5.1
  (p. 3).
- Prop. 3.1 (p. 4), with Kim–Sarnak θ ≤ 7/64 on p. 5.
- Lemma 4.3 (pp. 8–10), with 2 − 16/(3π) > 3/10 on p. 10.

I rendered p. 3 at 200 dpi (pdftoppm): the identity is printed Kl(1,ab) = Kl(\overline{a²},b)Kl(\overline{b²},a). The
card's claim that pdftotext drops the bars is confirmed.

Error 2 below: κ(p) = 4/(3π) is [FM03b] (3.4), not FM07. It is the mean of |Kl(b²,p)|/2: T has 2^{ω}κ, and
f(p) = 4κ(p) = 16/(3π). It is not the mean of |Kl(b²,p)|, which is 8/(3π).

**[Xi] arXiv:1310.8623v3** (SHA-256 91b12048…). The following are accurate:
- The abstract.
- Thm 1, ω ≤ 10 (p. 3).
- Lemma 8 (p. 16): Sivak-Fischler's µ² form, ref. [14], Cor. 2.2.

Error 1 below: the weights are on p. 4 with **√D** = X^γ exp(−√L), γ ≤ 1/4. So D ≤ X^{1/2}, not D = X^γ. As written,
the card's own "level 1/2 throughout" contradicted it.

**Zhang–Zhong arXiv:2411.13170v2** (3a6d0ec0…). These are accurate:
- Thm 1.2, ω ≤ 6 (p. 2).
- D = X^{1/2−ε} (p. 3).
- The history 23 → 18, 15, 10, 7 (p. 2).

**Xiao arXiv:2607.10862v1** (99ed0513…). These are accurate:
- Thm 1.1, ω ≤ 5 (p. 2).
- "Xi ultimately obtained P7" (p. 2).

**Xiao–Li arXiv:2609.24255v2** (8c46eff2…). These are accurate:
- Thm 1.1, ω ≤ 4 (p. 2).
- "to P7" (p. 2).
- The H_{≥5}, mean-square and twisted-multiplicativity sketch (p. 3).

**Heath-Brown 1983.** `curl -sSL https://doi.org/10.1112/plms/s3-47.2.193` still returns 403 at
http://doi.wiley.com/10.1112/plms/s3-47.2.193 (text/html). This is consistent with the card.

**Project paper §2.1** (papers/parity-barrier/main.tex l. 101) is "Selberg's example", cited as FI98 pp. 1044–1045. The
card's cross-reference is accurate.

## "Proved here" claims
- **Twisted multiplicativity.** The proof is correct line by line (bβ + aα ≡ 1 mod ab, CRT, u = β̄w). It agrees with
  FM (1.3) at a = b = 1, and it is the same as DM p. 3 with bars.
- **Weil attained.** |S(1,1;n)| ≤ 2^{ω(n)}√n for squarefree n follows from (1.1) + (1.3); for 2⁵ ∤ n it is FM (1.4).
  It was checked numerically for all n ≤ 600 with 32 ∤ n: no violation. So |M| = 2^ω is exactly the bound.
- **Signs.** M(p) = −(−1)·2 = +2. M(p₁p₂) = −(+1)·4 = −4. sign M = (−1)^{ω+1}. All correct.
- **Type I for M.** The claim is correct, but it was a sketch with a slip (gap 1).
  - Correct: n = qm with (m,q) = 1 is forced, and F_q(s) = ∏_{p∤q}(1 − 2p^{−s}) has no pole.
  - The slip: the displayed factorisation with "∏_{p|q, p≥3}" and a single H is right only for even q. For odd q,
    H must carry the factor (1 − 2^{1−s}). That factor vanishes at s = 1 + 2πik/log 2, so it must not be divided
    out when 2 | q.
  - With H_q defined by parity, the contour argument goes through uniformly in q. The bound is
    C^{ω(q)}·(X/q)·exp(−c√log(X/q)), and X/q ≥ X^ε. Σ_q τ(q)^{O(1)}/q is a power of log, which is absorbed.
  - So M satisfies FM Prop. 2.1 (both forms), Conjecture 2.1, and Xi's µ²-form Lemma 8.
- **Consequences.** These are valid as stated: no sign change at primes, and none within a fixed ω-layer, from Type I
  (level < 1) + Weil alone, because M is a counter-model.
  - They can be sharpened (gap 2). |M| = 2^ω ≥ |k|, on squarefree n, so M also satisfies every lower bound for Σ w|Kl|/√n with w ≥ 0 supported
    on squarefree n: FM (1.12) and DM's A(x), up to negligible non-squarefree terms (M = 0 there). Those inputs may therefore be added.
  - M fails exactly the absolute-value **upper** bounds: DM's S_C with κ ≡ 1 gives exponent 2 − 4 < 0, and
    Xiao–Li's H_{≥5}.
  - Only for those is M* needed, so the Heuristic part of the argument is smaller than the card said.

## Script
I re-ran the script unchanged first: 21 PASS, 0 FAIL, 5 controls. The output is identical to the stored `.out` apart
from timings.

Independent recomputation (my own code, complex-exponential sums, fsum):
- Twisted multiplicativity at 10 composites including prime-power parts (4·9, 8·15, 27·8, 7·121, 64·7, …): max error
  6·10⁻¹⁴.
- Horizontal moments over 3243 primes in [5, 3·10⁴]: mean k = −0.0158, k² = 1.0177, k⁴ = 2.0206, k⁶ = 4.9988,
  P(k > 0) = 0.4915, mean |k| = 0.8607. These match the card.
- Sato–Tate moments by quadrature: 1, 2, 5, 14, 132; E|k| = 8/(3π), E|cos θ| = 4/(3π).
- R(M) at X = 4·10⁵, Q = 632: 0.01106. This matches.

The thresholds are a priori. They are 4σ under an iid heuristic, or exact-identity tolerances; none is post-hoc.

Weak points:
- R(|s|) = 1 identically for any unsigned s, so D1-neg and D3-neg cannot pass whatever the data.
- The uniform-angle control (6 vs 2) is trivially failed.
- D3 (threshold 0.5) would be passed by random signs (R = 0.177).

I fixed these by adding the signed, non-tautological control D1-neg2 (+|M| on 3 | n, random signs elsewhere), which
gives R = 0.53 and fails as it should. I also added an INFO line giving the random-sign R at X = 10³. After the re-run:
**21 PASS, 0 FAIL; negative controls: 6 failed as expected, 0 unexpectedly passed** (13.4 s).

## Findings and fixes

### Errors (2)
1. **Xi's sieve level misquoted.** The card had "D = X^γ, γ ≤ 1/4". Xi p. 4 has √D = X^γ exp(−√L), γ ≤ 1/4, so the
   sieve level is D ≤ X^{1/2}.
   - Fix: as stated, with the page corrected to p. 4.
2. **DM's κ misdescribed.** The card had "FM's mean κ(p) = 4/(3π) of |Kl(b²,p)| over b". In fact κ(p) is the mean of
   |Kl(b²,p)|/2 = |cos θ|, from [FM03b] (3.4) (not opened), quoted on DM p. 9. The mean of |Kl(b²,p)| is 8/(3π).
   - Fix: as stated. Also note that f(p) = 4κ(p) and that κ ≡ 1 means the Weil bound is attained (model M).

### Gaps (3)
1. **Type I proof for M.** The proof was a sketch ("details not written out"). H was not uniform in the parity of q,
   non-squarefree q was not mentioned, and µ² was redundant.
   - Fix: define H_q by parity and write the contour sketch (σ = 1 − c/log T, T = exp(√log Y)) into the card.
2. **Scope of M understated.** The card did not say that M covers the absolute-value lower bounds and fails the upper
   ones.
   - Fix: add both points, and restrict M*'s role to the upper (size) bounds, in Q2 and in the Classification.
3. **Script controls.** D1-neg and D3-neg are tautological, and D3 is weak.
   - Fix: add D1-neg2 and the random-sign INFO line, and say so in Q5.

### Overstatements (3)
1. **Label too strong in Q3 item 3.** "Proved here, by the M* remark", but the M* remark is Heuristic.
   - Fix: "holds verbatim for M* (trivial); parity-blindness, i.e. M* also having Type I, is Heuristic".
2. **"No input in the Kloosterman setting addresses ΣΛΛ".** Only three inputs were examined.
   - Fix: "none of the three inputs examined".
3. **README line.**
   - "ω ≤ 7 (Xi)" is stated as fact although Xi IMRN was not opened. Fix: mark it secondhand.
   - "M* shares every absolute-value input (Heuristic)" mislabels the trivial part. Fix: "shares them trivially; its
     Type I bound is Heuristic".
   - "not audited". Fix: update it.

### Slips (6)
1. FM's individual-q bound needs the range q ≤ √X(log 2X)^{−B}.
2. FM's a±_n is for odd n and includes g(n/X).
3. Kim–Sarnak is on DM p. 5: "Prop. 3.1, p. 4; Kim–Sarnak p. 5".
4. The undefined K in "Explicitly for primes …". Fix: define K as the upper-sieve loss factor, rewrite the inequality,
   and label it Heuristic.
5. The semiprime sample has 5 ≤ p₁ < p₂, but the card did not say so.
6. The script docstring says "About 25 s"; the run takes 13 s.

### Style (3)
1. The redundant µ²(m) in the Type I display (removed together with gap 1).
2. The uniform-angle 4th-moment control (6 vs 2) is trivial. It is kept, but it is not counted as evidence.
3. The Q3 Λ(n+2) "κ(p) = 1" comparison is an analogy, not a computation. A note to that effect was added.

## Overstatement check (twins / parity)
The card says plainly that the twin prime conjecture is OPEN, that parity is not broken and that twins are untouched.
After the fixes, no sentence implies progress. "First unresolved implication" is labelled Open, and its implication to
primes is marked "not checked". The classification "located" is supported: the no-go criterion is met by DM's own
outline.
