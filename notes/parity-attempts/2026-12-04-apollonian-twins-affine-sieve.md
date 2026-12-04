# Route card N: Apollonian "twin primes", expansion and the affine sieve, and the transfer to (p, p+2) (2026-12-04, helper agent)

Bounded attempt (about 75 minutes). The twin prime conjecture stays OPEN. Nothing here gives p+2 prime, and nothing
here gets round parity. Labels: Literature (opened; page given) / Literature (secondhand: quoted in X) / Claimed
(preprint not verified) / Proved here (elementary, possibly folklore) / Computed (script) / Heuristic / Open.
Script: `code/parity/apollonian_twins_check.py`, output `code/parity/apollonian_twins_check.out` ([audit] after the audit fixes: 62 PASS, 0 FAIL;
9 of the PASS lines are negative controls that fail as required, after two tautological controls and one vacuous parity
control were demoted to info lines and two target-parity checks added; 40–60 s; deterministic, no randomness). Related earlier
cards, not repeated here: [route card E](2026-12-01-gaussian-twins-norm-form.md) (norm-form Type II),
[dimension ladder](2026-11-22-dimension-ladder.md), [Gowers / finite complexity](2026-11-17-gowers-infinite-complexity.md).

**Classification: located (no-go met).** The proved Apollonian "twin prime" theorem (Sarnak 2007: infinitely many
pairs of tangent circles with prime curvatures in every primitive integral packing) uses no expansion. It **fixes one
prime circle C_p**. The curvatures of the circles tangent to C_p are exactly the values f_p(x,y) − p, (x,y) coprime,
where f_p is a positive definite binary form of discriminant −4p². The second prime then comes from Iwaniec's theorem on
primes represented by a shifted binary quadratic form. That proof uses Bombieri–Vinogradov for the shifted primes
q + p ([audit] the Bombieri–Vinogradov identification is my inference from the level of distribution in [FHRSS] §3.4,
which does not name it) plus a **half-dimensional** sieve that removes the primes ℓ with (k(D)/ℓ) = −1, D = −4p²
([audit] [FHRSS] p. 12: ℓ ∤ 2DAΠ_{Z,D,A}; here these are the ℓ ≡ 3 mod 4). So the pair
condition is "q prime and q + p is represented by a fixed form". That is a one-prime problem with a parity-blind
representability side condition. Its Z-analogue is "p prime and p + 2 = x² + y²", which is known. It is not
"q − p = fixed". Expansion (a uniform spectral gap for the Apollonian group mod square-free q) gives a level of
distribution for **congruence counts** in the orbit, i.e. Type I information. [audit] Scope of this claim: it describes
how expansion is used in the sources read ([K14] (3.19)–(3.23), [KO] §8, [SGS], [S09] p. 23), namely to bound the
remainders r_q of congruence counts, with a small exponent ϑ = δΘ/(Cd). It is not a theorem that a spectral gap cannot
yield bilinear information. The orbit has bilinear structure in the group variable (γ = γ₁γ₂), and Bourgain–Kontorovich
use "bilinear forms" ([K14] p. 28). In the sources that structure only raises the Type I exponent and gives no Type II
estimate for Λ. The sources use it only for **upper** bounds of the
conjectured order (Kontorovich–Oh; [audit] "sharp" in [KO] means matching the conjectured asymptotic, Remark (1) p. 5) and for R-almost-primes (saturation). In the sources read, the improvements "beyond
expansion" are improvements of the Type I level. None of them is a Type II input for Λ. **First unresolved
implication** (Open): π₂_P(T) ≫ T^δ/(log T)² for tangent prime pairs counted with multiplicity, both circles varying
(δ = 1.3056…). [audit] What is proved: for one fixed odd prime
circle, [FHRSS] Thm 1.3(1) gives ≫ T/(log T)^{3/2} prime partners, so π₂_P(T) ≫ T/(log T)^{3/2} (Proved here,
immediate; Claimed via the preprint). That is a power of T short of T^δ. With only Type I orbit information this is a two-coordinate prime-detection problem. It meets the same
parity heuristic as (n, n+2) (Heuristic: no Apollonian parity example was found in the sources). Reaching it would need
a bilinear input for Λ(v_i)Λ(v_j) on a thin orbit, and none exists in the literature read.

