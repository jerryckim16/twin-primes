# Route card: which structure on the second factor f2 makes Σ λ(n) f2(n+h) = o(x)? (2026-12-01, helper agent)

**Classification: located (no-go: already implied in substance).** The dichotomy lemma (S) is proved below. Its parts
are: (i) the trivial example; (ii) an exact duality, which makes the Type I class C_I(D) equivalent to the
fixed-residue, absolute-value level of distribution of λ; (iii) an exact location of Λ(·+2) relative to C_I. The duality in
(ii) is exact at every D [corrected in audit: it is the resulting o(x) bound, not the duality, that depends on D]. The
bound sup_{C_I(D)}|Corr(λ, ·)| = o(x) holds for D ≤ x^{1/2}(log x)^{-B} relative to Bombieri–Vinogradov for λ. It fails
unconditionally at D ≍ x, for every ±1-valued f1 (also for 1-bounded elements of C_I(D) [corrected in audit; see the
Audit, G1]). Between those levels it is Open.

What is new against the parity paper is small and elementary: the duality identity, the unconditional lower bound
at D ≍ x, the ℓ¹ corollary, and the C_II identity. Everything about Λ(n+2) is already in the paper in substance:
- Selberg's example (§2.1). Lemma 5 below is that example moved to the first slot.
- Prop. prop:ss-split and Remark rem:ss-transfer (§6.3, Prop. 6.2 in the compiled PDF; the same split for
  Λ(n)Λ(n+2)) [corrected in audit: was "§5.4"].
- Prop. prop:B-parity (§5.1, Prop. 5.2) and Remark rem:ford-twin (§5.2, Remark 5.4) [corrected in audit: was "§4"].

The success criterion is met only weakly. The class C_I(D) is not in the paper. Its threshold is sharp at θ = 1 only
conditionally (on EH for λ at a fixed residue); unconditionally there is a gap [1/2, 1).

**First unresolved implication:** T_D(λ) = o(x) for one D = x^{1/2}(log x)^{-B} (defined in Lemma 4). By Lemma 4,
this is equivalent, unconditionally relative to BV, to Σ_{3≤p≤x+2} λ(p−2) log p = o(x). That is the λ-version of the
"Möbius on shifted primes" problem of rem:ford-twin. [corrected in audit: the μ-form with shift +2,
Σ_{p≤x} μ(p+2) = o(π(x)), is **Claimed** in the preprint LWW26, as main.tex records (rem:ford-twin, rem:ss-transfer,
§6.4, history 1.0.1; not verified). The λ-form with shift −2 used here is not that claim; it is Open to our knowledge,
not searched.] Twins are untouched.

## Question and criteria (from the task)
- **Question:** the 2026-11-30 audit observed that no two-point theorem can leave f2 arbitrary. Turn that into a
  precise statement: which structure on f2 suffices, and which fails, for Σ_{n≤x} λ(n) f2(n+h) = o(x)? Then locate
  Λ(n+2).
- **Success:** a correct lemma with full proof, whose class C contains functions not covered by the parity paper,
  with a θ threshold that is sharp in a stated sense.
- **No-go:** the statement reduces to facts already in the paper, or to standard facts.

## Inputs (labels)
- **(BV_λ)** For every A > 0 there is B = B(A) such that Σ_{d≤x^{1/2}(log x)^{-B}} max_a |Σ_{n≤x, n≡a (d)} λ(n)|
  ≪_A x(log x)^{-A}, with the max over **all** residue classes. **Standard input; no source was opened this session.**
  - Non-coprime classes reduce to coprime ones by n = gm, with g = (a, d). Then λ(n) = λ(g)λ(m), and (a/g, d/g) = 1,
    because for each prime p one of v_p(a/g), v_p(d/g) is 0.
  - The main term is 0, because Σ_{n≤y} λ(n)χ₀(n) = o(y).
  - Only the single residue a = −h is used below.
- **(PNT_λ)** L(y) := Σ_{k≤y} λ(k) ≪ y·exp(−c√(log y)). **Standard input** (the PNT with the classical error term);
  not re-read.
- **(Dav)** sup_α |Σ_{n≤x} λ(n)e(nα)| ≪_A x(log x)^{-A}. This is Davenport's bound, for λ. **Standard input**; not
  re-read.
