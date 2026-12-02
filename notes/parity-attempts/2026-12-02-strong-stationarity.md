# Route card G: dilation invariance (strong stationarity) of Furstenberg systems, and what Λ lacks (2026-12-02, Session 73, helper agent)

Bounded attempt, about 90 minutes. The twin prime conjecture stays OPEN. Nothing here breaks parity or proves
anything about twin primes. Labels: Literature (read in the source; page given), Proved here, Computed,
Heuristic, Claimed, Open. "Possibly folklore" applies to every Proved-here item: they are elementary.

**Classification: located (no-go for the Frantzikinakis–Host/Tao–Teräväinen dilation mechanism applied to Λ;
elementary plus literature; possibly folklore).** The mechanism needs two inputs. Λ fails both: the conclusion of the first (proved only for 𝕌-valued
sequences) is false for Λ already for one factor, by Mertens (P2), and the second fails identically (P1)
[audit A7]. The target identity itself is satisfied by
the Hardy–Littlewood prediction (P3; conditional on HL), so the identity is not what is false. It is parity-sensitive: a fake with
the residue-class data of the primes violates it (P4; that the fake is sieve-indistinguishable is Heuristic). The
first unresolved step is a prime-pair problem of twin type (see the end of the Findings).

## Criteria (fixed before work)
- **SUCCESS (falsifiable):** prove, by the FH/TT route, an identity of strong-stationarity type for Λ (or for the
  pair Λ(n)Λ(n+2) seen as a joining) that constrains the twin correlation. For example:
  c(2) = E^log_p c(2p) + o(1) unconditionally, where c(h) := E^log_n Λ(n)Λ(n+h), with every term other than c(2)
  computable. Falsified if any step of the FH/TT proof is shown to fail for Λ at the precision needed.
- **NO-GO:** show that (i) each place where FH/TT use multiplicativity or boundedness fails for Λ, with the failure
  quantified (exact counts), and (ii) the target identity is parity-sensitive. Then no sieve-type surrogate can
  supply the missing input.
- **Cheapest decisive check:** read FH arXiv:1804.08556 §3 (where multiplicativity enters) and Tao–Teräväinen's
  dilation step. Then compute, with exact counts, the dilated statistic L(p) (n ↦ pn restricted to multiples of
  p) against the unrestricted R(p), for λ, μ, χ₄ and Λ, with negative controls.

## Sources read
PDFs were downloaded from arxiv.org into the new empty directory /tmp/claude-0/hpar73/dl.WSKa/. They are not in
the repo. Text was extracted with pdftotext, page-tagged by form feeds (page numbers = PDF pages = printed
pages), and nothing was executed.
- **[FH]** N. Frantzikinakis, B. Host, *Furstenberg systems of bounded multiplicative functions and
  applications*, arXiv:1804.08556v3, SHA-256 9c7bb508fce143bc18f181f041e385d359f1be71d0e0b058d28f883b8bc612e5.
  Read pp. 1–4 (abstract, Thms 1.1–1.5, proof strategy §1.2), pp. 6–7 (§2.1 averaging notation, Def. 2.1,
  Prop. 2.3; added in audit, A16) and pp. 8–15 (Thm 2.6, Prop. 2.7, Defs 2.8–2.9,
  Thm 2.10, §3 in full, §4.1 in full, start of §4.2). Reference list p. 20.
- **[FH17]** Frantzikinakis–Host, *The logarithmic Sarnak conjecture for ergodic weights*, arXiv:1708.00677v4,
  SHA-256 68a33b6885e55277f8966957495257103fc3352c7592de61ed17654bc6e1ee2f. Read pp. 4–5 (strategy) and
  pp. 26–27 (§5.1 Def. 5.1, §5.2 Def. 5.2, Prop. 5.3 and the remark after it).
- **[Tao16]** T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*,
  arXiv:1509.05422, SHA-256 467329ae414b669808555fddf131be3bc07025777ae3af8ccdea6e98db6722e9. Read pp. 3–5
  (strategy; remark on twin primes), p. 14 (Lemma 2.5), pp. 15–16 (Prop. 2.6 and (2.12)–(2.14)), pp. 21–22
  (Lemma 3.2).
- **[TT-str]** T. Tao, J. Teräväinen, *The structure of logarithmically averaged correlations of multiplicative
  functions…*, arXiv:1708.02610v2, SHA-256 232bdb1ad6e46789bfc124a589d6c3afda803eaf3ba2f93278fc31be3aa276ad.
  This is [FH]'s reference [31]. Read p. 6 ((7), Thm 1.2, Remark 1.4), p. 11 (the functional equation
  heuristic), p. 16 (the multiplicativity step) and p. 21 (Thm 3.6).
- **[TT-odd]** Tao–Teräväinen, *Odd order cases of the logarithmically averaged Chowla conjecture*,
  arXiv:1710.02112v1, SHA-256 232dc29917cf20f223695e3a680830e5db3b4a221049cd22f040b31144369748. Read pp. 4–5
  (Thms 3.1–3.2) and pp. 7–10 (§4: (15), the dilation step, F_m, Prop. 4.2, Hoeffding).