## Criteria (fixed before reading)
- Success: an input derived from expansion that is genuinely bilinear (Type II) in the primes, e.g. a bound for
  Σ α_m β_n over orbit points with v_i = mn, and that would carry over to a one-parameter pair (n, n+2). Second form of
  success: a proved Apollonian twin result whose mechanism, read off the proof, has a fixed-shift analogue over Z not
  already blocked by the Selberg/Bombieri parity example.
- No-go: the proved Apollonian twin statements rest on (i) Type I level of distribution from expansion, which gives
  upper bounds and almost-primes only, and (ii) a lower-bound mechanism whose pair constraint is not a fixed shift
  (one curvature fixed, or the other condition parity-blind), so its Z-analogue is not the twin problem.
- Cheapest decisive check (fixed before reading): in Sarnak's letter, find what is fixed in the twin construction and
  which theorem produces the second prime; in Kontorovich–Oh, find which input gives the twin bound and in which
  direction. Outcome: one circle is fixed, Iwaniec's half-dimensional sieve gives the second prime, and the
  expansion input gives only an upper bound. No-go met.

## Sources (fetched today with curl into /tmp/claude-cardN/, `pdftotext -layout`; pages = PDF pages)
- [S07] P. Sarnak, Letter to J. Lagarias on integral Apollonian packings, June 2007 (rev. "March 19, 2008: gpp"),
  web.math.princeton.edu/sarnak/AppolonianPackings.pdf (sha256 37f751f2…). Letter, not refereed. The PDF header page
  numbers equal the PDF page numbers. p. 7 was also checked as a rendered image.
