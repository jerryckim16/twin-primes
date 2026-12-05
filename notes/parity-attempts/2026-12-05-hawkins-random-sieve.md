# Route card Q: Hawkins' random sieve and its deterministic counterpart (2026-12-05, Session 83, helper agent)

Bounded attempt (about 2 hours). The twin prime conjecture stays OPEN. Nothing here gets round parity or proves anything
about twin primes. Labels: Literature (opened and read; page given) / Proved here (elementary; possibly folklore, not
searched) / Computed (script) / standard, source not opened / Claimed / Heuristic / Open. Not yet audited.
Script: `code/parity/hawkins_sieve_check.py`, output `code/parity/hawkins_sieve_check.out` (**36 PASS, 2 FAIL, about
3 s**; 7 of the PASS lines are negative controls that fail as required; seeded; numpy). Both FAILs are real results
at tolerances fixed in advance. They are explained in §Computed and were not re-tuned.

**Classification: located (no-go met: re-encoding).** The Hawkins twin theorem rests on three properties: (a) a
non-degenerate *predictable* conditional probability for each m, (b) which depends on the past only through
y_m = ∏_{a<m, a∈α}(1 − 1/a), and (c) independent deletion coins for m and m+2. With these, a.s. Π₂(x) ~ Σ q_m follows from
Lévy's conditional Borel–Cantelli lemma (Q2). For Eratosthenes, (a) degenerates: w.r.t. its own history every
conditional probability is 0 or 1. If one uses n ≤ x as the randomness, (c) holds only in the CRT/fundamental-lemma
range z = x^{o(1)}, and there with the singular series in place of (1 − 1/p)² (Q3). The stage-wise hypothesis that the
random proof suggests, made deterministic and weakened to a lower bound (HQ_θ), is *equivalent* to
π₂(x) ≫ x/log²x (Q5). Its one-prime version holds for {λ = −1} and fails for {λ = +1}, which have the same Type I data at
every level ≤ x^{1−ε} (Q6). **First unresolved implication:** stage independence for z = x^{o(1)} (true, parity-blind)
⇒ a lower bound ∏_{x^θ<p≤√(x+2)} r_p ≥ c∏(1 − 2/p) for the top-stage conditional survival ratios at some fixed θ > 0.
This is π₂(x) ≫ x/log²x itself.

## Mechanism and novelty
Hawkins' sieve: at stage k the least survivor P_k is declared prime, and every larger survivor is deleted
independently with probability 1/P_k. Not covered by the README list. Card K randomises the *multiplicative
function* (λ ↦ random f_ε) and keeps the integers. Here the integers are kept and the *sieve* is randomised.
Grep for "Hawkins" / "random sieve" in notes/ and code/: no hits before this card.

## Criteria (fixed before the work)
- **Success:** a deterministic hypothesis on the sieve of Eratosthenes suggested by the random-sieve proof
  (stage-wise conditional independence / martingale-difference structure of the pair indicators up to a level z).
  It must be weaker than (not obviously equivalent to) the Hardy–Littlewood (HL) asymptotic, imply infinitely many
  twins, and survive the parity test.
- **No-go:** the needed hypothesis, made deterministic, is (or is equivalent, up to the fundamental-lemma range, to) a
  parity-sensitive statement beyond level x^{1/2}. Test: it holds for one of {λ = ±1} (or for the weight
  1 − λ(n)λ(n+2)) and fails for the other, although the sieve inputs agree.

## Literature actually read
- [BK] Bui–Keating, arXiv:math/0607196v2 (SHA-256 6ecf490b…edb994). p. 1: definition; PNT, Mertens and "RH"
  analogues hold a.s. (citing [Wu], [NW], Heyde). p. 2, Thm 1: a.s. Π_{X,X+2}(x) ~ x/(log x)². Thm 2: the same for
  every fixed difference k. Thm 3: l-tuples ~ x/(log x)^l. Remark: no twin constant, "the probabilistic setting …
  contains little arithmetical information". p. 3: P(m, m+2 ∈ α | past) = (1 − 1/m)(y_m² − (1 − 1/m)y_m³/(m+1)).
  pp. 3–6: proof by moment recursions for E(y^i Π̂), variance O(n²/M_n⁴), then [Wu, Thm 2].