- Tao16 and the OpenAI preprint, for multiplicative f2:
  - Tao16: **Literature, secondary**, as quoted in main.tex §2.3 (I did not open it).
  - OpenAI preprint: **Claimed**, as read in 2026-11-30-openai-two-point-chowla.md.
- **Not searched:** the literature on "level of distribution of λ / μ beyond x^{1/2} at a fixed residue with absolute
  values". The Open labels below are "Open to our knowledge, not searched", except where main.tex
  question oq:level covers the analogue for primes.

## Notation
- x ≥ 16. h is an integer with 0 ≤ h ≤ √x − 1.
- f: [1, x] → ℂ with |f| ≤ 1.
- S_d(f) := Σ_{1≤n≤x, n≡−h (mod d)} f(n).
- **C_I(D)** := { f2(m) = Σ_{d|m, d≤D} a_d : |a_d| ≤ 1 } (the Type I class).
- **C_II(M)** := { f2(m) = Σ_{dk=m, M<d≤2M} α_d β_k : |α_d|, |β_k| ≤ 1 }.
- **C_F** := { f2(m) = Σ_j c_j e(α_j m) : Σ_j |c_j| ≤ 1 } (the Wiener-algebra unit ball; it is the natural
  dual-U² class).
- Corr(f, f2) := Σ_{n≤x} f(n) f2(n+h).

## The statements

**Lemma 1 (trivial no-go). Proved here; folklore.**
- (a) For every f with Σ_{n≤x}|f(n)|² ≥ cx, the function f2(m) := conj f(m−h) (and 0 off [h+1, x+h]) is 1-bounded
  and Corr = Σ|f|² ≥ cx. For f = λ we get f2(m) = λ(m−h), with Corr = ⌊x⌋.
- (b) This f2 can be taken inside C_I(x+h) on the top half.
  - Put a_d := λ(d−h) for d ∈ ((x+h)/2, x+h], and a_d := 0 otherwise.
  - A divisor d > (x+h)/2 of m ≤ x+h must equal m, so f2(m) = λ(m−h) for m > (x+h)/2 and f2(m) = 0 below.
  - Hence Corr = #{n ≤ x : n+h > (x+h)/2} ≥ x/2 − 1.
- *Proof.* Immediate.

**Lemma 2 (Type I class: exact duality and the unconditional ceiling). Proved here; (a) and (b) elementary and
standard in substance; (c) possibly folklore.**
- (a) For every D ≥ 1 and every f, sup_{f2∈C_I(D)} |Corr(f, f2)| = Σ_{d≤D} |S_d(f)|.
  - *Proof.* Corr = Σ_n f(n) Σ_{d|n+h, d≤D} a_d = Σ_{d≤D} a_d S_d(f).
  - Take a_d = conj(S_d)/|S_d| (and a_d = 0 when S_d = 0). This attains the sup. ∎
- (b) **Relative to (BV_λ).** For f = λ and D ≤ x^{1/2}(log x)^{-B(A)}, the sup is ≪_A x(log x)^{-A}. In particular,
  for coefficients |a_d| ≤ (log x)^{C}, the correlation is still o(x).
  - *Proof.* By (a), the sup is Σ_{d≤D} |S_d(λ)|. Each term is at most the max in (BV_λ). ∎
- (c) **Unconditional ceiling for every ±1-valued f.** If K is an integer [corrected in audit: Step 4 uses that the
  smallest odd j ≥ K is ≤ K+1] with 1 ≤ K ≤ √x and D ≥ (x+h)/K, then
  Σ_{d≤D}|S_d(f)| ≥ x/(2K+2) − 4√x.
  - *Proof, step 1.* Fix d > h. The n ∈ [1, x] with n ≡ −h (mod d) are exactly n = jd − h with 1 ≤ j ≤ J_d,
    where J_d := ⌊(x+h)/d⌋.
  - *Step 2.* If J_d is odd, then S_d is an odd number of ±1 terms, so |S_d| ≥ 1.
  - *Step 3.* Let J* := ⌊√x⌋. For K ≤ j ≤ J*, the integers d with J_d = j fill ((x+h)/(j+1), (x+h)/j]. There are at
    least (x+h)/(j(j+1)) − 1 of them. All of them are ≤ D and > (x+h)/(√x+1) ≥ √x − 1 ≥ h.
  - *Step 4.* Pair each odd j with j+1; the terms 1/(j(j+1)) decrease. This gives
    Σ_{j odd, j≥K} 1/(j(j+1)) ≥ ½ Σ_{j≥K+1} 1/(j(j+1)) = 1/(2K+2). The tail beyond J* is ≤ 1/J*.
  - *Step 5.* So the sum is ≥ (x+h)(1/(2K+2) − 1/J*) − (J*+1)/2. For x ≥ 16 and h ≤ √x−1 this is ≥ x/(2K+2) − 4√x. ∎