- [S09] P. Sarnak, "Integral Apollonian Packings", MAA lecture, January 2009 ([audit] PDF footer: "January 12, 2010:
  gpp", a revision date), …/sarnak/InternalApollonianPackings09.pdf
  (sha256 7b266515…).
- [KO] A. Kontorovich, H. Oh, arXiv:0811.2236v5 (sha256 726149c3…).
- [FS] E. Fuchs, K. Sanden, arXiv:1001.1406v1, "Some experiments with integral Apollonian circle packings"
  (Exp. Math. 20 (2011), per [FFH] ref. list p. 40; sha256 b85a6dfb…).
- [Bou] J. Bourgain, arXiv:1105.5127v3, "Integral Apollonian circle packings and prime curvatures" (sha256 91d6986a…).
- [SGS] A. Salehi Golsefidy, P. Sarnak, arXiv:1109.6432v1, "Affine sieve" (sha256 b314b1c2…).
- [K14] A. Kontorovich, arXiv:1406.1375v1, "Levels of distribution and the affine sieve" (sha256 bb0720bf…).
  [K12] A. Kontorovich, arXiv:1208.5460v1 (survey). Only searched; nothing used.
- [FFH] Friedlander, Fuchs, Harris, Hsu, Rickards, Sanden, Schindler, Stange, arXiv:2410.00177v3, "Prime and thickened
  prime components in Apollonian circle packings" (sha256 17c53d32…).
- [FHRSS] Fuchs, Hsu, Rickards, Schindler, Stange, arXiv:2504.20289v1, "Primes represented by shifted quadratic
  forms: on primitivity and congruence classes" (sha256 078da5c5…). Preprint; refereed status not checked.
- Not opened: Bourgain–Gamburd–Sarnak, "Affine linear sieve, expanders, and sum-product" (Invent. Math. 179 (2010)).
  An arXiv API search by author (Gamburd AND Sarnak) and by title found no arXiv version. [S09] p. 23 cites it as
  "www.math.princeton.edu/sarnak", but the current page's link list has no such file. Iwaniec, "Primes of the type
  φ(x,y)+A where φ is a quadratic form", Acta Arith. 21 (1972) 203–234, and Iwaniec, Acta Arith. 24 (1974) 435–459
  (the paper [S07] p. 8 cites): not opened. The pldml.icm.edu.pl search page returned HTML with no article links in
  the time box. Sarnak's "Primes_and_Orbits.pdf" and "Affine sieve summer 2010.pdf" (same page) downloaded with
  HTTP 200 but are scans with no text layer. Not read.

## 1. What is proved about Apollonian twins (Literature, opened)
1. **Infinitude, with one circle fixed.** [S07] p. 8: "any integral Apollonian packing has infinitely many circles
   whose curvatures are prime and also infinitely many 'twin primes', i.e. pairs of tangent circles whose curvatures
   are primes". The stronger form is Zariski density, r(O, x₁x₂) = 2. Proof ([S07] p. 8–9): pick ξ₁ = (a,b,c,d) in
   the orbit with a ≠ 0. The curvatures tangent to the a-circle contain A₀ξ² + 2B₀ξη + C₀η² − a with (ξ,η) = 1 and
   B₀² − A₀C₀ = −a² ((20)–(22), p. 7–8). Iwaniec's theorem then gives infinitely many primes of that form, at least
   C₁T/(log T)^{3/2} below T. "To each fixed p of the infinitely many values for which (say) x₂ above is prime, we
   consider the orbit of ξ_p = (a, p, c_p, d_p) under A₂" (p. 9). So the twin partner is produced **with p fixed**.
   p. 9: "every circle in an integral packing O is tangent to infinitely many circles whose curvatures are prime".
   [S09] p. 20: "Eventually the half dimensional sieve ([Iw]) is what is used to produce primes."
   [S07] p. 8 also notes that four tangent prime curvatures are impossible: every quadruple has two odd and two even
   curvatures (Computed: checked on all 27,463,392 + 1,199,528 quadruples of the two packings up to 10⁶).
2. **The parametrisation is exact (multiset).** [FFH] Prop. 2.3.1 p. 10 (also [FHRSS] Prop. 1.2 p. 3): the multiset
   of curvatures of the circles tangent to C_a is exactly the multiset of f_a(x,y) − a over coprime (x,y), with
   f_a = (b+a)x² + (a+b+d−c)xy + (d+a)y² and disc −4a² ([FHRSS] p. 3). Computed (C): exact multiset equality, with
   (x,y) taken modulo ±, for 14 circles in the two packings up to curvature 3·10⁴ (a = −1, 2, 2, 3, 83, 227, 443;
   −11, 21, 24, 28, 733, 373, 877). [audit] The original Coins test circles 28789, 22717, 19069 had only 3 tangent
   circles ≤ 3·10⁴ (their birth quadruple), so those tests were near-vacuous. The script now requires ≥ 20. [audit] As
   printed, [FFH] Prop. 2.3.1 and [FHRSS] Prop. 1.2 say "for (x,y) coprime integers" with no ± identification. Read
   literally this double-counts (the control below). The statement holds only modulo ±, which is presumably the intended
   convention. **Slip in [S07] (21), p. 7, confirmed on the rendered page:** it prints
   B₀ = (a+d−c)/2. The letter's own (15) gives B₀ = (y₄+y₂−y₃)/2 = (a+b+d−c)/2, as [FFH] has. Computed: the printed
   version gives the wrong discriminant (control). Counting (x,y) without the ± identification doubles the multiset
   (control).
3. **The prime count for a fixed circle needs primitivity.** [S07] p. 8 says Iwaniec proves the bound "without the
   restriction (ξ,η) = 1 but one can modify the proof". [FHRSS] p. 2: "We found this modification is not entirely
   straightforward. Indeed, the statement is false for certain choices of A, B, and D". The failures are D ≡ 5 mod 8
   with AB odd. They do not occur here, since D = −4a². [FHRSS] Thm 1.3(1), p. 3–4: for odd a, the number of primes
   p ≤ N primitively represented by f_a − a is ≍ N/(log N)^{3/2} (Claimed: preprint). [FHRSS] p. 4 says this closes a gap in
   Corollary 1.3 of Bourgain–Fuchs [BF12]. ([audit] [FFH] p. 12 says only that Sarnak "claimed (without proof)" the
   primitive version; it does not mention the Bourgain–Fuchs gap.) Iwaniec 1972 Thm 1 (non-primitive, any non-zero shift ω):
   Literature (secondhand: quoted in [FFH] Thm 2.3.2, p. 11). [FFH] Prop. 3.2.1, p. 17: every prime component has
   ≫ X/(log X)^{3/2} circles, by the same fixed-circle argument.
4. **Upper bounds from expansion, of the conjectured order** ([audit] was "right order"; no matching lower bound is
   proved). [KO] Thm 1.4, p. 5: π_P(T) ≪ T^δ/log T and π₂_P(T) ≪
   T^δ/(log T)². The inputs are "the uniform spectral gap property … [BGS] together with the Selberg's upper bound
   sieve" (p. 5). The abstract (p. 1) calls them "sharp up to constant multiple". Remark (2), p. 5: the asymptotics
   π_P ∼ cT^δ/log T and π₂_P ∼ c₂T^δ/(log T)² follow from a Schinzel-type conjecture of [BGS]. Conjecture only.
   [S09] p. 22–23: the twin upper bound gives a Brun-type convergence Σ a(C′)^{−δ} < ∞.
5. **Lower bounds for primes counted with multiplicity: not of the right order.** [Bou] Thm 2, p. 2: ≫ X/log X
   **distinct** prime curvatures (circle method over families of binary forms). [audit] Bourgain calls his strategy
   "different" from "the arguments due to Sarnak and refined in [B-F2], that are based on Iwaniec' theorem". He does not
   contrast it with the affine sieve. The same page says the major arcs could be treated "by spectral methods (using
   the spectral analysis for the full Apollonian group), in the spirit of [B-K]", pursued in [B-K2].
   [K14] p. 26: Bourgain–Kontorovich got an asymptotic for this count, "again using the circle method instead of the
   Affine Sieve"; "while the group and orbit … are … thin, the set of all curvatures is not, and the primes are
   obtained as a byproduct". [FFH] p. 18: for quadruples with a prime maximum, "the best known lower bound … is
   X/log X … which is quite far from what is needed" (the expected order is X^δ/log X). Twin pairs counted with
   multiplicity: no right-order lower bound in any source read (Open).