- **Not opened:** Furstenberg–Katznelson, Jenvey (J. Anal. Math. 73), Frantzikinakis (J. Anal. Math. 93) on
  strongly stationary systems. They are known only as cited in [FH17] pp. 4–5 and 27. No source failed to open.

## The mechanism (Literature, as read)
**L0. A correction to the premise.** [FH] does not prove that Furstenberg systems of multiplicative functions are
strongly stationary. [FH17] Def. 5.1 (p. 27) defines strong stationarity: a shift-invariant ν on X^Z is strongly
stationary if it is invariant under τ_r(x)(j) = x(rj) for every r ∈ ℕ, and partially strongly stationary if this
holds for r ∈ dℕ + 1. Strong stationarity is a notion for the **system of arithmetic progressions with prime
steps** μ̃ built from a Furstenberg system ([FH] Def. 4.1, (13), p. 12). Even for μ̃ it is proved only in weakened
forms: partial strong stationarity when the base system has finite rational spectrum ([FH17] Prop. 5.3, p. 27),
full strong stationarity when its ergodic components are totally ergodic (remark after Prop. 5.3), and in general
only "roughly speaking, an inverse limit of partially strongly stationary systems" ([FH17] p. 5) [audit A3]. The Furstenberg system itself is only shown to be a *factor* of
such a system ([FH] Prop. 4.2, p. 13). [FH17] p. 27, remark after Prop. 5.3: full strong stationarity would
follow from total ergodicity, "we are not able to verify this hypothesis for Furstenberg systems of the Liouville
function". The dilation identity that the Furstenberg system itself satisfies is the **prime-averaged** one, L3.

**L1. General identity, no multiplicativity ([FH] Thm 3.2, p. 10).** For any sequences a₁,…,a_ℓ: ℤ → 𝕌 (the
closed unit disc), the following holds whenever the inner limits exist:

  E^log_{p∈ℙ} | E^log_{n∈𝐍} ∏_j a_j(pn + p h_j) − E^log_{n∈𝐍} ∏_j a_j(n + p h_j) | = 0

(with the absolute value inside, as printed; likewise in [FH] (6) [audit A2]). Here E^log_{n∈𝐍} is the full-range
logarithmic average over [N_k] ([FH] §2.1, p. 6), not the window (x/ω, x] of [Tao16] and the script [audit A5].

[FH] says it "follows from the proof of [31, Theorem 3.6] without any essential change". Its engine is the
entropy-decrement argument. In [TT-odd] pp. 7–8 the dilated average is rewritten by n′ = pn as
E^log_n (p·1_{p|n} − 1)·∏(…) + O(ε). Its average over p in a dyadic block is O(ε) whenever the conditional mutual
information I(X_m : Y_m | Y_{<m}) between the window X_m ∈ {−1,+1}^{C2^m} and Y_m = (n mod p)_p is
≤ ε³2^m/m (Prop. 4.2, (18), p. 9) [audit A4]. The proof is Hoeffding
for the independent, mean-zero, O(1)-bounded W_p (p. 10). (15), p. 7: "We may assume that x ≥ exp exp exp(aε⁻³) since
otherwise the claim is trivial by setting M to consist of all m ≤ log log x"; here a is the dilation integer of
f_x(a), not an absolute constant. So (15) is not a hypothesis but the range in which Thm 3.1 is non-vacuous
[audit A4]. [Tao16] Lemma 2.5 (p. 14): approximate affine invariance of log averages
needs logarithmic averaging. Lemma 3.2 (p. 21): the entropy decrement selects a good scale H.

**L2. Where multiplicativity enters (two places).**
- (a) The transfer. [TT-str] p. 16: "From multiplicativity, we can write g_j(p)g_j(n+ah_j) as
  g_j(pn+aph_j) unless n = −ah_j (p). The latter case contributes O(1/p)". [Tao16] p. 16, (2.12): "From complete
  multiplicativity…". This turns L1 into [FH] Thm 3.1 (p. 9; = [TT-str] Thm 3.6), with the weight
  c_{p,m} = ∏_j g_j(p) multiplying E^log_n ∏ g_j(n + h_j). [TT-str] Thm 3.6 (p. 21), the "approximate G-isotopy":
  E_{2^m≤p<2^{m+1}} |f(a)G(p) − f(ap)| ≪ ε for log-almost all m, where f(a) is the correlation at shifts a·h
  ((7), p. 6) and G = g₀⋯g_k.
- (b) Removing the weights. [FH] Prop. 3.6 (p. 11) uses [TT-str] Thm 1.2 ([FH] Thm 3.5): correlations vanish
  unless the product weakly pretends to be a character. Under (9) |f_j| ∼ 1, the pretentious exponents form a
  subgroup K ⊂ ℤ^ℓ, and on P_d = ℙ ∩ (dℕ + 1) all weights are ∼ 1. [FH] p. 4: the weights "appear because the
  multiplicative functions are not constant on primes".

**L3. The ergodic identity and the structure.** [FH] Cor. 3.7 (11), p. 12:

  E^log_n ∏ g_j(n + h_j) = E_{p∈P_d} E^log_n ∏ g_j(n + p h_j).

