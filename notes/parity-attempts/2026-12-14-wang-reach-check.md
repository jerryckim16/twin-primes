# Route card: Wang's Remark 6.17 reach claims vs our LWW cards (parity queue P1, 14 Dec 2026)

Session 107 (research run, 14 Dec 2026; helper card). Queue item P1 of notes/reviews/2026-12-14.md §4. One run.

**Classification: conditional (agreement on both exponents; success criterion met).** Wang's caps c < 1/5 ("as written")
and c < 1/4 ("within the framework") follow from LWW's displays as read here. They measure the roughness of p+2, not K,
but they sit in the same constraint system as our K_0 card, and the two are consistent. **First unresolved implication:**
that inserting 1[P^-(p+2) > z] really reaches these caps. This needs Wang's claim that "the Type I sums and the weight
insertion extend as long as z <= e^{L^{1-eps}}", plus a weight-removal step at precision L^{-c}. Neither Wang nor our
cards prove it. Nothing here bears on twin-prime existence: twins are K = 0, and the twin prime conjecture is open.

## Criteria (stated before working)
- **Success:** a table of matched quantities, with either agreement or a discrepancy located to one equation.
- **No-go:** the quantities cannot be compared without more than 1 run of reconciliation. Then one README sentence and stop.

## Sources opened (this run)
- **Wang v1.3:** Zenodo record 23736249 (version "1.3", created 2026-10-28; concept DOI 10.5281/zenodo.23687596), CC-BY-4.0.
  - Files fetched through the API into a new empty dir `scratchpad/wangP1/dl/`: `latex_source.zip` (md5 321309fb…, as
    listed by the API) and the PDF (md5 8b1e43e3…). No code was run.
  - Read in the source: `main.tex` Remark `rem:lww-ceiling` (PDF p. 27, printed **Remark 6.17**), Table `tab:ceiling`
    (LWW row), the intro sentence (main.tex l. 118) and the `LWW26` bibitem (= arXiv:2610.20242, no version given).
- **LWW:** arXiv:2610.20242v2, fetched fresh into `scratchpad/wangP1/lww/`. Its SHA-256 7ac34131…2423d000 matches all
  earlier cards. Read with pdftotext: p. 4 ((2.1): Z = exp(L^{0.24})); p. 6 (Rankin step with log Z); p. 7 ((2.12)); pp. 15-17 (the (a,h) > 1 removal
  and (4.11), which use a_i > 1/10); p. 18 (J); p. 27 (R = ⌈L^{1/2}/2⌉, in §4.3); p. 30 ((4.66) context, log(d0 Y) =
  O_K(L^{0.21})); pp. 34-35 ((4.84)-(4.87): S <= exp(O(L^{0.98})), needed for S^4 min{d0YM,N}^{-1/100} << x^{-cδ}); p. 40
  (log(R d0 Y) <= O(log L) + 2K(J+1)L^{0.2}); pp. 43-45 (truncation B = ⌈L^{3/4}⌉, (4.115) (C_K R)^B/B! << exp(-cL^{3/4}),
  and the p. 45 count exp(O_K(L^{0.71})) vs exp(-cL^{3/4})); p. 55 ((4.138)); p. 58; p. 64 (k < exp(L^{1/10}) < Z).
- **Our cards:** 2026-11-30-lww-minimal-K.md (attempt A, with its audit), 2026-11-25-lww-p55-58-emem(-audit).md,
  2026-11-21-lww-main-term.md, 2026-11-20-lww-orbit-test.md, notes/lww-check-report.md, notes/sources-lww26.md,
  notes/lit-wang-zenodo-2026.md, script output code/parity/lww_K0_check.out (not re-run).

## What Remark 6.17 claims (Literature, read in the source; Wang labels it analysis, not a theorem)
- **Mechanism:** W forces mn+2 to have a prime in each of K ranges P_i = (e^{L^{a_i}}, e^{2L^{a_i}}], 1/10 < a_i < 1/5.
  Then μ(ah) = (-1)^K μ(h), and Cauchy-Schwarz in h removes μ. Wang omits (a,h) = 1, as already noted.
- **Bounded parameter:** the roughness z of the *shifted value*, for the target μ(p+2)·1[P^-(p+2) > z]. It is **not**
  K, the number of prime sets, or the shift. The reach is z <= exp((log x)^c) = exp(L^c).
- **"As written": c < 1/5.** The stated reason is "the only binding constraint is that the ranges P_i lie above z".
- **"Within the same framework": c < 1/4.** The stated reason is "the moment bookkeeping of [LWW26, §4.3] (moments of
  order R ≍ L^{1/2}, all moduli of size x^{o(1)})". No derivation is displayed.
- **Cannot reach x^η:** for z = x^η we get a >= x^{Kη}, so K < 1/η, which destroys a = x^{o(1)}.
- Wang says "We have not verified their proof".

## Matched quantities
Notation: L = log x, θ = log J / log L (LWW: θ = 0.01), β = log B / log L (LWW: B = ⌈L^{3/4}⌉, so β = 3/4).

