# Route card I: signs of Kloosterman sums at almost-primes, and what transfers to twin primes (2026-12-03, helper agent)

Bounded attempt (about 60 minutes). The twin prime conjecture stays OPEN. Nothing here breaks parity or proves
anything about twin primes. Labels: Literature (opened and read; location given) / Proved here / Computed /
Heuristic / Open. Audited 3 Dec (fresh context; notes/parity-attempts/2026-12-03-kloosterman-signs-audit.md);
corrections are marked [corrected in audit].

**Classification: located (no-go criterion met).** The Kloosterman sign problem has three inputs. The parity break
(Drappeau–Maynard, ω(n) = 2) uses only the exceptional character, which in the twin setting is Heath-Brown's
mechanism, already carded (2026-11-16 Siegel card). The spectral (Kuznetsov) Type I input is parity-blind: a
parity-flipped model satisfies it at every level < 1 (Proved here, model M). The Kloosterman-specific size input
(|Kl| ≈ (8/3π)^ω on average) concerns |Kl| only. So it holds verbatim for a model with the same absolute values
(trivial); that this model also has the Type I input is Heuristic; and the input has no analogue for Λ(n+2)
(Heuristic). [corrected in audit]

## Criteria (fixed before reading)
- Success: an input available in the Kloosterman problem but not in the twin problem that removes the parity
  obstruction for some twin-type sum.
- No-go: the Kloosterman problem's parity break uses only exceptional-character input, which in the twin setting
  is Heath-Brown's mechanism (already carded).

Notation: S(m,n;c) = Σ*_{x mod c} e((mx + n x̄)/c), and k(n) = S(1,1;n)/√n. FM's Kl(1,1;n) is S(1,1;n); DM's
Kl(a,n) is S(1,a;n)/√n.

## Q1. What is known (Literature)
- **Level of distribution, spectral.** [FM07] Prop. 2.1, p. 683: for every A there is B with
  Σ_{q ≤ √X(log 2X)^{−B}} |Σ_{q|n} g(n/X) Kl(1,1;n)/√n| = O_{g,A}(X(log 2X)^{−A}), and the same with 2∤q, 2∤n.
  - This is Type I only: the classes are n ≡ 0 (mod q). There is a nontrivial bound for every single q ≤ √X(log 2X)^{−B}
    (p. 684, "(voir (2.3))"). [corrected in audit]
  - Inputs (pp. 684–685): Kuznetsov and Deshouillers–Iwaniec, plus the Luo–Rudnick–Sarnak bound on λ₁.
  - [FM07] Conjecture 2.1, p. 684: the same bound with q ≤ X^{1−ε}, an Elliott–Halberstam analogue. With it their
    method gives u₀ = 11.1 (p. 682).
  - Type II sums of Kloosterman sums: "il n'existe pour l'instant aucune théorie" (p. 680).
- **The sieve.** [FM07] p. 680: for odd n the sequence a±_n = (±Kl(1,1;n)/√n + 2^{Ω(n)})g(n/X) is ≥ 0 by Weil (1.4),
  and they sift it. [corrected in audit] The divisor sums have a second main term in log d. FM call this the "crible étrange" and treat it with a
  2-dimensional Selberg upper-bound sieve.
  - The lower bound for Σ|Kl| comes from n = p₁p₂p₃: vertical Sato–Tate plus the large sieve, (1.12) on p. 681.
  - Theorem 1.2/1.3, pp. 678–679: |Σ_{p|n ⇒ p ≥ X^{1/u}} g Kl/√n| ≤ (1 − δ₀) Σ g|Kl|/√n with u₀ = 23.9.
    Hence sign changes on squarefree n with ν(n) ≤ 23.
  - Remark 1.1 (p. 679): an elementary route to Kl(1,1;n) > 0 for infinitely many n with at most four prime
    factors (Chen-type). It gives no negative values.
- **The best unconditional r.**
  - Xi [1310.8623v3] Thm 1, p. 3: ω ≤ 10. Selberg weights (p. 4) λ_d = μ(d)(log(√D/d)/log √D)^k with
    √D = X^γ exp(−√L), γ ≤ 1/4, so the sieve level is D ≤ X^{1/2}. [corrected in audit]
    H₃ is controlled by FM Prop. 2.1 in Sivak-Fischler's μ² form (Lemma 8, p. 16).
  - Xi later reached ω ≤ 7. DM p. 1, Xiao p. 2 and Xiao–Li p. 2 all say so; Xi's IMRN paper was not opened.
  - Zhang–Zhong [2411.13170v2] Thm 1.2, p. 2: ω ≤ 6, with sieve level D = X^{1/2−ε} (p. 3).
  - Xiao [2607.10862v1] Thm 1.1, p. 2: ω ≤ 5. Xiao–Li [2609.24255v2] Thm 1.1, p. 2: ω ≤ 4.
  - The last two are recent preprints: statements read, proofs not checked.
  - The level is still 1/2 throughout. The improvements come from the weights and from absolute-value
    (mean-square) inputs.
