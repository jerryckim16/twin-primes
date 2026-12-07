# Route card T: signs of λ at shifted primes, a model problem with a provable target (2026-12-07, helper agent)

Bounded attempt (helper card, not yet audited). The twin prime conjecture is OPEN. Nothing here gets round parity.
Labels: **Literature** (opened and read; theorem number and page given) / **As quoted** (read in source X about
source Y; Y not opened) / **Claimed** (preprint or non-refereed claim, not verified here) / **Proved here** (elementary,
possibly folklore; not searched beyond the queries listed) / **Computed** (script + exact numbers) / **Heuristic** / **Open**.

Target: δ_±(x) = #{p ≤ x : λ(p+2) = ±1}/π(x). Note the exact identity Σ_{p≤x} λ(p+2) = (1 − 2δ_−(x))·π(x), so
**liminf δ_− > 0 ⟺ Σ_{p≤x} λ(p+2) ≤ (1−ε)π(x) for large x**, and likewise for δ_+ with ≥ −(1−ε)π(x). Conjecture: δ_± → 1/2.

## Success / no-go criteria (fixed before the search)
- **Success:** an unconditional proof (here, or in an opened source with a theorem number) that liminf δ_+ > 0 and
  liminf δ_− > 0 for the fixed shift 2. A one-sided version (one sign) counts as partial success.
- **No-go:** an opened source states that even infinitude of one sign is open, and every elementary input tried
  (sieve weights, BV, Erdős–Kac, dilation pairing) is shown to be parity-blind for this target. The card is then
  "located", with the first unresolved implication named.

## Classification
**Located; conditional on a claimed preprint.** No unconditional proof of positive lower density of either sign exists
in the sources opened. Even the infinitude of each sign for a fixed shift is stated as open: Pintz 2010, p. 1, for
λ(p+2) = −1; Richter–Teräväinen Oct 2026, p. 1, for λ(p−1) = +1. Positive lower density of λ(p+2) = −1 is,
by the identity above, exactly the one-sided bound that LWW attribute to Sarnak (AIM Problem 5.2, as quoted).
- **Conditional (T2).** If Lü–Wang–Wu Theorem 2 (arXiv:2610.20242v2; **Claimed**, under carded review in this repo)
  holds, then liminf δ_± ≥ A₂/2 = 0.3739558… for each sign. The deduction is one line.
- **Heuristic (T3, T4).** Sieve (Type I) information cannot give positive density of either sign. The conspiracy
  weights Λ(n−2)(1 ± λ(n)) have the same congruence sums, conjecturally. The factor-2 loss of upper-bound sieves on
  a single parity class is exactly what that model forces.

**First unresolved implication:** an input that sees λ along the primes (a Type II/bilinear estimate for λ(n)Λ(n−2),
or a Hildebrand-type pairing that stays inside {p+2}) ⟹ Σ_{p≤x} λ(p+2) ≤ (1−ε)π(x). No such input is proved.
LWW claim the μ-version.

## Q1. What is proved (literature)
Already carded, not repeated here: LT22 averages over h ≤ H, H ≥ (log X)^{1+ε} (2026-11-17 hybrid card); MRT shift
averages (2026-11-17 MRT card); LWW internals (Session 39–65 cards); KBSZ dilation (2026-11-23 card).
- **Literature: Pintz, arXiv:1004.1065v1 (2010; publ. Indag. Math. 26 (2015)), p. 1.** "it is not known whether
  there are infinitely many primes p such that p + 2 has an odd number of prime factors". This holds although
  Chen gives p+2 = P₂ infinitely often.
  - **Theorem 1:** there is an even d with 0 < |d| ≤ 16 such that λ(p+d) = −1 for infinitely many p.
  - **Theorem 1′:** either such a d exists with |d| ∈ {2, 4, 8}, or liminf(p_{n+1} − p_n) ≤ 16. The Remark after it
    says the same holds with λ(p+d) = +1.
  - **Theorem 1″:** some even d with 0 < d ≤ 18 works.
  - **Theorem 2:** an odd b ≤ C and |d| ≤ 30 with P⁻(p+d) > p^c and Ω(p+d) = b, infinitely often.
  - **Theorem 3:** the mechanism. For an admissible 6-tuple H and r ∉ H, infinitely often either n+H contains two
    primes, or some n+h_i is prime and λ(n+r) = −1.
  - **p. 3:** "even assuming the Elliott–Halberstam conjecture we cannot prove the existence of infinitely many primes
    p with λ(p + d) = −1 for even a single a priori given d."
  - These are "infinitely often" statements, not density statements, and the shift is not fixed.
