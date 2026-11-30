# Route card: the minimal number K_0 of auxiliary prime sets in the LWW mechanism (attempt A, 30 Nov 2026)


**Corrections applied after the Session 67 audit (see the Audit section):** 4201 -> 4601 (summary, F4 table, distance
paragraph, script); "K = 1, 2 excluded" now says "within LWW's mechanism"; the J ~ L^{0.79} row is no longer called a
floor (retunes give K_0 about 15-17, Heuristic); the ceil(L^2) truncation is LWW's choice (ceil(L^{0.75}) suffices,
giving honest K_0 about 998 / 1198); the S40 sieve-model Type II sum T_3(F_f) costs the same, so K_0 is unchanged;
script slips fixed (NC3 text, Möbius-slot comment). The "reproduces LWW's 4401" assert is a consistency check of the
formula, not an independent check. Headline unchanged: K_0 of order 10^3, never 1 or 2 within the mechanism; twins are K = 0.

**Classification: located (no-go for small K; first unresolved implication unchanged: LWW Prop. 4.2 with Prop. 5.3).**
Not in the parity paper. No parity-breaking content. Nothing striking: the honest K_0 is in the thousands.
- The gain per auxiliary prime is a **power of L**, but a tiny one: (J+1)^{-1} = L^{-0.01} in eps_K, so
  L^{-0.005} in the operator norm (p. 18, J = floor(L^{0.01}); p. 52, (4.132) and the line after it).
- K enters the saving only through the symmetrisation weight (J+1)^{-K} of (4.32). Everything else K touches is
  harmless for fixed K.
- **K_0 (honest constants, our reading):** 1123 for LWW's Theorem 1 and **1323 for the S39/S40 transfer**.
  With LWW's constants as written: 4401 and 4601 (4201 before the audit; corrected).
- Within LWW's mechanism, K = 1 or 2 is excluded structurally. It would need J+1 >= L^{13.2} (or L^{6.6}), and that forces log d0 >> L, i.e. d0 >= x.
- Control: the S39 transfer avoids P2 by construction (confirmed against p. 15). The direct Lambda(n+2) target fails, as
  the review predicted.

## Question
Where does K enter LWW's chain (Prop. 4.2, (4.27), (4.32), (4.132), J, R, a_i, the condition on K)? Is the gain per
auxiliary prime a constant or a power of L? What is the smallest K for (i) LWW's Theorem 1 (o(1) saving) and (ii) the
S39/S40 transfer (extra L^{1/2} loss)? Is there an intrinsic reason K -> infinity?
- **Success (stated before working):** an explicit K_0 with the constants checked against the source pages. K_0 = 1 or
  2 would be striking; it would then be checked against Chen and the literature on P^+(p+2), presuming it wrong first.
- **No-go:** the gain per prime is so small that K must grow. Then record the scaling as the honest distance to twins.

## Source read (this session)
- arXiv:2610.20242v2, downloaded 30 Nov into a new empty dir /tmp/claude-0/lwwsrc/. SHA-256
  `7ac341311b4a648c32c2b23b3029e1f4a3202258b55614a33ba7e8282423d000`: starts 7ac34131, **ends 2423d000**, the same
  file as all earlier cards. Read with pdftotext -layout; the PDF is not committed.
- Pages read: p. 7 ((2.12)-(2.15), Prop. 2.3), pp. 15-27 (Section 4.1, Lemma 4.1, Prop. 4.2, (4.17)-(4.52), Prop. 4.3),
  p. 30 ((4.66) and the end of the proof of Prop. 4.3), p. 40 and pp. 43-45 (every place where the size of J is used),
  pp. 51-58 ((4.129)-(4.148), Prop. 4.6 and its proof), pp. 69-70 (proof of Theorem 1).
- Earlier cards used: S39 (2026-11-20-lww-orbit-test.md), S40 (2026-11-21-lww-main-term.md), S50
  (2026-11-24-lww-mu-vs-lambda.md), 2026-11-24-lww-prop53-twist.md, 2026-11-26-lww-p48-53-norms(-audit).md.

## Findings

**F1. Where K enters (Literature, read in source).**
- p. 7, (2.12): K disjoint sets P_i = (exp(L^{a_i}), exp(2L^{a_i})] with 1/10 < a_1 < ... < a_K < 1/5. Any fixed K fits.
  The a_i affect only the threshold for x (p. 53).