6. **Conjectured constants.** [FS] Conj. 1.2, p. 3: ψ_P(x) ∼ L(2,χ₄) N_P(x), with L(2,χ₄) = 0.9159…. Conj. 1.3, p. 4:
   ψ⁽²⁾_P(x) ∼ c·L(2,χ₄)²·N_P(x), with c = 2∏_{p≡3(4)}(1 − 2/(p(p−1)²)) printed as "1.646…". Here ψ⁽²⁾ = Σ log a(C) log a(C′)
   over unordered tangent prime pairs below x. [S09] p. 21 states β = 0.460… for ψ⁽²⁾/N⁽²⁾, with N⁽²⁾ the number of
   tangent pairs ≈ 3N_P ([KO] (2.4), p. 12; [FS] (2.13), p. 13). **Computed (B): the Euler product equals
   1.649338 (mpmath cross-check to 2·10⁶), not 1.646.** [audit] Recomputed independently
   (mpmath, 30 digits, all p ≡ 3 mod 4 below 10⁷, tail < 10⁻¹⁵): c = 1.6493376891, cL² = 1.3837827,
   cL²/3 = 0.4612609. Confirmed. [FS] (2.32) and the text after it (p. 20) also give c = 2∏(…) explicitly with
   "c = 1.646…". [S09] p. 21 prints the local factor as "(1 − 2p(p − 1)⁻²)", an evident misprint for
   1 − 2p⁻¹(p − 1)⁻². With that reading, β = (2/3)L²∏(…) = cL²/3. So c·L² = 1.38378 and c·L²/3 = 0.46126. Both printed values are
   0.2% low, and Sarnak's β is the same constant divided by 3 (Computed). This is a numerical slip and does not affect
   any conclusion. The local factors behind it ([FS] (2.2) and Lemma 2.8, p. 6 and p. 14) are β(p) = 1/(p+1) or
   (p+1)/(p²+1), and g(p) = 1/(p+1)² or 1/(p²+1). They were recomputed from the orbit mod p for p = 5, 7, 11, 13
   (Computed, D). Proved here: (1 − 2β + g)/(1 − 1/p)² = (L-factor)²·(1 − 2/(p(p−1)²)) for p ≡ 3 mod 4, which is the
   source of c.

