# Audit of route card K (random multiplicative functions and derandomization at the vertex λ), 2026-12-03

This is a fresh-context adversarial audit of `notes/parity-attempts/2026-12-03-random-multiplicative.md` and
`code/parity/random_mult_check.py` (+ `.out`). The twin prime conjecture stays OPEN. Nothing in the card or in this
audit bears on it, and nothing here breaks parity.

**Verdict.** The classification **located (no-go met; folklore in substance)** stands, and so does the first
unresolved implication. That implication is that non-pretentiousness of λ implies Σ λ(n)λ(n+2) = o(x), i.e. the
corrected two-point Elliott conjecture at λ, i.e. the target. The card says plainly that it is the target.

Every "Proved here" item P1–P8 is correct. Every literature quotation checked is accurate up to slips. The script
reproduces exactly.

There is one real error, in the Heuristic part of Q3. It is repeated in "Relation to card J" and in the Secondary
Open item. The card claimed that an asymptotic for E P_x(t) at a fixed t ∈ (0,1) with error o(x(log x)^{2t−2}) "would
already be parity-sensitive". That precision excludes only the crude all-even fake. A fake that flips parity on a
positive-density set of typical n (large w_n) moves every fixed-t sum by only x(log x)^{2 log t + o(1)}, which is
o(x(log x)^{2t−2}). So the secondary target was too easy as stated. The correction makes the no-go stronger, not
weaker.

**Counts:** 1 error, 1 gap, 2 overstatements, 6 slips, 6 style (16 in total). All are fixed in the card (marked
[audit], with a summary in its new "Audit corrections" block). The script needed no change. Its weak controls are now
noted in the card's Q4.

## Sources checked
Every PDF was downloaded afresh from arxiv.org/pdf into the scratchpad (not in the repo) and extracted with pdftotext.
All SHA-256 hashes match the card except [SX], where the card mistyped the suffix (slip 1).

**[Naj] arXiv:1702.01470v2** (746c2c0d…3a12ed9d, matches). These are accurate:
- The abstract: completely multiplicative, values i.i.d. at primes, "X₂ uniform … on the roots of unity of a given
  order". §6 (p. 18): (X_p) i.i.d. uniform on U_q.
- Lemma 4.3 (p. 12).
- Prop. 5.1 (p. 14): the fourth moment of Σ X_nX_{n+1}, Steinhaus case.
- Prop. 5.4 (p. 17): a CLT conditional on o(N^q) non-trivial solutions of ∏ n_r(n_r+1) = ∏ n_{q+r}(n_{q+r}+1).
- Prop. 6.1 (p. 18): E|Σ ∏ X_{n+j}^{m_j}|² ≤ C(N − N′)N^ε for m not all divisible by q.
- Prop. 6.3 (p. 21): a.s. pattern frequencies q^{−k} + O(N^{−1/2+ε}), via Lemma 4.3 and Prop. 6.1.

The deduction P_x(ε) = O(x^{1/2+ε}) a.s. (k = 3, m = (1,0,1)) is valid. There are two slips:
- The Prop. 6.1 proof runs over pp. 19–21, not 18–19. It reduces to the pair count Σ r², then bounds that through
  k-rough parts ♯_k and a Mertens product, not through Pell (slip 3).
- Lemma 4.3 is a dyadic Chebyshev/chaining maximal inequality, not Borel–Cantelli (slip 4).