[FH] Thm 3.8 (12) restates this for the Furstenberg system. [FH] Prop. 4.2 (p. 13): the system is a factor of
(X^ℤ, μ̃_d, S). [FH] Lemma 4.4 (p. 14): μ̃_d ≤ φ(d)μ̃₁. Thm 4.3 (from [FH17]): μ̃₁ has no irrational spectrum
and has ergodic components that are products of infinite-step nilsystems and Bernoulli systems. [FH] p. 14:
that proof uses "properties of partially strongly stationary systems" and, indirectly, "the Gowers uniformity of
the W-tricked von Mangoldt function". [TT-str] Thm 1.2(i) (p. 6): the correlation sequence f is a **uniform**
limit of periodic functions.

**L4. The authors on twin primes.** [Tao16] p. 5: the arguments "rely in an essential fashion on
multiplicativity at small primes, they unfortunately do not appear to have any bearing as yet on twin prime-type
sums such as (1.2)".

## Findings
Notation: c(H) := lim E^log_n ∏_{h∈H} Λ(n + h) when the limit exists. S(H) is the Hardy–Littlewood singular
series. θ = 1_ℙ·log, which differs from Λ only on prime powers.

**P1 (Proved here; elementary). The transfer L2(a) fails identically for Λ.** Let p be an odd prime. If
Λ(pm)Λ(pm + 2p) ≠ 0, then pm = p^a and p(m + 2) = p^b are both powers of p (a ≥ 1). That gives
p^{a−1}(p^{b−a} − 1) = 2, so a = 1 and p^{b−1} = 3: p = 3, m = 1 (the pair 3, 9). For p = 2 the extra solution
a = 2, b = 3 gives m = 2 (the pair 4, 8) [audit A1]. So the dilated two-point statistic L(p) := E^log_m Λ(pm)Λ(pm + 2p) is supported on at most
one term: it is 0 in the limit for every p. For one factor (ℓ = 1; m is the summation variable here) [audit A16]: Λ(pm) ≠ 0 only for m a power of p, so
E^log_m Λ(pm) → 0. For θ both statements hold with no exceptional term at all. The identity
g(p)g(m) = g(pm) "unless m ≡ 0 (p)" ([TT-str] p. 16, error O(1/p)) holds for Λ at *no* m > 1 with
Λ(m) ≠ 0 and m not a power of p. The error is the whole mass, not O(1/p). Computed (A3, A3′): over p ≤ 47,
m ≤ N/p, N = 10⁶, the only hit is (3, 1).