## 2. What expansion supplies, and in which direction (Literature, opened; Heuristic where marked)
- Shape of the input. [K14] p. 17, (3.19)–(3.23): the spectral gap Θ gives Σ_{γ, ‖γ‖<x} 1_{γ≡γ₀ (q)} = (main term) ·
  (1 + O(q^C x^{−δΘ/d})). That yields an exponent of distribution ϑ = δΘ/(Cd) for the sets {f(γx₀) ≡ 0 mod q} and
  hence R-almost-primes with R = Cd/(δΘ). These are congruence (Type I) counts. [S09] p. 23: expansion "is a critical
  ingredient in controlling remainder terms in the affine sieve". [SGS] p. 1: the program is "a Brun combinatorial
  sieve in the context of a group of affine linear motions" (saturation).
- Direction. All expansion-based statements found are upper bounds ([KO] Thm 1.4) or almost-prime saturation
  ([SGS]). Every prime **lower** bound in the Apollonian setting found in the sources avoids the **affine sieve**
  ([audit] was "avoids expansion"): either arithmetic Fuchsian subgroups with Iwaniec's half-dimensional sieve ([S07]),
  or the circle method ([Bou]; BK, secondhand via [K14] p. 26: "using the circle method instead of the Affine Sieve").
  [audit] Whether the BK major-arc analysis uses a spectral gap was not checked. [Bou] p. 2 points to spectral methods
  for the major arcs. So "these lower bounds use no expansion" is not established. What is established is that in
  them the primes do not come from sifting the thin orbit; they come as a by-product of a non-thin set of curvatures.
- "Beyond expansion". [K14] p. 26–28 (§3.7): Bourgain–Kontorovich exploit "cancellation from the sum on q up to Q,
  in some analogy with the Elliott–Halberstam Conjecture". This raises the Type I exponent (thin hypotenuses: ϑ = 7/24,
  R = 4; McMullen traces: ϑ = 1/4, R = 5). The "bilinear forms, exponential sums, and dispersion" (p. 28) serve the
  remainder sum over q. No source read gives a bilinear (Type II) estimate for Λ(v_i) on an orbit.
- The twin problem as the affine sieve frames it. [SGS] p. 2: for f(x) = x(x+2), "r_f = 2 is equivalent to the twin
  prime conjecture and r_f = 3 is known [Ch73]". The affine sieve in dimension one reduces to the classical sieve
  and its parity limit.
- Heuristic. Bombieri's asymptotic sieve and Selberg's example say that Type I data of any level < 1 cannot tell
  Λ(n)Λ(n+2) from the same sum weighted by (1 ± λ). The Apollonian twin count with both circles varying has the same
  structure: two coordinates v_i, v_j of an orbit point must be prime, and the sieve knows only the local densities
  β, g. The Computed g(p) ≠ β(p)² for p ≡ 3 mod 4 (control D) shows that these densities carry a singular series, as
  the twin constant does. I found no Apollonian parity example in the sources (Open whether one has been written down).