- **Reading of the threshold.**
  - For the class C_I(x^θ) with f1 = λ, sup = o(x) is proved for θ < 1/2 (relative to BV).
  - It is impossible for D ≥ x/K with K fixed, by (c). This holds for every ±1 function, so it is not about λ.
  - It is equivalent, by (a), to the absolute-value fixed-residue level of distribution of λ at level D.
  - It is therefore **sharp at θ = 1 conditionally** on that level for every θ < 1 (an EH-type hypothesis for λ, which
    we call EH_λ). The window [1/2, 1) is **Open**. It is the λ-analogue of main.tex question oq:level, which records,
    as far as that search went, no absolute-value fixed-residue result for primes beyond x^{1/2}.
  - **Heuristic** (random-matrix model): sup ≍ √(xD) for θ < 1. This was **Computed** below to be of that order for
    λ, and indistinguishable from random signs.

**Lemma 3 (other one-function-input classes). Proved here, relative to the inputs named.**
- (a) C_F: sup_{f2∈C_F} |Corr(λ, f2)| = sup_α |Σ_{n≤x} λ(n)e(nα)|, by the same duality. By (Dav) this is
  ≪_A x(log x)^{-A}. This holds at every scale, with no level parameter.
- (b) Multiplicative or nonpretentious f2. This class needs both factors to be multiplicative (dilation identity, see
  the 2026-11-30 card) and is not a one-function-input class. Statements: Tao16 (Literature, secondary,
  log-averaged), OpenAI Thm 1.2 (Claimed, ordinary). It is already discussed in main.tex §2.3 and §7.1 [corrected in
audit: was "§8.1"; §8 is the numerical section] and in the
  2026-11-30 card. Nothing new here.

**Lemma 4 (where Λ(·+2) sits: exact split). Proved here; elementary, possibly folklore; the direct λ-analogue of
prop:ss-split.** Take h = 2, and let 3 ≤ D ≤ x+2. Since Λ(m) = −Σ_{d|m} μ(d) log d, for every f
Σ_{n≤x} f(n)Λ(n+2) = −Σ_{d≤D} μ(d) log d · S_d(f) − T_D(f), where
T_D(f) := Σ_{D<d≤x+2} μ(d) log d · S_d(f) = Σ_{e<(x+2)/D} Σ_{D<d≤(x+2)/e} μ(d) log d · f(de−2).
- (a) Λ(·+2) restricted to [3, x+2] lies in log(x+2)·C_I(x+2), with coefficients a_d = −μ(d) log d/log(x+2). The
  first term is the part of Λ(·+2) in log D·C_I(D). By Lemma 2(a) it is bounded by log D·Σ_{d≤D}|S_d(f)|.
- (b) **Relative to (BV_λ).** With D = x^{1/2}(log x)^{-B(A+1)}, Σ_{n≤x} λ(n)Λ(n+2) = −T_D(λ) + O_A(x(log x)^{-A}).
  Also Σ_{n≤x} λ(n)Λ(n+2) = Σ_{3≤p≤x+2} λ(p−2) log p + O(√x log x). So
  T_D(λ) = o(x) ⟺ Σ_{3≤p≤x+2} λ(p−2) log p = o(x). **Open** (the λ form of rem:ford-twin's problem; the μ form with
  shift +2 is Claimed in LWW26, not verified [corrected in audit]).
