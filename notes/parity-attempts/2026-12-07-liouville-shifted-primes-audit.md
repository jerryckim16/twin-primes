# Audit: route card T, signs of λ at shifted primes (2026-12-07, fresh-context adversarial referee)

Audited: notes/parity-attempts/2026-12-07-liouville-shifted-primes.md and code/parity/liouville_shifted_primes_check.py
(+ .out). Sources re-downloaded from arXiv and read with pdftotext. All five SHA-256 hashes match the card's prefixes and
suffixes: Pintz 1004.1065v1 (…d693), RT 2610.03417v1 (…5107), LWW 2610.20242v2 (…d000), Lichtman 2009.08969v2
(…4456), MRT 1509.01545v2 (…398d). Pages read: Pintz pp. 1–10; RT pp. 1–3; LWW pp. 1–4 and 71–72; Lichtman p. 1;
MRT pp. 1–3 and 9. The original script was re-run as instructed and reproduced the .out exactly, apart from timings
(26 PASS, 8.7 s).

Totals: 2 errors, 4 gaps, 5 overstatements, 7 slips, 4 style points. All are fixed in the card and marked [audit].
**The classification stands:** "Located; conditional on a claimed preprint". More precisely, it is conditional on LWW
Theorem 1 alone. The first unresolved implication stands as stated, now with the note on why Pintz's λ-input does not
meet it.

Quotations verified as faithful: Pintz p. 1 (the open problem is "infinitely many primes p such that p + 2 has an odd
number of prime factors", i.e. λ(p+2) = −1) and p. 3 (the EH sentence). Pintz Theorems 1, 1′ (with its Remark), 1″,
2 and 3 are on p. 2. RT p. 1 ("major open problem about the Liouville function") and Prop. 1.2. LWW Theorems 1–2
and Remarks 1, 4, plus the Sarnak quotes on p. 3. Prop. 6.1 and (6.8) are on pp. 71–72. Lichtman Thm 1.1. MRT
Thms 1.4, 1.6, 1.9 and the p. 2 quote. LWW Thm 2 is exactly #{p ≤ x : μ(p+2) = κ} = (½∏_{p>2}(1 − 1/(p(p−1))) +
o(1))π(x), and on p. 4 it says each sign takes half of the squarefree shifted primes. The constant is right: p ≡ −2
(mod q²) has relative density 1/φ(q²) = 1/(q(q−1)) among primes for odd q, and 4 ∤ p+2 for odd p. The value A₂/2 is
Artin's constant 0.3739558136…. The deduction liminf δ_± ≥ A₂/2 is correct.

## Errors
1. **T5, Poisson-type bounds, threshold C.** The card says no bound #{Ω(p+2) = k} ≪ C·P_k·π(x) "with a constant
   C > 1" decides parity. This is false. Suppose the bound holds for all k, with (P_k) a probability distribution
   whose odd part has mass → ½ (Poisson: e^{−μ} sinh μ → ½). Then δ_− ≤ C/2 + o(1) and δ_+ ≤ C/2 + o(1). So any
   C < 2 gives liminf δ_± ≥ 1 − C/2 > 0, which is parity-breaking. The mass-shift argument also does not preserve a
   pointwise bound with fixed C, because P_{k−1}/P_k = k/μ is unbounded in the upper tail. The correct blind spot is
   C ≥ 2. The T3 model meets the bound with C = 2 + o(1) heuristically, which matches T3's factor 2.
   *Fix (applied):* the CLT part is kept. The bound statement is replaced by the C < 2 ⟹ positive density
   computation and the C = 2 threshold.
2. **T5, local law.** The card says a local law "uniformly in the bulk would give δ_± → ½, but its case k = 1 is the
   twin prime asymptotic". k = 1 is not in the bulk |k − log log x| ≤ K√(log log x), so the obstruction is a non
   sequitur. A bulk local law already gives δ_± → ½, because the tails carry o(1) of the mass, and it is blocked by
   T3 just as density ½ is. Only a Sathe–Selberg-type law uniform down to k = 1 contains the twin asymptotic.
   *Fix (applied):* the bullet is rewritten in that form.

## Gaps
1. **Consistency with Pintz Theorem 1 was not argued.** T3 and the Classification say that "sieve (Type I)
   information cannot give positive density of either sign". But Pintz's GPY sieve does give infinitude of
   λ(p+d) = −1 for some d ≤ 16. Reading pp. 6–10 settles it. Pintz uses the prime marginal (Lemma 2, BV), the λ
   marginal over the integers (Lemmas 3–4: BV for λ in progressions via Vaughan's method, which is an input that
   sees λ, but not along primes), and a pigeonhole s(n) ≥ 2 that needs 0 ≤ χ_P ≤ 1. No joint prime–λ correlation at
   a fixed shift is used, and the shift d = r − h_i (or p′ − p) is not prescribed. The single-shift model a_σ is
   therefore untouched; its weight 2 > 1 is exactly what the pigeonhole cannot handle. The card represents the result
   correctly ("infinitely often", "shift not fixed"). It lacked the "fixed shift" qualifier in the Classification and
   the explanation. *Fix (applied):* "fixed shift 2" is added to the Classification. A consistency paragraph is added
   in T3, a proof summary under Pintz Theorem 3, and a note under the first unresolved implication.