- **The conditional r = 2.** [DM, 1802.10278v1]: the sign change is among n with ω(n) = 2 *exactly*, not "at
  most 2".
  - Thm 1.2 and Cor. 1.3, p. 2: if η_χ = L(1,χ) log D ≤ c, every [x, 2x] ⊂ [D^A, D^{100A}] contains n₁, n₂ with
    ω = 2 and Kl(1,n₁)Kl(1,n₂) < 0.
  - The inputs are these:
    1. Λ ≈ χ ∗ log on rough n (p. 3, (2.1)).
    2. A χ-twisted Type I bound at level x^{1/2−ε}, from Kuznetsov for Γ₀(qD) with nebentypus, Topacogullari,
       and Kim–Sarnak θ ≤ 7/64 (Prop. 3.1, p. 4; Kim–Sarnak on p. 5). [corrected in audit]
    3. For the central term S_C (Lemma 4.3, pp. 8–10), Hooley's factorisation plus the multiplicative κ with
       κ(p) = 4/(3π) + O(p^{−1/4}) ([FM03b] (3.4), quoted p. 9; FM03b not opened). κ(p) is the mean of
       |Kl(b², p)|/2 = |cos θ| (DM's Kl has |Kl| ≤ 2); the mean of |Kl(b², p)| itself is 8/(3π). DM use
       f(p) = 4κ(p) = 16/(3π), and the proof closes because 2 − 16/(3π) > 3/10. With κ ≡ 1 (Weil attained, as
       for model M below) the exponent would be 2 − 4 < 0. [corrected in audit]
    4. The lower bound A(x) ≫ x log²x of FKM14 Prop. 5.1 (quoted p. 3; FKM14 not opened).
  - Thm 1.1, p. 2: the same method gives |Σ_{p<x} Kl(1,p)| ≤ π(x)(ε + B L(1,χ) log x). Even so, sign changes at
    primes do not follow, because the lower bound (1.1) Σ_p |Kl(1,p)| ≫ π(x) is unknown (p. 2).
  - DM p. 3 call the failure of their central-point strategy for primes in Bombieri's setting "an expression of
    the fundamental parity problem".
- **Sign changes at primes** would follow from Katz's horizontal Sato–Tate conjecture ([Xi] Conj. 1, p. 2; [FM07]
  p. 678: "on ne sait même pas si Kl(1,1;p) est positive (ou négative) pour une infinité de nombres premiers").
  This is Open.

## Q2. Where parity enters
**Proved here (twisted multiplicativity; standard, cf. [FM07] (1.3), p. 675, read from the rendered page).**
For (a,b) = 1, with β = b̄ (mod a) and α = ā (mod b): S(1,1;ab) = S(1,β²;a) S(1,α²;b).
- Proof: bβ + aα ≡ 1 (mod ab), so 1/(ab) ≡ β/a + α/b (mod 1).
- By CRT, a unit x mod ab corresponds to x ≡ u (mod a), x ≡ v (mod b). Then
  e((x + x̄)/ab) = e(β(u + ū)/a) e(α(v + v̄)/b), which gives S(β,β;a)S(α,α;b).
- Finally, u = β̄w gives S(β,β;a) = S(1,β²;a). ∎
- DM p. 3's Kl(1,ab) = Kl(\overline{a²},b)Kl(\overline{b²},a) is the same identity. pdftotext drops the bars, and
  the bar-less reading is false (Computed A4).

