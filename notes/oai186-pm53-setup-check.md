# Rung 186: Polymath8a [15] §5.3 set-up, (5.19) to the Σ'_0 display (p. 49), as used by [8] App. A

2026-12-01, helper agent (Session 71). Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.
Audited 1 Dec 2026 (fresh context); see the block below.

## Audit (fresh context, 1 Dec 2026)

Adversarial re-check. [15] v3 re-fetched into `/tmp/claude-0/aud71-pm/pm/` (SHA-256 `f4b4556f...b65c`, matches), [8]
into `/tmp/claude-0/aud71-pm/oai/` (`456f05e0...0b930`, matches). Re-read [15] pp. 6-9 (Lemma 1.3, Defs 2.1, 2.2, 2.5),
pp. 29-31 (Lemma 4.9), pp. 38 (Thm 5.1), 44-49 (text; pp. 45, 47, 49 also as images), 50 (Thm 5.8 cases); [8] pp. 6-7,
10-11, 31-32, 35-37. Script re-run (`/usr/bin/python3 -I`, 18 s): now 45 checks, 0 failures, 14 controls (D2b, D2bN added).

Both MISPRINTs confirmed in the page images. M1: the Cauchy-Schwarz is over (r, m), m is the α-variable (scale M), and a
ψ_M at scale M cannot be ≥ 1 on supp β (scale N) unless M ≍ N, so "β" can only mean α. M2: in v3 Thm 5.1 (p. 38) and
Thm 5.8 (p. 50), cases (i)-(iii) carry N ≲ x^{1/2-2ϖ-c} and only (iv) carries N ≫ x^{1/2-2ϖ-c}; "For case (i)" must
be (iv). T1-T3 re-derived; T2 stands (the ℓ-progression has modulus rq0, and (1.4) gives the τ(rq0)^{O(1)} and
x^{o(1)} that the printed (1 + L/q0)log^{O(1)}x omits). [8]'s exponents E7 (A.9)-(A.10) and E9 (A.5) re-derived by hand:
correct. No ERROR found.

| # | Class | Location | Finding | Fix (applied) |
|---|---|---|---|---|
| B1 | SLIP | S2, H6, H8, S6 | The Cauchy-Schwarz step needs ψ_M **real and ≥ 0 everywhere** as well as ≥ 1 on supp α (otherwise Σψ_M\|Y\|² can be smaller than Σ_{supp α}\|Y\|²); the diagonal bound \|T\| ≤ Σ\|β\|²ψ_M(m)... uses it too. [15] Def 2.5(iii) and Lemma 4.9 allow complex ψ, so this is an unstated choice in [15] (harmless: take a real smooth bump 0 ≤ ψ ≤ 1 with ψ ≡ 1 on [c, C]) and was missing from the card | S2, H6, H8 reworded |
| B2 | OVERSTATEMENT | H5, P1 (A.5 part); H3 | P1 attributes a TERSE "[8] does not state RQ² ≪ x, which the diagonal T needs" to A.5 as well. A.5's dispersion is Baker-Irving [2, Lem. 3], not [15] §5.3, and [2] was not opened: whether its diagonal needs RQ² ≪ x (and whether its exceptional-set step gives q0 = 1 or q0 ≥ D0, H3) is unchecked. For A.4.2 P1 stands: [8] → [19] Lems. 3-9 → [19] Lemma 3 ("a summary of Lemmas 23, 26, 27") → Lemma 23 (a one-line citation of [15] §5.3, diagonal included), per `notes/oai186-stadlmann-L23-24-check.md` | P1 and H5 restricted to A.4.2; A.5 stated as "bound holds, need not checked ([2] unread)"; H3 notes A.5 |
| B3 | SLIP | U2, "What is NOT checked" | "[19] Lemmas 3-9, 23-25": [8] cites [19] Lems. 3-9, 4-8, 10-11, 13, 15-16 and App. Lem. 27, and Lemma 25 only as "[19, Appendix]" (p. 32); never 23-24 by number. The statement "[19] says Lemmas 23-24 are a summary of [15]'s journal pp. 2118-2125" sits next to "[19] ... Not opened here"; its source is the sibling card | U2 states the chain and cites the sibling card; "Next unresolved" updated (Lemmas 23-24 done there) |
| B4 | SLIP | T2(a) | "Q/L ≍ x^{1/2}/N": Q/L = QR/N ranges over [x^{1/2}/N, x^{1/2+2ϖ}/N]; the right relation is ≳. The conclusion (q0 > L occurs) is unaffected | Reworded |
| B5 | SLIP (label) | Inputs | [15] (1.4) is Shiu's Brun-Titchmarsh for multiplicative functions ([15] p. 7 proof cites [48]/[1]): a deep input, so **[Cl]**, not [Lit] (the A.1-A.2 card's Prop E proves it only for q ≤ y^{1-η}, primitive class). It is used only in T2's analysis of [15]'s printed route; the repaired route and [8]'s route use (1.3) and Σ\|β\|² only | Label changed |
| B6 | OVERSTATEMENT | Script section; D2 | "D2N shows that the D2 comparison is not vacuous": D2 computes X with `Cpred`, which for q0 = 1 reduces (5.23) mod 1, so X is b-independent by construction whatever the data; D2N concerns a different quantity (the q0 > 1 part) | New D2b: the directly enumerated m-count of (5.22) (`count_m`, no `Cpred`) is the same for all unit (b1, b2) when (q1, q2) = 1, 4252 cases; control D2bN: with q0 > 1 it varies (67 cases). D2 relabelled "structural" |
| B7 | STYLE | Script controls list | Some listed "data-sensitive" controls are trivially true: A3N (the "supp β" weight vanishes identically on supp α in the model, so any L > 0 fails), B4N (Σ1/[q1,q2] ≥ H_Y² > H_Y). B3 has a margin of ~4700 (87.9 vs 418176), so it is a sanity check; the counting content is B3b. E6, E8 compare constants/symbolic identities | Control list reworded; no verdict depends on them |
| B8 | STYLE | Header | "Not yet audited" | Updated |