**P2 (Proved here, except the precision bullet, which is Heuristic). The conclusion of L1 is false for Λ
(which is outside L1's hypotheses), and holds for 1_ℙ only in absolute terms [audit A7].**
- m = 1, h = 0, sequence Λ. L1 would read E^log_p (E^log_n Λ(pn) − E^log_n Λ(n)) = 0. By P1 and Mertens'
  theorem E^log_{n≤x} Λ(n) → 1 (no PNT needed), the left side is −1 [audit A7]. L1 does not apply to Λ, which is not 𝕌-valued; the point is that no normalisation rescues it.
- For the 𝕌-valued 1_ℙ, both sides of L1 tend to 0 (in [FH]'s full-range normalisation the one-point side is
  ≍ log log N/log N, the two-point sides ≍ 1/log N; in the window (N/ω, N] both are O(1/log N)) [audit A5]:
  L1 holds, vacuously. The relative error is 100%: the
  dilated side is exactly 0.
- The two-point form for Λ is the same: the dilated side is 0 (P1), while the undilated side is
  E_p c(2p) ≈ E_p S(2p) > 0. This is conditional on HL; unconditionally no lower bound for c(2p) is known.
- Mechanism (Turán–Kubilius). The weight W(n) = Σ_{p∈𝒫} 1_{p|n} / Σ_{p∈𝒫} 1/p has mean 1 and variance
  ≍ 1/Σ 1/p. Primes n > max 𝒫 lie in its exceptional set {W = 0}, which is all n coprime to ∏𝒫 (density
  ∏_{p∈𝒫}(1 − 1/p) ≈ 0.29 for 𝒫 = {3,…,47}); the primes are a density-0 part of it [audit A6]. Their density 1/log N sits below every
  error that a variance (or Hoeffding/entropy) bound can certify.
- (Heuristic [audit A7].) Quantitatively, [TT-odd] Thm 3.1 is non-vacuous at precision ε only when
  x ≥ exp exp exp(aε⁻³) ((15); a = 1 for f_x(1)), i.e. ε ≫ (log log log x)^{−1/3}. The twin signal in the 1_ℙ
  normalisation, averaged over the window (x/ω, x] or (x^ε, x], is ≍ 2C₂/log²x; in [FH]'s full-range average it
  is ≍ (Σ_{p≤x, p+2 prime} 1/p)/log x, dominated by small twins (Brun) and carrying no asymptotic information
  [audit A5]. Reaching it would need
  log log log x ≫ (log x)⁶, which is impossible. This bounds the argument as written in [TT-odd]. It is not a
  theorem that no entropy argument can do better.
- Computed (B7–B9, E3–E4, F1):
  - 1_ℙ: avgL − avgR = −0.0143 (absolute), with avgL = 0 exactly.
  - θ: avgL = 0 against avgR = 1.826.
  - m = 1: E^log θ = 0.997 against 0.
  - W = 0 on all 77,269 primes in the window. E^log W = 1.0000; Var W = 0.7139 against the predicted 0.7138.

**P3 (Proved here, conditional on HL for the values c(·); elementary). The target identity holds for the
Hardy–Littlewood prediction: the conjectured Λ-system is "averaged strongly stationary" but not strongly
stationary.**
- Claim. For a finite H ⊂ ℤ with k elements and a prime p: S(pH) = S(H)·(1 − 1/p)/(1 − ν_p(H)/p) when
  ν_p(H) < p.
- Proof. S(H) = ∏_q (1 − ν_q(H)/q)(1 − 1/q)^{−k}. For q ≠ p, multiplication by p permutes ℤ/q, so
  ν_q(pH) = ν_q(H). For q = p, ν_p(pH) = 1. ∎
- Hence the ratio a_p = S(pH)/S(H) satisfies |a_p − 1| ≤ 2k/p for p > 2k. Since Σ 1/p² < ∞ and
  Σ_{p≤P} 1/p → ∞, E^log_{p≤P} S(pH) → S(H). So, under HL, Λ satisfies the averaged identity L3 with all
  weights 1 and d = 1.
- It fails per prime. S(2p)/S(2) = (p − 1)/(p − 2), equal to 2 at p = 3. So the per-r invariance of
  Def. 5.1 is false for the conjectured Λ-correlations.
- The correlation sequence f(a) := c(aH) = S(2a) for H = {0,2} is **unbounded**: it grows like log log a along
  primorials, since ∏_{3≤p≤y} (p − 1)/(p − 2) ≍ log y. So f is not a uniform limit of periodic functions, unlike
  every 1-bounded case ([TT-str] Thm 1.2(i)). It is only a mean (Besicovitch-type) limit: f(a) = 2C₂ Σ_{d|a, d odd squarefree} ∏_{p|d} 1/(p − 2),
  and truncating to d ≤ D leaves a mean error ≤ 2C₂ Σ_{d>D} μ²(d)/(d ∏_{p|d}(p − 2)) → 0 [audit A8]. It satisfies
  an exact "isotopy" f(ab) = f(a)G(b) for (b, 2a) = 1, with G(b) = ∏_{p|b} (p − 1)/(p − 2) multiplicative and
  Σ_p (G(p) − 1)/p < ∞ ("pretending to be 1" in the only sense available for an unbounded G) [audit A8].
- Computed (C1–C4):
  - R(p)/C matches (p − 1)/(p − 2) for all 14 primes 3 ≤ p ≤ 47 within 8% (R(3)/C = 2.007).
  - avgR/C = 1.404 against the finite-𝒫 prediction 1.396.
  - The excess E^log_{p≤P}(p − 1)/(p − 2) − 1 is 0.396, 0.273, 0.234 and 0.210 at P = 47, 10³, 10⁴, 10⁵.
    The convergence is slow, about 1/log log P.

**P4 (Proved here for the stated facts; Heuristic for indistinguishability). The averaged identity is
parity-sensitive.** Let θ′(n) := θ(n)(1 + λ(n + 2)).
- If n + 2 is prime then λ(n + 2) = −1, so θ′(n)θ′(n + 2) ≡ 0 and c_{θ′}(2) = 0 exactly (Proved).
- Heuristically (Chowla-type independence of λ(n + 2), λ(n + 2p + 2) along prime pairs; Open),
  c_{θ′}(2p) ≈ S(2p). Then θ′ violates L3 by the full amount 2C₂.
- θ′ has the one-point residue-class data of θ, as long as Σ θ(n)λ(n + 2) cancels in progressions. That is a
  Chowla/Elliott-type statement for λ along shifted primes, which is Open. This is the Selberg-type fake of
  the parity obstruction.
- So a proof of L3 for Λ must use information that separates θ from θ′: non-sieve input.
- Computed (A4, D1–D4):
  - θ′θ′(+2) has 0 nonzero terms for n ≤ 10⁶.
  - avgR(θ′)/avgR(θ) = 1.018.
  - Residue-class ratios θ′/θ for q ≤ 13 (46 classes): max deviation 0.065, max |z| = 2.73 against the exact
    null SD of the random-sign control θ(n)(1 ± 1), below the Bonferroni 5% threshold 3.27; the fake ranks 90th
    of 100 seeded control draws (control median 0.049). History: a first run with a fixed threshold 0.03 FAILED
    (0.065; 0.03 is below the null median, so that test was miscalibrated); the helper then compared against one
    control draw (0.039, a low draw) with a factor-2 slack, which was post hoc. The audit replaced both by the
    z-test [audit A9]. D1 is a noise-level consistency check only: it would catch a single-class bias of about
    3σ (3–7%) for q ≤ 13 and says nothing about sieve-indistinguishability.

**P5 (Proved here; elementary). Furstenberg systems do not see 1_ℙ or Λ.**
- Every Furstenberg system of 1_ℙ (log or Cesàro, along any 𝐍) is the point mass at the all-zero sequence. A
  cylinder requiring a 1 at some coordinate in [−m, m] has log-density ≤ (2m + 1)·d(ℙ) = 0. Its strong
  stationarity is trivial and carries nothing.
- Λ is not 𝕌-valued and not uniformly integrable: E^log_{n≤x} Λ(n)1_{Λ(n)>K} → 1 for every fixed K. So the
  correspondence ([FH] Prop. 2.3) does not apply after any truncation.
- The natural object is the Λ-weighted Palm measure (the law of (Λ(n + h))_h under the weight Λ(n)). The
  mean of its h = 2 coordinate is c({0,2})/c({0}) = c(2), the twin density [audit A14]. The coordinate dilation
  τ_p of [FH17] Def. 5.1 does act on this measure; τ_p-invariance would say c(pH) = c(H), which fails per prime
  under HL (P3). What does not act is the substitution n ↦ pn by which L1 and L3 are proved: it sends the
  support ℙ of the Palm weight into the Λ-null set pℕ (P1) [audit A11].
- The "joining" reading of Λ(n)Λ(n + 2), as the off-diagonal self-joining by T² of that Palm system, inherits
  this. In [FH] Thm 1.5 the joinings are joint systems of 𝕌-valued multiplicative functions, which are closed
  under f ↦ f(p·) up to the scalar f(p), on n coprime to p (exactly, for completely multiplicative f)
  [audit A14]. Heuristic: that closure is exactly what makes the joinings' dilation
  structure computable. Λ has no such closure.

**Exactly where the analogy fails.** Write the FH proof as L1 (general dilation identity) ∘ L2(a) (transfer
g(pn) = g(p)g(n)) ∘ L2(b) (weights ∼ 1) ⟹ L3 ⟹ structure.
- For Λ, L3 is plausibly *true* (P3, under HL), and its consequences have the expected rational/procyclic flavour.
- L2(a) is false for every m (P1).
- L1 is false at m = 1 (P2), and at the needed relative precision it is out of reach of the entropy bookkeeping
  (P2, (15)).
- L3 cannot be obtained from sieve-type data (P4).
- The first broken step is L2(a): λ(p·) = −λ exactly, so the substitution n ↦ pn returns λ up to sign, while
  Λ(p·) is supported on the powers of p. (It is not claimed that τ_p preserves any Furstenberg system of λ; by
  L0 that is not known [audit A12].)
- L2(b) (removing the weights via [TT-str] Thm 1.2) is moot for Λ, since there is no weighted identity for it to
  act on [audit A15].

**First unresolved implication (Open).** The precise open statement on this route is L3 for Λ at H = {0,2}:
c(2) = lim_{P→∞} E^log_{p≤P} c(2p), an identity between prime-pair densities none of which is known. Heuristic
(no definition of "dilation-type action" is given, so necessity is not proved) [audit A13]: any pointwise
transfer of FH type on the Λ-Palm system needs a fixed affine map
ψ(n) = an + b with a ≥ 2 that carries a positive proportion of prime mass to prime mass. That is, it needs
lim inf E^log_{n≤x} Λ(n)Λ(an + b) > 0 for some fixed (a, b), a ≥ 2. This is a fixed-pair prime-pattern problem of
twin type (Dickson/HL for (n, an + b)), Open, and blocked by parity in the same way. Separately (not equivalently [audit A13]), for the
averaged form: L3 for Λ at H = {0,2}, with E^log_p c(2p) known, is equivalent to the twin asymptotic. This
equivalence is a tautology once the right side is known; it carries no independent information. So the route
gives no new input.

The success criterion is **not** met. The no-go criterion is met in the stated form: (i) P1, P2 with exact
counts (L2(b) is moot, audit A15), and (ii) P4, with the fake's sieve-indistinguishability Heuristic.

## Computation (Computed)
`/usr/bin/python3 -I code/parity/strong_stationarity_check.py`: N = 10⁶, log window (10⁴, 10⁶], 𝒫 = the odd
primes 3…47 (Σ 1/p = 1.1616). Runtime about 28 s after the audit's D1 change. **27 PASS, 0 FAIL** (the first run had 26 PASS, 1 FAIL: D1,
see P4 and audit A9). Several PASS lines are tautologies or formula evaluations, not tests: A3 (θ), B1, B4
(2p ≡ 2 mod 4), B6, B7 (passes for any avgR < 0.02), B8/B9 and every avgL = 0 for sparse sequences (hard-coded in
`elog_sparse`, justified by P1; A3′ and E4 are the independent computations), C4, E3, F1 [audit A10].
- **A** (exact counts):
  - λ(pk) = −λ(k) and χ₄(pk) = χ₄(p)χ₄(k): 0 mismatches.
  - Λ(pm)Λ(pm + 2p) ≠ 0 only at (3, 1); for θ, never.
  - θ′θ′(+2): 0 nonzero terms.
  - Twin pairs in the window: 7,964.