- **Literature: Richter–Teräväinen, arXiv:2610.03417v1 (2 Oct 2026), p. 1 and Prop. 1.2.** Finding {x, y, xy} in
  P − 1 cannot be done "without at the same time solving a major open problem about the Liouville function".
  Prop. 1.2: such patterns would give infinitely many p with λ(p−1) = +1, since λ(xy) = λ(x)λ(y). So as of Oct 2026
  even the infinitude of one sign (shift −1) is treated as open.
- **Literature (Claimed): Lü–Wang–Wu, arXiv:2610.20242v2 (19 Nov 2026).**
  - **Theorem 1:** Σ_{p≤x} μ(p+2) = o(π(x)).
  - **Theorem 2:** #{p ≤ x : μ(p+2) = κ} = (½A₂ + o(1))π(x) for κ = ±1, where A₂ = Π_{p>2}(1 − 1/(p(p−1))). This is
    deduced on p. 71 from Theorem 1 and Prop. 6.1 (6.8): Σ_{p≤x} μ²(p+2) = (A₂ + o(1))π(x).
  - **Remark 1 (p. 3):** the method is "very likely applicable" to λ. This is not done in the paper, so the λ version
    is not even claimed.
  - **p. 3, As quoted:** "Σ_{p≤x} λ(p+h₁) < (1−ε)π(x) is a problem of Sarnak [1, Problem 5.2]". Also quoted from
    that problem: "It would even be interesting to show that both sets {p : λ(p−1) = 1} and {p : λ(p−1) = −1} are
    infinite." Their [1] is the AIM problem list, which was not opened (see below).
  - **Remark 4, As quoted:** an OpenAI manuscript [18] states that μ(p−1) = 1 for infinitely many p. Not opened.
  - Repo status: many internal steps of LWW have been re-derived in this repo with no error found. The whole proof is
    not verified, and the 2026-11-20 card records a consistency red flag at Prop. 4.2.
- **Literature: Lichtman, arXiv:2009.08969v2, Theorem 1.1.** If H < X and log H/log₂X → ∞, then
  Σ_{h≤H} Σ_{p≤X} μ(p+h) = o(Hπ(X)). This is an average over shifts and says nothing about the fixed shift 2.
- **Literature (integers, not primes): Matomäki–Radziwiłł–Tao, arXiv:1509.01545v2.**
  - **Theorem 1.6:** every sign pattern of (λ(n), …, λ(n+k−1)) with k ≤ 3 occurs with positive lower density.
  - **Theorem 1.9:** the analogous statement for μ with k ≤ 2.
  - **Theorem 1.4 (Hildebrand, as quoted):** every such pattern occurs infinitely often. Per p. 2, the method relies
    "primarily on the multiplicative properties of λ at the small primes 2, 3, 5".
  - This is the integer analogue of Q2. It is proved, and T4 explains why it does not transfer to primes.
- **Claimed (math.GM, not refereed): Carella, arXiv:2206.12956v3.** Claims Σ_{p≤x} λ(p+a) = O(x(log x)^{−c}). The
  abstract was read, the text was not. This is not treated as established. The claim would also be far stronger than
  LWW, and LWW do not cite it.
- **Literature: Teräväinen, arXiv:2010.07924v4** (abstract only) concerns λ(P(n)) for polynomials and does not touch
  shifted primes.

## Q2. Can positive lower density be proved by elementary means?
- **T1 (Proved here, trivial).**
  - At least one sign occurs infinitely often, and max(limsup δ_+, limsup δ_−) ≥ ½.
  - Both liminf δ_+ and liminf δ_− could a priori be 0 at once, by oscillation. So even "one sign has positive lower
    density" is not trivial.
  - λ(p+2) = −1 at every twin pair. So the twin prime conjecture implies infinitely many −1, but not positive density,
    since twins have density 0 among primes.
- **T2 (Proved here relative to LWW Thm 2, which is Claimed).** If μ(p+2) = κ ≠ 0, then p+2 is squarefree, so
  λ(p+2) = μ(p+2) = κ. Hence δ_κ(x) ≥ #{p ≤ x : μ(p+2) = κ}/π(x) → A₂/2, and liminf δ_± ≥ A₂/2 = 0.3739558.
  - The same follows from LWW Theorem 1 plus (6.8) alone.
  - Density ½ for λ itself would need the λ-version of Theorem 1 (Remark 1), on which LWW make no claim.
