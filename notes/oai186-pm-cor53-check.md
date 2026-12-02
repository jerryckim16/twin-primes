# Rung 186: Polymath8a [15] Lemma 5.2 / Corollary 5.3 and input (1.4), as used by [8] App. A.4.2 and A.5

2026-12-02, helper agent. Status of [8]: **Claimed (preprint)**. Nothing here changes the project's bound. 186 stays
**not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open. Audited (fresh context) 2 Dec 2026: see "Audit" below.

**Verdict.** No ERROR or GAP in [8] or [15] at this point. [8] cites [15] Cor 5.3 explicitly once (p. 35), for one
thing: removing the exceptional moduli (5.8) and moving the primes ≤ D0 from q to r, which gives "q0 = 1 or q0 > D0".
(It also enters indirectly, inside cited inputs: [2] Lem 3 for A.5, and [15] Thm 2.8(ii),(iv) for A.4.2's larger-γ
range, p. 36; audit U1.) That explicit use is
**proved here [P]**, and it is **elementary**: Lemma 5.2 needs only Σ τ ≪ D log x and a Markov count. The
per-modulus "trivial bound" that Cor 5.3 takes from (1.4) (Shiu) follows from the project's Prop E with k = 3,
because [8]'s moduli satisfy d ≤ x^θ with θ < 4/7 < 2/3. So Shiu is **not needed** for the exceptional-moduli step
of A.4.2 and A.5 (nor, by `notes/oai186-lemmasA1-A2-check.md`, for Lemma A.1, which both cite). It is not removed
from the deep inputs these proofs also cite ([15] Thm 2.8, whose §5 proof uses Cor 5.3 and Lemma 1.3 again; audit
U1). (1.4) in its full stated range (q up to y) stays **[Cl]**, but [8] does not use that range here. We found 3
TERSE points and 2 FORM points, and no MISPRINT.

## Audit (fresh context, 2 Dec 2026)

