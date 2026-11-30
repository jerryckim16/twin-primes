# Route card: the Ratios-Conjecture route to prime pairs (attempt B, 30 Nov 2026)

Date 2026-11-30 · Session 68 · attempt B of the weekly review (notes/reviews/2026-11-30.md §4) · author: helper agent.
Not audited yet. The twin prime conjecture is open; nothing here proves it, breaks parity, or claims either.

**Classification: located (no-go: re-encoding).** Both preprints derive Hardy–Littlewood for a *fixed* h from a
2/2 zeta-ratios formula. The piece of the hypothesis that is actually used is, under RH, *exactly equivalent* (by a
finite Fourier identity) to a smoothed HL(h). The twin information sits in the ratios formula's lower-order
("swapped") main term, whose arithmetic factor is the Dirichlet series sum_k S(k) k^{-z}. The hypothesis asserts that
the true moment matches this term to better than its own size. That is the same "lower-order pair-correlation terms"
input that rem:gm(d) already identified as a reformulation of HL(2). **First unresolved implication:** the ratios
formula (Conrey–Snaith Conj. 2.1) at height U ≍ X with error o(U^{1-2η}) on Re-shift η (or o(U) at shifts ~1/log U).
This is open, and the CFZ recipe step that predicts it ("retain only the diagonal pieces") is where parity is hidden.

## Question
Exactly which L-function correlation input, at which shift/height scale and with what uniformity, gives HL for
h = 2 in Gou–Wang–Xu (GWX, arXiv:2611.18825) and S. Lee (arXiv:2610.32672)? What does "non-uniform" mean in Lee?
Is the hypothesis the standard CFZ/Conrey–Snaith one, inside its conjectured range? Is "Ratios ⟹ HL(h = 2)" a
genuine reduction or a re-encoding, and where does the parity-sensitive input enter?
- **Success (stated before working):** a precise, labelled minimal input that is not obviously equivalent to the
  twin asymptotic, compared with rem:gm.
- **No-go:** the input is the twin asymptotic in spectral dress (microscopic-scale uniformity, equivalent to HL
  for h = 2), or the conclusion is only averaged over h. Then one clear statement.

## Sources read (this session)
All downloaded 30 Nov 2026 with curl into new empty directories under /tmp/claude-0/ratios/ and converted with
`pdftotext -layout`. Page numbers are printed page numbers, which equal PDF pages here. PDFs are not committed.
- **Lee**, "The Hardy–Littlewood asymptotic for prime pairs of fixed even difference from a uniform zeta-ratios
  conjecture", https://arxiv.org/pdf/2610.32672, **v2** (3 Nov 2026; v1 23 Oct 2026, per the abs page). SHA-256
  `953089afb22af3ae16808b49bebf45401da55e8a976b8341edbdc7553be2d4a0`. **Read in full**, pp. 1-16.
  Declaration p. 16: "ChatGPT was used in generating proofs."
- **GWX**, "Landau's problems through ratios of L-functions", https://arxiv.org/pdf/2611.18825, **v1** (13 Nov 2026;
  the only version). SHA-256 `7734aac89774b4372a32964b10788a40ca3ded5231dd9c0e040417b12b29a79d`. This is the same file
  as in notes/news-2026-11-24.md §2.
  - Read: pp. 1-12 (introduction, hypotheses, §2 kernels, Lemma 2.3, Hyp. 2.4, §2.7).
  - Read: pp. 20-23 (§4 prime pairs in full, and Thm 5.1).
  - Read: pp. 39-44 (App. A qualitative version, App. B Chowla).
  - Not read: §3 (Goldbach), §§5-6 beyond p. 23, §7 (function fields).