2. **T2's conditionality was stated too broadly.** Prop. 6.1 (hence (6.8)) is an unconditional Siegel–Walfisz
   computation (read on p. 71; classical, Mirsky 1949). So the deduction depends only on LWW Theorem 1. The card's
   "The same follows from LWW Theorem 1 plus (6.8) alone" is literally LWW's own proof of Thm 2.
   *Fix (applied):* the card says "the conditional input is LWW Theorem 1 alone". It also notes that the result would
   settle the h₁ = 2 case of Sarnak's bound.
3. **Script: Ω was checked globally only in the first sieve block.** B1 (linear sieve) covers n ≤ 10⁶+16, which lies
   inside the first 2²³-block. Blocks 2–12 were checked only through primes (B2), squarefree counts (B5) and 467
   trial-division points. The parity of Ω at composites, which is the quantity measured, had no global check there.
   *Fix (applied):* B7 checks Σ_{n≤X} Ω(n) = Σ_{p^k≤X} ⌊X/p^k⌋ with X = 10⁸+16, using primes from the independent
   Eratosthenes sieve; both sides give 392351330. B8 checks Σ_{n≤x} λ(n)⌊x/n⌋ = ⌊√x⌋ (λ∗1 = 1_squares) at
   x = 10⁶, 10⁷, 10⁸. New negative controls: NC5 (ω in place of Ω) fails B7 and B8; NC6 (no large cofactor) fails B7.
4. **Script: the tautological E2 was counted among the PASSes.** E2 compared LAM with a re-derivation of LAM from
   OM. NC3 is criterion-only, like NC2, but was reported as "detected". *Fix (applied):* E2 now compares the sieve's
   μ(p+2) = SQF·λ with the independent linear-sieve Möbius function for every p ≤ 10⁶ (0 mismatches). NC2 and NC3
   are labelled "criterion-only".

## Overstatements
1. **Classification:** "Even the infinitude of each sign for a fixed shift is stated as open". Only Pintz states it
   verbatim, and only for λ(p+2) = −1. RT imply it for λ(p−1) = +1 without stating it ("major open problem" on p. 1,
   Prop. 1.2 on p. 2). No opened source addresses λ(p+2) = +1. *Fix (applied):* the claim is restated per source.
2. **Classification:** "exactly the one-sided bound that LWW attribute to Sarnak". LWW's quote has a generic h₁, and
   the Problem's explicit sets concern p − 1. *Fix (applied):* now "the case h₁ = 2 of …".
3. **T4 label:** "Proved here" covered the conclusion "the route needs twin-type information. It is not
   parity-free". Only the computation q(p+2) − 2 = qp + 2q − 2 (never prime for q = 2) is proved. Only the dilation
   m ↦ qm inside A was examined. *Fix (applied):* the label is split (Proved here / Heuristic) and the scope stated.
4. **T4:** "A positive proportion of such pairs is exactly the open input of the KBSZ card." The KBSZ input is pairs
   p₁m − 2, p₂m − 2 with primes p₁ ≠ p₂, needed there with right-order asymptotics. *Fix (applied):* now "of the same
   binary type as".
5. **T3:** "lose a factor ≥ 2 − o(1) against the truth (½π(x)), and this loss is forced". The "truth" ½ is
   conjectural, and "forced" holds within the heuristic. *Fix (applied):* now "against the conjectured value … within
   this heuristic".

## Slips
1. A₂ = 0.7479117 is the 7th digit of the product truncated at 10⁶. The true value is A₂ = 2 × 0.3739558136… =
   0.74791163. *Fix (applied):* card corrected. The script now prints 9 digits and adds E0, a check against Artin's
   constant (difference 2.5·10⁻⁸).
2. RT Prop. 1.2 is on p. 2, not p. 1. *Fix (applied).*
3. The opening equivalence lacked "for some ε > 0". *Fix (applied).*
4. Pintz Theorem 2 has 0 < |d| ≤ 30, and Theorem 3 needs r ≠ 0. *Fix (applied).*
5. The run summary (26 PASS, 8.9 s) is superseded. *Fix (applied):* 33 PASS, 0 FAIL, 12.0 s. All reported numbers
   are unchanged.
6. The journal reference for Pintz (Indag. Math. 26 (2015)) is not in the opened arXiv PDF. *Fix (applied):* marked
   as not checked.
7. "(density 0 in the limit)" for P₂-shifted primes sat in the Computed section as if read off the data. It is a
   theorem (upper-bound sieve, ≪ x log log x/(log x)²). *Fix (applied):* labelled as such.

## Style
1. "Literature (Claimed)" mixed two labels for LWW. *Fix (applied):* now "Claimed (opened and read)".
2. Note that A₂/2 is Artin's constant, an independent anchor for the value. *Fix (applied).*
3. Note that Pintz Theorem 1′(ii) is not settled by Zhang–Maynard–Polymath (the best known bound is 246 > 16), so 1′
   gives nothing unconditional about λ(p+d) = +1. *Fix (applied).*
4. "In the model, δ_{−σ} ≡ 0" applied a set density to a weight. *Fix (applied):* now stated as an a_σ-weighted
   proportion, with "if λ(p+2) is equidistributed" made explicit for "weight 2 on half the primes".

## Re-run
`/usr/bin/python3 -I code/parity/liouville_shifted_primes_check.py > code/parity/liouville_shifted_primes_check.out`
gives 33 PASS, 0 FAIL, 12.0 s. Every count of the original run is reproduced exactly: δ_±, S, the Ω histograms, the
μ split and the other shifts.