- **T3 (Heuristic: where parity stops positive density, not only density ½).** For σ = ±1 put
  a_σ(n) = Λ(n−2)(1 + σλ(n)), which is supported on λ(n) = σ. For d ≥ 1,
  Σ_{n≤x, d|n} a_σ(n) = Σ_{n≤x, d|n} Λ(n−2) + σλ(d) Σ_{m≤x/d} Λ(dm−2)λ(m).
  - The last sum is conjecturally o(x/φ(d)) uniformly for d ≤ x^{1−ε} (Hardy–Littlewood–Chowla in progressions).
  - So every congruence-sum input that a sieve uses about A = {p+2} (BV, EH, well-factorable remainders) is the same
    for the model (weight 2 on half the primes) as for the truth. In the model, δ_{−σ} ≡ 0.
  - The density-½ statement and the positive-density statement are therefore blocked by the same extreme model.
  - This is unlike Chen, whose target Ω ≤ 2 contains both parities, and unlike the integer case, where the base set
    is closed under n ↦ 2n.
  - Consistent with Pintz p. 3: even EH does not give a single fixed d.
  - Upper-bound form: positive density of λ = +1 needs an upper bound Σ_{k odd} #{Ω(p+2) = k} ≤ (1−ε)π(x). In the
    model, the odd class carries all of π(x). So any upper-bound sieve for the odd class must lose a factor ≥ 2 − o(1)
    against the truth (½π(x)), and this loss is forced, not technical.
- **T4 (Proved here, elementary; overlaps the 2026-11-23 KBSZ card).** The Hildebrand/MRT mechanism uses
  λ(qn) = −λ(n) for q = 2, 3, 5, pairing n with qn inside the integers.
  - For A = {p+2}: q(p+2) ∈ A ⟺ q(p+2) − 2 is prime.
  - For q = 2 this is never true for odd p, since 2p+2 is even.
  - For odd q it requires the prime pair (p, qp + 2q − 2), a binary Hardy–Littlewood problem that is open for every
    fixed q. A positive proportion of such pairs is exactly the open input of the KBSZ card.
  - So the "pairing p+2 with structure" route needs twin-type information. It is not parity-free.
- **T5 (Proved here, trivial).** Erdős–Kac-type laws for Ω(p+2) are distributional, at scale √(log log x). Moving
  mass from Ω = k to k+1 at every k changes the parity of Ω while keeping any such limit law. So no central limit
  theorem, and no bound of the form #{Ω(p+2) = k} ≪ (Poisson-type)·π(x) with a constant C > 1 (Halberstam's theorem,
  not opened, is not used), decides parity.
  - A *local* law #{p ≤ x : Ω(p+2) = k} ~ (expected) uniformly in the bulk would give δ_± → ½, but its case k = 1 is
    the twin prime asymptotic.

## Q3. Computation (Computed)
Script `code/parity/liouville_shifted_primes_check.py`, run as
`/usr/bin/python3 -I code/parity/liouville_shifted_primes_check.py > code/parity/liouville_shifted_primes_check.out`.
- **Result:** 26 PASS, 0 FAIL, 8.9 s (wall time 9.0 s).
- **Method:** a segmented numpy sieve for Ω, cross-checked as follows.
  - A pure-Python linear (smallest-prime-factor) sieve for n ≤ 10⁶+16: 0 mismatches.
  - An independent Eratosthenes sieve: π(10^{6,7,8}) = 78498, 664579, 5761455. Twin pairs: 8169, 58980, 440312.
  - Squarefree counts 607926 / 6079291 / 60792694, equal to Σ_{d≤√x} μ(d)⌊x/d²⌋.
  - Trial division at 467 points.
- **Main counts:**

| x | π(x) | #λ(p+2)=+1 | #λ(p+2)=−1 | δ_+ | δ_− | S = Σλ(p+2) | S/√π |
|---|---|---|---|---|---|---|---|
| 10⁶ | 78498 | 39252 | 39246 | 0.500038 | 0.499962 | +6 | +0.021 |
| 10⁷ | 664579 | 332031 | 332548 | 0.499611 | 0.500389 | −517 | −0.634 |
| 10⁸ | 5761455 | 2880578 | 2880877 | 0.499974 | 0.500026 | −299 | −0.125 |

- **Biased variants at 10⁸:** fraction of λ = −1 among primes with Ω(p+2) ≤ k.