- (c) **Conditional on the hypothesis EH_λ(θ)** (Σ_{d≤x^θ}|S_d(λ)| ≪ x(log x)^{-A-1}): the same holds with
  D = x^θ. Then only e < x^{1−θ} remains in T_D. For each e, the inner sum
  Σ_{D<d≤(x+2)/e} μ(d) log d · λ(ed−2) is a log-weighted two-point correlation of μ and λ along the
  non-proportional affine forms (d, ed−2).
  - What is needed is Σ_{e<x^{1−θ}} (these) = o(x).
  - The trivial size is ≍ (1−θ) x log²x. So this asks for an average saving beyond (log x)^{-2} over
    e < (x+2)/x^θ. [corrected in audit: was "uniformly in e < x^{1−θ}"; uniformity in e is sufficient, not
    necessary.]
  - The only ordinary-average results in view are for fixed coefficients. OpenAI Thm 1.1 gives (log X)^{-c}, c small,
    for λλ only; Thm 1.2 and Cor. 1.3 are qualitative. Both are Claimed.
  - **Heuristic:** this is two-point Chowla with uniformity and a strong saving, a parity-type problem.
- (d) **The exact parity contrast, per e. Proved here.** Replace λ(ed−2) by λ(ed), which is (up to the sign: f*(ed−2)
  = −λ(ed) [corrected in audit]) what the fake of Lemma 5 sees. The inner sum becomes λ(e)·Σ_d μ²(d) log d, with no
  cancellation at all, because μλ = μ².
  - So the high part of Λ(·+2) separates λ from the fake exactly through the shift −2 inside λ.
  - That is, it separates them through Chowla-type cancellation Σ μ(d)λ(ed−2), not through any Type I datum.

**Lemma 5 (Selberg's example in the first slot). Proved here relative to (PNT_λ). This is Selberg's example of
main.tex §2.1 (FI98, R at D = x^{1−ε}) rewritten; possibly folklore.** Let f*(n) := −λ(n+2) (h = 2).
- (a) For 0 < ε < 1 and D ≤ x^{1−ε}: Σ_{d≤D}|S_d(f*)| ≪_ε x log x·exp(−c√(ε log x)). This is ≪_{ε,A} x(log x)^{-A}
  for every A.
  - *Proof.* S_d(f*) = −Σ_{3≤m≤x+2, d|m} λ(m) = −λ(d)L((x+2)/d) + O(1), by complete multiplicativity. Here
    (x+2)/d ≥ x^ε. Apply (PNT_λ) and sum 1/d. The O(1) terms total O(D). ∎
- (b) Σ_{n≤x} f*(n)Λ(n+2) = −Σ_{3≤m≤x+2} λ(m)Λ(m) = x + o(x), by the PNT. Primes give +log p; prime powers give
  O(√x log x).
- (c) **Consequence (Proved here).** Let any argument bound Σ f(n)Λ(n+2) for 1-bounded f using only the fixed-residue
  Type I data {S_d(f) : d ≤ x^{1−ε}}, with any power-of-log saving. Then it cannot give o(x), since f* satisfies
  those data and has correlation ~x. Equivalently, for every A and ε, the ℓ¹[1, x]-distance from Λ(·+2) to
  (log x)^A·C_I(x^{1−ε}) is ≥ (1−o(1))x, which is all of ‖Λ(·+2)‖₁.
  - *Proof.* Take g ∈ (log x)^A C_I(x^{1−ε}). By Lemma 2(a) and (a), |Σ f* g| = o(x). By (b) and |f*| = 1,
    x(1 − o(1)) ≤ |Σ f*(Λ(·+2) − g)| + o(x) ≤ ‖Λ(·+2) − g‖₁ + o(x). ∎
  - For f*, T_D(f*) = −x(1+o(1)) for every D ≤ x^{1−ε}. The whole correlation sits in the part of Lemma 4 above level D.

**Lemma 6 (the Type II class contains weighted two-point Chowla). Proved here; elementary.**
- (a) Take α_d = λ(d)1_{M<d≤2M} and β_k = λ(k). For the resulting f2 ∈ C_II(M),
  Corr(λ, f2) = Σ_{n≤x} λ(n)λ(n+h)τ_M(n+h), where τ_M(m) := #{d | m : M < d ≤ 2M}. The proof is complete
  multiplicativity of λ.
  - So a bound sup_{C_II(M)}|Corr(λ, ·)| = o(x) would imply divisor-weighted ordinary two-point Chowla.
  - Conversely, C_II(M) with M fixed contains 1_{d₀|m}·β_{m/d₀}, which is arbitrary on multiples of d₀. This gives
    Corr ≥ x/d₀ − O(1) by Lemma 1, so the class must have M → ∞ and x/M → ∞.
- (b) For M, x/M → ∞, whether sup_{C_II(M)}|Corr(λ, ·)| = o(x) is **Open** (not searched). **Heuristic:** the
  random-matrix model gives ≪ √(xM)+√(x²/M) = o(x).
- So the "λ vs Type II" form of parity is: the C_II classes contain the Chowla problem for λ itself, while the C_I
  classes are dual to level-of-distribution data, which (Lemma 5) never see the shift.

## The dichotomy (S), assembled
- (i) Arbitrary 1-bounded f2: fails (Lemma 1). It already fails inside C_I(D) once D ≥ x/K (Lemma 2(c)), for every
  ±1-valued f1. [corrected in audit: elements of C_I(D) are only divisor-bounded, |f2(m)| ≤ τ(m), so Lemma 2(c) alone
  is a statement about that larger class. The failure persists for 1-bounded f2 ∈ C_I(D): for an odd integer K' ≥ K
  put a_d = sgn S_d(f1) on ((x+h)/(K'+1), (x+h)/K'] and 0 elsewhere. Then |f2| ≤ 1, because a divisor d of m ≤ x+h in
  that interval has m/d in [mK'/(x+h), m(K'+1)/(x+h)), which contains at most one integer. Every such d has J_d = K'
  odd, so Corr ≥ (x+h)/(K'(K'+1)) − 1 ≫_K x. See Audit G1.]
