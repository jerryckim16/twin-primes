# Rung 186: Stadlmann [19] App. A, Lemmas 23-24 (dispersion set-up and completion in m), as used by [8] App. A.4

2026-12-01, Session 71, helper agent. Status of [8] and [19] throughout: **Claimed (preprints)**. Nothing here changes
the project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.
Audited (fresh context, 1 Dec 2026); see the Audit block below.

## Audit (fresh context, 1 Dec 2026)

Adversarial re-check. [19] v3, [8] and [15] v3 re-fetched into `/tmp/claude-0/aud71-st/{s19,s8,s15}/` (SHA-256
`d356514b...e9ea399`, `456f05e0...0b930`, `f4b4556f...b65c`, all match). Re-read [19] pp. 5-6 (Def 2, notation
index), p. 11 (Lemma 3), pp. 39-43 (text; p. 42 also as a 130-dpi image), [15] pp. 29-32 (Lemma 4.9 and proof), [8]
p. 6 (Defs 2.5-2.9) and p. 35 (A.4.2), plus a grep of [8] for every "[19," citation. Script re-run (26 checks, 0
failures, 8 controls, 3.6 s; was 23/7).

Confirmed. Lemma 24 is printed with only "B ≥ qM(x)^{-1+ε}", a discrete φ_H (A.4) (so q-periodic in h) and an
implied constant "not depending on ... q, a_i or B". The counterexample q = 1, B = 1, |I| = 1 is inside the printed
hypotheses (q ∈ N; B ≥ M^{-1+ε}; any (shifted) smooth ψ_M with M(x) → ∞). Both sides are then exact: right side =
3 × left side ≍ M, so the O(M^{-A}) claim fails. **The F1 misprint claim survives**, in a sharper form: it fails for every
B ≥ q, and the safe range is B ≤ q − qM^{-1+ε}, not only B ≤ q/2 (X1). [15] (4.15) uses the single cut-off
qM^{-1+ε}. In Lemma 26 the cut-off is B = H(q0) = x^ε RQ²/(q0M) with q = [q1,q2]r, so B/q = (x^ε/M)·t with
t ∈ (1/8, 1] (new exact check A4c). With M ≫ x^{1/2} this is far inside the valid range. [8] p. 35 uses the same H.
(A.5)'s "(n+ℓr, q2) = 1" with q2 already reduced was confirmed on the p. 42 image (F3), against "(n+ℓr, q0q2) = 1" in
Lemma 26 and in Lemma 27's restatement. F2's (log x)^{O_j(1)} ([19] Def 2(iii); [8] Def 2.8 (log x)^{C_j}) versus
[15]'s log^{O(1)} M was confirmed. The L26.3 and L26.8 arithmetic was redone and holds (the q0-sum ≤ τ(ℓ)H_Q).
Labels are right: Lemmas 23 and 25 and Prop 2.18 stay [Cl], and Lemma 24 (corrected) is [P] relative to [15]'s Poisson bound.