Both PDFs re-downloaded into a fresh empty directory `/tmp/claude-0/aud72-cor53/` (not committed); SHA-256
`456f05e0…0b930` ([8]) and `f4b4556f…b65c` ([15]) match. Read in `pdftotext -layout`: [8] pp. 6-13, 31-32, 35-37;
[15] pp. 5-8, 12, 19-20, 38, 42-45, 48-49, 52-53; [8] and [15] grepped for every citation of Cor 5.3, §5.3, Lemma
1.3, (1.4), Shiu, Lemma A.1, Thm 2.8, [19, Lem], [2, Lem]. Every quotation in the card matches the source verbatim
(up to extraction of symbols), and every page number checks except U6. The script was re-run with
`/usr/bin/python3 -I`: 26 checks, 0 FAIL, output identical to the stored `.out` except runtime.
Re-derivation R1-R12 re-checked line by line: R2's Markov count, R6's exponent B = 2C2 + 2^{6m}, R7's
x(log x)^{B+3/2−A'/2} and R10's log x ≥ ε^{−3} are right; Prop E with k = 3 gives exactly the needed per-modulus
bound (no τ(d) in the mass term, τ(d)/d in the mean term) for primitive classes, which is all [8] uses (fixed
primitive class mod P_I, (2.5) p. 7; the mean term runs over all reduced classes and uses Prop E at q = 1). The
moduli range is right: (2.5) gives q ≤ x^{1/2+2ω−ε}, (2.14) gives ω < 1/72, (2.17) gives ω < 1/28.

| # | Class | Location | Finding | Fix applied |
|---|---|---|---|---|
| U1 | OVERSTATEMENT | Verdict; "What [8] uses"; Classification (consequence for `drafts/186-check.md`) | "[8] uses [15] Cor 5.3 for one thing only" and "Shiu is not needed for A.4.2 or A.5" hold for [8]'s *explicit* text only. A.4.2 also uses "the sums Σ1, ..., Σ6 ... of [19, Lems. 3–9]" (p. 35; [19] not opened) and, for larger γ, "[15, Thm. 2.8(ii),(iv)]" (p. 36), whose proof (Thm 5.1, §5.3) applies Cor 5.3 and Lemma 1.3 (pp. 43, 49, 53). These are deep inputs kept as [Cl]; the Cor 5.3 step inside them has the same range (d ⪅ x^{1/2+2ϖ}, primitive a mod P_I), so Prop E would cover that step too, but the other (1.4)/Lemma 1.3 uses inside them were not checked | Verdict, "What [8] uses" and the consequence bullet scoped to the explicit exceptional-moduli step; indirect routes listed |
| U2 | GAP (coverage; no [P] claim affected) | R9-R11; Classification "covers every use in [8] A.4.2 and A.5" | The move of small primes, the window and the density were re-derived only for A.4.2's (A.10). A.5 needs the same move inside [2] Lem 3 (window x^{−δ−O(ε)}N ≪ R ≪ x^{−2ε}N, p. 37). It goes through: for i = 1, (j,k) = (0,0), so no density of q, r is needed (`notes/oai186-baker-irving-L3-check.md`, L0), and R10's computation is unchanged | Row R13 added |
| U3 | SLIP | H7, F1 | "[8]'s D runs ... to x^{1/2+2ω+ε}. This is outside [15]'s (5.6) at both ends". The moduli of E_r satisfy q ≤ x^{1/2+2ω−ε} ((2.5), p. 7); the "+ε" in (A.10) is a loose dyadic bound. Only the lower end x^{1/2−ε} is outside (5.6) | H7, F1 corrected |
| U4 | SLIP | H8, F1 | "Thm 5.1 (p. 38) lists i ∈ {1, 2, 4}": Thm 5.1 says "let i ≥ 1 be fixed", and §5.3 (p. 42) takes "ϖ, δ, σ, I, i, a, M, N, α, β ... as in Theorem 5.1". Only the hypotheses (i)-(iv) restrict i to {1, 2, 4}. So i = 3 is inside Cor 5.3's setting; what is outside is that none of (i)-(iv) holds, and Cor 5.3's proof uses none of them | H8, F1 corrected |
| U5 | SLIP | "What [15] states", p. 44 bullet; R11 | The quotation "by Lemma 2.10(0), (i)" is attached to (5.11); in [15] it justifies q ∈ D^{(j)}(sx^δ), r ∈ D^{(k)}(sx^δ), not the window. R11's inclusion D(cx^{δ0}) ⊆ D(x^δ) is Lemma 2.10(0) (monotonicity), which R11 did not cite ([8] p. 35 cites only (i); immediate) | Bullet and R11 corrected |
| U6 | SLIP | Sources ([8] pages); H2 | "p. 32 (Lemma A.2, (A.3))": Lemma A.1 and Lemma A.2 with (A.2) are on p. 31, (A.3) and "In the dispersion reduction of [15, §5.3]" on p. 32. H2 quotes "q ≤ x^{1/2+2ω−ε}" as A.5's; A.5's display (p. 37) has RQ ≪ x^{1/2+2ω+O(ε)}, the −ε bound is (2.5) on p. 7 | Pages and attribution corrected |
| U7 | STYLE | R4, R7 | R4's condition "X^{1/3} ≤ X/d" should be X^{1/3} ≤ K/d (K ≍ X the support length). R7's Σ τ² ≪ D log³x is the classical bound; the elementary route needs only (1+log 2D)^4 (LWW Step 2), which changes nothing since A' is free | R4, R7 reworded |
| U8 | STYLE | "Script", weak checks | Besides E1, B2 (max ratio 1.2·10^{−3}) and B4 (2.8·10^{−7}) are very slack; A2 checks the Dirichlet identity Σ τ = Σ⌊y/e⌋, not the bound ≤ y(1+log y) used in R2; D1/D2 check exponent arithmetic on the card's reading of [8] (re-read here: correct). B2N (take d = (a,q)) and B3N are trivially true controls (B3N already labelled). The meaningful data-sensitive controls are A1N, B1N, C2N, C3N | "Weak checks" extended |
| U9 | STYLE | Header | "Not yet audited" | Updated |

Counts: 0 ERROR, 1 GAP (coverage, closed), 1 OVERSTATEMENT, 4 SLIP, 3 STYLE. **The verdict stands** as rescoped
(U1): no ERROR or GAP in [8] or [15] at this point; the explicit Cor 5.3 step of A.4.2 and A.5 is [P] and elementary
via Prop E with k = 3. Nothing here changes any bound.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact); **[Cl]** claimed in a source, proof not checked here; **[O]** open.
Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