- (ii) Classes handled by a one-function input on λ:
  - C_I(x^θ), θ < 1/2, relative to BV (Lemma 2(b));
  - C_F at all scales, relative to Davenport (Lemma 3(a)).
  - Each has an exact dual description (Lemma 2(a), Lemma 3(a)). The C_I threshold is sharp at θ = 1 only
    conditionally on EH_λ; [1/2, 1) is Open.
- (iii) Λ(·+2) is an element of log x·C_I(x+2) (Lemma 4).
  - Its part at levels d ≤ x^{1/2−o(1)} is handled (Lemma 4(b), relative to BV_λ).
  - Its part at levels d > x^{1−ε} (cofactor e < x^ε) is outside every C_I class that can be handled: Lemma 2(c)
    shows absolute values are useless there.
  - That part requires the cancellation Σ_d μ(d)λ(ed−2), a two-point Chowla correlation uniform in e (Lemma 4(c)).
  - The fake f* = −λ(·+2) satisfies, relative to (PNT_λ) only, the fixed-residue absolute-value Type I bounds
    Σ_{d≤x^{1−ε}}|S_d(f*)| ≪ x(log x)^{-A} at every level x^{1−ε}, i.e. the bounds that EH_λ predicts for λ (for λ
    itself they are known only up to x^{1/2−o(1)}, via BV_λ). It carries correlation ~x entirely in that part
    (Lemmas 4(d), 5). [corrected in audit: was "has all the Type I data of λ unconditionally at every level < 1";
    the S_d(f*) are not those of λ, and the fake controls only the single residue −2.]
  - This is the parity obstruction in the "λ vs Type II" form. In substance it is already in main.tex: Selberg's
    example (§2.1), prop:ss-split / rem:ss-transfer (§6.3 [corrected in audit: was "§5.4"]: the same split for ΛΛ,
    "a reformulation, not progress"), and prop:B-parity / rem:ford-twin (§5).

## Computed (script)
`code/parity/f2_structure_check.py` (/usr/bin/python3 -I, standard library only, ~2 s, x = 4·10⁵, h = 2). Output
in `.out`. 34 PASS, 0 FAIL [corrected in audit: was 32; two checks added and one display bug fixed, see Audit S1].
- **Exact identities:**
  - Lemma 2(a): duality on a random instance (x = 2·10⁴, D = 500), with the sup attained by a_d = sgn S_d.
  - Lemma 1(b) (since the audit, f2 is built from the coefficients a_d; before, only the count was checked).
  - Lemma 4 split at D ∈ {x^{1/4}, x^{1/2}, x^{3/4}, x/10}, for three functions f (this checks the Möbius identity
    for Λ; the (e, d) form of T_D is checked separately for λ at D = x^{1/2}, added in audit).
  - Lemma 5(b).
  - Lemma 6.
  - The B_e = λ(e)·trivial identity of Lemma 4(d).
- **Lemma 2(c) lower bound** at K = 100, 10, 4, 2, 1, for all three ±1 functions. [audit: at K = 100 the bound is
  negative (−550) at this x, so those three checks are vacuous.]