## 3. Where the transfer to Z twins fails (Proved here, elementary, for the structural points; Computed where marked)
1. **The proved pair is not a fixed shift.** The fixed-circle construction pairs p with q = f_p(x,y) − p. The
   difference q − p is f_p(x,y) − 2p and ranges over the whole form's values. Computed (E): for the circle a = 83 in
   the Bugeye packing, f = 82x² + 146xy + 149y², the 431 prime partners below 10⁶ give 431 distinct differences.
   For a fixed circle, partners at distance 2 satisfy f_p(x,y) = 2p ± 2 with f_p positive definite, so there are
   finitely many (Proved here). There are none for a = 83 (Computed).
2. **The one sieve condition is parity-blind.** The Iwaniec / [FHRSS] proof (p. 10–13) sieves the set
   M = {(p − A)/(Bd) : p prime in a progression}. Its level of distribution comes from π(N; QBdσm, l) averaged
   over moduli up to y ≈ √N/(log N)^U, i.e. Bombieri–Vinogradov (§3.4, p. 11–13; [audit] BV is not named in [FHRSS];
   the identification is inference). The sifting set is P = {ℓ : χ_D(ℓ) = −1} (p. 12). The sieve is half-dimensional
   (Iwaniec Thm 5, p. 13), and the target "no prime factor in P" does not fix the parity of Ω (Heuristic framing, [audit]). Computed (E):
   among the 11,500 tangent curvatures ≤ 10⁶ of the a = 83 circle, a fraction 0.4984 have Ω odd. [audit] That
   measures the curvatures q, not the sieve target. The target is m = q + a = f_a(x,y) for prime q. The script now
   checks it: over the 431 prime partners, Ω(q + a) is odd for a fraction 0.4849. Over Z, Ω(p + 2) is odd for 0.5713 of
   the 13,507 p with p + 2 = x² + y². Of those p + 2, 30.5% are prime; heuristically that share → 0 like
   (log X)^{−1/2}. So both parities occur in bulk. Exact balance is only an asymptotic heuristic. The former control
   "the prime subset is not balanced" was tautological (Ω(q) = 1) and is now an info line. The prime condition itself is the underlying sequence (primes in progressions), never a
   sifted target.
3. **The Z-analogue of the proved statement is known and is not the twin problem.** Over Z the mechanism of 1–2
   proves "p prime and p + 2 represented by x² + y²", i.e. f = x² + y², ω = 2 in Iwaniec 1972 Thm 1 (secondhand:
   [FFH] Thm 2.3.2, p. 11). Its order is X/(log X)^{3/2}. Computed: 13,507 such p ≤ 10⁶ against 8,169 twin p ≤ 10⁶.
   Replacing "represented by a form" (dimension 1/2, parity-blind) with "prime" (dimension 1) is the twin problem.
   Route card E already showed that the norm-form Type II structure does not supply the missing input for a fixed
   shift. This card's mechanism is different (a half-dimensional sieve on a linear prime sequence) and hits the same
   wall from the other side (Heuristic, [audit]).
4. **Fixing more structure lands on Bunyakovsky.** Fixing two tangent circles (a pinch family) gives a one-variable
   quadratic f(x) = (a+b)x² − (a+b+c−d)x + c ([FFH] Lemma 2.4.2, p. 13 [audit: was p. 12], from HKRS24). Primes in a pinch family are "a
   special case of" Bunyakovsky's conjecture ([FFH] p. 14), which is open ([FFH] p. 14: "quite out of reach").
   [audit] "Parity-limited like n² + 1" is Heuristic. So the
   proved case sits in the middle of a ladder: 0 fixed circles (orbit, two prime coordinates; right-order lower bound
   Open), 1 fixed circle (binary form, half-dimensional; proved), 2 fixed circles (one-variable quadratic; Open). Only
   the middle rung avoids parity, because only there is the second condition representability rather than primality
   (Heuristic, [audit]).