| k | primes with Ω(p+2) ≤ k | fraction of primes | fraction with λ = −1 |
|---|---|---|---|
| 1 | 440312 | 0.076424 | 1 |
| 2 | 1762579 | 0.305926 | 0.249811 |
| 3 | 3446741 | 0.598241 | 0.616372 |
| 4 | 4709348 | 0.817389 | 0.451118 |
| 5 | 5365011 | 0.931190 | 0.518198 |
| 6 | 5629698 | 0.977131 | 0.493834 |

  - P₂ split: 1322267 with Ω = 2 against 440312 twins, a ratio of 3.003. At 10⁷ the k ≤ 2 fraction is 0.339508
    and at 10⁶ it is 0.381526, so the P₂ shifted primes are slowly thinning (density 0 in the limit).
  - Mean Ω(p+2) is 3.3035 and the variance is 1.9929; log log 10⁸ = 2.9135.
- **μ(p+2) at 10⁸ (the LWW Thm 2 quantity):** 4309466 of the p+2 are squarefree (0.747982; A₂ = 0.7479117).
  μ = +1 for 2154714 (0.373988) and μ = −1 for 2154752 (0.373994); A₂/2 = 0.3739558.
- **Other shifts at 10⁸:** δ_− = 0.500333 (d = −1), 0.500203 (d = 1), 0.500119 (d = 4), 0.499981 (d = 6),
  0.500139 (d = 8), 0.500154 (d = 16).
- **Negative controls:** each PASS means the planted error was detected.
  - NC1: a wrong λ, (−1)^ω. It differs at 1096656 of the primes.
  - NC2/NC2b: the conspiracy model λ ≡ +1. It is rejected by the δ_− ≥ 0.4 test and disagrees at all 440312 twins.
  - NC3: odd numbers used as "primes". It fails π(10⁶).
  - NC4: Ω without the large cofactor. 513948 mismatches.
- **Weak checks, named as such:** NC2 tests only the criterion, not the data. E2 is a tautology. C2 and E1 are
  heuristic consistency checks, not evidence for any theorem.
- **Reading:** |S| ≤ 0.64√π(x) at all three points, consistent with square-root cancellation. It says nothing about
  liminf, which is a statement at infinity.

## Sources opened
- Pintz, arXiv:1004.1065v1 (PDF, SHA-256 45d7a850…d693): pp. 1–3; Theorems 1, 1′, 1″, 2, 2′, 3, 4.
- Richter–Teräväinen, arXiv:2610.03417v1 (PDF, SHA-256 3eb72b60…5107): p. 1, Theorem 1.1, Prop. 1.2.
- Lü–Wang–Wu, arXiv:2610.20242v2 (PDF, SHA-256 7ac34131…3d000, the same hash as in this repo's LWW cards):
  pp. 1–4 (Theorems 1–2, Remarks 1–4), p. 71 (Prop. 6.1, (6.7)–(6.8)), and the reference list.
- Lichtman, arXiv:2009.08969v2 (PDF, SHA-256 7f7421c3…4456): Theorem 1.1.
- Matomäki–Radziwiłł–Tao, arXiv:1509.01545v2 (PDF, SHA-256 934cc576…398d): pp. 1–3, Theorems 1.4, 1.6, 1.9.
- Abstract pages only: Teräväinen arXiv:1710.01195 (not relevant), arXiv:2010.07924, and Carella arXiv:2206.12956
  (math.GM).

## Sources not opened
- AIM Problem List "Sarnak's conjecture", §5, Problem 5.2.
  - https://aimpl.org/sarnakconjecture/5/ : WebFetch "HTTP 503 Service Unavailable" (twice, also without the
    trailing slash).
  - curl: "SSL certificate problem: certificate has expired" (exit 60).
  - Known here only as quoted by LWW p. 3.
- Hildebrand, "Additive and multiplicative functions on shifted primes", Proc. LMS (3) 59 (1989) 209–232.
  https://doi.org/10.1112/plms/s3-59.2.209 → HTTP 403 at doi.wiley.com.
- Murty–Vatwani, "Twin primes and the parity problem", JNT 180 (2017). https://mast.queensu.ca/~murty/TwinPrimes-Parity.pdf
  redirected (HTTP 200) to an HTML homepage, https://www.queensu.ca/academia/ram-murty/, not the PDF.
- OpenAI, "Prime Predecessors with an Even Number of Prime Factors" (2026). It is cited as [18] in LWW, but no URL
  was found: a web search for the exact title returned no match.
- Halberstam's Erdős–Kac theorem for shifted primes (1955–56) was not searched. It is mentioned in T5 only to say
  that it is not used.

Twins untouched. No parity-breaking content.
