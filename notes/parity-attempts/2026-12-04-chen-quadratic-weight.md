# Route card M: the "quadratic refinement of Chen's weight" (arXiv:2612.04863) and the twin Chen problem (2026-12-04, helper agent)

Bounded attempt (about 80 minutes). The twin prime conjecture stays OPEN. Nothing here gives p+2 prime, and nothing
here gets round parity. Labels: Literature (opened; page given) / Literature (secondhand: quoted in X) / Claimed (the
two new preprints; not independently verified) / Proved here (elementary, possibly folklore) / Computed (script) /
Heuristic / Open. Script: `code/parity/chen_weight_check.py`, output `code/parity/chen_weight_check.out`
(37 PASS, 0 FAIL, 9 s, fixed seed). Earlier Chen cards: [2026-11-16-chen-consistency-test.md](2026-11-16-chen-consistency-test.md)
(parity halves; Lean), [2026-11-22-switching-rung3.md](2026-11-22-switching-rung3.md) (one-step switching on the
dimension ladder). Constants for older papers come from `notes/sources-chen-parity.md` (16 Nov) and were re-opened today.

**Classification: located (no-go met for verbatim transfer; retuned transfer Open).** "1+1.745928" is NOT a Chen
constant. It is the Li–Liu exponent: N = p + rq with r ≤ q^{0.745928}. The Chen constant claimed in 2612.04863 is
D_{1,2}(N) ≥ 1.98819 H_N, with H_N = C(N)N/(log N)². In this normalization R. Li's preprint already had 1.9728, and
2612.04863 does not cite it. [audit] [GLLSY] Prop. 2.2 (p. 8) claims a larger 2.05988 H_N (Claimed). The new weight is
purely combinatorial and its inequality (Lemma 5.1) carries over to twins unchanged. The only Goldbach-specific input
found in the parts read [audit: §3.3–3.11 not audited] is the level cap: the residue a = N brings in a factor |a|^θ =
N^{7/32}. For twins (a = −2) this factor is O(1); the cap entry becomes 1 − 3t/2, it does not disappear [audit], and
v_tw ≥ v_Gb holds pointwise (Proved here, termwise [audit]). So, if the
preprint's proof is right, the same certificate with C(N) → C₂ gives π_{1,2}(x) ≥ 1.98819 C₂x/(log x)² =
0.994 Π(x) (Heuristic transfer). That is below Wu 2004 (1.104 Π, refereed) and R. Li (1.2759 Π, preprint), so verbatim
transfer gives nothing new. [audit] The same holds for [GLLSY]'s 2.05988: 1.030 Π(x) < 1.104 Π(x). **First unresolved
implication:** does re-tuning the class endpoints and caps to the twin levels (d₀ = 25/128 → 25/107 with Lichtman's
θ = 7/32, or → 1/4 with the θ-free levels behind R. Li's 1.2759 [audit]; 57/224 → 2/7; cap v_tw = min((1+t)/2,
(32−34t)/39, 1 − 3t/2); w with 153/256 − 3z/8 replaced by (5 − 3z)/8 [audit]), with the same quadratic term
C(v₂,2), give L_tw − K_tw J_tw > 2 × 1.2759 = 2.5518 in H-units? Open; it needs the full certificate re-run.

## Criteria (fixed before reading)
- Success: a concrete, checkable statement that the refinement transfers to #{p ≤ x : p+2 = P₂} with an explicit
  constant above the previous twin record, or a precise obstruction to transfer.
- No-go: the refinement is Goldbach-specific, or the transfer gives nothing new, or the claims cannot be checked from
  the text.
- Cheapest decisive check (fixed before reading): find the one input in the proof that depends on N (the residue
  class), and compare the verbatim-transferred constant with the twin record in a common normalization. Outcome:
  the input is the level cap (|a|^θ); the verbatim constant is 0.994 Π(x), below the twin record 1.104 Π(x) (refereed)
  and 1.2759 Π(x) (preprint). No-go for verbatim transfer.