## 4. Computation (code/parity/apollonian_twins_check.py; [audit] 62 PASS / 0 FAIL after the audit fixes, 40–60 s)
- A/B. Bugeye (−1,2,2,3) and Coins (−11,21,24,28) up to 10⁶: 27,463,395 and 1,199,531 circles. Descartes holds and
  there are exactly two odd curvatures on every quadruple. The local growth exponent is 1.3058 / 1.3056 ([FFH] p. 18:
  δ ≈ 1.3056). ψ_P/N_P = 0.9150 / 0.9178 (Heuristic; FS
  0.9160). ψ⁽²⁾_P/N_P = 1.3485 / 1.2787, rising with x (1.306 → 1.326 → 1.349 for Bugeye), against c·L² = 1.3838
  (Heuristic, 15% band). Control: reading Sarnak's β = 0.460 per circle fails. The FS figures go to 10⁸ ([FS] p. 12,
  [S09] p. 21–22). At 10⁶ this is consistency only, not a test of the constant.
- C. Exact multiset parametrisation for 14 circles, with 2 controls per packing (the misprinted B₀; no ± identification).
  The number of unordered tangent pairs, counted as neighbour sets up to 3·10⁴, is 3N_P − 6, which is [KO] (2.4) with
  #{γ} = N_P − 3 (also stated directly as [KO] Lemma 2.5(2), p. 12). [audit] The former control "3N_P + 3 fails"
  followed from the passing check (3N − 6 ≠ 3N + 3) and tested nothing. It is now an info line.
- D. |O_p| = |cone(F_p) ∖ 0| ([FS] (2.3)), β(p) and g(p) exact for p = 5, 7, 11, 13. The Schreier graph spectral gaps
  4 − λ₂ are 0.382, 0.300, 0.343, 0.388. Four primes illustrate the [BGS] uniform gap and do not test it. Controls:
  g(p) ≠ β(p)² for p = 7, 11.
- E. Fixed-circle partners, distance-2 finiteness, parity balance, and the Z-analogue counts as in §3.

## Summary
Located (no-go met). The Apollonian "twin prime" theorem is a pair-of-primes statement that is proved, but it proves
one prime at a time. One circle is fixed, and the second prime comes from Bombieri–Vinogradov plus Iwaniec's
half-dimensional sieve on a parity-blind representability condition. The expansion / affine-sieve input is a Type I
level of distribution for orbit congruence counts ([audit] as used in the sources read; this is not a proof that
expansion cannot give more). In the sources it gives only upper bounds of the conjectured order (Kontorovich–Oh; [audit])
and almost-primes. The sources' "beyond expansion" improvements raise the Type I level and add no Type II input for Λ.
The success criterion is not met: no expansion-derived bilinear input exists in the sources, and the proved mechanism's
Z-analogue ("p and p+2 = x² + y²") is a known, non-twin statement. First unresolved implication: a right-order lower
bound for tangent prime pairs with both circles varying (Open; the expected obstruction is the same parity heuristic as
for (n, n+2)). Side findings: the misprint B₀ = (a+d−c)/2 in [S07] (21), p. 7; the Fuchs–Sanden constant is 1.6493,
not the printed 1.646, and Sarnak's β = 0.460 is the same constant per tangent pair; primitivity in Iwaniec's theorem
was a gap that [FHRSS] closes for odd a (Claimed).