- **B** table (C = E^log a(n)a(n+2); avgL, avgR as defined in the script header):

  | seq | C | avgL | avgR | L1: avgL−avgR | L3: C−avgR |
  |---|---|---|---|---|---|
  | λ | 0.00114 | −0.00129 | −0.00051 | −0.00078 | 0.00164 |
  | μ | 0.00051 | −0.00054 | −0.00074 | 0.00020 | 0.00126 |
  | χ₄ | −0.50001 | −0.50003 | −0.50001 | −0.00002 | 0.00000 |
  | random ±1 | −0.00204 | 0.00071 | 0.00077 | −0.00006 | −0.00281 |
  | 1_{3∣n} | 0 | 0.28695 | 0.09565 | 0.19130 | −0.09565 |
  | 1_ℙ | 0.01019 | 0 | 0.01432 | −0.01432 | −0.00413 |
  | θ | 1.30063 | 0 | 1.82629 | −1.82629 | −0.52566 |
  | θ′ (fake) | 0 | 0 | 1.85837 | −1.85837 | −1.85837 |

  - λ, μ and random ±1 satisfy both identities trivially (all values ≈ 0; Tao16).
  - χ₄ is the nonzero positive control: per-prime invariance holds exactly.
  - 1_{3∣n} fails only at p = 3 (L(3) = 1, R(3) = 1/3). Its weight in the average, 0.287, tends to 0 as 𝒫 grows:
    the averaging over p is essential.
  - For θ, the L3 discrepancy −0.53 is the finite-𝒫 HL excess. Against the HL-corrected prediction it is −0.011.