Counts: 0 ERROR, 0 GAP, 2 OVERSTATEMENT, 4 SLIP, 2 STYLE. **Verdict:** the re-derivation (5.18) → Σ'_0 stands; M1, M2
are genuine misprints; T1-T3 stand; [8]'s Lemma A.2 route for Σ'_0 is correct. "No ERROR and no GAP" stands, with
P1 limited to A.4.2 (via [19] Lemma 23) and A.5's dependence on [2] Lemma 3 left open.

**Result.** The set-up is re-derived step by step below; every step holds, relative to the inputs listed. **No
ERROR and no GAP**, either in [15] §5.3 (pp. 44-49) or in [8]'s uses of it. Found: 2 MISPRINTs in [15], 3 TERSE
points in [15] (one sharpens finding 4 of `notes/oai186-lemmasA1-A2-check.md`), and 1 TERSE point in [8]. [8]'s
parameters satisfy every hypothesis the set-up needs, with a power of x to spare where one is needed (for A.5, whose
dispersion is [2]'s, H3 and the need for H5 are not checked; audit B2).

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed exactly by `code/oai186_pm53_setup_check.py` (check id given); **[Cl]** claimed in a source, proof
not checked here; **[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM / OK.

## Sources

Fetched with curl on 1 Dec 2026 into `/tmp/claude-0/s71-pm53/` (scratch; not in the repository). Text read with
`pdftotext -layout`. Pages with formulas were rendered (`pdftoppm -r 110`) and read as images. This matters:
pdftotext drops the overbars, so the extracted text of (5.20) looks as if the conjugates were missing. The images
show them.
- [15] D.H.J. Polymath, arXiv:1402.0811v3, https://arxiv.org/pdf/1402.0811v3. SHA-256
  `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (matches). Read: Lemma 1.3 (pp. 6-7), Def 2.1,
  Def 2.2, Def 2.5 (pp. 8-9), Lemma 4.9 and proof (pp. 29-32), Thm 5.1 (p. 38), §5.3 pp. 42-51 (through (5.31) and
  Remark 5.9). Images: pp. 45, 46, 47, 48, 49, 50.
- [8] OpenAI, short_gaps.pdf, https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf.
  SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (matches). Read (PDF pages): p. 4
  (Def 2.1), p. 6 (Defs 2.5-2.9: complex coefficient sequences), p. 7 ((2.5), E_r, D_I), pp. 10-11 (Props 2.16-2.18,
  Cor 2.19, Lemma 2.20), p. 13 (order-two example), pp. 31-32 (Lemmas A.1-A.2, (A.3)), p. 35 (A.4.2, (A.9)-(A.11)),
  pp. 36-37 (end of A.4, A.5). Images: pp. 31, 35.

## Where [8] relies on [15] §5.3 between (5.19) and Σ'_0 ([Lit])

| # | [8] location | What is taken |
|---|---|---|
| U1 | p. 32, Lemma A.2, (A.3) | "In the dispersion reduction of [15, §5.3] and [19, Appendix], the noncoprime zero-frequency contribution satisfies \|Σ'_0\| ≪ MN(log x)^C(1 + N/(RD0))"; proof: "Insert L ≍ N/R in [15, §5.3, preceding (5.26)]". So [8] uses the whole chain (5.19) → Σ_0 → Σ'_0 and only replaces the last bound. |
| U2 | p. 35, A.4.2 (proof of Prop 2.18) | The qr factorisation with x^{-δ0-3ε}N ≤ r ≤ x^{-3ε}N, moving the primes ≤ D0 from q to r ("[15, §5.3, Cor. 5.3]"), (A.10), "After the dispersion square, put q^(i) = q0 qi ... Every q0 > 1 exceeds D0; Lemma A.2 applies ... since R0/N ≪ x^{-2ε}", "H < 1 contributes nothing". The dispersion sums themselves are [19]'s: [8] cites [19] Lems. 3-9 (and 4-8, 10-11, 13, 15-16, App. Lem. 27), never 23-24 by number. [15] §5.3 enters through [19] Lemma 3 ("a summary of Lemmas 23, 26 and 27") and Lemma 23 (a one-line citation of [15] §5.3, diagonal included), as read in `notes/oai186-stadlmann-L23-24-check.md` (audit B3). |
| U3 | p. 37, A.5 (Lemma 2.20) | Baker-Irving [2, Lem. 3] dispersion with x^{-δ-O(ε)}N ≪ R ≪ x^{-2ε}N, RQ ≪ x^{1/2+2ω+O(ε)}, H = x^ε RQ²/(q0M), "Lemmas A.1 and A.2 for the exceptional and zero-frequency terms". |
| U4 | p. 10, Prop 2.16; p. 36, "larger γ" | [15] Thm 2.8(i),(ii),(iv) as a black box. Its proof contains §5.3; the steps below are part of it. |

## Hypotheses the set-up uses (H) and whether [8]'s parameters satisfy them

| H | Needed at | [15] | [8] | Status |
|---|---|---|---|---|
| H1 | (5.22) CRT, q0 coprime to r | q_i r ∈ D_I = S_I ∩ D: squarefree, so (q_i, r) = 1 | D_I^(r)(Y) = {q \| P_I, q ∈ D^(r)(Y)}, I a finite set of primes (p. 7). The same sets | OK [Lit] |
| H2 | (5.22), C(n), (A.2) | a, b1, b2 coprime to P_I | "one primitive class a mod P_I" (p. 7), b's from the Δ1 → Δ0 step | OK [Lit] |
| H3 | q0 = 1 or q0 ≥ D0 | q has no prime factor ≤ D0 (p. 44) | A.4.2: "move the remaining such primes from q to r" (p. 35). A.5: only "Lemmas A.1 and A.2 for the exceptional ... terms" inside [2, Lem. 3] (not opened; audit B2) | OK [Lit] for A.4.2; A.5 open |
| H4 | diagonal T; MN term of Σ'_0 | R ≲ x^{-3ε}N | R0 ≪ x^{-2ε}N ((A.10); A.5) | OK [P] [C: E4, E12] |
| H5 | diagonal T (the "+1" counts) | (5.15) RQ² ≪ x | not stated; R0Q² ≪ x^{3/4-8ω-3δ-94ε} under (A.9)-(A.10); RQ² ≪ x^{3/4-3ω-δ+O(ε)} in A.5 | OK [P] [C: E7, E9]; TERSE in [8] for A.4.2 (finding P1). In A.5 the dispersion is [2]'s; the bound holds, whether [2] needs it is unchecked (audit B2) |
| H6 | Cauchy-Schwarz; \|T\| bound | ψ_M smooth at scale M, real, ≥ 0, and ≥ 1 on supp α (≥ 0 unstated in [15]; audit B1) | [8] Def 2.8 smooth = ψ_x(n/N), derivatives ≪ (log x)^{C_j}: inside Lemma 4.9's class (x0 = 0, log M ≍ log x) | OK [Lit] |
| H7 | everywhere | coefficient sequences, \|α\| ≪ τ^{O(1)}log^{O(1)}, located at scales M, N, MN ≍ x | [8] Def 2.6: \|α\| ≪ τ^{C1}(log x)^{C2}, **complex**; [15] Def 2.5: **real**. [8] p. 6: real-valued estimates "apply to complex sequences by separating real and imaginary parts". §5.3 is in any case printed with conjugates and holds verbatim for complex β [C: B1] | OK |
| H8 | Lemma 4.9(ii) | ψ_M(x) = ψ((x - x0)/M), ψ supported on [c, C], \|ψ^(j)\| ≪ log^{O(1)}M | the ψ_M is chosen in the proof (a real bump 0 ≤ ψ ≤ 1 on [c/2, 2C] with ψ ≡ 1 on [c, C]); nothing from [8] enters | OK |
| H9 | Σ'_0 | D0 = exp(log^{1/3}x) ≫ log^A x | same D0 ((A.3), p. 35) | OK |
| H10 | factorisation d = qr | d ∈ D_I^(i)(x^δ), j + k = i - 1 | order 3 with orientation (j, k) = (1, 1) (p. 35); orders 1, 2 via [15] Thm 2.8 | OK [Lit] [C: E10] |

Dense divisibility itself is not used between (5.19) and Σ'_0. It enters only through the existence of the
factorisation d = qr with r in the window (5.11) (H10), and as an indicator carried along in every sum.

## Step-by-step re-derivation ((5.18) → Σ'_0)

Notation as in [15]: Σ_q, Σ_r as in (5.16)-(5.17); c_{q,r} complex, |c| = 1; ≲ allows a factor x^{o(1)}.

| # | Claim ([15] page) | Re-derivation | Status |
|---|---|---|---|
| S0 | Δ1 → Δ0 (p. 46): Σ\|Δ1\| ≤ φ(P_I)^{-1}Σ_b Σ\|Δ0(a,a,b)\| | Σ_{(n,q)=1, n≡a(r)} splits over b mod q; each class mod q lifts to φ(P_I)/φ(q) classes b mod P_I, so Δ1 = φ(P_I)^{-1}Σ_{b (P_I)*}Δ0(a,a,b) exactly | [P] [C: A1, A1N] |
| S1 | Dirichlet expansion (p. 46) | Σ_{n≡a(r),n≡b(q)}(α⋆β)(n) = Σ_m α(m)Σ_{mn≡a(r), mn≡b(q)}β(n) | [P] [C: A2] |
| S2 | Cauchy-Schwarz in (r, m) ⇒ it suffices to prove (5.19) | (Σ_rΣ_m\|α\|\|Y\|)² ≤ (Σ_rΣ_m\|α\|²)(Σ_rΣ_mψ_M\|Y\|²) **when ψ_M is real, ψ_M ≥ 0 everywhere and ψ_M ≥ 1 on supp α** (audit B1); Σ_rΣ_m\|α\|² ≪ RM log^{O(1)}x by (2.4), (1.3); then R^{1/2}M^{1/2}(N²MR^{-1}log^{-A})^{1/2} = MN log^{-A/2} | [P] [C: A3, E1, E1N]; MISPRINT M1 |
| S3 | (5.20) | Expanding \|Σ_{q,n}c_{q,r}β(n)(1_{b1} - 1_{b2})\|² gives four terms Σ(bi, bj) with c_{q1,r}c̄_{q2,r}β(n1)β̄(n2) (conjugates present in the image) | [P] [C: B1, B1N] |
| S4 | (5.21) ⇒ (5.19) | X is the same in all four Σ(bi, bj) (the c_{q,r} are fixed once), so X - X - X + X = 0 | [P] [C: D2] |
| S5 | n2 = n1 + ℓr, 0 ≤ \|ℓ\| ≪ L := N/R (p. 47) | mn_i ≡ a (r), (a, r) = 1 ⇒ (m, r) = 1 ⇒ n1 ≡ n2 (r); \|n1 - n2\| ≤ (C - c)N; (n, q1r) = (n + ℓr, q2r) = 1 forced by the indicators | [P] [C: B2, B2b] |
| S6 | Diagonal: \|T\| ≲ Σ_{r,q1,q2,s≍x}τ(s)1[...] ≲ Σ x/(r[q1,q2]) ≲ x ≪ N²MR^{-1}log^{-A}x | Σ_{mn=s}\|β(n)\|²ψ_M(m) ≤ τ(s)·max\|β\|²·max ψ ≲ τ(s); the three congruences on s define one class mod r[q1,q2] or none (b1 ≢ b2 (q0)), count ≤ (C-c)x/(r[q1,q2]) + 1; Σ_{q1,q2≤2Q}1/[q1,q2] ≤ H_{2Q}³, Σ_r 1/r ≤ 1 + 1/R; the "+1" terms total ≤ 8RQ² ≪ x by (5.15); finally N²MR^{-1} ≍ x·N/R ≥ x^{1+3ε} | [P] [C: B3, B3b, B3N, B4, B4N, E4] |
| S7 | (5.15) RQ² ≪ x | (QR)²/R ≲ x^{1+4ϖ+3ε+δ}/N. Cases (i)-(iii), N ≳ x^{1/2-σ}: exponent 1/2 + σ + 4ϖ + δ + 3ε, and σ + 4ϖ + δ < 1/5, 1/4, 9/34 by coefficient domination. Case (iv), N ≫ x^{1/2-2ϖ-c}: exponent 1/2 + 6ϖ + δ + 3ε + c, and 6ϖ + δ < 3/34 | [P] [C: E3a-E3d, E3N1, E3N2]; MISPRINT M2 |
| S8 | (5.22) + (5.23) | m ≡ b1 n^{-1} (q1), m ≡ b2(n+ℓr)^{-1} (q2), m ≡ a n^{-1} (r). By CRT ((q1q2, r) = 1) these give exactly one class mod [q1,q2]r iff b1/n ≡ b2/(n+ℓr) (q0), and none otherwise | [P] [C: C1, C1N]; TERSE T1 |
| S9 | C(n) is a union of ≤ (b1-b2, q0, ℓrb1) ≤ (q0, ℓ) classes mod q0 (p. 48) | b1(n+ℓr) ≡ b2 n ⇔ (b1-b2)n ≡ -b1ℓr (q0): (b1-b2, q0) solutions if that gcd divides b1ℓr, else none. That number equals (b1-b2, q0, b1ℓr) = (b1-b2, q0, ℓ) since (q0, rb1) = 1. For fixed n there is exactly one class of ℓ mod q0 | [P] [C: C2, C2N] |
| S10 | Completion: Σ(b1,b2) = Σ_0 + Σ_1 + O(MN²R^{-1}log^{-A}x) (p. 48) | Lemma 4.9(ii) for each (q1, q2, r, ℓ): index set = n, c_n = β(n)β̄(n+ℓr)C(n)·1[units], a_n = γ(n), q = r[q1,q2]. Main term (M'/q)Σc_n gives Σ_0. The error (log M)^{O(1)}(M/q)Σ_{0<\|h\|≤qM^{-1+ε}}\|Σ_n c_n e_q(a_n h)\| has M/q = x^ε/H and qM^{-1+ε} ≤ H = x^ε[q1,q2]r/M (M ≤ x). The M^{-A}Σ\|c_n\| terms total ≪ M^{-A}·RLQ²N·x^{o(1)} ≪ 1. The T term goes into the O(·) | [P] relative to Lemma 4.9(ii) [C: D1, D1N, E6]; TERSE T3 |
| S11 | Lemma 4.9(ii) itself (pp. 29-32) | Periodise ψ_M, Plancherel (4.16), Poisson summation, integration by parts for \|ψ̂(s)\| ≪ log^{O(1)}M(1+\|s\|)^{-A}, (ii) from (4.14) with f(m) = Σ_{a_i≡m}c_i. Read; the discrete identity is checked exactly; the decay estimate is the standard one | [Lit] + [C: D1] |
| S12 | X := the (q1,q2) = 1 part of Σ_0, independent of b1, b2 (p. 49) | For q0 = 1, C(n) ≡ 1; the remaining unit restrictions do not involve b1, b2 | [P] [C: D2, D2N] |
| S13 | Σ'_0 display (p. 49) | q_i = q0 q_i', [q1,q2] = q0 q1'q2', r^{-1} ≍ R^{-1}, Σψ_M ≪ M log^{O(1)}, \|c\| = 1, \|β(n)β(n+ℓr)\| ≤ (τ(n)τ(n+ℓr))^{O(1)}log^{O(1)}x, q0 ∈ S_J, q0 ≠ 1; dropping (q1', q2') = 1 only enlarges | [P] |
| S14 | [15]'s bound Σ'_0 ≪ MN log^{O(1)} + D0^{-1}MN²R^{-1}log^{O(1)} | [15]'s route: sum over ℓ first "by Lemma 1.3". This is correct only after averaging (TERSE T2). [8]'s route: Lemma A.2 per (r, q0, q1', q2') gives ≤ (⌊2cL/q0⌋+1)Σ\|β\|² ≪ (1 + N/(Rq0))N log^C; then Σ_r r^{-1} ≪ 1, Σ_{q1',q2'≍Q/q0}(q1'q2')^{-1} ≪ 1, Σ_{D0≤q0≪Q}q0^{-1}(1 + N/(Rq0)) ≤ H_Q + (N/R)/(D0-1) | [P] [C: D3, D3N, D4, E12] |
| S15 | Σ'_0 ≪ MN²R^{-1}log^{-A}x | MN/(MN²/R) = R/N ≤ x^{-3ε} ([15]), x^{-2ε} ([8]); D0^{-1}log^{O(1)} ≪ log^{-A} | [P] [C: E12] |

## Findings

| # | Class | Where | Finding |
|---|---|---|---|
| M1 | MISPRINT ([15]) | p. 47, line 1 | "ψ_M(m) ≥ 1 for m in the support of β" must read **α**: m is the α-variable, and the Cauchy-Schwarz step divides by ψ_M on supp α. Control A3N: with supp α and supp β disjoint and ψ_M = 1 on supp β only, the inequality fails in 60 of 60 models. Harmless: any smooth ψ ≥ 1 on [c, C] works. |
| M2 | MISPRINT ([15]) | p. 45, after (5.15) | "For case (i), we have 6ϖ + δ < 1/2 ... with (5.2) replaced by N ≫ x^{1/2-2ϖ-c}" must read **case (iv)**. Case (i) has the upper bound N ≲ x^{1/2-2ϖ-c}, and (i) is already covered by "(i)-(iii)". Only (iv) leaves σ unconstrained: control E3N2 (ϖ = δ = 1/100, σ = 49/100 satisfies 68ϖ + 14δ < 1 but σ + 4ϖ + δ > 1/2). With "(iv)", 6ϖ + δ < 3/34 [C: E3d]. |
| T1 | TERSE ([15]) | (5.22)-(5.24), Σ_0 | (5.22) is stated as an identity "for some residue class γ". It holds only when (5.23) holds and (n, q1r) = (n + ℓr, q2r) = 1. Otherwise the left side is 0 [C: C1]. So Σ_0's n-sum carries the unit restrictions implicitly ("remembering that ...", p. 47) besides C(n). They do not involve b1, b2, so X is unaffected. [8]'s Lemma A.2 explicitly allows them ("including any further unit restrictions"). |
| T2 | TERSE ([15]); sharpens finding 4 of the A.1-A.2 card | p. 49, ℓ-sum "by Lemma 1.3" | The ℓ-progression {n + ℓr : ℓ ≡ ℓ0 (q0)} has modulus rq0. (1.4) gives (N/(Rq0))τ(rq0)^{O(1)}log^{O(1)}x + x^{o(1)}, not (1 + L/q0)log^{O(1)}x. Two consequences. (a) q0 > L occurs, since Q/L = QR/N ≳ x^{1/2}/N ≥ 1 (≳ x^{2ϖ+c} in cases (i)-(iii)). Then the sum has O(1) terms, each up to x^{o(1)}: a loss of MN·x^{o(1)}, which R ≲ x^{-3ε}N absorbs. (b) Pointwise, τ(r)^{O(1)} on the N/(q0R) term can exceed D0 = exp(log^{1/3}x), since τ(r) can be as large as exp(c log x/log log x), which would destroy the D0 saving. Averaging repairs it: Σ_{r≍R}τ(r)^C ≪ R log^{O(1)}x and Σ_{q0≥D0}τ(q0)^C/q0² ≪ D0^{-1}log^{O(1)}x by (1.3) and partial summation. So [15]'s conclusion stands [P]. [8] avoids the issue: Lemma A.2 needs only Σ\|β\|² ≪ N log^C [C: D3]. |
| T3 | TERSE ([15]) | p. 48, Σ_1 ≪ 1 + x^εΣ̂_1 | Lemma 4.9(ii)'s factor (log M)^{O(1)} is dropped, and Σ̂_1 is written with c_{q1,r}c̄_{q2,r} rather than \|c c̄\| = 1. Both are harmless: (5.27) already drops the c's, and the final saving x^{-ε} (with ≲) absorbs the log. This sits on the edge of this card's scope (Σ_1 is not analysed further here). |
| P1 | TERSE ([8]) | A.4.2 (p. 35); A.5 (p. 37) only as a remark | [8] does not state the analogue of (5.15) (RQ² ≪ x^{1-c}), which the diagonal T needs in A.4.2 (there [15] §5.3 enters through [19] Lemma 3 → Lemma 23, a one-line citation of [15] §5.3; see `notes/oai186-stadlmann-L23-24-check.md`). In A.5 the dispersion is [2, Lem. 3] (not opened), so no TERSE is asserted there (audit B2). It holds with room: R0Q² ≪ x^{3/4-8ω-3δ-94ε} from (A.9)-(A.10) [C: E7], and RQ² ≪ x^{3/4-3ω-δ+O(ε)} in A.5 from γ > 1/4 + 7ω + 2δ [C: E9]. For Prop 2.18's range (2.14), σ + 4ω + δ < 1/4 [C: E8]. The diagonal saving is x^{2ε} (R0 ≪ x^{-2ε}N) rather than x^{3ε}, which suffices [C: E4]. |
| OK1 | OK ([8] vs [15]) | U1, (A.3) | (A.3) equals [15]'s final Σ'_0 bound (S14). [8]'s Lemma A.2 hypothesis "(b1 - b2)n + b1ℓr ≡ 0 (q0)" is (5.23) with denominators cleared (valid on the unit set). (b1b2r, q0) = 1 holds by H1-H2. L ≥ 1 because R0/N ≪ x^{-2ε}. That is the only role of "Lemma A.2 applies on n, n + ℓr ≍ N since R0/N ≪ x^{-2ε}". |
| OK2 | OK | parameters | Every H1-H10 holds for [8]'s parameters (table above; for A.5, H3 is open, audit B2). [8] Prop 2.16's conditions transcribe [15] Thm 5.1 (i), (ii), (iv) [C: E10]. The p. 13 example (ω0, δ0) = (1/500, 1/50), σ ≈ 1/10, satisfies (2.11) for r = 2, 68ω + 14δ < 1, and σ + 4ω + δ < 1/2 [C: E11]. |

## Differences between [8]'s formulation and [15]'s (none affects the set-up)

1. Coefficient sequences: complex in [8] (Def 2.6, p. 6) and real in [15] (Def 2.5). [8] reduces to real parts, and
   §5.3 is printed with conjugates anyway (S3).
2. Index set I: in [8], a finite set of primes with D_I = divisors of P_I in D^(r)(Y). In [15], a bounded subset of R
   with D_I = S_I ∩ D^(i). These are the same moduli.
3. Range: [8] E_r uses q ≤ x^{1/2+2ω-ε} (strictly inside [15]'s d ≲ x^{1/2+2ϖ}).
4. Names: [8]'s ω = [15]'s ϖ. [8]'s multiplicity r = [15]'s i. [8] also uses r for the dispersion factor, as [15]
   does (FORM, notational clash only).
5. Windows: [8] (A.10) has explicit x^{±ε} slack (x^{-δ-4ε}N ≪ R0 ≪ x^{-2ε}N, x^{1/2-ε} ≪ R0Q ≪ x^{1/2+2ω+ε}) in place
   of [15]'s ≲ ranges (5.12)-(5.13). The diagonal and the Σ'_0 term then save x^{2ε}, not x^{3ε}.
6. Order three (A.4.2): orientation (j, k) = (1, 1) for i = 3. [15] uses i ∈ {1, 2, 4} with (j, k) ∈ {(0,0), (1,0),
   (1,2)}. This is consistent with j + k = i - 1 (5.10). The dispersion sums in A.4.2 are [19]'s, not [15]'s.
7. Definition 2.1 (dense divisibility): [8] p. 4 is [15] Def 2.1 with letters renamed (R → U, q → u, r → v).
8. Σ'_0: [8] keeps |β(n)β(n+ℓr)|, where [15] majorises by divisor powers. [8]'s route is the cleaner one (T2).

## Inputs and their labels

- [15] Lemma 1.3 (1.2), (1.3): [Lit] (standard divisor bounds; (1.3) also [P] via the A.1-A.2 card's Prop E). (1.4) is
  Shiu's Brun-Titchmarsh for multiplicative functions: [Cl] ([P] only in Prop E's range q ≤ y^{1-η}); used only in T2's
  analysis of [15]'s printed route, not in the repaired route or [8]'s (audit B5).
- [15] Lemma 4.9(ii): [Lit], proof read; its discrete identity is [C: D1]. The analytic decay (4.17) is the standard
  integration-by-parts bound (not re-derived in detail).
- [15] Def 2.1, 2.2, 2.5, Thm 5.1 hypotheses, (5.11)-(5.13): [Lit]. The factorisation d = qr and the move of the primes ≤ D0
  (Lemma 2.10): [Lit], previously checked in `notes/oai186-dense-div-check.md`.
- (5.14), (5.15), (5.25) exponent bookkeeping: [P] [C: E2, E3*, E5].
- [8] Lemma A.2, (A.2): [P] (`notes/oai186-lemmasA1-A2-check.md`); its use here: [P] [C: D3].
- Earlier steps (5.5) Bombieri-Vinogradov, Lemma 5.2, Cor 5.3, Lemma 5.6: outside this card. BV stays [Cl].
- [8] itself: [Cl] (preprint). Weil/Deligne enter only after Σ̂_1 (Thm 5.8) and stay [Cl].

## What is NOT checked

- Everything after Σ'_0: Σ̂_1, (5.26)-(5.31), Theorem 5.8 and its proofs (§§5.4-5.6, §8), and Lemma 1.4's use.
- [19] itself (not opened here). Lemmas 23-24 are checked in `notes/oai186-stadlmann-L23-24-check.md` (which reads
  Lemma 23 as a one-line summary of [15]'s journal pp. 2118-2125), Lemmas 3-17 and 27 in `notes/oai186-appA4-check.md`.
  [2] (Baker-Irving) Lemma 3 (A.5's dispersion): not opened, so whether A.5 needs RQ² ≪ x or q0 ≥ D0 is open.
- Bombieri-Vinogradov, the Siegel-Walfisz inputs, Lemma 5.6, and Lemma 4.9's analytic decay beyond a read-through.
- Small models test algebra and counting only. No asymptotic statement is tested numerically.

## Script

`code/oai186_pm53_setup_check.py` (`/usr/bin/python3 -I`, standard library, seed 20261201, about 15 s on one core),
output `code/oai186_pm53_setup_check.out`: **45 checks, 0 failures, 14 controls** (after the audit; 18 s). All verdicts are exact (integers,
Gaussian integers, Fractions, or Z[ζ_q] modulo the cyclotomic polynomial). Floats appear only in display values.
- Part A (S0-S2): A1 Δ1 = φ(P_I)^{-1}Σ_bΔ0 (28 cases, P_I = 2310); A2 Dirichlet expansion; A3 Cauchy-Schwarz.
- Part B (S3-S6): B1 (5.20) in a Gaussian-integer model; B2, B2b the substitution n2 = n + ℓr and the ℓ-range; B3,
  B3b the diagonal count; B4 Σ1/[q1,q2] ≤ H_Y³.
- Part C (S8-S9): C1 (5.22)-(5.23), 257,325 cases (exhaustive for [q1,q2]r ≤ 105, random for larger moduli); C2 the
  class count of C(n), q0 ≤ 60, 143,550 cases.
- Part D (S10-S14): D1 completion identity in Z[ζ_q], q ≤ 30; D2 independence of X from (b1, b2) (structural: computed with `Cpred`, which reduces (5.23) mod 1 when q0 = 1);
  D2b the same on the directly enumerated m-count of (5.22), 4252 cases (audit B6); D3 [8]'s Lemma A.2
  route with C(n) and the unit restrictions exactly as in (5.22)/(5.24), 200 models; D4 the q0-sum.
- Part E: exponent bookkeeping (E1-E12) as linear forms with Fraction coefficients.
- Controls (14). Data-sensitive (a wrong variant fails on computed data): A1N, B1N (missing conjugates), B3N (q1q2 in
  place of [q1,q2]), C1N ((q1, r) > 1), C2N ((r, q0) > 1), D1N (wrong sign), D2bN (q0 > 1: the m-count sees (b1, b2),
  so D2b is not vacuous), D3N (no L/q0), and E3N2 (M2's counterexample point). Trivially true by construction (audit
  B7): A3N (the "supp β" weight vanishes on supp α in the model) and B4N (Σ1/[q1,q2] ≥ H_Y² > H_Y). D2N shows only
  that the q0 > 1 part depends on (b1, b2); it does not make D2 non-vacuous (audit B6). E1N and E3N1 only show that
  the comparator separates two formulas. E10 is a transcription comparison; E4, E6, E8, E12 are symbolic identities
  or constant comparisons. B3 is a sanity bound (margin ~4700); the counting content is B3b.

Next unresolved: [19] Lemmas 23-24 are now covered by `notes/oai186-stadlmann-L23-24-check.md` (Lemma 23 = citation of
[15] §5.3, i.e. this card). Open: [2] Lemma 3 for A.5 (its diagonal, its exceptional set, q0 ≥ D0), and everything
after Σ'_0.