| # | Class | Location | Finding | Fix (applied) |
|---|---|---|---|---|
| X1 | OVERSTATEMENT | Result; F1; L24.2; hypotheses row; Classification; A3 text | "The correct statement needs B ≤ q/2". For q/2 < B < q the double-counted classes have \|h/q mod 1\| ≥ 1 − B/q, and \|Ψ\| ≪ M(M\|y\|)^{-j} is negligible there once 1 − B/q ≥ M^{-1+ε}. The real failure threshold is B ≥ q (h = ±q adds 2q^{-1}ΣψΣc). The F1 remark "[15]'s (4.15) is an upper bound, so overcounting is harmless there" also misdescribes [15]: its cut-off qM^{-1+ε} < q/2 never double-counts | Reworded: fails for every B ≥ q, holds for B ≤ q − qM^{-1+ε}, B ≤ q/2 is a sufficient form. Added A6 (q = 7, B = 6: residual 6e-13) and NEG A6N (B = 7: residual = (2/q)Σψ) |
| X2 | SLIP | F2 | "Shifted sequences whose support reaches m ≤ 0 would clash with the main term's Σ_{m≥1}". [19] Def 2 makes coefficient sequences functions on N, so Σ_m already means m ≥ 1. The clash exists only in [15] Lemma 4.9, where ψ_M lives on R | Sentence replaced |
| X3 | SLIP | Hypotheses table, γ row | "(12ω+6δ, 1/2−2ω−8ε) (Lemmas 3, 27)". Lemma 27 (p. 42) states (4ω+2δ, 1/2−2ω−8ε). Only Lemma 3 (p. 11) and the p. 6 index have 12ω+6δ. No effect: C1 checks the narrower range | Corrected |
| X4 | OVERSTATEMENT (vacuous check) | L26.2, A4 | "[C: A4]" is cited for B/q ≍ x^ε/M and qM^{-1+ε/2} ≪ B ≤ q/2. A4's two inequalities (ε − e_M < 0, ε > e_Mε/2) hold for every ε > 0, e_M ∈ (0, 1]. The ratio itself was never computed. L26.2 also silently reads ≍ as dyadic | New exact check A4c on 3000 dyadic tuples; L26.2 cites A4c and notes the dyadic reading; A4 relabelled as bookkeeping |
| X5 | STYLE | Script | A1's h = 0 sub-check compares two computations of the same sum; D2 is a tautology; B4N holds trivially (Σ(q0,ℓ) ≥ Q). A3 uses a non-smooth block ψ, which is harmless for q = 1 (ratio 3 for any ψ) | Noted in the Sources/script paragraph and in A3's text |
| X6 | STYLE | Header; Counts | "Not yet audited"; "13 steps (3 + 8, plus the two tables)" is 11 steps; check counts out of date | Updated |