- **Controls:**
  - f = random signs (seeded) and f = f* = −λ(n+2).
  - Σ_{d≤D}|S_d| at D = x^{1/2}: λ 24621, random 23721, f* 20877, against √(xD) = 15900. At small x the three are
    indistinguishable. The fake's asymptotic advantage (exp(−c√log) savings, Lemma 5(a)) is invisible at this x.
    This is recorded honestly, not as evidence. [corrected in audit: "indistinguishable" holds only roughly, for
    D ≤ x^{0.6}; the fake's sum is smaller at every D in the table, by a factor ≈ 1.85 at D = x^{0.9}. This is
    consistent with Lemma 5(a) but is not evidence for it at this x.]
  - Σ f Λ(n+2): λ: 430; random: 2620; f*: 398839 (ratio 0.997 to x).
  - Per e (D = x^{1/2}), A_e/trivial for λ(ed−2) lies in [−0.003, +0.010] for e ∈ {1, 2, 3, 5, 10, 30}
    [corrected in audit: was "for e ≤ 30"; only these six e are computed]. With λ(ed) it is exactly ±1.

## Distance to twins
None: the lemmas re-express Σ λ(n)Λ(n+2), not Λ(n)Λ(n+2). The one unresolved implication, T_D(λ) = o(x),
equivalently Σ_p λ(p−2) log p = o(x), is itself a parity-type open problem, and it does not imply anything about twins.

## Not checked / not read
- (BV_λ), (PNT_λ) and (Dav) are used as standard inputs; no source was opened this session.
- Tao16 is cited only as quoted in main.tex.
- The OpenAI statements come from the 2026-11-30 card, not re-read.
- No literature search on fixed-residue absolute-value levels for λ/μ beyond x^{1/2}, or on Type II sums
  Σ α_d β_k λ(dk−h). These are the "Open (not searched)" items.
- No fresh-context audit. [corrected in audit: audited below, Session 69.]

## Audit (fresh-context, Session 69)
Auditor: a fresh-context agent, 2026-12-01. I re-derived every proof line by line and re-ran the script with
`/usr/bin/python3 -I` (it reproduced the old `.out` up to timings). I checked each claim about main.tex against
`papers/parity-barrier/main.tex` and against the section and theorem numbers of the compiled `main.pdf`.

**Verified, no finding:**
- Lemma 1(a), (b).
  - In (b), d > (x+h)/2 > h for x ≥ 16 and h ≤ √x−1, so λ(d−h) is defined.
  - The count ⌊x⌋ − ⌊(x−h)/2⌋ ≥ x/2 − 1 holds.
- **Lemma 2(a): exact.** Corr = Σ_{d≤D} a_d S_d, and the sup over |a_d| ≤ 1 equals Σ|S_d|. Complex f is fine.
- **Lemma 2(b).**
  - The reduction of non-coprime classes in (BV_λ) is correct: (a/g, d/g) = 1.
  - Large g can be handled trivially. This is standard and not re-derived in detail.
- **Lemma 2(c), steps 1–5 (for integer K).**
  - Step 3: d > (x+h)/(J*+1) ≥ x/(√x+1) > √x − 1 ≥ h, so d > h strictly. Also d ≤ (x+h)/j ≤ (x+h)/K ≤ D.
  - The count of integers in a half-open interval of length ℓ is ≥ ℓ − 1.
  - Step 4: the pairing gives Σ_{j odd ≥ j0} 1/(j(j+1)) ≥ 1/(2 j0), with j0 ≤ K+1. The tail is ≤ 1/(J*+1).
  - Step 5: for x ≥ 16, (x+√x)/J* + (J*+1)/2 ≤ (5/3 + 5/8)√x < 4√x.
- **Lemma 3(a).** The single-frequency choice attains the sup. Elements of C_F are 1-bounded.
- **Lemma 4: split identity exact.**
  - Λ = −μ log ⋆ 1, and the d = 1 term vanishes.
  - For d > D ≥ 3, n = de − 2 ≥ 1 for every e ≥ 1, and e ≤ (x+2)/d < (x+2)/D. So the (e, d) form is right; the script
    now checks it numerically too.
  - (b): the Type I part is ≤ log x · Σ|S_d(λ)|. Prime powers contribute O(√x log x).
  - (c): the trivial size is Σ_e (6/π²)(x/e)·log(x/e) ≍_θ (1−θ) x log²x.
  - (d): μλ = μ².