- [Wu] Wunderlich, Acta Arith. 26 (1974) 59–81 (scan, matwbn.icm.edu.pl/ksiazki/aa/aa26/aa2618.pdf). Def. 2, p. 61:
  one probability space in which m ∈ α with conditional probability ∏_{a∈α, a<m}(1 − 1/a). p. 65: "logically
  equivalent" to Hawkins' setting. Thm 2, p. 74: strong-law criterion (Chebyshev along l(n) = [(1+δ)ⁿ], Borel–Cantelli,
  monotonicity). Thm 3, p. 75: a.s. h_n ~ n/log n and x_n ~ 1/log n, with the remark that for the primes Mertens gives
  e^{−γ} instead. Thm 4, p. 77: consecutive pairs (k−1, k) ~ n/log²n a.s. Conjectures 1–2, p. 77.
- [NW] Neudecker–Williams, Compositio Math. 29 (1974) 197–200 (numdam). Theorem p. 198:
  L·li(X_n/L) = n + O(n^{1/2+ε}) a.s. (4), p. 198: given the past, X_{n+1} − X_n is geometric with parameter 1/Y_n.
  The normalised gaps give orthogonal martingale differences (Loève). p. 199 Note: Y_n ~ log n, X_n ~ n log n, "one
  could not expect the e^γ factor".
- [FW] Foster–Williams, Compositio Math. 37 (1978) 277–289. pp. 277–279 only: Thm 1 (a Strassen invariance
  principle: a Brownian motion carries the error term). The rest was not read.
- [Ba] L. E. Baum, arXiv:1709.01146v1 (informal note; Claimed, no proofs). PDF pp. 5–6: in the deterministic case,
  randomness of the least elements "seems more difficult to prove". A non-anticipatory sieve rule with the same
  per-stage density 1/x_n has no twin least elements for n ≥ 3. This is a "same stage densities, no twins" fake, in
  the spirit of Q6.