## Audit (fresh context, 2026-12-04)
I re-fetched all nine opened sources into /tmp/claude-audit7/ (curl, `pdftotext -layout`). All sha256 prefixes match the
card. I checked each cited page, re-ran the script with `/usr/bin/python3 -I` (63 PASS / 0 FAIL, 52 s, before the
fixes), and recomputed the Fuchs–Sanden constant independently. Findings: **1 error, 4 gaps, 4 overstatements,
6 slips, 1 style** (16). Changed passages are marked [audit].

- error: [Bou] p. 2 "different" was quoted as if contrasted with the affine sieve. It is contrasted with Sarnak's and
  [B-F2]'s Iwaniec-based arguments.
- overstatement: "every prime lower bound … avoids expansion". Supported only as "avoids the affine sieve" ([K14] p.
  26). [Bou] p. 2 points to spectral methods for the BK major arcs.
- overstatement: KO bounds called "right order". They are of the conjectured order; KO's "sharp" is relative to the
  conjectured asymptotic.
- overstatement: "expansion gives only Type I information" needed its scope: how expansion is used in the sources read,
  not a theorem. Bilinear structure in the group variable exists (BK) but there serves the Type I exponent.
- overstatement: "parity-limited like n² + 1", "only the middle rung avoids parity" and "same wall from the other side"
  were unlabelled. Now Heuristic.
- gap: the Bombieri–Vinogradov attribution is inference ([FHRSS] does not name BV). Now labelled.
- gap (script/claim): the parity-blindness evidence measured Ω on the curvatures q, not on the sieve target
  m = q + a. Its control was tautological (Ω(prime) = 1). Fixed: new checks give 0.4849 (a = 83) and 0.5713 (Z,
  p + 2 = x² + y², 30.5% of them prime).
- gap (script): the control "3N_P + 3 fails" was implied by the passing 3N_P − 6 check. The Coins test circles
  28789/22717/19069 saw only 3 tangent circles. Fixed: demoted to an info line; test circles now need ≥ 20 tangents
  (new: 733, 373, 877).
- gap: the known lower bound π₂_P(T) ≫ T/(log T)^{3/2} (one fixed circle) was not stated beside the open
  T^δ/(log T)² target. Added.
- slip: [FFH] Lemma 2.4.2 is on p. 13, not p. 12.
- slip: [FFH] p. 12 does not mention the Bourgain–Fuchs gap. Only [FHRSS] p. 4 does.
- slip: [FFH] Prop. 2.3.1 / [FHRSS] Prop. 1.2 as printed have no ± identification. "Exactly" holds only modulo ±.
- slip: the runtime 25–42 s is now 40–60 s; the PASS/control counts were updated (62 PASS, 9 controls).
- slip: [S09] carries a revision footer of Jan. 12, 2010.
- slip (source misprints not noted by the card): [S07] p. 8 refers to a nonexistent "(23)" (meaning (22)). [S09] p. 21
  prints "(1 − 2p(p − 1)⁻²)".
- style: "χ_D(ℓ) = −1" was replaced by [FHRSS]'s (k(D)/ℓ) = −1, ℓ ∤ 2DAΠ.

Confirmed: [S07] pp. 7–9 (fixed circle, Iwaniec 1974, (21) misprint B₀ = (a+d−c)/2 against (15)); [KO] Thm 1.4 and
Remarks p. 5, (2.4)/Lemma 2.5 p. 12; [FS] Conj. 1.2/1.3 pp. 3–4, (2.2)–(2.4) p. 6, Lemma 2.8 p. 14; c = 1.6493376891
(not 1.646), cL²/3 = 0.4612609 = Sarnak's β; the identity (1 − 2β + g)/(1 − 1/p)² = L_p²(1 − 2/(p(p−1)²)); [K14]
pp. 17, 26–28; [SGS] p. 2; [FHRSS] pp. 1–4, 10–13; [FFH] pp. 10–12, 14, 17–18, 40. Not opened (as in the card):
BGS 2010 and Iwaniec 1972/1974. The classification **located (no-go met)** stands with the scope corrections above.
Nothing here bears on the twin prime conjecture, which remains open.