| quantity | Wang Rem. 6.17 | LWW v2 (source) | our cards | verdict |
|---|---|---|---|---|
| what c bounds | roughness z = exp(L^c) of p+2 | no rough target; Z = exp(L^{0.24}) is the roughness of m, n (2.1) | S39/S40 transfer, no rough target | different parameter from K, same constraint system |
| as-written cap | c < 1/5 | (2.12): a_K < 1/5; z <= min P_i needs c <= a_1 < a_K | a_K < 1/5 used throughout (main-term, orbit-test, sources-lww26 l. 108) | **agree** |
| framework cap | c < 1/4, from "R ≍ L^{1/2}, moduli x^{o(1)}" | p. 45: count exp(O(L^{1/2+θ+a_K})) must lose to the truncation gain exp(-cL^β) (4.115), so 1/2+θ+a_K < β. pp. 34-35: log S ≈ B·L^{a_K} <= O(L^{0.98}), so β+a_K <= 0.98 (< 1 for x^{o(1)}). Together: **a_K < 1/4 - θ/2** (0.24 - θ/2 with 0.98 literal) | minimal-K F2: "p. 45 ... needs θ < 0.05" at a_K = 0.2 is the same inequality with β = 3/4 fixed | **agree**; the cap is reached only as θ → 0 |
| (4.66) moment root (d0Y)^{1/(2R)} = O(1) | (part of "R ≍ L^{1/2}") | log(d0 Y) << L^{θ+a_K} <= R needs θ + a_K <= 1/2 | F2 states it | not binding (gives 1/2) |
| a_1 > 1/10 | quoted | used on pp. 15-17, 21-22, 61, 64 | quoted | not binding for c |
| K | "sufficiently large, fixed" | (4.135): K > 200(A+3) | K_0 = 1123 (Thm 1) / 1323 (transfer), honest, θ = 0.01 | **agree** (fixed K; void at x^η) |
| K_0 at reach c (Heuristic, this card) | — | same displays | A_Q > 2(1+a_K+c) (the rough target's main term is x L^{-c}); E0 > A_Q+2+θ+a_K; K > (2/θ)(E0+1). c → 1/5: **K_0 ≈ 1203**. c → 0.245 (θ = 0.01): **≈ 1248**. c → 1/4: θ → 0, so K_0 → ∞ | consistent; extends attempt A |

**Located derivation of Wang's 1/4 (Proved here, relative to LWW's displays).** Write a_K = log log(max P_K)/log L.
- p. 45: R(J+1) tuple primes, each from a set of size <= exp(2L^{a_K}), give exp(O(L^{1/2+θ+a_K})) configurations.
  This must be beaten by the truncation error exp(-B log(B/R)) of (4.115), which needs B > L^{1/2+θ+a_K}.
- pp. 34-35: the moduli S = abDq_1…q_k (k < B, q_ν ∈ ∪P_i) must satisfy S <= exp(O(L^{0.98})), so that the
  equidistribution error S^4 min{d0YM,N}^{-1/100} stays below x^{-cδ}. So B·L^{a_K} << L^{0.98}.
- Eliminating B gives 2a_K + θ < 0.48 (literal), or < 1/2 (any moduli x^{o(1)}). Since c <= a_1 < a_K, **c < 1/4 - θ/2 < 1/4**.
- Wang cites §4.3, where R is introduced (p. 27). The binding displays are in §4.5 (pp. 34-35, 43-45). This is a
  citation-precision point, not an error.

## Findings
1. **Agreement.** Both of Wang's exponents agree with LWW's displays read in the source:
   - c < 1/5 from (2.12);
   - c < 1/4 from p. 45 together with (4.84)-(4.87) and (4.115).
   - Strictly, the framework gives c < 1/4 - θ/2 with θ > 0 needed for fixed K. With LWW's literal L^{0.98}, the cap
     is 0.24 - θ/2. Wang's strict "< 1/4" covers all of these.
2. **Not the same quantity.**
   - Wang's c bounds the roughness of p+2. Our K_0 counts auxiliary prime sets.
   - They are linked through (a_K, θ): reach c <= a_1 < a_K < 1/4 - θ/2, and K_0 ≈ (2/θ)(A_op + 1).
   - So pushing c to 1/4 costs K_0 → ∞. At θ = 0.01, K_0 stays about 1.2 × 10^3 for every c up to 0.245 (Heuristic:
     it keeps the shape of every other step).
3. **Unchecked (Wang's claim, not ours):**
   - that the Type I sums and the weight insertion survive z <= e^{L^{1-ε}};
   - that the weight removal (Prop. 2.3, p. 70) keeps precision o(x L^{-c}).
   - Our main-term card uses "primes of a <= exp(2L^{0.2}) < Z" (S40 F1). At a_K > 0.24 that needs Z retuned; Z enters
     Prop. 2.2's proof only through a log Z = L^{0.24} factor and a Rankin bound exp(-cδ L^{0.76}) (p. 6), so a retune
     looks harmless, but it is unchecked.
4. **No error found in Wang's Remark 6.17 or in LWW** on this point. Two slips in our own notes (below).

## Corrections to our notes (proposed; README files not edited by this helper)
- notes/parity-attempts/README.md l. 57 says "Theorem 1 needs K > 1123 and the S39/S40 transfer K > 1323".
  notes/lit-wang-zenodo-2026.md l. 87 says "K > 1123".
  - The card and the script give **K_0 = 1123 / 1323**, the smallest admissible K (K > 1122 / K > 1322; .out l. 4, 6).
  - Fix: "needs K >= 1123 … K >= 1323". Off by one; the order of magnitude is unchanged.
- 2026-11-30-lww-minimal-K.md F2 says "J <= L^{0.05} with these R and a_i".
  - This holds only with LWW's truncation B = ⌈L^{3/4}⌉ held fixed.
  - Retuning B under pp. 34-35 allows θ < 0.48 - 2a_K = 0.08 (literal L^{0.98}), or 0.1.
  - The Heuristic row "J ~ L^{0.049}, K_0 = 272" is therefore not the largest J. Precision note only; the 10^3 headline
    and "never 1 or 2" stand.

## What this does NOT show
- It does not show that LWW's Theorem 1 holds, which is unrefereed. Our cards check it relative to standard inputs.
- It does not show that the rough extension reaches z = exp(L^c) for any c > 0.
- It shows nothing about Λ at the shifted point or about twins.
- Stop rule (review §4): P1 is closed. P2 is next. Nothing to promote.