- Project: `papers/parity-barrier/main.tex` §2.1 (Selberg's example, FI98 pp. 1044–1045 as recorded there) and §2.2
  (PM8b weight ω(n) = 1 − λ(n)λ(n+2)).
- Standard, source not opened: Mertens; PNT for λ with error x·exp(−c√log x); the fundamental lemma (FL) and the
  upper-bound sieve in dimension 2; Lévy's conditional Borel–Cantelli lemma; the HL conjecture.

## Analysis
Notation. ν(2) = 1, ν(p) = 2 (p odd). V(z) = ∏_{p≤z}(1 − ν(p)/p). For a ≥ 0 on [1, x],
S_a(x, z) = Σ_{n≤x, (n(n+2), P(z))=1} a_n (a ≡ 1: S(x, z)). Stage ratio r_p(a) = S_a(x, p)/S_a(x, p⁻).

**Q1 (Literature [BK] p. 3; re-derived, Proved here).** In Wunderlich's form, with y = y_m and
y′ = y(1 − 1/m):
- P(m ∈ α, m+2 ∈ α | F_{m−1}) = y·y′·(1 − y′/(m+1)) =: q_m, where F_{m−1} = σ(α ∩ [2, m−1]).
- Proof: m enters w.p. y. Then y_{m+1} = y′, and m+1 enters w.p. y′, after which y_{m+2} = y′(1 − 1/(m+1)).
  Otherwise y_{m+2} = y′. So P = y[y′·y′(1 − 1/(m+1)) + (1 − y′)y′]. ∎
- This agrees with [BK]'s printed formula.

**Q2 (Proved here, given Lévy's lemma (standard, not opened) and [Wu] Thm 3). A.s., Π₂(x) ~ Σ_{m≤x} q_m ~ x/log²x.**
- Proof: fix r ∈ {0, 1, 2}. Let A_k = {3k+r ∈ α, 3k+r+2 ∈ α} and G_k = F_{3k+r+2}. Then A_k ∈ G_k, and
  G_{k−1} = F_{3k+r−1}, so P(A_k | G_{k−1}) = q_{3k+r} by Q1.
- Lévy: on {Σ_k P(A_k | G_{k−1}) = ∞}, Σ_{k≤K} 1_{A_k} ~ Σ_{k≤K} P(A_k | G_{k−1}) a.s.
- A.s. y_m ~ 1/log m ([Wu] (37)), so q_m ~ y_m² and each class sum is ~ x/(3 log²x) → ∞. Add the three classes. ∎
- This is shorter than [BK]/[Wu]. It may be the "short proof" of Neudecker 1975 (abstract only, see below; not checked).
- It shows exactly what is used: (a) predictable conditional probabilities in (0, 1); (b) q_m = Φ(y_m, m), which is
  blind to the arithmetic of m; (c) Σq = ∞. Hence no singular series, and gap-1 pairs exist (H3).
- Corollary (Proved here): the prime sequence is μ-null. Along it, y^E_m ~ e^{−γ}/log m and Σ y^E_m = ∞, so
  ∏_{m composite}(1 − y^E_m) = 0. So "almost surely" carries no information about the primes.

**Q3 (Proved here, trivial). The exact deterministic counterpart.**
- Eratosthenes is Hawkins with each coin ξ_{P,m} ~ Bernoulli(1/P) replaced by 1_{p|m}.
- (i) *Own filtration.* With the primes < m known, 1_P(m) = ∏_{p<m}(1 − 1_{p|m}) is determined. The conditional
  probability is 0 or 1, the Lévy compensator equals the indicator, the martingale is identically 0, and Q2 becomes
  the tautology Σ1_T = Σ1_T. Property (a) fails.
- (ii) *Randomness in n.* For n uniform mod P(z), the pairs (1_{p|n}, 1_{p|n+2}), p ≤ z, are independent across p
  (CRT). Within a stage they are not independent coins: P(p | n and p | n+2) = 0 for odd p (Hawkins: 1/p²), and
  P(survive stage p) = 1 − ν(p)/p instead of (1 − 1/p)².
  The product of the ratios ∏_p(1 − ν(p)/p)/(1 − 1/p)² = 2C₂ is the twin constant. Property (c) fails; property (b)
  fails, since survival depends on n mod p.
- (iii) *Late stages.* A composite m ≤ x+2 has a prime factor ≤ √(x+2), so stages p > √(x+2) delete nothing.
  In Hawkins, a.s. the stages P ∈ (√m, m) still delete m with total probability → 1/2 (y_m/y_{√m} → 1/2 by
  [Wu] Thm 3). The deterministic sieve has no randomness exactly where the random proof spends half its deletions.

**Q4 (Proved here, telescoping).** ∏_{p≤z} r_p(a) = S_a(x, z)/S_a(x, 1). So "stage-wise conditional independence /
martingale differences with mean zero up to z", meaning ∏_{p≤z} r_p/(1 − ν(p)/p) → 1, is *equivalent* to
S(x, z) ~ xV(z). A one-sided (supermartingale) version is equivalent to a lower bound for S(x, z)/(xV(z)).

**Q5 (Proved here, modulo the standard sieve facts listed).**
- (a) For z = x^{o(1)}, S(x, z) ~ xV(z) (FL). This is true and parity-blind (Q6), but says nothing about primes.
- (b) At z = √(x+2): S(x, z) = π₂(x) − π₂(z) + O(1), and xV(√x) ~ 2C₂·4e^{−2γ}·x/log²x (Mertens).
  - Under HL, S/(xV) → e^{2γ}/4 = 0.7931. So the literal Hawkins-type hypothesis "stage independence up to √x" is
    false if HL holds (Heuristic for twins).
  - For single primes it is false unconditionally: π(x)/(x∏_{p≤√x}(1 − 1/p)) → e^γ/2 (PNT + Mertens).
- (c) Cheapest stage-wise hypothesis. **HQ_θ:** there is c > 0 such that, for all large x,
  ∏_{x^θ<p≤√(x+2)} r_p ≥ c∏_{x^θ<p≤√(x+2)}(1 − 2/p).
  - HQ_θ is weaker than HL: any c works, and it gives no asymptotic.
  - For θ small enough that S(x, x^θ) ≍ x/log²x (FL lower bound plus the upper-bound sieve), HQ_θ ⟺
    π₂(x) ≫ x/log²x.
  - Proof: by Q4 the left side is S(x, √(x+2))/S(x, x^θ) = (π₂(x) + O(√x))/S(x, x^θ). The product on the right is
    ≍_θ 1 (Mertens). ∎
  - So HQ_θ implies infinitely many twins only because it *is* the positive-lower-density twin conjecture,
    rewritten stage by stage. This is the re-encoding.

**Q6 (parity test).**
- (a) One prime: Proved here, modulo PNT for λ and FL (standard, not opened).
  - For A± = {n ≤ x : λ(n) = ±1}: |A±_d| = ½⌊x/d⌋ ± ½λ(d)L(x/d), with L(y) = Σ_{m≤y}λ(m). So both sets have density
    1/(2d) and Σ_{d≤D}|r_d| ≪ x·exp(−c√(ε log x))·log D for every D ≤ x^{1−ε}. Their Type I data agree at every
    level < x.
  - FL applied to a = (1 ± λ)/2 gives S_{A±}(x, z) ~ ½x∏_{p≤z}(1 − 1/p) for z = x^{o(1)}.
  - The one-prime HQ_θ needs S_{A}(x, √x) ≫ x/log x. It holds for A− (S_{A−}(x, √x) = π(x) − π(√x)) and fails for
    A+ (S_{A+}(x, √x) = 1, namely n = 1).
  - So the hypothesis is parity-sensitive. It cannot follow from FL-range stage data plus Type I input at any level
    < x. This is Selberg's example (paper §2.1) in stage language.
- (b) Twins: Proved here (trivial) for the vanishing; Heuristic for the matching.
  - For ω = 1 − λ(n)λ(n+2), S_ω(x, √(x+2)) = 0 exactly: every surviving n is a twin with λλ = +1. So HQ_θ fails for ω.
  - That ω has the same pair Type I data as 1 needs Σ_{n≤x, d|n(n+2)}λ(n)λ(n+2) = o(x/d) on average over d. This is
    two-point Chowla in progressions: Open (PM8b's Möbius-randomness heuristic). Its log-averaged bounded-level case
    is in paper §2.3.

## Computed checks
`/usr/bin/python3 -I code/parity/hawkins_sieve_check.py > code/parity/hawkins_sieve_check.out`: 2.4–3.0 s,
36 PASS, 2 FAIL.
- **H (Hawkins, N = 10⁶, seeds 1–3).**
  - Π₂/Σq_m = 0.9995, 0.9920, 0.9964 (tolerance 5%): Q2's compensator.
  - Π₂·log²N/N = 1.077, 0.932, 1.028 (loose 35%; [BK] Thm 1). The spread comes from the random constant L of [NW].
  - Consecutive pairs / compensator: 0.986, 1.000, 1.006.
  - Control "Hawkins twins carry 2C₂" fails as required (ratio 0.75).
  - The stage-by-stage process and Wunderlich's sequential form give the same mean twin count at N = 2·10⁴
    (ratio 0.991).
- **E (Eratosthenes).**
  - CRT exactness over 30030: count 1485 = ∏(p − ν(p)). Control: the Hawkins stage law is off by 1.344 (FAIL as
    required). P(p | n and p | n+2) = 0 for p = 3, 5, 7.
  - FL range, x = 10⁷, z = 5, 11, 31: S/(xV) = 1.00000, 1.00000, 0.99999. Info: z = 100 gives 1.0009; z = 316 gives
    1.0066.
  - Top stage z = √(x+2): S/(xV) = 0.9784, 0.9397, 0.9208 at x = 10⁵, 10⁶, 10⁷. It decreases towards
    e^{2γ}/4 = 0.7931. Control "independence up to √x" fails as required.
  - Against the HL value 2C₂·li₂(x)/(xV): within 1.4% and 0.2% at 10⁶ and 10⁷, but **FAIL at 10⁵ (3.6% > 3%)**.
    At 10⁵ the second-order terms of HL are still visible (S = 1204). The tolerance was not changed.
  - Late stages delete nothing (0 composites).
  - One prime: π/(x∏(1 − 1/p)) = 0.9548 against the li value 0.9553 (limit 0.8905).
  - Hawkins compensator on the true primes: π₂(10⁷)/Σ(1 − 1/m)(y^E_m)² = 4.205 (limit 2C₂e^{2γ} = 4.188). Control
    "within 10% of 1" fails as required.
- **P (parity, x = 10⁶).**
  - Type I data: max_{d≤1000}|L(x/d)|/(x/d) = 0.037 (≤ 0.05). This check was added after the first run, with its
    tolerance fixed before the second run.
  - S_{A+}/S_{A−} at z = x^{1/8}, x^{1/6}: 0.981, 0.969 (PASS). **FAIL at x^{1/5}: 0.940.** Info: 0.830 at x^{1/4},
    0.539 at x^{1/3}, 0.085 at x^{0.45}, then 1/78330 at √x.
  - The FAIL is a real result, not a bug. Blindness of the sifted counts holds only as s = log x/log z → ∞. At
    fixed s, primes are a positive proportion of the x^{1/s}-rough numbers (≈ 41% at s = 5 here), so the stage
    ratios differ by a constant factor. Stage ratios beyond the FL range are *outputs* that differ between A±,
    while the *inputs* (Type I data, P0) agree. The "parity-blind range" of Q5(a) is z = x^{o(1)}, not z = x^θ.
  - Top stage: S_{A+} = 1, S_{A−} = π(x) − π(√x) = 78330. Control "top stage blind" fails as required.
  - Twins: at z = x^{1/8} the four sign classes carry 0.245–0.254 each. At z = √(x+2), all 8134 survivors are in
    (−, −) and Σω = 0.

## Classification and distance
**Located (no-go met: re-encoding).** The random proof needs independent coins at every stage up to m. The
deterministic sieve supplies them only at stages p ≤ x^{o(1)} (CRT/FL), with the singular series. Beyond that, the
stage-wise statement needed (HQ_θ, θ > 0 fixed) is equivalent to π₂(x) ≫ x/log²x and is parity-sensitive (Q6).
**First unresolved implication:** "S(x, z) ~ xV(z) for z = x^{o(1)}" ⇒ "∏_{x^θ<p≤√(x+2)} r_p ≥ c∏(1 − 2/p) for some
fixed θ > 0". This is Open, and it is the twin conjecture in lower-density form.
**Distance to twin primes:** none gained; the random sieve proves its twin theorem by supplying, through
independent coins, exactly the top-stage randomness whose deterministic analogue is the parity-sensitive statement
we cannot prove.

## Sources not accessed
- C. C. Heyde, *On asymptotic behavior for the Hawkins random sieve*, Proc. AMS 56 (1976) 277–280:
  https://www.ams.org/journals/proc/1976-056-01/S0002-9939-1976-0404177-X/S0002-9939-1976-0404177-X.pdf: HTTP 403.
- C. C. Heyde, *A log log improvement to the Riemann hypothesis for the Hawkins random sieve*, Ann. Probab. 6 (1978)
  870–875:
  https://projecteuclid.org/journals/annals-of-probability/volume-6/issue-5/A-log-log-Improvement-to-the-Riemann-Hypothesis-for-the-Hawkins/10.1214/aop/1176995435.full:
  HTTP 200 but a bot-protection (Incapsula) page with no content.
- D. Hawkins, *The random sieve*, Math. Mag. 31 (1957/58) 1–3: https://www.jstor.org/stable/3029322: JSTOR landing
  page only, no full text.
- D. Hawkins, *Random sieves II*, J. Number Theory 6 (1974) 192–200: not attempted (no open URL found).
- J. Lorch, G. Ökten, *Primes and probability: the Hawkins random sieve* (2007): no full-text URL found;
  https://sugaku.net/oa/W2054517364: HTTP 403.
- J. Lorch, *A generalized Hawkins sieve and prime k-tuplets*, Rocky Mountain J. Math. 37(2) (2007):
  https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-37/issue-2/A-Generalized-Hawkins-Sieve-and-Prime-K-tuplets/10.1216/rmjm/1181068765.pdf:
  bot-protection page; WebFetch of the `.full` URL returned empty. A search snippet (not read) says it gives a new
  probabilistic model for k-tuplets. Whether it builds in the singular series is unknown. It is relevant to Q3(ii).
- W. Neudecker, *On twin 'primes' and gaps between successive 'primes' for the Hawkins random sieve*, Math. Proc.
  Camb. Phil. Soc. 77(2), doi:10.1017/S0305004100051185: abstract only (a short proof of Wunderlich's twin result
  and gap estimates). Full text paywalled; not read.