- **C, D, E, F:** as quoted in P2–P4. F tabulates (log log log x)^{−1/3} against 1/log²x for
  log₁₀ x = 6 … 10⁶; the ratio is ≥ 1.9·10².
- Weak spots:
  - All values are at one N, so they illustrate P1–P4 and prove nothing asymptotic.
  - The λ, μ rows cannot distinguish L1 from L3 (both trivially ≈ 0).
  - D1 is a noise-level consistency check (z-test since audit A9).
  - The (p − 1)/(p − 2) agreement is HL numerics, not a test of the mechanism.

## Overlap with existing cards
- **2026-11-15 Tao twisted Type I card.** That card uses Tao16 Thm 1.2 as a black box along periodic sieve
  weights (bounded level). This card opens the proof: the dilation/entropy identity L1, the transfer L2(a), and
  the ergodic layer L3/strong stationarity. It asks why none of these acts on Λ. No result there is repeated. Its
  first unresolved step (uniformity in the modulus) reappears here as the slow 1/log log P convergence (P3): any
  quantitative L3 needs p up to large P.
- **2026-11-30 OpenAI two-point card.** That card located the same transfer f₁(dm)f₂(d(m+h)) = f₁(d)f₂(d)·
  f₁(m)f₂(m+h) in a different (ordinary-average, graph) proof. New here:
  - L1 needs no multiplicativity, and it fails for Λ for a support/precision reason (P2);
  - the conjectured Λ-correlations *do* satisfy the averaged identity but are unbounded and not strongly
    stationary per prime (P3);
  - the parity-sensitivity of L3 (P4);
  - the triviality of Furstenberg systems of 1_ℙ (P5).
- **2026-11-23 Kátai–BSZ card.** The first unresolved implication here (an affine map carrying prime mass to prime
  mass) is the single-pair version of that card's necessary input (HL for dilation pairs (p₁m − 2, p₂m − 2)).
- **2026-11-17 Gowers card.** [FH]'s structure theorem itself uses the Gowers uniformity of W-tricked Λ ([FH]
  p. 14). That is finite-complexity input and does not reach the infinite-complexity twin pattern.
- **Session 43 exploration (notes/explorations.md).** That run measured block entropy of λ(p + 2). It made no
  dilation statement; no overlap.

## Files
- `notes/parity-attempts/2026-12-02-strong-stationarity.md` (this card).
- `code/parity/strong_stationarity_check.py`, SHA-256
  62dd5fdf61c28e9e9fb4c886ff804453f1d8fa04cb5c923bc3dbf122a009fea8 (after audit A9/A10).
- `code/parity/strong_stationarity_check.out`, SHA-256
  4ffc9671111103a25681acd9b4183d14e0e796d7ae1f39eb8d63214b062ae849 (regenerated in audit). Timings vary between runs; all other lines
  are deterministic.
- The README index was not edited (helper instruction). Nothing was committed.

## Honesty notes
- P1, P2, P5 are elementary and almost certainly folklore. P3 is a standard singular-series computation. The
  observations that f is unbounded and that the per-prime invariance fails were not searched for in the
  literature.
- P3 and the Λ half of P2 at m = 2 are conditional on HL. Unconditionally, the m = 1 failure (PNT) suffices for P2.
- The (15) precision bound describes [TT-odd]'s argument as written. It is not a lower bound for all arguments.
- The fake's sieve-indistinguishability (P4) is Heuristic. It rests on an Open Chowla-type statement for λ along
  shifted primes.