- p. 15: the only use of the target's structure. "mu(ah) = (-1)^K mu(h), omega(ah) = K + omega(h) when (a,h)=1" (this is P2).
- p. 18: **J = floor(L^{0.01})**, the length of each prime list minus one. Also (4.17): d0 is about the product of K*J primes.
- pp. 21-22: (4.26)-(4.31). There are (J+1)^K choices of D-tilde and 2^K - 1 subsets I, so the exceptional measure is
  O_K(exp(-c L^{0.1})). This costs nothing for fixed K.
- p. 22, (4.32): the symmetriser S averages over (J+1)!^K permutations of the lists.
- p. 52: "at most one choice of the omitted entry in each tuple is possible, and its weight in (4.32) is (J+1)^{-K}"; then
  (4.132): eps_K = C_{K,rho}( ceil(L^2) (J+1)^{-K} + ceil(L^2)^K e^{-cL^{0.1}} ). The ceil(L^2) counts the choices of the
  coordinate (p*, l*) in m_{i*} under the truncation sum k_i <= ceil(L^2) (imposed on p. 49, (4.125); costed on pp. 54-55, (4.138)).
- p. 52, after (4.132): "J + 1 ≍ L^{0.01}" gives ||O_j^(ind)|| << sqrt(eps_K) << L^{1-0.005K} + L^{-A}.
- p. 53: "choosing A_0 > A + 3 and then K > 200(A+3), we get ||O_j|| <= L^{-A}" (4.135). In the proof of Prop. 4.6 this A is
  **E0 + 5** (p. 53, "Take A = E0 + 5").