**Model M (Proved here, relative to the classical zero-free region of ζ; possibly folklore).** On squarefree n set
M(n) = −μ(n)2^{ω(n)}, and M(n) = 0 otherwise.
- Then |M(n)| = 2^{ω(n)}, which is the Weil-type bound (1.4) attained.
- M(p) = +2 at every prime. M(n) = −4 whenever ω(n) = 2. In general sign M(n) = (−1)^{ω(n)+1}.
- **Type I at every level < 1.** For non-squarefree q the inner sum is identically 0. For squarefree q,
  Σ_{q|n} M(n)g(n/X) = −μ(q)2^{ω(q)} Σ_{(m,q)=1} μ(m)2^{ω(m)}g(qm/X). [corrected in audit]
  - The Dirichlet series is F_q(s) = ∏_{p∤q}(1 − 2p^{−s}) = ζ(s)^{−2}·H_q(s)·∏_{p|q, p≥3}(1 − 2p^{−s})^{−1}, with
    H_q(s) = (1 − 2^{−s})^{−2}·∏_{p≥3}(1 − 2p^{−s})(1 − p^{−s})^{−2}·[(1 − 2^{1−s}) if 2∤q]. H_q depends on the
    parity of q (the factor 1 − 2^{1−s} vanishes on Re s = 1 and must not be divided out when 2|q); it is
    holomorphic and O(1) for Re s ≥ 0.9, uniformly in q. [corrected in audit]
  - Sketch [added in audit]: with Y = X/q ≥ X^ε, Σ = (1/2πi)∫_{(2)} F_q(s)ĝ(s)Y^s ds (ĝ the Mellin transform,
    ĝ(s) ≪_B (1+|t|)^{−B}). F_q has no pole. Move to σ = 1 − c/log T for |t| ≤ T, where ζ^{−1} ≪ log T and
    |∏_{p|q,p≥3}(1 − 2p^{−s})^{−1}| ≤ C^{ω(q)}; the tails |t| > T cost Y·T^{−B+1}. With T = exp(√log Y) this is
    ≪ C^{ω(q)}·Y·exp(−c′√log Y) ≪_{ε,A} τ(q)^{O(1)}(X/q)(log X)^{−A} for q ≤ X^{1−ε}.
  - Summing over q gives Σ_{q ≤ X^{1−ε}} |…| ≪ X(log X)^{−A}.