## Sources (all fetched today with curl from arxiv.org, `pdftotext -layout`; pages = PDF pages)
- [WZS] Wang–Zhu–Song, arXiv:2612.04863v1 (dated 2 Dec 2026; arXiv stamp 3 Dec [audit]). Abstract page and PDF opened. Claimed.
- [GLLSY] Guo–Li–Luo–Shen–Yan, arXiv:2612.04463v1 (2 Dec 2026). Abstract page and PDF opened. Claimed.
- [Wu04] J. Wu, arXiv:0705.1652v1 (Acta Arith. 114 (2004)). [Wu08] arXiv:0709.3764v1 (Acta Arith. 131 (2008)).
- [Li] R. Li, arXiv:2405.05727v4 (preprint, 31 May 2025). [Lich] J. D. Lichtman, arXiv:2309.08522v1.
- Not opened: the Zenodo/GitHub supplements. The DOI 10.5281/zenodo.24676274 resolves (HTTP 200, record 24754998:
  V8 numerical supplement zip, V9.3 tex/pdf). I did not download or run it (untrusted code; outside the budget).
  github.com/WestriverOfJLU/goldbach-1745928 and github.com/Nero-17/goldbach-below-two both returned HTTP 403: "GitHub
  access to this repository is not enabled for this session" (proxy). The Lean formalization and its axiom audit
  ([WZS] p. 24) were therefore not inspected. Zhu, Wei, Chan, Su, Li–Shen and Li–Liu were not opened.

## Q1. What the preprints claim (Claimed; Literature opened)
- [WZS] p. 2, Thm 1.1 (b = 93241/125000): liminf D_{1,2}(N)/H_N > 1.98819 and liminf D_b(N)/H_N > 1/400000. Here
  D_b counts p with N − p = rq, q prime, r = 1 or prime, r ≤ q^b. (2.1) p. 2: C(N) = ∏_{ℓ>2}(1 − 1/(ℓ−1)²)
  ∏_{ℓ|N,ℓ>2}(ℓ−1)/(ℓ−2), H_N = C(N)N/(log N)². The expected D(N) is 2H_N. p. 1: "(1+a)" is the Li–Liu
  proposition N = p + rq with r ≤ q^{a−1}, so "1+1.745928" means b = 0.745928.
- The weight, (5.1)–(5.2) p. 18. Exponents α = 9/100, β = 31/200, d₀ = 25/128, σ = 29/125, τ = 29/100. On squarefree
  N^α-rough m = N − p, let r, d, s, t count the prime factors below N^β, N^{d₀}, N^σ, N^τ. Then
  W = 6 + 1_{r=0} − 2t − d − s + r(d+s−r−1) + C(d−r, 2) and E = 1_{Ω≥3} max(W, 0).
  The "quadratic refinement" is the last term. d − r = v₂ counts the primes in [β, d₀), and C(v₂,2) is the number of
  unordered pairs in that class. Lemma 5.1: W − E ≤ 7·1_{Ω≤2}. (5.4) p. 19: D_{1,2} ≥ (1/7)(6S₁ + S₂ − 4S₃ −
  2S₄ − 2S₅ − 2S₆ − S₇ + 2S₈ + 2S₉ + S₁₀ + S_BB) − (1/7)Σ_p E(N−p). Switching ([WZS] §4, p. 16–18) bounds the E-part:
  a sieve on {N − m}, m a product of primes, gives the upper coefficient K = 6.78273257 (Prop. 4.1, p. 17).
  §6 (p. 20–21) gives the mass J. The result is L − KJ with L > 5.20025515 and J < 0.473563690 ((8.1)–(8.2), p. 23).