- The strongly-stationary-systems literature (Furstenberg–Katznelson, Jenvey, Frantzikinakis 2004) was not
  opened.
- No claim about twin primes is made. Twins untouched.

## Audit (fresh context, 2 Dec 2026)
Adversarial referee, fresh context. All five PDFs re-downloaded from arxiv.org into the new empty directory
/tmp/claude-0/aud73-g/; all five SHA-256 values match the card. Text extracted with pdftotext (form-feed pages
= printed pages, checked); [FH] pp. 9, 10, 12 rendered at 130 dpi to check the displayed formulas (6), Thm 3.2,
(11)–(13). Every cited page was read: [FH] pp. 1–4, 6–15, 20; [FH17] pp. 4–5, 26–28; [Tao16] pp. 3–5, 14–16,
21–22; [TT-str] pp. 6, 11, 16, 21; [TT-odd] pp. 4–5, 7–10. All quoted words are present at the cited pages.
The "correction to the premise" (L0) is right: [FH] never claims strong stationarity of Furstenberg systems;
the system itself satisfies only the prime-averaged identity (12), and is a factor of μ̃_d (Prop. 4.2); [FH17]
p. 27 says total ergodicity cannot be verified for Liouville. Script re-run with `/usr/bin/python3 -I`: before
the audit's edits, output identical to the committed .out except timings (27 PASS, 0 FAIL, 15.6 s).
Proofs checked line by line. P3 is correct: for H = {0,2} and odd p, the p-factor of S changes from
(1 − 2/p)(1 − 1/p)⁻² to (1 − 1/p)⁻¹, so S(2p)/S(2) = (p − 1)/(p − 2); in general a_p − 1 = (ν − 1)/(p − ν) ≤ 2k/p
for p > 2k; the log-average (and the Cesàro average of [FH] (11)) of a_p tends to 1. P1 is correct for odd p.