**[CS] arXiv:2409.05952v2** (0c5c52fa…1b651bb2, matches). These are accurate:
- Thm 1.2 (p. 3).
- (1.2)–(1.3) (p. 4).
- Lemma 2.1, McLeish (p. 6).
- §1.4 (p. 5): the completely multiplicative model, the second moment Σ_d(#{P(x) = d□})² solved for degree 2 via
  Hooley [Hoo84], and "a subject of ongoing investigation".

The admissibility hypothesis of Thm 1.2 was omitted (slip 6). The fourth-moment sentence was overstated (overstatement
2).

**[KSX] arXiv:2202.08767v2** (8e6e46cb…b30d2571, matches). These are accurate:
- Thm 1.1 (p. 2), Steinhaus.
- Prop. 1.4 (pp. 4–5): E×(P([N])) = 2N² + O(N^{5/3+o(1)}) for d = 2, via Bombieri–Pila.
- McLeish and the P⁺(P(n)) filtration (pp. 4–8).

**[Tao] arXiv:1509.05422v4** (467329ae…db6722e9, matches; same file as card G). These are accurate:
- Thm 1.3 (p. 5).
- Cor. 1.5 with (1.8)/(1.9) (pp. 5–6).
- Remark 1.6 (p. 6): (1.10) is "the k = 2 version of the corrected Elliott conjecture"; Vinogradov–Korobov gives (1.8)
  for λ; and the χ(n)n^{it} example.
- Entropy decrement plus MRT (p. 4).

Slip 2: Thm 1.3's conclusion is "≤ ε log ω" (1.7), and o(log ω) is Cor. 1.5. The hypothesis a₁b₂ − a₂b₁ ≠ 0 was
omitted. I added Tao's own p. 5 sentence that the method does "not appear to have any bearing as yet on twin
prime-type sums".

**[TT] arXiv:2512.01739v2** (ce10e83b…25d7b41e, matches). These are accurate:
- Thm 1.7 (p. 8).
- Thm 3.1(ii) (p. 24).
- Remarks 3.2 (pp. 24–25), including the λ special case with exceptional set E of logarithmic density ≪ (log X)^{−c}.

**[SX] arXiv:2212.06098v2** (544e297e…11c6e75a). Thm 1.1 and (1.2) (p. 2) are accurate. The card's hash suffix
"6c1e75a" should read "1c6e75a" (slip 1).

**[Py] arXiv:2611.14579v1** (577d8673…d3cb07a3, matches). The abstract is accurate, and so is footnote 2 (p. 2), which
treats the completely multiplicative model.

## "Proved here" claims, line by line
- **P1.** Correct: f_ε(m) = f_ε(core m), and n(n+2) = (n+1)² − 1 lies strictly between n² and (n+1)².
- **P2.** Correct: the ε^c are orthonormal characters, and Σ_c r = x.
- **P3.** Correct.
  - (a) u_j > η^j/2 gives r ≤ log(2(x+1))/log η.
  - (b) r ≥ 2 forces 2u₁² − 1 ≤ x + 1, and u₁ determines c. Since u₁ ≥ 2 the count is in fact ≤ √((x+2)/2) − 1
    (style 6).
  - (c) Var = x + Σ r(r−1) ≤ x + #{r ≥ 2}·R_x². The true order of Σ r(r−1) is ≍ √x (the r = 2 classes dominate),
    consistent with 234, 664, 1900.
- **P4, P5.** Correct and trivial.
- **P6 (χ₋₄-type).** Correct line by line. Odd n gives −1. Even n gives f(a)f(a+1). The pair (e−1, e) cancels because
  χ₋₄(e−1) + χ₋₄(e+1) = 0. There are ⌈x/2⌉ odd n ≤ x.
- **P7.** Correct: (n, n+2) = 1 for odd n, core(4a(a+1)) = core(a)core(a+1), and g₁ = λ.
- **P8.** The o(x) proof is correct. It uses p ∥ n ⇒ p ∤ n+2 for odd p, CRT independence with
  δ_p = (1/p)(1 − 1/p), Chebyshev with variance ≤ mean, and μ_y → ∞. The all-even fake w′ is a valid witness that
  o(x) data cannot decide t = 1. Slip 5: the polynomial's coefficients are (−1)^k a_k, not a_k.
- **χ₋₈ (gap 1).** This was asserted from three numerical values. It is now Proved: |P_x| ≤ 4 for all x. The proof
  pairs (e−1, e) as in P6, and the pair sums reduce to 2χ₈(m) on e = 2m, m odd. The bound is attained:
  max_{x≤10⁶}|P_x| = 4.

## Script
I re-ran the script unchanged (`/usr/bin/python3 -I`, numpy 2.5.3): **20 PASS, 0 FAIL** in 40.9 s. The output is
identical to the stored `.out` apart from timings (diff after masking the two timing fields).

Independent recomputation used my own pure-Python code: a list-based spf sieve, cores taken from the combined exponent
vector of n·(n+2), and vertices built directly from f(p):
- Σ_{n≤x} λ(n)λ(n+2) = 12, 258, 68 at x = 10⁴, 10⁵, 10⁶. These match.
- At x = 10⁵: Σ r² = 100664, #{r ≥ 2} = 211, max r = 9 at c = 3. These match.
- E P_x(0.5) at 10⁵ = 63.367. This matches.
- χ₋₃ at 10⁵: −33332. χ₋₄-type: −5000 and −500000 at 10⁴ and 10⁶. These match.
- χ₋₈: P = 0, 0, 0, with max_{x≤10⁶}|P_x| = 4. χ₈: P = 4, 0, 8, with max |P_x| = 23 (new).

Weak points, now noted in the card:
- B2-neg (η²), C2-neg (Var = 2x, z = −36.6) and D2-neg (dropping the ⌈·⌉) fail by structural or very wide margins, so
  they catch only gross errors.
- D3 (|P| < 0.05x) does not discriminate: the random vertices also pass it.
- B3 tests √((x+2)/2) + 1, weaker than P3(b).

The C2 seed-20261203 z = −2.89 is within threshold. The replications (0.17, −0.62, −0.82) do not suggest a bias.

## Findings and fixes

### Errors (1)
1. **Parity-sensitivity threshold in Q3** (Heuristic, last bullet). It is repeated in "Relation to card J" and in
   Classification "Secondary (Open)". The claim was that error o(x(log x)^{2t−2}) at a fixed t would be
   parity-sensitive. That only excludes the all-even fake w′.
   - Counter-fake (Heuristic): flip parity on S = {w_n odd, w_n ≥ median}, which has density ≍ 1. Σ(−1)^w then moves
     by ≍ x, but each fixed-t sum moves by ≤ 2x·t^{median} = x(log x)^{2 log t + o(1)}. Since log t < t − 1, this is
     o(x(log x)^{2t−2}) for all t ∈ (0,1) at once.
   - Computed at 10⁶ (median w = 5): S = {w odd, w ≥ 7} (65230 elements) moves the t = 0.25, 0.5, 0.75 sums by 5, 757
     and 15147, against A = 5474, 54480 and 274603.
   - Fix: the threshold is now about x(log x)^{2 log t − δ} (the typical-n scale) in all three places, and in the
     header and README line. I added that the heuristic main term c(t)x(log x)^{−2−2t} lies below this scale exactly
     for t > t₀ ≈ 0.2785 (log t₀ = −1 − t₀). At such t a genuine asymptotic would already have to resolve parity at
     typical n.

### Gaps (1)
1. **χ₋₈ "P = o(x)"** (Q2, after the table) rested on numerics at three heights, yet was used as a conceptual point.
   - Fix: a proof that |P_x| ≤ 4 (see above), plus the computed maximum 4. χ₈ is recorded as unproved, with maximum 23.

### Overstatements (2)
1. **"Every input of the random-Chowla theorems"** (header, Classification). Only [Naj] was read with proofs. [CS] and
   [KSX] were read as outlines, and [SX] and [Py] as statements only.
   - Fix: "examined", with the reading depth stated.
2. **[CS] §1.4: "The fourth moment needs …".** [CS] writes "for starters, one would like to know …".
   - Fix: quote it, and label it a desideratum.

### Slips (6)
1. The [SX] SHA-256 suffix is …1c6e75a, not …6c1e75a.
2. [Tao] Thm 1.3 is the ε log ω form (1.7), and o(log ω) is Cor. 1.5 (1.9). The condition a₁b₂ − a₂b₁ ≠ 0 was
   missing.
3. [Naj] Prop. 6.1: the proof is on pp. 19–21, and it bounds Σ r² via rough parts and Mertens, not via Pell.
4. [Naj] Lemma 4.3 is a maximal inequality, not Borel–Cantelli. This is fixed in Q1 and in the header list.
5. P8: the coefficients of E P_x(t) are (−1)^k a_k.
6. [CS] Thm 1.2: the admissibility hypothesis was missing.

### Style (6)
1. "Rademacher" in P2 and Q4. In [CS]/[Py] it means the squarefree-supported model, while ours is the completely
   multiplicative ±1 model. The P2 heading was renamed, with a note.
2. The [Naj] model wording "X₂ uniform on U_q" was clarified as (X_p) i.i.d. uniform on U_q (§6).
3. P3(b): −1 added, and the note that B3 tests a weaker bound.
4. The script's crude controls and the non-discriminating D3 are now noted in Q4.
5. "card J" now names its file.
6. Audit status: the header and README line said "not audited". The header now gives the audit counts. An "Audit
   corrections" block was added.

## Overstatement check (twins / parity)
The card says plainly that the twin prime conjecture is OPEN and that nothing breaks parity or bears on
λ(n)λ(n+2). The first unresolved implication is honestly identified with the target itself, the corrected Elliott
conjecture at λ. Its log-averaged form is correctly attributed to Tao, as known and as card G's mechanism.

The one place that made a substitute target look easier than it is was the o(x(log x)^{2t−2}) "parity-sensitive"
threshold. It is corrected. The corrected threshold sits at or below the typical-n scale, which reinforces the
card-J pattern ("data that would extrapolate are as hard as the target"). After the fixes no sentence suggests that
twin primes or parity are closer to being solved. **The classification "located" stands.**