Counts: 0 ERROR, 0 GAP, 2 OVERSTATEMENT, 2 SLIP, 2 STYLE. **Verdict:** the card's conclusions stand. Lemma 24 as
printed is literally false (for every B ≥ q, including q = 1, B = 1), the fix is an upper bound on B, and [19] Lemma 26
(hence [8]) uses it with B/q ≍ x^ε/M, well inside the valid range. "No ERROR or GAP in [8]" stands. Lemma 23 stays [Cl].

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact unless marked float); **[Cl]** claimed in a source, proof not checked
here; **[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

**Result.** No ERROR or GAP in [8]. Lemma 24 as literally stated in [19] is false (it has no upper bound on the
h-range B; see F1). It fails for every B ≥ q and holds (within its error term) for B ≤ q − qM^{-1+ε}; B ≤ q/2 is a
convenient sufficient form. [19] Lemma 26 applies it with B/q ≍ x^ε/M, far inside that range, both in [19] and in [8]. Every hypothesis of Lemmas 23 and 24 is met by [8]'s parameters [Lit + C]. Lemma 23 itself is a
one-line citation of [15] §5.3, so it stays **[Cl]** here. That part is the parallel card's subject.

## What is checked

- The item "Stadlmann [19] Lemmas 23-24" from the "Next unresolved" line of `notes/oai186-lemmasA1-A2-check.md`. It is
  also row U1-U3 of `notes/oai186-appA4-check.md`, and the "[19] Lemma 24 (completion in m)" input that card named as [Cl].
- How the two lemmas enter [8]. [8] never cites Lemmas 23-26 by number. Its §A.4.2 (p. 35) says "Use the sums
  Σ1, ..., Σ6 and parameter partitions of [19, Lems. 3-9]", and [19] Lemma 3 is "simply a summary of Lemma 23,
  Lemma 26 and Lemma 27" ([19] p. 43). Lemma 24 enters only inside the proof of Lemma 26 (p. 41).
  [grep of the whole [8] text: the only [19]-appendix citations are "[19, Appendix]" on p. 32 (Lemma A.2, replacing
  [19] Lemma 25) and "[19, Appendix, Lem. 27]" on p. 35.] So the chain checked here is:
  Lemma 23 + Lemma 24 (+ Lemma 25 → [8] A.2) ⇒ Lemma 26.
- The proof of Lemma 26 is re-derived step by step, because it is the only place where Lemma 24 is used and where
  Lemma 23's hypothesis is discharged.

**Out of scope.**
- [15] §5.3 itself (pp. 43-49, the content of Lemma 23's proof). The parallel card
  `notes/oai186-pm53-setup-check.md` covers it; that card did not yet exist when this one was written.
- [19] Lemma 25 / [8] Lemma A.2 and (A.3): already checked in `notes/oai186-lemmasA1-A2-check.md`.
- [19] Lemma 27 and Lemmas 3-17: checked in `notes/oai186-appA4-check.md`.

## Sources

Each file was fetched with curl on 1 Dec 2026 into its own new empty directory under `/tmp/claude-0/s71-stad/`. Text was
read with `pdftotext -layout`, and [19] pp. 39-42 were also rendered with `pdftoppm -r 130` and read as images.

- [19] J. Stadlmann, arXiv:2309.00425v3, https://arxiv.org/pdf/2309.00425v3, 43 pp.
  SHA-256 `d356514b423fbd799642e53ed92cad434b084da3630f444a2cc90c084e9ea399` (same as earlier cards).
  Pages used: p. 5 (Def 2: coefficient sequences, Siegel-Walfisz, (shifted) smooth), p. 6 (notation index),
  p. 7 (Prop 1, §2.1.1), pp. 10-11 (Defs 3-4, Lemma 3), pp. 39-42 (Lemmas 23-27, (A.1)-(A.5); images), p. 43.
- [8] OpenAI, "Improved short gaps between primes",
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf.
  SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930` (matches).
  Pages used: p. 6 (Defs 2.5-2.9, (2.5)), p. 10 (Props 2.16-2.18, Cor 2.19), p. 12 (Prop 2.22 and its order-three
  example ω = 253/20000, 0 < δ < 10^-6), p. 32 ((A.3)), p. 35 (A.4.2: (A.9), (A.10)).
- [15] D.H.J. Polymath, arXiv:1402.0811v3, https://arxiv.org/pdf/1402.0811v3.
  SHA-256 `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (matches).
  Pages used: pp. 29-32 (Lemma 4.9 and its proof), pp. 44-50 ((5.10)-(5.30), for comparing ranges only).

No source failed to open.

Script: `code/oai186_stadlmann_L23_24_check.py`, run with `/usr/bin/python3 -I` (Python 3.13, standard library only).
Output: `code/oai186_stadlmann_L23_24_check.out`. **26 checks, 0 failures, 8 negative controls; 3.6 s** (after audit; was 23/7).
- Part A is exact in Z[ζ_q], computed as integer polynomials reduced modulo Φ_q.
- Parts B-D use exact integers and Fractions.
- A5, A6 and A6N are float illustrations. They are counted, but they prove nothing.
- Audit additions: A4c (exact B/q ratio), A6, A6N. A4 itself is only exponent bookkeeping (its two inequalities hold
  for any ε > 0); A1's h = 0 sub-check, D2 and B4N are near-tautological sanity checks.

## Statements (read in [19], images of pp. 40-41)

**Lemma 23** [Lit, p. 39-40]. Hypotheses:
- ω, δ > 0 and ε ∈ (0, 10^-100 δ).
- α, β are coefficient sequences at scales M, N, with x ≪ MN ≪ x and N = x^γ, γ ∈ (4ω+2δ, 1/2].
- β has the Siegel-Walfisz property.

Z0(x) is the set of tuples (Q, R, a, ψ_M, (c_{q,r})) where:
- a ∈ Z;
- ψ_M is real, ≥ 0 and smooth at scale M;
- |c_{q,r}| = 1;
- (A.1) x^{-4ε-δ}N ≪ R ≪ x^{-2ε}N;
- (A.2) x^{1/2-ε} ≪ QR ≪ x^{1/2+2ω+ε}.

Write C*(n) = 1_{b1/n ≡ b2/(n+ℓr) ((q1,q2))} and D0 = exp((log x)^{1/3}). The sum Σ(b1,b2) runs over:
- r ≍ R with (r,a) = 1;
- 0 ≠ |ℓ| ≪ N/R;
- q_i ≍ Q with q_i r | P(x^δ), (q_i, a) = 1 and (q_i, P(D0)) = 1, with weight c_{q1,r} c̄_{q2,r};
- n with (n, q1r) = (n+ℓr, q2) = 1, with weight C*(n) β(n) β̄(n+ℓr);
- m with weight ψ_M(m) 1_{m≡y ([q1,q2]r)}.

Here y ≡ b1/n (q1), y ≡ b2/(n+ℓr) (q2) and y ≡ a/n (r).

Claim: suppose that for all z ∈ Z0 and all b1, b2 with (b1b2, P(x^δ)) = 1,
Σ(b1,b2) = X(z) + O(N²MR^{-1} log^{-A} x), with X(z) independent of b1, b2. Then (A.3) holds: the
Bombieri-Vinogradov-type bound over q ≤ x^{1/2+2ω}, q | P(x^δ), (q, a0) = 1. Proof: "essentially a summary of pages
2118 to 2125 of Section 5C of [13]" (= [15]).

**Lemma 24** [Lit, p. 40]. Let ψ_M be shifted smooth at scale M, I finite, c_i ∈ C, q ∈ N, a_i mod q, and
φ_H(h) = M^{-1} Σ_m ψ_M(m) e(−mh/q) (A.4). Then for A, ε > 0 and **B ≥ qM^{-1+ε}**:

  Σ_i c_i Σ_m ψ_M(m) 1_{m≡a_i (q)} = q^{-1} Σ_{m≥1} ψ_M(m) Σ_i c_i + (M/q) Σ_{0<|h|≤B} φ_H(h) Σ_i c_i e(a_i h/q)
  + O_{A,ε}(M^{-A} Σ_i |c_i|),

with the implied constant independent of x, I, c_i, q, a_i, B. The proof given is "a direct consequence of the proof
of Lemma 4.9 of [13]".

## Re-derivation

| # | Step | Check | Status |
|---|---|---|---|
| L24.1 | Finite Fourier identity. 1_{m≡a(q)} = q^{-1} Σ_{h mod q} e(h(a−m)/q) gives the statement **exactly**, with h over (−q/2, q/2] and no error term. h = 0 is the main term, and Mφ_H(h) = Ψ(h/q) is [15]'s Ψ (p. 31) | exact in Z[ζ_q], 132 cases, q ≤ 60 [C: A1] | [P + C] |
| L24.2 | φ_H as defined in (A.4) is a discrete transform, hence q-periodic in h. Lemma 24's "0 < \|h\| ≤ B" counts classes twice once B > q/2; the extra terms sit at \|h/q mod 1\| ≥ 1 − B/q, so they are negligible while 1 − B/q ≥ M^{-1+ε}, and include h = ±q (Ψ(0) ≍ M) once B ≥ q | [C: A2]; NEG A3 (q = 1, B = 1: right side = 3 × left side), NEG A3b (q = 5, B = 5); A6 (q = 7, B = 6: fine), NEG A6N (q = 7, B = 7) | **F1** |
| L24.3 | Truncation for B ≤ q/2. For B < \|h\| ≤ q/2, Poisson gives Ψ(y) = M Σ_k ψ̂(M(k+y)) e(..), so \|Ψ(y)\| ≪ M (log x)^{O_j(1)} (M\|y\|)^{-j} on \|y\| ≤ 1/2 ([15] (4.17)). The tail is ≤ Σ\|c_i\| q^{-1} Σ_{\|h\|>B} \|Ψ(h/q)\| ≪ Σ\|c_i\| (log x)^{O(1)} M^{-εj+1}. This is O(M^{-A} Σ\|c_i\|) once (log x)^{O(1)} ≤ M^{o(1)} | proof read ([15] pp. 30-32) and redone [P]; float illustration (bump, M = 400, q = 997: residual 6.5e-12) [C-num: A5] | [P]; **F2** |
| L26.1 | Apply Lemma 24 for fixed (r, ℓ, q1, q2) to m, with I = {n}, c_n = c_{q1,r} c̄_{q2,r} C*(n) β(n) β̄(n+ℓr), a_n = y(n), modulus q = [q1,q2]r. y exists and is unique iff C*(n) = 1. This needs q1r and q2r squarefree, (n, q1r) = (n+ℓr, q2) = 1 and a unit | exhaustive in m, 350 instances [C: B1]; NEG B1N ((q1, r) > 1: no y although C* = 1) | [P + C] |
| L26.2 | B = H(q0) = x^ε RQ²/((q1,q2)M) and q = r q0 q1' q2' ∈ [RQ²/q0, 8RQ²/q0) (dyadic reading of ≍; with other constants only the 8 changes). So B/q ∈ (x^ε/(8M), x^ε/M], which gives qM^{-1+ε/2} ≪ B ≤ q/2 for large x (M ≍ x^{1-γ} ≥ x^{1/2}) | ratio exact on random dyadic data [C: A4c]; exponent bookkeeping [C: A4] | [P + C] |
| L26.3 | Accumulated Lemma 24 error: Σ_{r,ℓ,q1,q2} M^{-A} Σ_n \|c_n\| ≪ M^{-A} Q²N²(log x)^{O(1)}. This is ≪ N²M R^{-1} x^{-c} since Q²R ≤ x^{1+4ω+δ+6ε−γ} < M² | [C: A4b] | [P + C] |
| L26.4 | Main term Σ0*: weight 1/(r[q1,q2]). Its (q1,q2) = 1 part is X, independent of b1, b2 (C* ≡ 1 when the modulus is 1). The q0 > 1 part is Lemma 25 = [15] p. 49 → [8] (A.3); every q0 > 1 has q0 > D0 | [C: D2]; (A.3) checked in the A1-A2 card | [P]; (A.3) see that card |
| L26.5 | Σ1*: split by q0 = (q1,q2), q_i = q0q_i'. CRT (1.6) gives e_{rq0q1'q2'}(yh) = Φ_ℓ(h, n, r, q0, q1', q2') ([15] (5.29)). This needs (q0, q2') = 1, i.e. q2 squarefree | exact, 900 × 12 phases [C: B2]; NEG B2N (q2 = 4) | [P + C] |
| L26.6 | (A.5) weight M/(r[q1,q2]) = q0M/(rq1q2) ≍ q0M/(RQ²). The coefficients c_{q,r} are removed by the triangle inequality outside the h- and n-sums. Adding (rq0q1q2, ab1b2) = 1 does not change the range | [C: B5, D1] | [P + C] |
| L26.7 | C0(n) cuts out ≤ (q0, ℓ) classes mod q0. This is the source of (q0, ℓ) in the target | exhaustive, 588 cases [C: B3] | [P + C] |
| L26.8 | Final summation: Σ_{q0≤Q} (q0M/RQ²) Σ_ℓ (q0,ℓ)RQ²N/(x^ε q0²) ≤ MN x^{-ε} Σ_ℓ τ(ℓ) H_Q ≪ N²M R^{-1} x^{-ε} log² x | exact divisor inequalities [C: B4]; NEG B4N (with q0^{-1} in place of q0^{-2} the q0-sum is ≥ Q) | [P + C] |

## Hypotheses of Lemmas 23-24 against [8]'s use (Prop 2.18 via A.4.2)

| Hypothesis ([19]) | [8]'s supply | Status |
|---|---|---|
| ω, δ > 0, ε ∈ (0, 10^-100 δ) | p. 35: "enlarge them to ω, δ preserving (2.14). Choose 0 < ε < 10^-100 δ" | [Lit] |
| α, β coefficient sequences, x ≪ MN ≪ x | Prop 2.18: MN ≍ x. [8] Def 2.6 allows complex sequences ("separating real and imaginary parts"), while [19] Def 2 is real; see F6 | [Lit] |
| γ ∈ (4ω+2δ, 1/2] (Lemmas 23, 26); (12ω+6δ, 1/2−2ω−8ε) (Lemma 3, p. 11; Lemma 27, p. 42, has the wider (4ω+2δ, 1/2−2ω−8ε)) | (A.9) [1/4+12ω+4δ+100ε or 32ω+10δ+400ε, 1/2−4ω−2δ−50ε] lies inside both. (A.9) reaches N = x^{1/2−σ} exactly when 64ω+20δ+2σ < 1 holds with room 800ε | [C: C1 at ω = 253/20000, δ ≤ 10^-6 − 10^-12, σ = σ_m + τ; C1b on 400 random admissible triples; NEG C1N at δ = 2·10^-6] |
| γ > 4ω+2δ ⇒ RQ² ≪ x ([15] (5.15); used for the ℓ = 0 diagonal) and q0H ≤ H0 | same exponent identities; H0 = x^{4ω+δ+7ε} as in [8] (A.12) | [C: C3; NEG C3N] |
| β Siegel-Walfisz | Prop 2.18 hypothesis. [8] Def 2.9 ((2.4), τ(qs)^{C_SW}) = [19] Def 2(ii) (τ(qr)^{O(1)}) | [Lit] |
| ψ_M real, ≥ 0, smooth at scale M (Lemma 23); shifted smooth (Lemma 24) | [8] Def 2.8 = [19] Def 2(iii) with x0 = 0, support in a fixed [c, C] ⊂ (0, ∞), derivatives ≪ (log x)^{C_j}; "fixing coefficient supports and derivative bounds before taking suprema" (p. 35) | [Lit] |
| (A.1)-(A.2) | (A.10) is literally (A.1)-(A.2). It comes from the (1,1) orientation x^{-δ0-3ε}N ≤ r ≤ x^{-3ε}N, the transfer c = x^{o(1)} and dyadic subdivision; moduli below x^{1/2−ε} go to Prop 2.15 (BV) | [Lit + C: C2] |
| q_i r \| P(x^δ) (squarefree; used for CRT) | q_i r \| P_I, squarefree | [Lit + C: B1, B2, NEG B1N, B2N] |
| (q_i, P(D0)) = 1 | small primes moved from q to r ([15] Cor 5.3 discard + transfer); "Every q0 > 1 exceeds D0" | [Lit + C: D2] |
| (r,a) = (q_i,a) = 1, (b1b2, P(x^δ)) = 1 ⇒ (rq0q1q2, ab1b2) = 1 | one fixed primitive class a mod P_I; b1, b2 coprime to P_I ([15] (5.18)) | [Lit + C: D1] |
| Lemma 24: B ≥ qM^{-1+ε} (stated); B ≤ q − qM^{-1+ε} (e.g. B ≤ q/2) and M ≥ (log x)^C (needed, not stated) | B/q ≍ x^ε/M with M ≫ x^{1/2} | [C: A4c, A4] |
| Conclusion (A.3): q \| P(x^δ), q ≤ x^{1/2+2ω}, all a0 with (q, a0) = 1 | [8] needs q \| P_I, q ∈ D^(3)(x^{δ0}), q ≤ x^{1/2+2ω−ε}, one class. The smaller range and the single class are a sub-case. The **dense** moduli are not covered by Lemma 23 as stated; see F5 | [Lit]; F5 |

## Findings

| # | Class | Where | Finding |
|---|---|---|---|
| F1 | MISPRINT (missing hypothesis; the statement is literally false) | [19] Lemma 24, p. 40 | The h-range has only the lower bound B ≥ qM^{-1+ε}. With the discrete, q-periodic φ_H of (A.4), any B ≥ q counts residue classes twice. For q = 1, B = 1 the right side is 3× the left side [C: A3, A3b]. The proof [19] cites ([15] Lemma 4.9) sums over −q/2 < h ≤ q/2. The statement fails for every B ≥ q (the terms h = ±q add 2q^{-1}Σψ_M Σc_i) and holds, within O(M^{-A}), for B ≤ q − qM^{-1+ε} (double-counted classes then have \|h/q mod 1\| ≥ M^{-1+ε}) [C: A3, A3b, A6, A6N]; B ≤ q/2 or h restricted to (−q/2, q/2] is the clean fix. [15]'s (4.15) has the single cut-off B = qM^{-1+ε} < q/2, so no class is counted twice there. **Application unaffected:** B/q ≍ x^ε/M ≤ x^{ε−1/2} [C: A4]. One could call this a statement-level GAP in [19]. It is not a gap in [8], which uses only Lemma 26 |
| F2 | TERSE | [19] Lemma 24 | "Implied constant independent of x", but [19] Def 2(iii) gives derivative bounds (log x)^{O_j(1)}, while [15] Lemma 4.9 has (log M)^{O(1)}. The tail is O(M^{-A}Σ\|c_i\|) only if M ≥ (log x)^C. In the application M ≍ x^{1−γ} ≫ x^{1/2}, so this does not matter [P]. (The main term's Σ_{m≥1} is no issue: [19] Def 2 coefficient sequences are functions on N, so every m-sum starts at 1.) |
| F3 | MISPRINT | [19] (A.5), p. 42 | The inner n-sum carries "(n+ℓr, q2) = 1" with q2 already the reduced q2'. It should be (n+ℓr, q0q2) = 1. This is the original condition, it is what Lemma 26's Σ* has, and C0(n) needs n+ℓr invertible mod q0. Harmless |
| F4 | TERSE (in [19]) | Lemma 23 | The proof is one line ("summary of pages 2118-2125 of [13]"). Compared with [15] (5.12)-(5.13), Z0 is widened by x^ε on each side ((A.1)-(A.2) vs x^{-3ε-δ}N ⋖ R ⋖ x^{-3ε}N, x^{1/2} ⋖ QR ⋖ x^{1/2+2ϖ}). A wider Z0 makes the hypothesis stronger, so the deduction only gets easier, and Lemmas 26-27 do prove it on the wider range [Lit]. The ℓ = 0 diagonal and BV for small moduli are inside the summary. They are not re-done here (parallel card) |
| F5 | TERSE (in [8]) | [8] p. 35 | [8] never states its version of Lemma 23. Lemma 23 is stated for x^δ-smooth moduli; [8] needs q \| P_I, q ∈ D^(3)(x^{δ0}). What [8] actually uses is [15] §5.3 itself, which is written for D_I^(i) with a (j,k) split ((5.10)), here (j,k) = (1,1). So [8] reverts [19]'s smooth specialisation to [15]'s original setting, with (A.10) as the range. Every property the Lemma 23 → 26 chain uses is supplied (table above): squarefree, (1,1) orientation, roughness of q_i, units. This matches row U1-U3 of the A.4 card. The text leaves the reader to assemble it |
| F6 | FORM | [8] Def 2.6 vs [19] Def 2 | [8]'s coefficient sequences are complex and [19]'s are real. The β(n)β̄(n+ℓr) of Lemma 23 is the complex form [15] uses, and [8] notes the reduction by real and imaginary parts. No effect |
| F7 | FORM | (A.3) vs [8] (2.5) | (A.3) sums q ≤ x^{1/2+2ω} for every a0; [8]'s E_r sums q ≤ x^{1/2+2ω−ε} for one primitive class mod P_I. The latter is a sub-case |

**Counts.** 7 findings:
- in [8]: 0 ERROR, 0 GAP, 1 TERSE (F5);
- in [19]: 2 MISPRINT (F1 is a missing hypothesis that makes the statement literally false, harmless in
  application; F3) and 2 TERSE (F2, F4);
- 2 FORM.

11 steps (3 for Lemma 24, 8 for Lemma 26), plus the hypotheses table. Script: 26 checks, 0 failures, 8 negative
controls, 3.6 s.

## Classification

- **Lemma 24:** [P]. It is proved here in the corrected form (B ≤ q/2, or more generally B ≤ q − qM^{-1+ε}; M ≥ (log x)^C), from the exact finite Fourier
  identity [C: A1] and [15]'s Poisson tail bound, whose proof was read and redone. As printed it is false for
  every B ≥ q (F1). The use in Lemma 26 is inside the corrected range.
- **Lemma 26 from Lemmas 23, 24, 25:** [P + C], relative to Lemma 23 and to (A.3) / Lemma 25 (checked in the A1-A2 card).
- **Lemma 23:** **[Cl]**. It is a citation of [15] §5.3, which is not re-proved here. All its hypotheses hold for
  [8]'s parameters and moduli [Lit + C]. For [8]'s dense moduli, it is [15] §5.3 with (j,k) = (1,1) (F5).
- Prop 2.18 of [8] stays **[Cl]**: [15] §5.3, Deligne/Katz, Lemma A.3 and [15] Thm 2.8 are not re-proved. (3.11)
  remains **Open**. 186 stays **not adopted**.

## Not checked

- [15] §5.3 pp. 43-49 (Lemma 23's content): the Cauchy-Schwarz/dispersion expansion (5.19)-(5.21), the ℓ = 0
  diagonal, the use of Siegel-Walfisz, and the Lemma 5.2 / Cor 5.3 discard (parallel card).
- Deligne/Katz, Bombieri-Vinogradov (Prop 2.15), and [15] Thm 2.8 (larger γ).
- A rigorous (non-float) evaluation of the Poisson tail for a concrete bump. Only the asymptotic argument [P] and a
  float illustration [C-num: A5] are given.
- Whether [8]'s order-three ladder rows ([14] Lemma 1.1, 67 rows) all satisfy C1's inclusions. C1 uses the p. 12
  example and C1b uses random triples. The rows' (2.14) margins were checked in `notes/oai186-lemma11-analytic.md`,
  and C1b shows that (2.14) alone implies the inclusions.

Next unresolved: [15] §5.3 (5.19)-(5.21) dispersion set-up with dense moduli, (j,k) = (1,1) (= the content of [19] Lemma 23; parallel card `notes/oai186-pm53-setup-check.md`).