## Sources

Fetched with curl on 2 Dec 2026, each into its own new empty directory under `/tmp/claude-0/h72-cor53/`. Text was
extracted with `pdftotext -layout`. Key pages were also rendered with `pdftoppm -r 110` and read as images.
No source failed to open.
- [8] OpenAI, short_gaps.pdf, https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf, in
  `s8.djdd/`. SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (matches). Read: pp. 6-7
  (Defs 2.5-2.9, (2.5), Prop 2.11), pp. 10-11 (Props 2.15-2.18, (2.14), Lemma 2.20, (2.17)), p. 12 (ω = 253/20000),
  pp. 31-32 (Lemma A.1 and Lemma A.2 with (A.2) on p. 31; (A.3) on p. 32; page corrected by audit U6), p. 35 (A.4.2; image), p. 37 (A.5). We also grepped the whole text for "Cor. 5.3", "§5",
  "Lem. 5", "Lem. 1.3", "D0", "q0", "exceptional" and "Shiu".
- [15] D.H.J. Polymath, **"New equidistribution estimates of Zhang type"** (title checked on p. 1 of the PDF),
  arXiv:1402.0811v3, https://arxiv.org/pdf/1402.0811v3, in `s15.ugZh/`. SHA-256
  `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (matches). Read: Def 1.2 (p. 5, asymptotic
  notation), Lemma 1.3 with (1.2)-(1.4) and its proof (pp. 6-7; p. 6 as an image), Def 2.1 (p. 8), Lemma 2.10 (p. 12),
  Thm 5.1 (p. 38), (5.5)-(5.6) (p. 42), (5.7)-(5.8), Lemma 5.2, Cor 5.3 (p. 43; image), (5.9)-(5.11) (p. 44),
  (5.12)-(5.15) (p. 45), p. 48 (the q0 dichotomy) and p. 49 (Σ'_0).
- Shiu [18] of [8] (= [48] of [15]): **not opened**. Already listed in `notes/sources-needed.md`. Below it is used
  only as [Cl], and nothing needs it.

## What [8] uses (every place found) [Lit]

[8] cites Cor 5.3 by name exactly once, on p. 35.
- **p. 35, A.4.2** (proof of Prop 2.18, E3 on triply dense moduli): "Strong order-three density with orientation
  (1, 1) factors each modulus as qr, with both factors singly x^{δ0}-dense and x^{−δ0−3ε}N ≤ r ≤ x^{−3ε}N. By [15,
  §5.3, Cor. 5.3] and Lemma A.1, discard moduli whose part on primes at most D0 = exp((log x)^{1/3}) exceeds
  exp((log x)^{2/3}), and move the remaining such primes from q to r. The transferred factor is c = x^{o(1)}; [15,
  Lem. 2.10(i)] makes both factors singly cx^{δ0}-dense, hence x^δ-dense. Dyadic subdivision gives (A.10)
  x^{−δ−4ε}N ≪ R0 ≪ x^{−2ε}N, x^{1/2−ε} ≪ R0Q ≪ x^{1/2+2ω+ε}. Proposition 2.15 covers smaller moduli. After the
  dispersion square, put q^(i) = q0qi with q0 = (q^(1), q^(2)). Every q0 > 1 exceeds D0; Lemma A.2 applies ..."
  The first sentence of the proof is "Write ω0, δ0 for the given parameters and enlarge them to ω, δ preserving
  (2.14). Choose 0 < ε < 10^{−100}δ sufficiently small."
- **p. 37, A.5** (first assertion of Lemma 2.20): "Apply [2, Lem. 3, (2.3)–(2.4)], using Proposition 2.15 below
  x^{1/2−ε} and Lemmas A.1 and A.2 for the exceptional and zero-frequency terms." Cor 5.3 is not named here. It comes
  in through [2]'s "follow [15, §5.3] until (5.28)" (`notes/oai186-baker-irving-L3-check.md`, L0, T2).
- **p. 32, Lemma A.2 / (A.3)**: "In the dispersion reduction of [15, §5.3] ... D0 := exp((log x)^{1/3})"; the proof
  uses "harmonic summation over q0 ≥ D0". This is where the q0 dichotomy is consumed (checked in
  `notes/oai186-lemmasA1-A2-check.md`).
- **Indirect routes (audit U1).** A.4.2 also runs "the sums Σ1, . . . , Σ6 and parameter partitions of [19, Lems.
  3–9]" (p. 35; [19] not opened) and, for larger γ, "[15, Thm. 2.8(ii),(iv)]" (p. 36), whose proof via Thm 5.1 and
  §5.3 applies Cor 5.3 itself and Lemma 1.3 again (pp. 43, 49, 53). These stay deep inputs; this card covers only
  the explicit step.
- Neither A.4.2 nor A.5 cites (1.4) directly. Lemma 1.3 is cited directly only on p. 7 ((ii)), p. 8 (unspecified)
  and p. 31 ((i), (ii)), all outside this card.

## What [15] states [Lit]

- **(1.4)** (p. 6, Lemma 1.3(iii)): Σ_{d≤y, d≡a (q)} τ^C(d) ≪ (y/q)τ^{O(1)}(q)log^{O(1)}x + x^{o(1)}. This holds for
  fixed C > 0, any residue class a (q) (not necessarily primitive), and y > 1 of polynomial size. Proof (p. 7): reduce
  to a primitive class by (1.2); the case q > y is trivial by (1.2); otherwise apply "the Brun-Titchmarsh inequality
  for multiplicative functions (see [48] or [1])".
- **(5.7)-(5.8)** (p. 43): D0 := exp(log^{1/3}x). E(D) is the set of d ∈ [D, 2D] with Π_{p|d, p≤D0} p > exp(log^{2/3}x).
- **Lemma 5.2**: for fixed A > 0 and D obeying (5.6) (x^{1/2} ⪅ D ⪅ x^{1/2+2ϖ}), |E(D)| ≪ D log^{−A}x.
- **Cor 5.3**: Σ_{d∈D_I^(i)(x^δ), d∈E(D)} |Δ(α⋆β; a (d))| ≪ x log^{−A}x for every fixed A > 0, in the setting of
  Thm 5.1. Proof: "From (1.4) we derive the trivial bound |Δ(α⋆β; a (d))| ≪ xD^{−1}τ(d)^{O(1)}log^{O(1)}x for every
  d ≍ D". Then Cauchy-Schwarz, "by Lemma 5.2 and (1.3)".
- **p. 44**: s := Π_{p|d, p≤D0} p ⪅ 1. "Replacing q by q/(q,s) and r by r(q,s)" makes q free of primes ≤ D0, with
  (5.11) x^{−3ε−δ}N ⪅ r ⪅ x^{−3ε}N; then "By Lemma 2.10(0), (i)" q ∈ D^{(j)}(sx^δ), r ∈ D^{(k)}(sx^δ) (the citation
  is for the density, not the window; audit U5).
- **p. 48**: "since q1, q2 have no prime factor less than D0, we have either q0 = 1 or q0 ≥ D0".

## Re-derivation

| # | Step | Argument | Status |
|---|---|---|---|
| R1 | (5.8) ⇒ ω_{≤D0}(d) > log^{1/3}x ⇒ τ(d) ≥ 2^{log^{1/3}x} | exp(log^{2/3}x) = D0^{log^{1/3}x}, and each prime factor counted is ≤ D0 (strict ">" matters) | [P] [C: A1; NEG A1N] |
| R2 | Lemma 5.2 | #{d ∈ [D,2D]: τ(d) ≥ κ} ≤ κ^{−1}Σ_{d≤2D}τ(d) ≤ κ^{−1}·2D(1 + log 2D) (Dirichlet). With κ = 2^{log^{1/3}x} > (log x)^{A+1} for large x, this is ≪ D log^{−A}x. **The lower end of (5.6) is never used.** Any D ≤ x^{O(1)} works | [P] [C: A2, A3] |
| R3 | Pointwise \|α⋆β\| ≤ τ^{1+2C1}(log x)^{2C2} | τ(a), τ(b) ≤ τ(ab), and the sum has τ(n) terms | [P] [C: B1; NEG B1N] |
| R4 | Mass term: Σ_{n≡a(d), n≍x} τ(n)^m ≪ (x/d)(log x)^{B_m} | Option (a): (1.4), which needs x^{o(1)} ≤ x/D, true since D ≤ x^{4/7}. That route is [Cl] (Shiu). Option (b): Prop E (`notes/oai186-lemmasA1-A2-check.md`) with k = 3, which needs (a,d) = 1 and X^{1/3} ≤ K/d (K ≍ X the support length), i.e. d ≪ X^{2/3}. That route gives 2^{5m}(1+log X)^{2^{6m}}·2X/d with no τ(d) factor | (a) [Cl]; **(b) [P]** [C: B2, B2b, B4; NEG B2N] |
| R5 | Mean term: φ(d)^{−1}Σ_{(n,d)=1}\|α⋆β\| ≤ (τ(d)/d)·x(log x)^{O(1)} | q/φ(q) ≤ 2^{ω(q)} ≤ τ(q), together with (1.3) (or Prop E at q = 1). [15] says only "from (1.4)" (TERSE 1) | [P] [C: B3; NEG B3N] |
| R6 | Trivial bound \|Δ(α⋆β; a(d))\| ≪ xD^{−1}τ(d)(log x)^{B} for d ≍ D | R3 + R4(b) + R5, where B = 2C2 + 2^{6m} and m = ⌈1 + 2C1⌉ depend only on the coefficient bounds | [P] [C: B4, E0, E1] |
| R7 | Cor 5.3 | Σ_{d∈E(D)} τ(d) ≤ \|E(D)\|^{1/2}(Σ_{D≤d≤2D}τ²)^{1/2} ≪ (D log^{−A'}x)^{1/2}(D log³x)^{1/2} (classical; elementarily Σ_{d≤2D}τ² ≤ 2D(1+log 2D)^4 by LWW Step 2, equally good since A' is free). This gives x(log x)^{B+3/2−A'/2}. A' is free in R2 and B does not depend on it, so the bound is ≪ x log^{−A}x. The density condition d ∈ D_I^(i) is never used: the bound holds for every subset of E(D) | [P] [C: E2, E3] |
| R8 | Summing over dyadic D | There are O(log x) blocks, and A is arbitrary | [P] |
| R9 | Move of the small primes | d squarefree (d \| P_I), d ∉ E(D), c := Π_{p\|q, p≤D0} p ≤ s ≤ exp(log^{2/3}x) = x^{o(1)}. Then q' = q/c is D0-rough, r' = rc, and q'r' = d is unchanged | [P] [C: C1] |
| R10 | Window after the move | r' ≤ x^{−3ε}N·exp(log^{2/3}x) ≤ x^{−2ε}N once log x ≥ ε^{−3}. Also r' ≥ r ≥ x^{−δ0−3ε}N ≥ x^{−δ−4ε}N. Together these give (A.10) | [P] [C: D4] (bookkeeping) |
| R11 | Density after the move | [15] Lemma 2.10(i) [Lit, p. 12]: a divisor m of n ∈ D(y) lies in D(y·n/m), and a multiple l lies in D(y·l/n). So q', r' ∈ D(c x^{δ0}) ⊆ D(x^δ) once c ≤ x^{δ−δ0}; the inclusion is Lemma 2.10(0) (monotonicity; audit U5). This needs δ > δ0, which is possible because (2.14) is open | [P] [C: C3, D3; NEG C3N] |
| R12 | q0 dichotomy | q^(1), q^(2) are D0-rough, so every prime factor of q0 is > D0. Hence q0 = 1 or q0 > D0 (strict; [15] writes ≥) | [P] [C: C2; NEG C2N] |
| R13 | Same move in A.5 (added by audit U2) | A.5 runs [2] Lem 3, i.e. [15] §5.3 with i = 1, window x^{−δ−O(ε)}N ≪ R ≪ x^{−2ε}N (p. 37). For i = 1, (j,k) = (0,0), so q, r need no density (`notes/oai186-baker-irving-L3-check.md`, L0); R9, R10 (with exp(log^{2/3}x) ≤ x^ε) and R12 apply verbatim | [P] |

**Prop E (from `notes/oai186-lemmasA1-A2-check.md`, [P], audited 1 Dec).** For an integer interval I ⊆ [1, X] with K
elements, (a, q) = 1 and m, k ≥ 1:
Σ_{n∈I, n≡a(q)} τ(n)^m ≤ 2^{m(2k−1)}Σ_{d^k≤X,(d,q)=1} τ(d)^{2km}(⌊K/(dq)⌋ + 1) ≤ 2^{m(2k−1)}(1+log X)^{2^{2km}}(K/q + X^{1/k}).
Its log power is far worse than Shiu's. This does not matter here: R7 has a free A'.

## Hypothesis check for [8]'s parameters (exact)

| # | What the proof needs | [8] | Check | Status |
|---|---|---|---|---|
| H1 | d ≤ x^θ with θ < 2/3 (Prop E, k = 3) | A.4.2: (2.14) 72ω + 24δ < 1 ⇒ ω < 1/72; (A.10) R0Q ≪ x^{1/2+2ω+ε}, ε < 10^{−100}δ. Sup θ = 19/36 + 10^{−100}/24 | margin ≥ 5/36 − 10^{−100}/24 [C: D1] | OK |
| H2 | same | A.5: (2.17) 4σ + 28ω + 8δ < 1 ⇒ ω < 1/28; q ≤ x^{1/2+2ω−ε} by (2.5) (p. 7; A.5's display p. 37 has RQ ≪ x^{1/2+2ω+O(ε)}), sup θ = 4/7. Prop 2.22's numbers: θ = 0.5253 | margin 2/21 [C: D1, D2]; k = 2 fails at 0.5253 [NEG D2N] | OK |
| H3 | (a, d) = 1 | [8] (2.5): one fixed primitive class a mod P_I, d \| P_I | [C: B2b; NEG B2N] | OK |
| H4 | α⋆β pointwise τ^{O(1)}log^{O(1)}, support ≍ x | Prop 2.18: α, β coefficient sequences, MN ≍ x. Lemma 2.20: α coefficient, β smooth (a coefficient sequence) | Defs 2.6, 2.8 [Lit]; R3 | OK |
| H5 | d squarefree (so "part on primes ≤ D0" = s(d)) | d \| P_I | [Lit] | OK |
| H6 | δ > δ0 strictly (R11) | "enlarge them to ω, δ preserving (2.14)" (p. 35); p. 7: "Whenever the parameter inequalities are strict, we may first increase ω and δ slightly" | [C: D3] | OK (F2) |
| H7 | D range | [8]'s D runs from x^{1/2−ε} to x^{1/2+2ω−ε} ((2.5); (A.10)'s x^{1/2+2ω+ε} is a loose dyadic bound). This is **outside** [15]'s (5.6) at the lower end by x^{−ε} only (corrected by audit U3), but R2 and R7 use no lower bound on D, and the upper bound is H1 | [P] | OK (F1) |
| H8 | Setting "as in Thm 5.1" | Thm 5.1 (p. 38) takes any fixed i ≥ 1, and only its hypotheses (i)-(iv) have i ∈ {1, 2, 4} (corrected by audit U4); [8] A.4.2 has order three (E3), so i = 3 is in the setting but under none of (i)-(iv). Cor 5.3's proof uses neither those hypotheses nor any density (R7) | [P] | OK (F1) |

## Findings

| # | Class | Where | Finding |
|---|---|---|---|
| T1 | TERSE ([15]) | p. 43, proof of Cor 5.3 | "From (1.4) we derive the trivial bound". The mean term of Δ also needs (1.3) and d/φ(d) ≤ τ(d) (R5). The x^{o(1)} of (1.4) must also be absorbed, which needs D ≤ x^{1−η}; that holds by (5.6). Harmless |
| T2 | TERSE ([15]) | p. 7, proof of (1.4) | The sketch covers q > y by (1.2) and q ≤ y by "Brun-Titchmarsh for multiplicative functions". It does not say how the range y^{1−ε} < q ≤ y is handled. Shiu-type bounds are usually stated for q ≤ y^{1−ε}, but we did not open [48], so this is unverified. Under [15] Def 1.2 the x^{o(1)} term can absorb that range if ε = ε(x) → 0 slowly, provided Shiu's constant grows slowly enough in ε. That last point is not verified, so (1.4) in its full range stays [Cl]. **[8] does not need that range** (H1, H2: q ≤ x^{4/7}) |
| T3 | TERSE ([8]) | p. 35, "By [15, §5.3, Cor. 5.3] and Lemma A.1" | Cor 5.3 is self-contained relative to (1.4). Lemma A.1's bounds (Σ\|v\|² ≪ N(log x)^C, x^ε(N/q+1)) cannot replace (1.4): x^ε loses against a log-power saving. So "and Lemma A.1" is at most redundant. This confirms finding 6 / audit A2 of `notes/oai186-lemmasA1-A2-check.md` for p. 35 (not re-counted). Likewise A.5's "Lemmas A.1 and A.2 for the exceptional ... terms" (p. 37) needs Cor 5.3 (BI-L3 card T2) |
| F1 | FORM ([8] vs [15]) | p. 35 | Cor 5.3 is applied outside its literal hypotheses: D from x^{1/2−ε} (not ⪆ x^{1/2}; the upper end x^{1/2+2ω−ε} is inside (5.6), audit U3), and on order-three moduli, for which none of Thm 5.1's cases (i)-(iv) holds (i = 3 itself is allowed by the setting, audit U4). The proof (R2, R7) uses neither the D range below x^{2/3} nor the density, so the use is valid [P] |
| F2 | FORM ([8]) | p. 35 | "Hence x^δ-dense" needs δ > δ0 strictly (R11, NEG C3N). "Enlarge" must therefore be read as strict. That is possible because (2.14) is open, and p. 7 says so |
| OK | – | [8] p. 35 "Every q0 > 1 exceeds D0"; [15] p. 48 "q0 = 1 or q0 ≥ D0" | Both correct (R12). [8]'s strict form is the sharper one |

Counts: 12 re-derivation steps, 8 hypothesis items. Findings: 0 ERROR, 0 GAP, 0 MISPRINT, 3 TERSE (T1, T2 in [15]; T3
in [8], already known), 2 FORM.

## Classification and labels

- [15] Lemma 5.2: **[P]**, elementary, for every D of polynomial size.
- [15] Cor 5.3, in the range D ≤ x^{θ} with θ < 2/3 (for any fixed θ < 1, take k the least integer with 1/k < 1 − θ): **[P]**, elementary,
  via Prop E. This covers the explicit exceptional-moduli step of [8] A.4.2 (p. 35) and A.5 (via [2] Lem 3; R13).
- [15] (1.4) as stated (all q ≤ y, any class): **[Cl]** (Shiu [48], not opened). It is not needed for this card.
- The move of small primes, the window (A.10) and the density after the move: **[P]**, relative to [15] Lemma
  2.10(i) [Lit]. Lemma 2.10(i) was checked in `notes/oai186-dense-div-check.md` and re-tested here for i = 1 [C: C3].
- "q0 = 1 or q0 > D0": **[P]**.
- Consequence for `notes/drafts/186-check.md` §4: "[15] Cor 5.3 / Shiu" can leave the deep-input list as the
  exceptional-moduli step of A.4.2 and A.5 (scoped by audit U1: the same step and other Lemma 1.3 uses inside the
  deep input [15] Thm 2.8, used for A.4.2's larger γ, stay with that input). Shiu remains Claimed only for (1.4) in full range and for [15]-internal uses not located here (cf. A1-A2
  card, audit A1).

**First unresolved implication (this chain).** None remains inside Cor 5.3 as [8] uses it. The next items are:
- the remaining deep inputs of the A.4.2/A.5 chain: Bombieri-Vinogradov ([8] Prop 2.15, [15] Thm 2.9) and [15]
  Cor 4.16 / Lemma 4.9 / Weil;
- separately, [2] Lemma 5 via [8] footnote 4 (p. 13: "The nonsmooth factor in [2, Lem. 5], invoked by [19, Lem.
  18(I)], must satisfy Siegel–Walfisz ... Lemma A.8 proves the property"). **Not done here** (time).

## Script

`code/oai186_pm_cor53_check.py` (`/usr/bin/python3 -I`, standard library, seed 20261202), output
`code/oai186_pm_cor53_check.out`: **26 checks (19 positive, 7 negative controls), 0 FAIL; 9 s.** All verdicts are
exact (integers, Fractions). The printed max ratios are floats, for display only.
- Part A (Lemma 5.2): A1 tests R1 on all d ≤ 2·10^5 for six D0 and t ≤ 3. A2 tests the Markov count on model E(D).
  A3 gives the exact threshold u0(A) beyond which 2^u ≥ u^{3(A+1)}.
- Part B (trivial bound): B1 checks (τ^c⋆τ^c) ≤ τ^{1+2c} for n ≤ 10^5. B2 and B2b check Prop E at k = 3 for q ≤ X^{2/3}
  (210 random cases). B3 checks q/φ(q) ≤ τ(q). B4 checks the exact max_a |Δ(τ^m 1_I; a(q))| against the Prop E bound
  on I = [10^5, 2·10^5].
- Part C: C1 is the move of small primes (2.7·10^5 factorizations). C2 is the q0 dichotomy (1.3·10^6 pairs). C3 is
  [15] Lemma 2.10(i) for single density, exhaustive for n ≤ 3000.
- Part D: [8]'s exponents (D1, D2), openness of (2.14) (D3), and the window (D4).
- Part E: a model Cor 5.3 assembly with a genuine signed α⋆β, D0 = 7, threshold 35, d | P_I and a fixed primitive a0.
- Negative controls, data-sensitive: A1N ("≥" in (5.8)), B1N (exponent 2c), B2N (non-primitive class: the step
  "(d,q) = 1 is forced" fails), C2N (no move: 1 < q0 ≤ D0 occurs), C3N (no density loss factor: fails both ways).
  Exponent control: D2N (k = 2 fails at θ = 0.5253). Trivial control: B3N (φ(q) ≥ q is false for every q ≥ 2).
- Weak checks:
  - D4 and A3 are bookkeeping of exact inequalities.
  - E1's bound is about 10^{22} times the actual value, so it tests the bookkeeping only. No asymptotic statement is
    tested numerically.
  - B2 (max ratio 1.2·10^{−3}) and B4 (2.8·10^{−7}) are also very slack; A2 checks the Dirichlet identity, not the bound
    Σ_{d≤y}τ ≤ y(1+log y) used in R2; D1/D2 check exponent arithmetic on the card's reading of [8] (audit U8).
  - B2N is trivially satisfiable (d = (a,q)); the data-sensitive controls are A1N, B1N, C2N, C3N (audit U8).
  - Prop E for non-primitive classes was **not** refuted on data (exploration: ratio ≤ 0.24, because of the slack
    2^{m(2k−1)}). So B2N refutes a proof step, not the inequality.

## Not checked

- Shiu [18]/[48] (not opened); (1.4) for q near y.
- [15]-internal uses of (1.4) other than Cor 5.3 (e.g. p. 49's ℓ-sum, which [8] avoids via Lemma A.2; Lemma 3.4(iii)).
- [2] Lemma 5 via [8] footnote 4: skipped for time.