- **Lemma 5: the central claim is TRUE, with input (PNT_λ) with the classical error term.**
  - For d ≥ 3, S_d(f*) = −λ(d)·L((x+2)/d) exactly.
  - For d = 1 also exactly, since L(2) = 0. For d = 2 the error is ±1. So "O(D)" is generous: the error is O(1).
  - For d ≤ x^{1−ε}, (x+2)/d ≥ x^ε, which gives ≪ x log x · exp(−c√(ε log x)).
  - The input is genuinely needed. With only L(y) = o(y) one gets o(x log x), which is not enough for o(x).
  - The datum is for the single residue n ≡ −2 (mod d) only. At other residues, S_d(f*) is λ's own level of
    distribution at residue a+2, which is not known beyond x^{1/2}.
  - (b) holds: −Σ_{3≤m≤x+2} λ(m)Λ(m) = θ(x+2) − log 2 + O(√x log x) = x + o(x).
  - (c): the ℓ¹ argument is correct, with |f*| = 1 on [1, x] and o(1) depending on (A, ε).
  - **Independent cross-check of the closing claim.** T_D(f*) = −Σ_e λ(e)Σ_{D<d≤(x+2)/e} μ²(d) log d
    ≈ −(6/π²)x·Σ_e λ(e)log(x/e)/e → −(6/π²)x·(π²/6) = −x. This uses Σλ(e)/e = 0 and Σλ(e)log e/e = −ζ(2), from
    ζ(2s)/ζ(s). It agrees with T_D(f*) = −x(1+o(1)).
  - Selberg's example in main.tex §2.1 is ½(1±λ(n)) with (R) at D = x^{1−ε} (quoted from FI98). This is the same
    estimate at residue 0, so "Lemma 5 is that example moved to the first slot" is accurate.
- **Lemma 6(a).**
  - The identity is correct.
  - The M-fixed counterexample is 1-bounded, with Corr ≥ x/d₀ − 1.
  - The x/M → ∞ requirement follows symmetrically, from β = 1_{k=k₀}.
- **Lemma 6(b) heuristic.** (√M + √(x/M))·√x is the operator-norm bound for a random M × (x/M) sign matrix.
- **main.tex claims verified:**
  - §2.1 Selberg's example (FI98, (R) at x^{1−ε}).
  - prop:ss-split (T_D for ΛΛ; BV level; EH at the fixed residue 2).
  - rem:ss-transfer: the quote "a reformulation, not progress" and the "first unresolved implication" wording are
    both present.
  - prop:B-parity: (B) at C = 1 separates Λ(n+2) from Λ(n+2)(1+λ(n))/2.
  - rem:ford-twin: the μ(p−2) no-bias condition, the folklore conjecture, and the prime powers O(√x log x).
  - oq:level: no absolute-value fixed-residue result for all moduli beyond x^{1/2}.
  - Tao16 in §2.3.
- **Twin-prime claims.** No statement claims or suggests progress on the twin prime conjecture. "Distance to twins:
  None" and "Twins are untouched" are accurate. Every Λ(n+2) statement concerns Σ f(n)Λ(n+2) with f = λ or a fake,
  never ΛΛ.

**Findings.**
- **G1 (GAP; corrected in dichotomy (i) and in the header).**
  - C_I(D) is not a class of 1-bounded functions: |f2(m)| can reach τ(m). The question asks about 1-bounded f2.
  - So "it already fails inside C_I(D) once D ≥ x/K" was proved only for divisor-bounded elements.
  - Repair, proved in the corrected text: restrict a_d to one band ((x+h)/(K'+1), (x+h)/K'] with K' odd. Then
    f2 is 1-bounded and Corr ≥ (x+h)/(K'(K'+1)) − 1. The failure at D ≍ x survives, with a constant ≍ 1/K² in place
    of 1/(2K).
- **G2 (GAP; corrected in the header and in Lemma 4(b)).**
  - The card labels Σ_p λ(p−2) log p = o(x) Open as "the λ form of rem:ford-twin's problem". It does not mention what
    main.tex records there: the μ-form with shift +2 is **Claimed** in the preprint LWW26 (rem:ford-twin,
    rem:ss-transfer, §6.4, history 1.0.1).
  - The λ, shift −2 form is not covered by that claim as stated, so Open (not searched) stands. The omission
    misreported the state of the neighbouring problem.