- So M satisfies [FM07] Prop. 2.1 in both forms, and even Conjecture 2.1.
- Consequence: no argument whose only inputs are a Type I bound (any level < 1) and the Weil bound can produce a
  sign change among primes. The same holds within any fixed layer ω(n) = k, including DM's layer ω = 2.
  - Since |M| = 2^ω ≥ |k| on squarefree n, M also satisfies every *lower* bound for Σ w(n)|Kl(1,1;n)|/√n with
    w ≥ 0 supported on squarefree n (FM (1.12) and DM's A(x), up to negligible non-squarefree terms), so these may
    be added to the inputs. M fails the *upper* bounds for Σ w|Kl| (the size inputs:
    DM's S_C with κ ≡ 1, Xiao–Li's H_{≥5}); only for those is M\* needed. [added in audit]
- This is Selberg's example (project paper §2.1, FI98 pp. 1044–1045 as carded there) moved to signed sequences.
- Explicitly for primes (Heuristic): if an upper-bound sieve gives Σ_p (2 ± k(p)) ≤ K·2π(X), with K the sieve's
  loss factor, then ±Σ_p k(p) ≤ (K − 1)·2π(X). This beats the Weil bound |Σ_p k(p)| ≤ 2π(X) only if K < 2, and
  the parity phenomenon forces K ≥ 2. [corrected in audit]
- Computed (D0, D0b, D1): at X = 4·10⁵ and Q = √X, R(M) = 0.011 against 1.000 for |M|. Random signs give 0.018.

**Model M\* = −λ(n)|k(n)| (Heuristic as a model; the |·|-part is trivial).** M\* has exactly the absolute values
of k(n). Every input that only bounds Σ w(n)|Kl(1,1;n)| therefore holds for M\* verbatim (trivially):
- FM (1.12);
- DM's lower bound A(x);
- the mean-square and H_{≥5} upper bounds of Xiao–Li;
- the vertical Sato–Tate input.

M\* is positive at every prime. Its signed Type I bound is λ-twisted Type I for |Kl|. That is Open, Heuristically
true, and illustrated only at X = 10³ (Computed D2/D3: R(k) = 0.083, R(M\*) = 0.104, R(|k|) = 1; random signs × |k|
give 0.177, so D3 shows cancellation of random-sign order, nothing more [added in audit]).

**What excludes the models (Heuristic).** In a Siegel world μ ≈ χ on rough n (DM §2). There χ(n)M(n) ≈ −2^{ω(n)}
and χ(n)M\*(n) ≈ −|k(n)| on rough squarefree n. Both violate DM's χ-twisted Type I bound (3.1). So the
exceptional character is the only input in DM that sees parity. The input that would give r = 1 is either
- horizontal Sato–Tate at primes, or
- a parity-sensitive bound: a λ-twisted or bilinear (Type II) bound for Kl(1,1;ac) with a, c ≍ √x ([FM07]
  p. 680: no theory).

Even conditionally, r = 1 fails for a non-parity reason: the missing mass bound (1.1) for Σ_p |Kl(1,p)|.

## Q3. Transfer test to twin primes
Heath-Brown 1983 was **not opened**. `curl -L https://doi.org/10.1112/plms/s3-47.2.193` returns HTTP 403 at
http://doi.wiley.com/10.1112/plms/s3-47.2.193 (text/html), as in notes/sources-needed.md. It is known here only
through DM p. 2 ("the existence of twin primes [HB83]") and TT (2026-11-16 card). The three inputs compare as
follows.
1. **Exceptional character, Λ ≈ χ∗log.** This is Heath-Brown's mechanism (DM cite HB83 for it). The project has
   it in the 2026-11-16 Siegel-world card. Nothing new.
2. **Spectral Type I, level 1/2.** For Λ(n+2) the same level is Bombieri–Vinogradov. The spectral level-1−ε
   conjecture is the EH analogue, and EH does not break parity (Selberg; PM8b §8; paper §2). Kl(1,1;·) has this
   level because it is the geometric side of Kuznetsov, i.e. automorphic and rigid. For Λ that is exactly what
   card F (P1, P3) shows to be missing. Card H covers growing-level approximants. Nothing new.
3. **The size input** |Kl| ≈ (8/3π)^ω, with κ(p) = 4/(3π) < 1.
   - Heuristic: Λ(n+2) has no per-prime decay, so κ(p) = 1. DM's central-term exponent 2 − 16/(3π) > 0 would
     become 2 − 4 < 0, and the central term is not small.
   - The input concerns |Kl| only, so it holds verbatim for M\* (trivial). That it is therefore parity-blind,
     i.e. that M\* also satisfies the remaining (Type I) inputs, is Heuristic. [corrected in audit: was
     "Proved here"]
   - Note: in DM's normalisation κ(p) is the mean of |cos θ|, and "κ = 1" means the Weil bound is attained; the
     Λ(n+2) comparison is an analogy only, not a computation. [added in audit]

So none of the three inputs examined here addresses Σ Λ(n)Λ(n+2) beyond what is carded. [corrected in audit:
was "no input in the Kloosterman setting"] The success criterion fails
and the no-go criterion holds.

## Q5. Computation
code/parity/kloosterman_signs_check.py (standard library only; `python3 -I`, 13 s), output
code/parity/kloosterman_signs_check.out: **21 PASS, 0 FAIL; 6 negative controls fail as expected** (the
unsigned controls D1-neg, D3-neg are tautological, since R(|s|) = 1 identically; D1-neg2, added in audit, is a
signed sequence without Type I cancellation and gives R = 0.53). [corrected in audit]
- Computed (exact up to rounding):
  - A1: twisted multiplicativity at 1666 composites ≤ 2000. Max error 6·10⁻¹³; naive multiplicativity fails at
    1506.
  - A2: FM Remark 1.1 for q ≤ 45.
  - A3: Σ_a S(1,a;p)² = p(p−1) − 1 at p = 101 and 1009 ([FM07] p. 676).
  - A4: DM's identity holds with bars and fails without them (559/563).
- Computed, Heuristic content (horizontal Sato–Tate is a conjecture). For the 3243 primes 5 ≤ p ≤ 3·10⁴, the means
  of k, k², k⁴, k⁶ are −0.016, 1.018, 2.021 and 4.999 (ST 0, 1, 2, 5), and P(k > 0) = 0.4915.
  - The Gaussian (3) and uniform-angle (6) fourth moments are rejected.
  - Mean |k| = 0.861, against 8/(3π) = 0.849.
  - Vertical at p = 1009: mean k⁴ = 1.999.
- Semiprimes p₁p₂ ≤ 2·10⁴ with 5 ≤ p₁ < p₂ (2962 of them) [corrected in audit]: P(k > 0) = 0.492, mean k² = 0.877, mean |k| = 0.681 against
  (8/3π)² = 0.72. Signs look balanced at primes and at semiprimes alike. Numerics are never proof.

## Classification, first unresolved implication
**Located (no-go met).** DM's parity break is Siegel-world input. Model M (Proved here) shows that the spectral
Type I level, at any level < 1, cannot give r = 1, nor a sign change within one ω-layer. M also satisfies every
absolute-value lower bound. Model M\* (Heuristic: its Type I bound) extends this to the absolute-value upper
bounds (size inputs). [corrected in audit]

**First unresolved implication (Open):** a bilinear (Type II) or λ-twisted estimate for Kl(1,1;ac) with a, c ≍ √x.
This is the unconditional replacement of DM's χ-input. Its implication to sign changes at primes is not checked
here. Its twin analogue (bilinear sums of Λ(ac+2)) is the Type II input already isolated in the project's cards.
Kloosterman theory gives no route to it ([FM07] p. 680).

## Sources
Opened and read, all downloaded to the scratchpad:
- [DM] Drappeau–Maynard, arXiv:1802.10278v1, all 11 pp. SHA-256 60d9609a…0a705a62.
- [FM07] Fouvry–Michel, Ann. Math. 165 (2007) 675–715, annals.math.princeton.edu PDF. pp. 675–684 read; SHA-256
  02290f1b…f4e9458.
- [Xi] arXiv:1310.8623v3, pp. 1–5 and 16–17.
- Zhang–Zhong, arXiv:2411.13170v2: pp. 2–3 and 23.
- Xiao, arXiv:2607.10862v1: pp. 1–4.
- Xiao–Li, arXiv:2609.24255v2: pp. 1–3.

Abstract only: Xiao–Li I, arXiv:2609.24248v2.

Not opened:
- Heath-Brown 1983 (HTTP 403, above).
- FKM14, Matomäki 2011 (Bull. SMF 139), Sivak-Fischler 2007/2009, Xi IMRN (ω ≤ 7), Katz 1988, FI98: all cited
  secondhand as stated.

## Proposed README line
- 2026-12-03 — [Signs of Kloosterman sums at almost-primes (route card I)](2026-12-03-kloosterman-signs.md) — **located (no-go met; helper card; audited 3 Dec)** — FM07 Prop. 2.1 (p. 683) gives Type I level 1/2 for Kl(1,1;n)/√n via Kuznetsov; unconditional sign changes reach ω ≤ 7 (Xi IMRN, secondhand), ω ≤ 6 (Zhang–Zhong), and in preprints ω ≤ 5, 4; Drappeau–Maynard (1802.10278v1, Cor. 1.3) get ω = 2 exactly only with an exceptional character (Λ ≈ χ∗log, Heath-Brown's mechanism, already carded). The parity model M = −μ2^ω has Type I level < 1 (Proved here) yet constant sign on primes and on each ω-layer; M also satisfies all absolute-value lower bounds; M* = −λ|k| shares every absolute-value input trivially, its Type I bound is Heuristic. The Kloosterman-specific size input (8/3π)^ω is parity-blind and has no Λ(n+2) analogue. Script code/parity/kloosterman_signs_check.py (13 s; 21 PASS, 6 controls). First unresolved: Type II / λ-twisted bounds for Kl(1,1;ac). Heath-Brown 1983 still 403. Twins untouched.

## Audit corrections (fresh-context audit, 3 Dec)
Full audit: notes/parity-attempts/2026-12-03-kloosterman-signs-audit.md (2 errors, 3 gaps, 3 overstatements,
6 slips, 3 style). The classification **located (no-go met)** stands.
1. (error) Xi's weights: √D = X^γ exp(−√L), γ ≤ 1/4 (p. 4), so D ≤ X^{1/2}; the card had D = X^γ.
2. (error) DM's κ(p) = 4/(3π) is the mean of |Kl(b², p)|/2, from [FM03b] (3.4); the mean of |Kl(b², p)| is 8/(3π).
   κ ≡ 1 means the Weil bound is attained.
3. (gap) Model M Type I: the contour-shift sketch is now written out. H_q depends on the parity of q (the old
   formula with "p ≥ 3" was correct only for even q). Non-squarefree q is trivial. The redundant μ² is removed.
4. (gap) M also satisfies every absolute-value *lower* bound. M* is needed only for the *upper* (size) bounds,
   which M fails (κ ≡ 1 gives DM's exponent 2 − 4 < 0).
5. (gap, script) The unsigned controls are tautological (R(|s|) ≡ 1). Added the signed control D1-neg2 (R = 0.53)
   and an INFO line: random signs × |k| give R = 0.177, so D3 is weak. Re-run: 21 PASS, 0 FAIL, 6 controls fail
   as expected; .out regenerated. Docstring runtime 25 s → 13 s.
6. (overstatement) Q3 item 3 "Proved here, by the M* remark" is now trivial (|·|-part) plus Heuristic (Type I for
   M*). "No input in the Kloosterman setting" is now "none of the three inputs examined". README line: Xi's
   ω ≤ 7 marked secondhand; the M* wording fixed; "not audited" updated.
7. (slips) FM's individual-q bound has the range q ≤ √X(log 2X)^{−B}. a±_n is for odd n with g(n/X). Kim–Sarnak
   is on DM p. 5. The undefined K in the "explicitly for primes" remark is now defined (Heuristic). The
   semiprimes have p₁ ≥ 5.