- p. 27, Prop. 4.3: E0 > A + 4C + 2, where A is the saving in Prop. 4.2 and |alpha|, |beta| <= L^C.
- So, as written, the condition is K > 200(A_Q + 4C + 10), where A_Q is the Prop. 4.2 saving. (The review's "K > 200(A+1)"
  is the sharper threshold for (4.135) alone, from the p48-53 audit. LWW write A+3. The "A" there is E0 + 5, not the
  theorem's A.)
- No other step needs K large. Theorem 1's final o(1) comes from b -> infinity in Prop. 2.3 (p. 70), not from K.

**F2. Gain per auxiliary prime (Literature + arithmetic; Proved here, elementary).**
- (J+1)^{-K} = L^{-0.01K}(1+o(1)), so each auxiliary prime set multiplies eps_K by L^{-0.01}, and the norm by L^{-0.005}.
- This is a power of L, which is why a fixed K suffices for any fixed saving.
- If J were fixed (a constant-factor gain), K would have to grow like (A_op+1) log L / log(J+1). That is negative control
  NC2 in the script.
- Why J cannot be much larger inside LWW's architecture (Literature, pp. 30, 45):
  - p. 30, (4.66): (d0 Y)^{1/(2R)} = O(1) with R = ceil(L^{1/2}/2), and log(d0 Y) = O_K(L^{0.21}). This needs 0.2 + theta <= 1/2.
  - p. 45: the count exp(O(L^{0.71})) of lists, with 0.71 = 1/2 + 0.01 + 0.2, must lose to exp(-c L^{3/4}).
    This needs theta < 0.05.
  - So J <= L^{0.05} with these R and a_i. The authors chose 0.01.

**F3. The required saving (Proved here from LWW's displays; exponents of L, strict).** Chain:
- (a) (4.6)-(4.8), (5.32): |T_3| << sum over segments (M,N,Y) and over v of (X/Y * L^{2cs} * Q_Y)^{1/2}.
  - Honest segment count: M has O(L) dyadic values, N has O(1) given M, and Y has O(K L^{0.2}) (a <= exp(2K L^{a_K}));
    total L^{1.2}. The v-integral costs log L. LWW count L^3 (p. 70).
  - cs = 0 for mu, cs = 1/2 for the transfer (sum_h Lambda(h)^2 << L X/Y; S39 F3).
  - Main term: S40 F4 gives sum Lambda(n) G(n+2) = 2 C_2 x (1+o(1)), so **c = 0**: the error must be o(x).
    (The prime count >> x/L^2 comes from each p carrying weight about L^2.)
  - So A_Q > 2(1.2 + cs): **2.4** (Thm 1) or **3.4** (transfer).
- (b) Prop. 4.3, (4.66) and p. 30: sum over d0 of <f,Af>/d0 << XY L^{-E0+4C+1}.
  - Honest: sup|f| <= sup|alpha| sup|beta| <= L, so the loss is L^2, not L^{4C}.
  - The d0-intervals number O(L^{0.21}), since log d0 <= 2KJ L^{0.2}, not O(L).
  - So E0 > A_Q + 2.21.
- (c) (4.147), p. 57: the moment is L^{-2 A_op R + o(R)}, and (4.78) needs L^{-2R E0}.
  - So A_op > E0 suffices (our reading; LWW use E0 + 5 and prove L^{-2R(E0+4)}, which is slack).
- (d) (4.132): L^{1 - 0.005K} < L^{-A_op}, i.e. K > 200(A_op + 1).

**F4. K_0 (Proved here relative to the displays read; script `code/parity/lww_K0_check.py`, output in `.out`).**

| case | A_Q > | E0 > | A_op > | K_0 |
|---|---|---|---|---|
| Thm 1, LWW constants as written (A' = 2A+8, L^3, 4C+2, E0+5, 200(A+3)) | 8 | 14 | 19 | 4401 |
| Thm 1, honest | 2.4 | 4.61 | 4.61 | 1123 |
| transfer S39/S40, LWW constants | 9 | 15 | 20 | 4601 |
| **transfer S39/S40, honest** | 3.4 | 5.61 | 5.61 | **1323** |
| transfer, J ~ L^{0.049} (largest J allowed by p. 45; Heuristic retune) | 3.4 | 5.65 | 5.65 | 272 |
| transfer, J ~ L^{0.79} (only constraint log d0 = o(L); ignores (4.66), p. 45) | 3.4 | 6.39 | 6.39 | 19 |

- The last two rows are Heuristic: they keep the shape eps_K = L^2 (J+1)^{-K} and assume every other step survives.
  The last row violates (4.66) and p. 45. It is NOT a floor: retunes with a_K near 1/10 allow J up to about L^{0.89} and K_0 about 15-17 (audit, finding 4). All K_0 values are purely asymptotic (J >= 2 already needs L >= 2^100).
- Check: the script reproduces LWW's threshold 200(A_Q + 4C + 10) + 1 = 4401 for A_Q = 8, C = 1.
- **K = 1, 2 (Proved here within the mechanism's shape):**
  - Norm bound L^{1 - (theta/2)K} < L^{-5.61} needs (J+1) >= L^{13.2} (K = 1) or L^{6.6} (K = 2).
  - But log d0 >= K J L^{0.1}, which would then be >= L^{6.7} >> L, i.e. d0 > x. Impossible.
  - So no small-K statement "p + 2 = q l" or "q_1 q_2 l" comes out of this mechanism, even conditionally. This matches
    the literature: Chen gives p + 2 = P_2 with no tiny cofactor, and the unconditional record is P^+(p+2) > p^{0.677}
    (S39/S40 cards, Baker–Harman as cited by Ding).
- **Intrinsic reason K -> infinity? No.**
  - Theorem 1 and the transfer need a fixed power saving (A_Q > 2.4, 3.4), so a fixed K suffices.
  - K = K(A) grows linearly in A only if one wants O(x L^{-A}) for arbitrary A, as stated in (5.33) and in S39's
    "O(x L^{-A})". That is never needed for o(1).
  - The fixed-K feature rests entirely on J = L^{0.01} -> infinity.

**F5. Control: why the S39 transfer avoids P2 (Proved here, elementary; checked against p. 15).**
- For mu W, T(M,N) is rewritten on p. 15 through mu(ah) = (-1)^K mu(h) and rho^{omega(ah)} = rho^K rho^{omega(h)},
  for (a,h) = 1, followed by removing (a,h) > 1. This is the only step where the target's arithmetic is used, and it is
  exactly P2: the h-coefficient becomes a-independent.
- For G(N) = prod V_i^{-1} sum_{a in A, a | N} Lambda(N/a), the same sum is
  prod V_i^{-1} sum_a sum_{mn+2=ah} alpha_m beta_n Lambda(h) **by definition**. The h-coefficient Lambda(h) is
  a-independent identically. No multiplicativity, no sign and no coprimality condition are used.
- (4.6) needs only sum_h |Lambda(h)|^2 << L X/Y. So the transfer is P2-free by construction, confirming S40 F2.
- The price: G is supported on n + 2 = a*l. That is why it yields P^+(p+2) > p^{1-o(1)} and not twins (A = {1}, i.e. K = 0).
- Direct target Lambda(n+2) (the review's control):
  - (i) Lambda(ah) = 0 for a > 1, h > 1, so Lambda(n+2) W(n+2) vanishes off prime powers. The weight-removal step
    (Prop. 2.3 + Cauchy–Schwarz, p. 70) then fails: it needs |target| <= 1, and the support of Lambda(p+2) lies entirely
    where W = 0. The bound x sqrt(C_{K,rho} L / b) exceeds the main term about x.
  - (ii) In Heath-Brown's identity (k <= 2) the auxiliary prime p | N lands in a Möbius slot (sign flip) for a fraction
    bounded away from 0 and 1. By slot count it is 1/2 for the j-fold terms before truncation. Log-weighted numerics
    give mean 0.334, range 0.27-0.41, over 40 random N with p = 101. The negative control p > z gives 0.
  - **So no fixed sign: the direct transfer is dead on arrival**, as the review predicted.

**F6. Errors or slips found.**
- In LWW: none. Two generous constants: E0 + 5 and 200(A+3) on p. 53; L^3 segments and O(L) d0-intervals on pp. 30, 70.
  These only inflate K_0 by a factor of about 3.5 and do not affect correctness.
- In our notes: review 2026-11-30 §4A says "LWW take K > 200(A+1)". LWW write K > 200(A+3) with A = E0 + 5 (p. 53);
  200(A+1) is the p48-53 audit's sharpening. Wording slip only.
- No error found in S39/S40. S39's "K must be large in terms of A" is correct but stronger than needed: for the o(x)
  transfer a fixed K = 1323 suffices (honest constants).

## Honest distance to twins
- In LWW's mechanism each auxiliary prime set buys L^{-0.005} in the operator norm, against a fixed overhead of about L^{6.6}.
- So the transfer needs K of order 10^3 auxiliary primes (honest K_0 = 1323, or about 1198 with the truncation retuned to
  ceil(L^{0.75}); 4601 with LWW's constants; Heuristic retunes of J reach K_0 of order 15-20, never 1 or 2).
- Twins are K = 0, where the bound is L^{+1}: no saving at all.

## Scripts
`code/parity/lww_K0_check.py` (/usr/bin/python3 -I; exact Fractions for the bookkeeping) and `lww_K0_check.out`:
- the K_0 table;
- a reproduction of LWW's threshold;
- negative controls: K = 0 gives L^{+1}; J fixed gives no finite K; K = 1, 2 need J >= L^{13.2}, L^{6.6};
- the Heath-Brown slot fraction, with a p > z negative control.

## Audit (fresh-context, Session 67)
**Verdict: the classification "located (no-go for small K; first unresolved implication unchanged)" stands.** The headline
numbers 1123 / 1323 hold as a reading of LWW's displays *with LWW's own parameters* (theta = 0.01, truncation ⌈L^2⌉). One
secondary number is wrong (4201 should be 4601). Counts: 1 ERROR, 2 GAP, 2 OVERSTATEMENT, 4 SLIP, 2 STYLE.

**Source.** arXiv:2610.20242v2 was downloaded fresh into a new empty dir /tmp/claude-0/lwwaudit/. SHA-256 `7ac34131…2423d000`
matches. Read with pdftotext -layout, split by page (printed page = PDF page).

Every page reference and quoted display in F1–F3 checks out against the source:
- p. 7 (2.12)–(2.15);
- p. 15 (P2 sentence);
- p. 18 (J = ⌊L^{0.01}⌋, (4.17));
- pp. 21–22 ((4.28)–(4.31), (4.32));
- p. 27 (Prop. 4.3, E0 > A + 4C + 2; R = ⌈L^{1/2}/2⌉);
- p. 30 ((4.66), "O_K(L) intervals");
- p. 45 (exp(O_K(L^{0.71})) vs exp(-cL^{3/4}));
- p. 52 ("its weight in (4.32) is (J+1)^{-K}", (4.132), L^{1-0.005K} + L^{-A});
- p. 53 (A_0 > A+3, K > 200(A+3), "Take A = E0 + 5");
- p. 57 ((4.147));
- pp. 69–70 (A' = 2A+8, L^3 segments, (5.32)–(5.33), b → ∞).

Also checked: the script reruns byte-identically (`/usr/bin/python3 -I`).

**Exponent bookkeeping, re-derived independently.**
- (a) |T_Y|^2 << (X/Y) Q_Y comes from (4.6), with sum_h |coef|^2 << L^{2cs} X/Y.
  - Segments: O(L) values of M, O(1) of N, and O(K L^{0.2}) of Y (log a in [K L^{0.1}, 2K L^{0.2}]). The v-integral
    costs log L. Total L^{1.2+o(1)}, so A_Q > 2(1.2 + cs). Correct.
  - Q^maj is << XY L^{-A} for every A (Prop. 5.3, (5.28)). The same holds for Lemma 4.1, (4.47) and (4.148). So none of
    these add a K-relevant loss.
- (b) Redoing the Hölder chain (4.62)–(4.66) gives <f, A g> << d0 Y M N (sup|f|)^2 L^{-E0} (d0 Y)^{1/(2R)}.
  - sup|f| <= sup|alpha| sup|beta| <= L, so the loss is L^2. LWW's L^{4C} comes from their sup|f| <= L^{2C} with C = 1.
  - The d0-count is O_K(L^{0.21}), since log d0 is in [K J L^{0.1}, 2K J L^{0.2}].
  - So E0 > A_Q + 2.21. Correct.
- (c) (4.147) gives L^{-2 A R + o(R)}: the C_{K,rho}^{2R+1} and L^{2C*kappa} factors are L^{o(R)} for fixed K. So A_op > E0
  suffices. Correct.
- (d) sqrt(eps_K) = L (J+1)^{-K/2} <= L^{1-0.005K}, since J+1 >= L^{0.01} exactly. Correct.
- No double counting: the Y-count (outer sum in (4.8)) and the d0-count (inside Q_Y via (4.47)) are different sums.
- Nothing else is missed at the level of LWW's displays, apart from G1 below.
- Main term: S40 F4 gives 2 C_2 x (1+o(1)), conditional and in outline. Thm 1 needs (5.33) only as o(x) before weight
  removal. So c = 0 is right in both cases.

**Findings.**
1. **ERROR (secondary number). The row "transfer S39/S40, LWW constants" (K_0 = 4201) is not computed with LWW's constants.**
   - It uses the strict boundary A_Q = 2(3 + 1/2) = 7.
   - The Thm 1 row uses LWW's A' = 2A + 8 = 8, which carries LWW's +2 margin. The two rows are therefore not comparable.
   - The table then says the transfer needs *less* than Thm 1 (4201 < 4401), although it needs strictly more saving.
   - LWW-style, the transfer has A' = 2A + 9, so A_Q > 9, E0 > 15, A_op > 20, and **K_0 = 4601**.
   - Fix: 4201 → 4601 in the summary, the F4 table and "Honest distance". Headline unaffected.
2. **GAP. "Honest" K_0 treats LWW's truncation ⌈L^2⌉ as fixed. It is a free parameter.**
   - The ⌈L^2⌉ in eps_K (4.132) is the number of coordinates of m_{i*}, which is capped by the truncation sum k_i <= ⌈L^2⌉.
     That truncation is imposed on p. 49 and costed in (4.138).
   - (4.138) only needs 2^{-T} exp(O_K(L^{0.74})) << L^{-2AR}, so T = ⌈L^{0.75}⌉ works.
   - Then eps_K ~ L^{0.75}(J+1)^{-K}, and K > 200(A_op + 0.375). That gives **K_0 = 998 (Thm 1) and 1198 (transfer)**;
     with T ~ L^{0.72}, 1195.
   - The "fixed overhead about L^{6.6}" is then really about L^{5.985}. The claim "Everything else K touches is harmless"
     is true, but the K_0 also depends on this non-K parameter.
   - Fix: label 1123 / 1323 "with LWW's parameters (theta = 0.01, truncation ⌈L^2⌉)", and add a Heuristic retune row with
     ≈ 998 / 1198. Order of magnitude (10^3) unchanged.
3. **GAP (harmless). S40's conclusion needs two Type II sums: T_3(F_Lambda) - T_3(F_f).**
   - The card costs only Lambda(h). The sieve model has |f| << log D <= L and sum_h f(h)^2 << (X/Y) log D, so its cs is
     <= 1/2 as well. No change to K_0, but it should be said.
4. **OVERSTATEMENT. "at least about 19 even under a J-retune … only a floor for this mechanism" is not a floor.**
   - The J ~ L^{0.79} row uses log d0 <= 2KJ L^{0.2} = o(L). Taking a_K close to 1/10 allows J ~ L^{0.89}.
   - With segments L^{1.1} and d0-count L^{0.99} this gives K_0 = 17, and 15 with truncation T ~ L^{0.72}.
   - Fix: "about 15–20 under an unconstrained J-retune".
5. **OVERSTATEMENT (mild). "the script reproduces LWW's threshold 200(A_Q + 4C + 10) + 1 = 4401" is circular.**
   - The assert recomputes the same formula the row was built from. It is a consistency check of the code, not an
     independent check against LWW.
6. **SLIP. Factor 2 in F2 and in the script's NC2 message.**
   - With fixed J, L (J+1)^{-K/2} < L^{-A_op} needs K > **2**(A_op + 1) log L / log(J+1), not (A_op + 1) log L / log(J+1).
     This is consistent with K > 2(A_op + 1)/theta.
7. **SLIP (script). NC3 prints "J <= L^{0.8} since log d0 <= 2KJ L^{0.2} must be o(L)".**
   - The necessary constraint goes the other way: d0 >= exp(K J L^{0.1}) must be <= x, so J <= L^{0.9}/K. The card text
     (F4, K = 1, 2) uses the correct direction. The script line and the L^{0.79} row should be aligned with it.
8. **SLIP (script). The comment above `hb2_slots` says p lands in a Möbius slot for "exactly half … Exact check on small N".**
   - The output is a log-weighted mean of 0.334. The 1/2 is the unweighted slot count. Reword the comment.
9. **SLIP (page reference). F1 places the ⌈L^2⌉ truncation at "pp. 54-55".**
   - It is imposed on p. 49 (kernel restriction sum |m_i| <= ⌈L^2⌉, (4.125)). pp. 54-55 only cost it ((4.138)).
10. **STYLE. The top bullet "K = 1 or 2 is excluded structurally" should say "within LWW's mechanism", as F4 does.**
    - Attacked: the exclusion is robust to every retune above. K = 1 needs J+1 >= L^{2A_op + tau} with tau >= 0.71
      (truncation) and A_op > E0 > 2 (the sup|f|^2 loss alone), while J <= L^{0.9}. So it survives.
    - "This matches the literature (Chen …)" is an analogy, not support. A tiny-cofactor statement p + 2 = q l with
      q = x^{o(1)} is parity-hard, which is the real reason it is unknown.
11. **STYLE. Every K_0 here is purely asymptotic. Worth one line.**
    - J = ⌊L^{0.01}⌋ >= 2 needs L >= 2^{100}.
    - The second term of (4.132), ⌈L^2⌉^K e^{-cL^{0.1}}, is small only once c L^{0.1} > 2K log L. For K = 1323 that means
      L^{0.1}/log L > 2646/c.

**Claims attacked that survive.**
- "No intrinsic reason K → ∞": every step other than (4.135) costs O_K(1) or L^{o(R)} for fixed K, and the final o(1)
  comes from b → ∞ (p. 70). Survives.
- "K = 1, 2 excluded" within the mechanism: survives (see 10).
- P2-freeness of the S39 transfer: checked against p. 15. The h-coefficient Lambda(h) is a-independent by definition.
  Survives.
- The direct Lambda(n+2) control (W = 0 on the support, so the Cauchy–Schwarz bound x sqrt(C L/b) diverges for fixed b):
  survives.
- The F6 attribution of "200(A+1)" (review 2026-11-30 l. 67 vs the p48-53 audit) is verified.