| # | Class | Location | Finding | Fix (applied) |
|---|---|---|---|---|
| A1 | SLIP | P1 | "Let p be a prime … so p = 3, m = 1" misses p = 2: p^{a−1}(p^{b−a} − 1) = 2 also has p = 2, a = 2, b = 3 (Λ(4)Λ(8) ≠ 0, m = 2). The script uses odd primes only, so nothing else changes. | "odd prime"; the p = 2 solution stated. |
| A2 | SLIP | L1 | [FH] Thm 3.2 (p. 10) and (6) (p. 9) have the absolute value inside E^log_p (rendered page checked); the card quoted the weaker signed form. P2 is unaffected (each term is −1). | Absolute value restored. |
| A3 | OVERSTATEMENT | L0 | "Strong stationarity is a property of μ̃": [FH17] proves partial strong stationarity only under finite rational spectrum (Prop. 5.3), full only under totally ergodic components (remark), and in general only "an inverse limit of partially strongly stationary systems" (p. 5). | Reworded with these three levels. |
| A4 | SLIP | L1, P2 | Prop. 4.2 of [TT-odd] needs the *conditional* mutual information I(X_m : Y_m \| Y_{<m}) ≤ ε³2^m/m. (15) is not a hypothesis: "otherwise the claim is trivial by setting M to consist of all m ≤ log log x", and a is the dilation integer, not a constant. | L1 and the P2 bullet reworded ("non-vacuous only when"). |
| A5 | SLIP | L1, P2 | Normalisation. [FH] average over [N_k] in full (§2.1, p. 6). There the 1_ℙ one-point mean is ≍ log log N/log N (not O(1/log N)), and the 1_ℙ twin correlation is ≍ (Σ_{twin p ≤ x} 1/p)/log x, fixed by small twins (Brun). The 2C₂/log²x signal is a window (x/ω, x] (Tao16, script) or (x^ε, x] ([TT-odd]) quantity. | Normalisation stated in L1 and P2. |
| A6 | SLIP | P2, Turán–Kubilius | "Primes n > max 𝒫 are exactly its exceptional set" is false: {W = 0} = {n coprime to ∏𝒫}, density ≈ 0.29 for 𝒫 = {3..47}. The primes are a density-0 part of it. The point (a variance bound certifies nothing at density 1/log N) survives. | Reworded. |
| A7 | OVERSTATEMENT | header, P2 | (i) "L1 fails for Λ": L1 is a theorem for 𝕌-valued sequences, so for Λ only its conclusion is false, outside its hypotheses. (ii) The precision-budget bullet is a heuristic comparison of one argument with a signal, filed under "Proved here". (iii) "by the PNT": Mertens (Σ Λ(n)/n = log x + O(1)) suffices. | P2 title and header reworded; bullet labelled Heuristic; Mertens. |
| A8 | GAP | P3 | "only a mean (Besicovitch-type) limit" was asserted without proof. "G pretending to be 1" uses a notion defined for 𝕌-valued G, but G > 1 is unbounded. Main claims (formula, ratio (p − 1)/(p − 2), unboundedness ≍ log log a along primorials, isotopy for (b, 2a) = 1) checked and correct. | Proof added: f(a) = 2C₂ Σ_{d\|a, d odd sqfree} ∏ 1/(p − 2), with a summable tail. "Pretending" replaced by Σ_p (G(p) − 1)/p < ∞. |
| A9 | OVERSTATEMENT | P4, script D1 | The threshold was changed after a failure. The original 0.03 is *below* the null median (0.049 over 100 seeded control draws), so that test was miscalibrated and would fail most of the time even for an ideal random fake. The replacement "≤ 2 × one control draw" was post hoc, and that draw (0.039) was a low draw (in an audit scratch run of 200 draws the 5th percentile was 0.035 and the median 0.050), which flattered the comparison. Judgement: the disclosure was honest, but neither design is legitimate. D1 can be kept only as a noise-level consistency check, since it cannot test sieve-indistinguishability. | D1 rewritten: exact null SD per class, max \|z\| = 2.73 against the Bonferroni 5% threshold 3.27 over 46 classes; fake ranks 90/100 among seeded control draws. Relabelled "consistency at noise level only". .out regenerated. Still PASS. (The z-test was also chosen after seeing the data; its threshold comes from the null model, not from the fake.) |
| A10 | STYLE | script, Computation | Tautologies counted as PASS. B4: R(p) = C for χ₄ because 2p ≡ 2 mod 4, with difference exactly 0. B8/B9 and every sparse avgL = 0 are hard-coded in `elog_sparse`'s step branch, not computed; A3′ and E4 are the independent checks. B7 passes for any avgR < 0.02. A3 (θ), B1, B6, C4, E3 are exact identities. F1 evaluates a formula with a = 1. | Labels added to B4, B8, B9, F1 in the script; list added to Computation. |
| A11 | ERROR (minor) | P5, Palm measure | "the dilation n ↦ pn does not act on it: τ_p sends the support ℙ into pℕ" conflates two maps. τ_p of [FH17] Def. 5.1 is the coordinate dilation x(j) ↦ x(pj). It acts on the Palm measure without trouble, giving (Λ(n + pj))_j at base point n ∈ ℙ, and its invariance would be c(pH) = c(H), which is false per prime under HL. The substitution n ↦ pn used to *prove* L1/L3 is what kills the support. | Sentence rewritten with the distinction. |
| A12 | OVERSTATEMENT | "Exactly where the analogy fails", last bullet | "n ↦ pn is an endomorphism of the λ-system" contradicts L0: τ_p-invariance of λ's Furstenberg systems is not known, and n ↦ pn is not a map of the system (S∘τ_p = τ_p∘S^p). The true statement is about sequences: λ(p·) = −λ. | Reworded. |
| A13 | OVERSTATEMENT | First unresolved implication | (i) "Any dilation-type action … needs" an affine prime-to-prime map: no definition is given and no necessity proof, so this is Heuristic. (ii) "Equivalently" joins two statements that are not equivalent (a fixed Dickson pair (n, an + b) against the averaged L3). The Open statement itself (lim inf E^log Λ(n)Λ(an + b) > 0, e.g. Sophie Germain for (2, 1)) is correctly labelled Open and parity-blocked. | The precise open statement is now L3 for Λ at {0,2}. The affine-map claim is labelled Heuristic; "Equivalently" changed to "Separately". |
| A14 | SLIP | P5 | "marginal at h = 2 is c({0,2})/c({0})" should be the *mean* of the h = 2 coordinate. The closure f ↦ f(p·) = f(p)f holds only on n coprime to p unless f is completely multiplicative. | Reworded. |
| A15 | GAP | no-go criterion (i), "Exactly where" | Criterion (i) asks for *each* place where multiplicativity enters. L2(b) (weight removal via [TT-str] Thm 1.2) was not discussed for Λ. It is moot, since there is no weighted identity, but this was not said. | Bullet added. |
| A16 | STYLE | Sources, P1/P2 | [FH] Prop. 2.3 (p. 7) and §2.1 (p. 6) are used, but pp. 6–7 were not in the read list. m denotes both the number of factors ("m = 1") and the summation variable. | pp. 6–7 added (read in audit); P1 wording disambiguated. |

Counts: 1 ERROR (minor), 2 GAPs, 5 OVERSTATEMENTs, 6 SLIPs, 2 STYLE (16 items).
**Verdict.** The literature layer is accurate: every quotation was found at its cited page, and the premise
correction is right. The elementary core is correct: P1 (odd p), P2's m = 1 failure, P3 (including
S(2p)/S(2) = (p − 1)/(p − 2) under HL) and P4's exact facts. The faults are in the interpretive glosses: P5's
τ_p / n ↦ pn conflation, the "endomorphism" and "equivalently" sentences, and the D1 test design. All are fixed in
place. The D1 recalibration was disclosed but was not legitimate as a test. Rebuilt as a z-test, it is consistent
with noise and is now labelled a consistency check. **Classification stands: located** (where the FH/TT mechanism
breaks for Λ: the transfer L2(a), P1). The no-go holds only in its stated form, with the fake's
sieve-indistinguishability Heuristic and the "first unresolved implication" restated as L3 for Λ at {0,2} (Open).
No claim about twin primes; twins untouched.