- **Conrey–Snaith (CS07)**, "Applications of the L-functions ratios conjectures", https://arxiv.org/pdf/math/0509480,
  v2 (20 Jul 2007). SHA-256 `2deeeb0ff78b51835f2e59f7fcf2c0a8343f4cc65ff1aeb611ac12268ff42ac3`.
  - Read: pp. 2-7 (RH standing assumption p. 4, recipe p. 5, Conj. 2.1 and (2.11a-c) p. 6, Thm 2.5 pp. 6-7).
  - Read: pp. 20-21 (Thm 4.1, the Bogomolny–Keating pair correlation).
- **CFZ08**, "Autocorrelation of ratios of L-functions", https://arxiv.org/pdf/0711.0718, v3 (5 Dec 2007). SHA-256
  `d65cf4b2791fbbbe0e4a6ed15b416a90fe4c93116ed273ee8717e8eadd9a6efc`. Read: p. 1 (Farmer's conjecture), p. 12
  (remark on the error and the range), p. 14 (Conj. 5.1).
- **Not opened** (not needed for the verdict; nothing is said about their content): Conrey–Keating, "Pair correlation
  and twin primes revisited" (Lee's [2]; the S31 card has its abstract only); Keating–Smith (Lee's [5]); Wang–Xu
  [WX25]; Harper [Har23]; Bogomolny–Keating.

## Precise statements (labelled)

**S1. Lee's hypothesis (Literature, Lee p. 3, Hypothesis 2.1, (2.1)-(2.4)).** For every ε > 0, as U → ∞,
  ∫_0^U ζ(1/2+α+it)ζ(1/2+β−it) / (ζ(1/2+γ+it)ζ(1/2+δ−it)) dt
      = U·Y(α,β;γ,δ) + ∫_0^U (t/2π)^{−α−β} Y(−β,−α;γ,δ) dt + O_ε(U^{ϑ+ε}),
uniformly for 3/64 ≤ Re α, Re β, Re γ, Re δ ≤ 5/64 and |Im| ≤ U^ν. Here 1/2 ≤ ϑ < ϑ* = (39−√177)/32 ≈ 0.8030 and
0 < ν ≤ 1/4 are fixed; ν may be arbitrarily small. RH is **not** assumed. The hypothesis itself implies:
- no zeros in 35/64 ≤ Re s ≤ 37/64 (Lemma 2.2, (2.6), p. 3);
- ζ'/ζ(9/16+iv) ≪ log²(2+|v|) (2.7);
- N(9/16, T) ≪ T^{ϑ+ε} (2.8, proof p. 4).

**S2. GWX's hypothesis (Literature, GWX p. 2, Hypothesis 1.2 = RC_Z(ω_Z)).** The CFZ 2/2 formula with the exact
χ-integral main terms (2.14), p. 9. It has error O_ε(Q^{1−ω_Z+ε}), 0 < ω_Z ≤ 1/2, and is uniform for
1/log Q ≤ Re a, Re b ≤ 1/16, |Im a|, |Im b| ≤ Q^{1/2}, and numerator offsets |u|, |v| ≤ min{1/100, Re a/2, Re b/2}.
- Thm 1.2 (p. 3): **RH** + RC_Z(ω_Z) give sum_{n≤X} Λ(n)Λ(n+h) = S(h)X + O_{h,ε}(X^{1−ω_Z+ε}) for each fixed h.
- Qualitative variant (Prop. A.2, p. 41): **RH** + Hyp. 2.4 (p. 10) give the smoothed HL(h) with o(X).
  Hyp. 2.4 asks for an error o(Q), uniformly for **1/log Q ≤ Re a, Re b ≤ 8/log Q** and **|Im| ≤ A log Q**
  (every fixed A).

**S3. Comparison with the standard conjecture (Literature).**
- CS07 Conj. 2.1 (p. 6, (2.10)): exactly the 2/2 formula of S1, with error O(T^{1/2+ε}).
  - Range (2.11a-c), p. 6: −1/4 < Re(numerator shift) < 1/4; 1/log T ≪ Re(denominator shift) < 1/4;
    Im ≪_ε T^{1−ε}.
  - "In conjectures that refer to these conditions the error terms are believed to be uniform in the above range of
    parameters."
  - The whole paper assumes RH (p. 4).
  - Remark 2.4 (p. 6) allows differentiation in the shifts. Thm 2.5, (2.12), pp. 6-7, is the differentiated
    ζ'/ζ·ζ'/ζ formula, i.e. Lee's Lemma 2.3 and GWX (4.4).
- CFZ08 Conj. 5.1 (p. 14): Re γ, Re δ > 0, Re α_j > −1/(2(K+L)), error O(T^{1/2+ε}). On p. 12, CFZ say: "we are not
  able to give any objective evidence for such a small error term. Also, we have not specified the allowable range
  for the shifts".
- **Verdict (Proved here, by comparing ranges):**
  - Lee's shifts (Re in [3/64, 5/64], Im ≤ U^ν with ν ≤ 1/4) lie inside (2.11a-c). So do GWX's
    (Re in [1/log Q, 1/16], Im ≤ Q^{1/2}).
  - Both relax the error: Lee ϑ < 0.803; GWX any ω_Z > 0, or o(Q) at logarithmic shifts.
  - No shift outside the conjectured range is needed.
  - Hence **RH + CS07 Conj. 2.1 ⟹ Lee's Hyp. 2.1 and GWX's Hyp. 1.2 / 2.4.**
  - Lee's Hyp. 2.1 is stated without RH. It is then a stand-alone statement that forces a zero-free strip (S1), which
    is unknown unconditionally. This is not an error (Lee says so, p. 2). It only means "without RH" is not a weakening
    of anything known.

**S4. Lee's conclusions and "non-uniform" (Literature, Lee pp. 2, 12-14).**
- Thm 1.2 / Prop. 6.2: for **each fixed even h** and fixed real W ∈ C_c^∞((1, κ_h)), κ_h = 1 + 1/(25h),
  sum_n Λ(n)Λ(n+h) W(n/x)²/n = S(h) ∫ W(u)² du/u + O_{h,W,ε}(x^{−Δ(ϑ)+ε}), with Δ(ϑ) = 7/16 − ϑ + ϑ/(3−ϑ) > 0.
  - Under RH the error is O(x^{ϑ−7/8+ε}) (Prop. 6.3).
  - The window has relative width 1/(25h), and it shrinks with h.
- Thm 1.1 (§7, Lemma 7.1): sum_{n≤x} Λ(n)Λ(n+h) = S(h)x + o(x) and π_h(x) ~ S(h)x/log²x. There is **no rate**: the
  Tauberian Lemma 7.1 lets λ ↓ 1 after x → ∞.
- **"Non-uniform" therefore means** (our reading of GWX p. 1, which contrasts it with the *uniform-in-h* HL that implies
  pair correlation [Mon73, GM87, MS02]):
  - h is fixed and every constant depends on h;
  - the unsmoothed statement is o(x) with no rate;
  - the smoothed statement holds on (x, κ_h x) for every large x. Nothing is averaged over x or over h.
- GWX Thm 1.2 is also non-uniform in h (constants O_{h,ε}, p. 22), but it has a power saving.

**S5. The mechanism (Literature: Lee §§3-6; GWX §4. Re-derived here line by line).**
- (a) **Exact filter identity** (Lee Lemma 3.1, p. 6; GWX (4.2), p. 20). Set P_x(t) = sum Λ(n) n^{−1/2−it} W(n/x)
  (length ≍ x) and T = 2πx. Take g with ĝ supported in [−1/4,1/4] ∪ ±[h−1/4, h+1/4]. Then
  ∫_0^∞ g(t/T)|P_x(t)|² dt = (diagonal) + T·sum_j sum_n (Λ(n)Λ(n+j)/√(n(n+j))) W W ĝ(x log(1+j/n)).
  For n/x in (1, κ_h) only **j = h** survives (checked: C3 in the script).
  This is a finite identity, valid unconditionally.
- (b) **Mellin step.** P_x = Q_x + R_x − Z_x (Lee (4.4)). Q_x is the Mellin integral of −ζ'/ζ(1/2+it+s) on
  Re s = η = 1/16. R_x is the pole of ζ, Z_x the zeros with β > 9/16. Under RH, Z_x = 0 and R_x is negligible against g
  ((6.2): x^{−23/16}).
- (c) **Ratios input** (Lee Prop. 4.2, §4.2; GWX (4.6)). The differentiated ratios formula is integrated against
  W̃(a)W̃(b)x^{a+b} on Re a = Re b = η and against g'(U/T)/T in the height U. This gives
  ∫ g(t/T)|Q_x|² dt = T G(1)·(diagonal) + (T/2πi) ∫_{(2η)} (Mellin of W²)(z) C(z) G(1−z) dz + O(x^{2η}·T^{ϑ+ε}).
  Here C(z) = ζ(1+z)ζ(1−z)A(z) is the arithmetic factor of the **swapped** term.
- (d) **Arithmetic identity** (Lee Lemma 5.1, p. 9; GWX (2.8)-(2.10), p. 8). C(z) = Ξ(z)·D_S(z) with
  D_S(z) = sum_k S(k)k^{−z} = ζ(z)ζ(1+z)A(z).
  - Checked numerically in C2 to 1e-13 at z = 2.5, 3, 4. Negative control: dropping p = 2 fails by 70-90%.
  - Checked exactly at the level of local factors in C1.
  - Moving the line to Re z = 3/2 and inserting the Dirichlet series gives T·sum_j S(j)∫W²φ(j/u)du/u = ±T S(h)K_{W,a}
    (Lee Prop. 5.3).
- (e) **Two-sided bound without RH** (Lee Prop. 6.2). Since g_± ≥ 0, |Q+E|² ≥ |Q|² − 2|Q||E| gives one-sided
  inequalities. The two weights g_± have the same diagonal and opposite h-coefficients, so the two one-sided bounds
  pin J_W from both sides. The zeros right of 9/16 cost x^{1−Δ(ϑ)} through (2.8) and Ingham's density bound (Lemma 6.1).
  GWX instead use a signed filter (ĝ_h(0) = 0, which kills the diagonal) and assume RH.

**S6. The minimal input actually used (Proved here, elementary, from S5(a)-(b); under RH).** Fix h, the filter g (Lee's
g_± or GWX's g_h) and W. The ratios hypothesis enters **only** through one statement:

  (M_h)  ∫_0^∞ g(t/2πx) |Q_x(t)|² dt = [diagonal] + (T/2πi) ∫_{(2η)} (Mellin of W²)(z) C(z) G(1−z) dz + o(x),

i.e. a single weighted second moment of the Mellin-smoothed ζ'/ζ, at real part 1/2+η, at **height T = 2πx equal to
2π times the length of the Dirichlet polynomial**. The ratios formula is needed only for U ∈ [x^{1/2}, x^{1+ε}]
(Schwartz decay of g' beyond that). It is needed only for |Im a|, |Im b| ≪ x^{ε}: Mellin decay, and Lee allows any
fixed ν > 0. The larger ranges Q^{1/2} (GWX) and U^ν serve only to remove smoothing without loss (GWX Prop. 4.1) and to
truncate.

**Under RH, (M_h) ⟺ the smoothed HL(h):**
  sum Λ(n)Λ(n+h) W(n/x)² a(n/x)/n = S(h)∫W²a du/u + o(1).
- Proof: by S5(a), ∫g|P_x|² is *identically* the diagonal plus T times this h-sum.
- By S5(b) under RH, ∫g|P_x|² = ∫g|Q_x|² + O(x^{−23/16}) (cross term, Lee (6.2)) + O(x^{−1}) (the |R_x|² term,
  from g(v) ≪ v² and (4.6)).
- By S5(d) the right side of (M_h) equals the diagonal + T·S(h)K_{W,a}, exactly.
- Both directions hold: after dividing by T, the errors match up to O(x^{−1} log² x).

So the minimal input is HL(h) in Mellin/spectral variables. It is the twin asymptotic in spectral dress for h = 2.

**S7. Where the precision sits (Proved here from the displays; script C5).**
- In the differentiated 2/2 formula on Re a = Re b = η, the diagonal is U·D(2η). The swapped term (the only one
  carrying S(k)) has size U^{1−2η}.
- The use of the hypothesis needs the ratios error to be **o(U^{1−2η})**: below the swapped term.
  - Lee: ϑ + 2η < 1, i.e. ϑ < 7/8 under RH. Unconditionally ϑ < ϑ* ≈ 0.803, to beat the zeros right of 9/16.
  - GWX: ω_Z > 2η, p. 20 and App. A, p. 39: "The condition ω > 2η compensates for the fixed Mellin-line factor X^{2η}".
- In GWX App. A the Mellin lines move to η = 4/log X. Then the swapped term is a fixed fraction of the diagonal, and
  o(Q) suffices, **but only at microscopic shifts Re ≍ 1/log Q, |Im| ≪ log Q** (Hyp. 2.4). This is literally the no-go's
  "uniformity at the microscopic scale ~1/log T".
- The two versions are the same requirement seen two ways (**Heuristic**, our reading): resolving one difference h at
  n ≍ x needs frequency resolution 1/x in log n, i.e. time T ≍ x. In zero language this is pair correlation at the
  mean spacing with its arithmetic lower-order terms.
  - CS07 Thm 4.1 (p. 20, (4.25)) derives exactly these Bogomolny–Keating lower-order terms from Conj. 2.1 with
    O(T^{1/2+ε}).
  - CS p. 3 recall that Bogomolny–Keating found them "through a careful analysis of the Hardy-Littlewood conjectures
    for prime pairs".

**S8. Where the parity obstruction goes (Literature + our reading).**
- The CFZ/CS recipe (CS07 p. 5): expand the numerators by the approximate functional equation and the denominators
  as sum μ(n)n^{−s}; "We only use the pieces which have the same number of χ(s) as χ(1−s) and we integrate
  term-by-term, retaining only the diagonal pieces. We then complete all of the sums."
- At height T with Dirichlet polynomials of length ≍ T (the regime of S6), the discarded off-diagonal terms are
  shifted convolution sums: of μ·μ, μ·1 and, after differentiation, Λ·Λ. The conjectured error O(T^{1/2+ε}), or even
  o(T^{1−2η}), is the assertion that these contribute no further main term. **That assertion is the parity-sensitive
  input.**
- GWX App. B (Thm B.2, p. 43) makes this explicit for the denominator-only ratio ∫ 1/(ζζ). The hypothesis "model =
  diagonal U·D_μ(a+b), error U^{1−ω_C}" (Hyp. B.1, k = l = 1) gives, through the same filter,
  sum μ(n)μ(n+h)Φ(n/X) ≪ X^{1−(ω_C−2η)+ε}: power-saving two-point Chowla.
  - (Literature. GWX p. 43 note that B.1 with square twists is "not a consequence here of a published untwisted
    formula". The k = l = 1 case is the recipe's prediction.)
- So the ratios recipe's "diagonal only" step contains two-point Chowla and HL. No step in Lee or GWX converts a
  parity-blind input into parity information. The filter identity S5(a) is unconditional and linear, so it can only
  move the information, not create it.

**S9. Answer to "reduction or re-encoding?" (Proved here at the level of S6; the global statement is Heuristic).**
- **Re-encoding.** The implication Ratios ⟹ HL(h) is a correct and clean transfer: an exact Fourier filter at height
  2πx plus Mellin inversion. Lee adds a positivity trick that avoids RH.
- But the portion of the hypothesis used, (M_h), is equivalent under RH to the smoothed conclusion.
- The full hypothesis (uniform in shifts and heights) is much *stronger* than HL(2): it gives all fixed h, Chowla-type
  statements (App. B), a zero-free strip (Lee Lemma 2.2), and Legendre-type results (GWX Thm 1.3).
- It is not averaged over h. The no-go clause that applies is the first one: spectral dress, at the precision of the
  swapped term, equivalently at microscopic shifts.
- **Relation to rem:gm.**
  - rem:gm(d) / prop:gm(d): c(2) is the second difference of I(K), and the needed lower-order terms are equivalent to
    HL(2).
  - Lee §8, Prop. 8.2 (8.7), p. 15 is the same second-difference identity, F_x(j+1) − 2F_x(j) + F_x(j−1) =
    2 sum Λ(n)Λ(n+j), written for the continuous variable u.
  - rem:gm stops at the mean gap because SPC (leading-order pair correlation) controls only averages over K ≳ log N.
  - The ratios conjecture supplies exactly the missing lower-order terms, to power-saving precision, as a hypothesis.
  - Nothing new for the parity paper: it is the rem:gm(d) gap filled by assumption.

**S10. Errors or slips found (presume our reading wrong first).**
- **Lee: none found.** Re-derived and confirmed:
  - Lemma 3.1 (signs and the factor 1/2);
  - the support claim (C3);
  - Lemma 5.1 (C2);
  - the arithmetic Δ(1/2) = 11/80, Δ(3/4) = 1/48, Δ(4/5) = 1/880 and ϑ* (C5);
  - the exponent bookkeeping 1 − Δ(ϑ) = 9/16 + ϑ − ϑ/(3−ϑ) in Lemma 6.1;
  - (4.13) = x^{−3/8} log⁴ x;
  - the inequality ϑ + 1/8 < 1 − Δ(ϑ) (needs ϑ < 21/23).
  - Lemma 2.2 reads Hyp. 2.1 as asserting that the integral is finite. That is legitimate for a stand-alone
    hypothesis, but it is how the hypothesis smuggles in a zero-free strip.
- **GWX: none found** in §4 and Apps. A-B as read.
  - Wording only: the abstract says Lee "announced a proof of the Twin Prime Conjecture assuming the Ratios
    Conjecture", while p. 1 more accurately says "a non-uniform version of the Hardy–Littlewood Prime Pair
    Conjecture". Both are consistent with Lee's Thm 1.1 (h = 2), but the second is the precise one.
- In our notes: notes/news-2026-11-24.md §3 quotes Lee's abstract correctly. The S31 card's remark that Conrey–Keating
  is "heuristic, ratios conjecture; not used" stays as it is (not opened here).

## Distance to twins (one sentence)
The Ratios route proves HL(2) from a hypothesis whose used part is, under RH, HL(2) rewritten as the swapped term of
the ζ'/ζ·ζ'/ζ moment at height 2πx (to precision o(U^{1−2η}), or o(U) at shifts ~1/log U), so the distance to twins is
unchanged: it is the CFZ recipe's "diagonal-only" assertion for shifted convolutions of Λ, which is where parity lives.

## Script
`code/parity/ratios_route_check.py` (/usr/bin/python3 -I, pure Python, about 2 s; output `ratios_route_check.out`).
- C1: exact local Euler-factor identity.
- C2: sum S(k)k^{−z} = ζ(z)ζ(1+z)A(z) to 1e-13, with a negative control.
- C3: single-difference selection for h ≤ 40; control: a wide window selects j = 2, 3.
- C4: unconditional numerics of Lee's smoothed main-term normalisation. Ratios at x = 1e8 are 0.983 (h = 2, 7704 pairs)
  and 0.989 (h = 6, 5159 pairs), within about 1.5 √N-fluctuations. This illustrates the constant only.
- C5: exponent bookkeeping.

## Do not repeat
Ratios-type hypotheses for any binary additive prime problem (GWX Thms 1.1-1.4) all go through the same
swapped-term mechanism. Unless a source shows a ratios-type input *weaker than* the swapped-term precision at height
≍ length, treat further cards on this route as re-encodings.