- **O1 (OVERSTATEMENT; corrected in dichotomy (iii)).**
  - "f* has all the Type I data of λ unconditionally at every level < 1" was too strong.
  - What holds is that f* satisfies, relative to (PNT_λ), the fixed-residue absolute-value bounds that EH_λ predicts
    for λ. For λ itself these are known only up to x^{1/2−o(1)}. The numbers S_d(f*) are not S_d(λ), and only one
    residue class is controlled.
- **O2 (OVERSTATEMENT; corrected in Lemma 4(c)).** "Average saving … uniformly in e" stated a sufficient condition as
  if it were the requirement. Only the e-sum must be o(x).
- **S1 (SLIP, script; fixed).**
  - The Lemma 2(c) table's LB column used K = ⌊(x+h)/D⌋ on the x^θ rows. That violates the hypothesis
    D ≥ (x+h)/K, e.g. D = 8345 with K = 47 gives (x+h)/47 ≈ 8511. The LB shown was the bound for a smaller K, hence
    too large. It was display only and not used in any check.
  - It now uses the smallest K with ⌊(x+h)/K⌋ ≤ D.
  - The PASS/FAIL checks at K = 100, …, 1 were correct: d is an integer, so Σ_{d≤⌊(x+h)/K⌋} = Σ_{d≤(x+h)/K}.
- **S2 (SLIP, script; fixed).**
  - The "Lemma 1(b)" check used the closed form of f2, so it only tested λ² = 1. It now builds f2 from the
    coefficients a_d and checks the divisor claim. One PASS was added.
  - The script also had no check of the (e, d) form of T_D. One was added, for λ at D = x^{1/2}.
  - The `.out` was regenerated: 34 PASS, 0 FAIL, ~2 s. All old numbers are unchanged except the LB column on the
    x^θ rows.
- **S3 (SLIP; corrected).**
  - main.tex locations were wrong: prop:ss-split / rem:ss-transfer are in §6.3 (Prop. 6.2), not "§5.4". prop:B-parity /
    rem:ford-twin are in §5 (Prop. 5.2, Rem. 5.4), not "§4". Tao16's second discussion is in §7.1, not "§8.1".
  - The labels themselves and their content were reported correctly.
- **S4 (SLIP; corrected).** Lemma 2(c) needs K to be an integer. For non-integer K ∈ (1, 2), the smallest odd j ≥ K
  is 3 > K+1, and Step 4 fails as written.
- **S5 (SLIP; corrected).**
  - Σ_{p≤x+2} λ(p−2) includes the undefined λ(0); it should be p ≥ 3.
  - Lemma 4(d): the fake sees −λ(ed), not λ(ed).
  - Per-e data: only six e ≤ 30 are computed, not all of them.
  - The K = 100 checks of Lemma 2(c) are vacuous at x = 4·10⁵.
  - "The three are indistinguishable" is only rough. The fake's sum is visibly smaller at large D.
- **ST1 (STYLE; not changed).** "Random-matrix model" in Lemma 2 means independent random signs per n. Under it
  E Σ|S_d| ≈ 2√(2/π)·√(xD) ≈ 1.6√(xD), which matches the computed ratio of ≈ 1.55 at D = x^{1/2}. In Lemma 6(b) the
  phrase is apt. Also, in Lemma 4(c), only e < (x+2)/x^θ (not e < x^{1−θ}) remains, which is immaterial.

**Counts:** ERROR 0, GAP 2, OVERSTATEMENT 2, SLIP 5 (two of them in the script, fixed), STYLE 1.

**Verdict: correct after the corrections above.**
- No proof has an error.
- Lemma 5's fixed-residue Type I claim at level x^{1−ε} is true, with input (PNT_λ) (classical error term), at the
  single residue −2.
- The two gaps are repaired in place. The repair of G1 is proved in the corrected text.

**Classification survives: located (no-go: already implied in substance).**
- What is new against main.tex is elementary: the duality, the ceiling at D ≍ x, the 1-bounded band version from this
  audit, the ℓ¹ corollary, and the C_II identity.
- Everything about Λ(·+2) is the λ-analogue of Selberg's example (§2.1), prop:ss-split / rem:ss-transfer (§6.3), and
  prop:B-parity / rem:ford-twin (§5).
- Nothing here bears on Λ(n)Λ(n+2). The twin prime conjecture remains open.