- Inputs: Lichtman's well-factorable estimates beyond 1/2 ([WZS] p. 2; §3, p. 3–16), with Kim–Sarnak θ = 7/32.
  Applied "with a = N" (p. 4), via (3.1) p. 3: |a|^θ U Q₁Q₂⁵Q₃² < x^{2−15ε}. [WZS] abstract (p. 1 [audit]) claims a Lean 4
  formalization "relative to well-established mathematical results" (p. 24: "building upon well-established classical
  results"). Not inspected (403 above).
- [GLLSY] p. 2: exponent 1 + 0.699998 for large N, with the explicit threshold N₀ = E₇(14000) (Thm 3.12), and
  D_{2499/2500}(N) > 0 for all even N ≥ 4 (Thm 4.1). p. 3: the prime-distribution estimates use an "external
  all-conductor Dirichlet zero theorem" from [18] = "Verification files for the Lean proof of the Riemann
  Hypothesis" (Sutherland, Nov 2026). I did not open it, and I take the explicit threshold as conditional on that
  unverified external claim. Its weight (p. 4) is a different multi-band weight. It has its own quadratic terms
  c_ii C(n_i,2) and cap v(t) = min{(1+t)/2, 57/64 − 3t/2} for t < 57/224, 1/2 beyond [audit]. [audit] Correction:
  [GLLSY] Prop. 2.2 (p. 8) claims D_{1,2}(N) > 2.05987786939 H_N (same H_N, p. 2). Claimed; above [WZS] and [Li].
- Neither preprint treats twin primes. [GLLSY] names C₂ "the twin-prime constant" (p. 2), mentions the shift 2 (p. 3)
  [audit], and §5 (p. 40) notes Chen's Theorem II and quotes Wei.

## Q2. Previous records (normalization checked in each source)
- Goldbach, in H_N units. [Wu04] p. 2 defines Θ(N) = C_N N/(log N)² with the same C_N as [WZS] (2.1), and gives
  D(N) ~ 2Θ(N) (p. 1, (1.1)). So Θ = H_N (Literature, opened). Chen 0.67 ([Wu04] p. 3, (1.5)); Wu 0.836 ([Wu04]
  p. 3, Thm 2); Wu 0.899 ([Wu08] p. 2). **R. Li 1.9728** ([Li] p. 2, Thm 1.1; C(N) as in (3), p. 1 = H_N; for Goldbach Li
  uses Lichtman's levels with θ₁ = 7/32, Lemmas 2.1–2.2 p. 3–4; Pascadi's θ-free levels only for twins [audit]).
  [WZS]'s introduction (p. 1) cites only Wu's 0.836/0.899, which is correct in the H_N normalization but out of date.
  The claimed gain over [Li] is 1.98819/1.9728 − 1 = 0.78%. [audit] [GLLSY]'s claimed 2.05988 is +4.4% over [Li], so
  [WZS]'s constant is not the largest claimed one (simultaneous preprints; not an error of [WZS]).
- Li–Liu exponents (all Literature, secondhand, quoted in [GLLSY] p. 2): Li–Liu 1.9; Chan 1.74816865 (ineffective);
  Su–ChatGPT 1.73808; Zhu 1.70845. So 1.745928 is not the smallest exponent claimed by 4 Dec 2026.
- Twins, in Π(x) = 2C₂x/(log x)² units (twin expected count = Π). Chen 0.335; Wu 1.104 ([Wu04] p. 4, Thm 4); R. Li
  1.2759 ([Li] p. 2, Thm 1.3, where Li's "C₂" = 2∏, (7)). Intermediate Cai 1.123 and 1.13 (secondhand, [Li] p. 2).
  In H-units (C₂x/(log x)²) these are 2.208 and 2.5518, against Goldbach's 1.988. The twin constants are larger
  because twins have had levels beyond 1/2 since Fouvry–Grupp (fixed residue a = −2, BFI) [audit: secondhand;
  [Li] p. 2 lists Fouvry–Grupp 0.71; [Lich] p. 2–3 dates such levels for twin upper bounds to Fouvry–Iwaniec 1983]. Goldbach first got them
  in [Lich] (p. 2: "for the first time a level of distribution beyond the 'square-root barrier' for the Goldbach
  problem").
- Twin Li–Liu analogue (Literature, secondhand, [GLLSY] p. 40–41): Wei, "(1 − 1.67440)": infinitely many p with
  p+2 = rq, r ≤ q^{0.67440}. Zhu: "(1 − 1.67293)". Neither was opened.

## Q3. Does the quadratic refinement transfer to twins? (input by input)
1. **The weight and Lemma 5.1: verbatim.** Proved here / Computed (B). W and E depend only on the occupation vector
   (v₁..v₅) of the prime factors. The script checks Lemma 5.1 on all 4367 vectors with 1 ≤ Ω ≤ 11 (max excess 0) and
   checks the expansion (5.4) as an identity. Controls: base coefficient 6 → 7 breaks the Lemma, and dropping the −1
   breaks the identity.
2. **Singular series and geometry: verbatim.** Heuristic, structural reading. A = {p+2 : p ≤ x}. Only ℓ = 2 is
   excluded, which is the case of N with no odd prime factor, so C(N) → C₂. The tuple measure (6.1) is the same for
   m = p + 2 ≤ x + 2. The switched set {m − 2 : m a prime product} has residue a = 2 in place of N.
3. **Level caps: the one Goldbach-specific input, and it is better for twins.** [WZS] (3.6) p. 5 defines
   v(t) = min((1+t)/2, (32−34t)/39, 57/64 − 3t/2). Proof of Lemma 3.2 (p. 5) [audit]: "the only a_R-dependent entry
   of the minimum is 1 − (a_Rθ + 3t)/2". Its θ-part comes from |a|^θ with a = N ≍ x. Computed (E), from [Lich] (7.11) p. 31 and
   Thm 1.7 p. 4: (32−34t)/39 is exactly Lichtman's twin cap at θ = 7/32, and 57/64 − 3t/2 is his Goldbach cap ϑ₁.
   d₀ = 25/128 = (1−θ)/4 = μ₁ is the Goldbach breakpoint, and 57/224 solves v(t) = 2t. [audit] For a = −2 only the
   θ-part goes: [Lich] (6.2) p. 24 with α = 0 keeps the entry as 1 − 3t/2, so v_tw(t) = min((1+t)/2, (32−34t)/39,
   1 − 3t/2) ((7.11) p. 31 omits 1 − 3t/2, which binds only for t > 2/7). Breakpoint μ₀ = 25/107, square endpoint 2/7.
   v_tw ≥ v_Gb on [0, 1/2] holds termwise (1 − 3t/2 > 57/64 − 3t/2; Proved here [audit]), e.g. 0.6026 against
   0.5156 at t = 1/4. Same for w (3.7): the entry 153/256 − 3z/8 = (5−θ)/8 − 3z/8 is the |a| < x^{1+ε} level; for
   twins it becomes (5 − 3z)/8 [audit], which binds against (66−34z)/107 for z > 1/7 (levels 66/107 against 153/256
   at z = 0). With the θ-free twin levels [Li] uses (Lemmas 2.3–2.4 p. 4–5, from Pascadi; secondhand): v = min((1+t)/2,
   1 − 3t/2), μ₀ = 1/4, square endpoint still 2/7, level up to 2497/4000 [audit]. Every
   factorization that is legal for Goldbach is therefore legal for twins. Lower-bound f increases with level and
   upper-bound F decreases, so the certificate transfers with the same numbers (Heuristic: this assumes [WZS]'s proof
   and that nothing else uses a = N. I found nothing else in §3, but did not audit §3.3–3.11).
4. **Consequence: nothing new verbatim.** 1.98819 C₂x/(log x)² = 0.994 Π(x) < 1.104 Π(x) < 1.2759 Π(x) (arithmetic
   [audit]). [GLLSY]'s 2.05988 would give 1.030 Π(x) (Heuristic, same reasoning for its own weight), also below
   [audit]. The re-tuned version (larger caps, new class endpoints) is Open. Its gain cannot be estimated without
   re-running all seven certificate programs.
5. **What the quadratic term itself is worth (Computed, D; first order, other terms held fixed).** The gain in L is
   S_BB/7 = 0.03258 H_N (Table 1, p. 21). The cost in the correction is K·ΔJ = 6.7827 × (0.47338 − 0.47129) = 0.01417.
   Net +0.0184 H_N, i.e. about 0.9% of the constant. For twins the class B = [β, d₀) would move with d₀, so this
   number does not transfer as is.

## Q4. Parity content (short; folklore)
- Where positivity uses the P₂ allowance (Proved here, Computed B). Lemma 5.1 bounds W − E by 7·1_{Ω≤2}, and W > 0 on
  most semiprime classes: EE 7, DE 5, DD 3, CE 4, CD 2, CC 1, BE 3, BD 1, AE 2. Under Hardy–Littlewood the semiprime
  part of the weighted sum is 3.065 H_N, against 2.0 H_N from primes (Computed, Heuristic main terms). To bound primes
  alone, one would need W' ≤ 0 on every Ω = 2 class.
- Parity-model test (Computed D; Heuristic interpretation). Use HL main terms (each k-prime-product box has density
  2 × tuple mass in H-units) and compute the signed A-side sum in three worlds: true L_HL = 5.6784; 1+λ world (N − p
  never prime) L_even = 5.6787; 1−λ world (no Ω-even N − p) L_odd = 5.6782. They agree to MC error (|Δ| = 4e-4;
  the MC se of Δ is about 6e-4; printed by the script, not asserted [audit]): the HL main term of the aggregate signed
  A-side sum is parity-blind (individual S_j not tested [audit]). The printed L = 5.20025515 lies below all three.
  [audit] The method's conclusion is the fixed number L − KJ; what parity needs is that every input stays true in the
  model world. The switched upper bound does: its model truth (1/7)Σ_p E(N−p)/H_N is 4J_even = 0.024 in the 1+λ world
  (J_even = 0.0060; k = 3 is odd and carries J) and 4J_odd = 1.87 in the 1−λ world, both ≤ KJ = 3.21. So if the
  A-side inputs cannot see λ(N−p), the whole chain of inequalities stays valid in a world with no prime N − p, where
  D_{1,2} ≥ 1.988 H_N is met by semiprimes alone; it cannot prove that N − p is prime. (The script's L − 2KJ_even =
  5.118 and L − 2KJ_odd = −1.14 are not the relevant quantities [audit].) The hypothesis that λ(N−p), or λ(p+2), is equidistributed
  in progressions to level about 0.6 is not known. So this is the Selberg/Bombieri parity heuristic, not a theorem
  for shifted primes. For the integer model it is a theorem: [Wu04] p. 2 says the linear-sieve bounds are attained
  by B_ν = {n ≤ x : Ω(n) ≡ ν mod 2} (quoting Halberstam–Richert p. 239, secondhand). Card 2026-11-16 has the
  combinatorial (Lean) version: no non-negative fair weight kills the P₂ target.

## Computation (code/parity/chen_weight_check.py; 37 PASS / 0 FAIL, 9.0 s)
- A. Exact rationals reproduce (8.2): L − KJ = 1.9881993 > 1.98819. (8.3) bounds log(1/b) (excess 1.6e-18).
  (8.4) gives 2.674e-6 > 1/400000. The zero b₀ = 0.7459277059 from the rounded L, J, K lies 8.9e-10 above the printed
  bracket (the script asserts only distance < 1e-8 from its midpoint [audit]); the printed bracket uses unrounded endpoints. Also checked: U* − G₄ < K (4.7), J_rat < 0.473563690
  (6.3), and the excluded-semiprime mass = log(1/b). Table 1 (six decimals, outward rounding) gives L = 5.2002529 ≤
  5.20025515 ≤ +4.6e-6 (consistent).
- C. Normalized linear-sieve functions (sF = 1 on [1,3], sf = 0 on [0,2]). Grid DDE with Richardson extrapolation,
  cross-checked against mpmath closed forms on [3,5]. D(10) = F(10) − f(10) = 1.016e-10, so the printed D(10) ≤
  6.07699e-9 (§4, p. 18) is valid but about 60× loose (an enclosure width). Control: bound 1e-10 fails. The Q_F table
  of §7 (1, 23/36, 3/10, 2/11, 1/15) holds; the true values are 1, 0.691, 0.479, 0.330, 0.223. Control: 7/10 fails.
  The (4.4) reference bound holds, 6.6897234 ≤ 6.6897343. Slip, not an error: [WZS] p. 3 says "F decreases to 1"
  right after defining the normalized functions. The normalized ones tend to e^{−γ}/2 = 0.2807, so the remark must
  mean the unnormalized F, f.
- D. Monte Carlo (seed 20261204) for (6.2) gives J = 0.473377 ± 1.4e-4. The printed J < 0.473563690 is a valid and
  tight (+0.04%) upper bound: **an independent reproduction of a printed constant from the paper's own formula.**
  Control: base coefficient 7 gives J = 0.81, which breaks the bound.
- E. Lichtman caps and breakpoints as in Q3 (exact Fractions). Control: the reverse inequality v_Gb ≥ v_tw fails.
  [audit] The script's v_tw omits the entry 1 − 3t/2 (Q3.3), and this control cannot detect a wrong v_tw. The PASS
  survives the correction (termwise), but a test against [Lich] (6.2) at α = 0 is what would catch such an error.
- Not reproduced: L itself (the 14 components need the paper's cap trees, root.py/components.py), and K.
  Consistency only: K = 6.7827 against Lichtman's Goldbach upper constant 2 × 3.3907 = 6.7814 ([Lich] p. 2, Thm 1.2);
  [GLLSY]'s K = 6.76099 (p. 3) is for a different product family. The twin analogue would start near
  2 × 3.2290 = 6.458 ([Lich] Thm 1.1).

## Probable errors in the preprints
None found in what I checked. Every printed number I could recompute is consistent (A, C, D). Omissions, not
errors: [WZS] does not cite R. Li's 1.9728 (arXiv:2405.05727), the directly preceding Goldbach constant, and does not
cite Zhu, Chan or Su for smaller Li–Liu exponents. [GLLSY]'s explicit threshold rests on an external, unverified
"Lean proof of the Riemann Hypothesis" ([GLLSY] p. 3, ref. [18]). I make no judgement on it beyond "not verified".
§3 of [WZS] (distribution transfer, p. 3–16) was read only for where a = N enters. It was not audited.

## Conclusion and next step
Located. The quadratic refinement is a combinatorial device that transfers to twins unchanged. The only place the
two problems differ in the parts of [WZS] I read [audit] is the |a|^θ level penalty, and it favours twins. Verbatim transfer gives 0.994 Π(x),
below the twin records, so nothing new. The first unresolved implication is the re-tuned twin certificate against
1.2759 Π(x). The cheapest decisive check for it is to download the Zenodo V8 supplement into a sandbox and change v,
w, d₀ and the 57/224 split in root.py, components.py, pair_gain.py, single_gain.py, base.py, four_endpoint.py and
correction.py, using the corrected twin caps of Q3.3 and preferably the θ-free levels that [Li] uses [audit].
Then compare (L − KJ)/2 with 1.2759. Even a success there would be a Chen-type P₂ constant. By Q4 it
says nothing about p+2 prime (parity).

## Audit corrections (2026-12-04, fresh-context audit; see 2026-12-04-chen-quadratic-weight-audit.md)
- Error: [GLLSY] does give a D_{1,2} constant: Prop. 2.2 (p. 8) claims 2.05988 H_N (Claimed), above [WZS] and [Li].
  Verbatim twin transfer of it would give 1.030 Π(x) < 1.104 Π(x), so the no-go still holds.
- Error: the twin cap does not lose the θ-entry. It becomes 1 − 3t/2 ([Lich] (6.2), α = 0; binds for t > 2/7), and in
  w the entry becomes (5 − 3z)/8 (binds for z > 1/7). v_tw ≥ v_Gb and the endpoint 2/7 survive (termwise).
- Gap: R. Li's twin 1.2759 uses Pascadi's θ-free levels (μ₀ = 1/4), so the re-tune should use those, not θ = 7/32.
- Gap: the parity paragraph now checks that the inputs stay valid in the model worlds (4J_world ≤ KJ), not L − 2KJ_world.
- Overstatements: "only Goldbach-specific input" is now limited to the parts read; parity-blindness to the aggregate L.
- Slips fixed: Lean quote page, Lemma 3.2 wording, Li's level sources, twin mentions in [GLLSY], [GLLSY] cap branch,
  b₀ tolerance, arXiv date, Fouvry–Grupp sourcing. Script not changed (suggested fixes are in the audit file).
- Classification unchanged: located (no-go met for verbatim transfer; retuned transfer Open).

## Main-session re-check (Session 79)
- Script fixes from audit items 5-6 applied (marked [audit, S79] in the code): part E now uses Lichtman (6.2) with α = 0,
  v_tw = min((1+t)/2, (32−34t)/39, 1 − 3t/2), with a new negative control (the dropped-entry cap must disagree beyond 2/7);
  part D now asserts |L_even − L_odd| < 3 se with the real se (4.3e-4 vs se 6.1e-4) and the model-world inequalities
  4J_even = 0.024, 4J_odd = 1.869 ≤ KJ = 3.211. Re-run: 39 PASS, 0 FAIL, 7.7 s.
- Breakpoints recomputed independently in exact rationals: (1+t)/2 = (32−34t)/39 at t = 25/107; (1+t)/2 = 57/64 − 3t/2 at
  25/128; v = 2t at 2/7 (both (32−34t)/39 and 1 − 3t/2 give 4/7 there) and at 57/224 for Goldbach; 1.98819/2 = 0.994.
