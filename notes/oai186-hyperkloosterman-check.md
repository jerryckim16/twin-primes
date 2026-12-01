# Rung 186: [8] §A.3, hyper-Kloosterman correlations (Lemma A.4, C_p(a,b;h), Lemma A.5)

2026-12-01, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the project's bound.
186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

## Audit (fresh context, 1 Dec 2026)

Independent re-check. [8] re-fetched into `/tmp/claude-0/aud-hk/pdf/` (SHA-256 matches), p. 33 read as text and as an
image; [5] re-fetched (SHA-256 matches), Props. 2 and 6 read (p. 3 as an image). Every quotation below matches the page.
The script was re-run (33/33 PASS, 21 s; output identical except runtime). Orthogonality (step 4) and the Fourier
identity (step 7) were re-derived by hand. An independent float script (`/tmp/claude-0/aud-hk/code/indep.py`, brute
force, outside this repo) confirms C_p(a,b;0), C_p(a,b;h) = S(a/h,b/h) − p^{-2}, the Fourier identity, and the p / 9√p / 3√p
bounds for p ∈ {2, 3, 67, 71}, with deviation < 5e-13. **0 ERROR, 1 GAP, 2 OVERSTATEMENT, 3 SLIP, 1 STYLE.** None of
these concerns [8]. The conclusion (no ERROR or GAP in [8] §A.3 *through Lemma A.5*) stands.
- **GAP (coverage, Parts A-C).** The script uses only 3 ≤ p ≤ 61, but Lemma A.4 and the C_p bounds are stated for every
  prime, and p = 2 enters Lemma A.5. Closed by the independent run above: at p = 2, C_2(1,1;0) = 1/4, C_2(1,1;1) = −1/4
  (S is an empty sum), and the (A.6) sum is empty.
- **OVERSTATEMENT (step 11, D6N).** Six primes p ≤ 23 cannot refute an asymptotic ≪ q^{1/2+ε} bound. The refutation of
  [15] Lemma 6.25 as printed is the formula F(0) = (p − 1 − p^{-1} − p^{-2})/6 for all p, which is **[P]**: it follows from C1 at p
  and the h = 0 case of C7 (= −1/ℓ) at ℓ = 2, 3. D6N only illustrates it. Fixed in place.
- **OVERSTATEMENT (negative controls).** "12 negative controls" overcounts. C6N evaluates the closed formula only, and D4N2
  records that two formulas differ; neither could catch a faulty check. C1N, C1N2, C3N and C7N pass automatically once
  C1, C3 and C7 pass, so they guard only against a vacuous comparator. The data-sensitive controls are A4N, B1N, B3N, D1N and D4N.
- **SLIP (step 11, script summary).** D6 is a float comparison (tolerance 1e-9, CRT product of float Kl3), not exact.
  Fixed in place.
- **SLIP (error budget).** The bound "≤ 140 terms of modulus ≤ 9" is wrong for B1, C5 and C8, which evaluate exact integer vectors
  with coefficients up to ~p^4. The rounding error there is still < 1e-8 after normalisation, far below every margin, so
  no conclusion changes. Fixed in place.
- **SLIP (next implication).** The text lists Lemma A.6 first, but then calls the §7.3 rerun "the first of these". Fixed in place:
  in page order, Lemma A.6 comes first.
- **STYLE.** [Lit]/[Cl] labels are honest. Deligne (|Kl3| ≤ 3), Weil (|K2| ≤ 2√p) and the inputs to [5] Prop. 2 are
  consistently [Cl]. The float instances are presented as instances, not as proofs. No change needed.

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact unless marked float); **[Cl]** claimed in a source, proof not checked
here; **[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

## What is checked

The "next first unresolved implication" of `notes/oai186-masked-qvdc-check.md`: [8] §A.3 (p. 33), i.e.
- the normalisations Kl3(c;m) = m^{-1} Σ_{x1x2x3=c} e_m(x1+x2+x3) and K2(c;p) = Σ_{u∈F_p^×} e_p(u + c/u);
- Lemma A.4: |Kl3(c;p)| ≤ 3, and (A.6) |Σ_{t∈F_p∖{0,−1}} K2(A/t;p)K2(B/(t+1);p)| ≤ 8p√p, via [5] Prop. 2;
- the unit-masked correlation C_p(a,b;h) = Σ_{v∈F_p^×} Kl3(av;p) conj(Kl3(bv;p)) e_p(hv): the orthogonality formula
  C_p(a,b;0) = p1_{a=b} − 1 − p^{-1} − p^{-2}, the bound ≤ 8√p + p^{-2} for h ≠ 0 "via [5] Props. 2, 6", the case display
  (p if a = b, h = 0; 9√p otherwise), and the 3√p bound for the unit-masked Fourier coefficients of v ↦ Kl3(av;p);
- Lemma A.5 (A.7) and its proof via [15] Lem. 6.25, Lem. 4.9(i), Rem. 6.10.

Not re-proved, and named where they enter (all **[Cl]**): Deligne's bound |Kl3(c;p)| ≤ 3 ([10] Thm 4.1.1; also
[15] Prop 6.9/Rem 6.10, [Lit] p. 69, which cite the same theorem); Weil's bound |K2(c;p)| ≤ 2√p for c ≠ 0; and, inside
[5] Prop. 2, Deligne's Weil II (Th. 3.3.1) plus the Kloosterman-sheaf facts of [5] Lemma 3 (rank 2, lisse on G_m, tame
at 0, Swan conductor 1 at ∞, purity), from which [5] derives dim H^1_c = 8. [15] Lemma 4.9 (completion) is
**[Lit, proof read]** in the masked-qvdc card and is not re-derived.

## Sources

- [8] OpenAI, "Improved short gaps between primes", fetched with curl on 1 Dec 2026 from
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf into the new empty directory
  `/tmp/claude-0/hk186/src.xUZP/`. SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`
  (matches). 39 pp. Pp. 32-35 read with `pdftotext -layout`; p. 33 also read as an image (`pdftoppm -r 150`), which
  corrects the text extraction (the proof of Lemma A.5 writes s′ = sd, not "s0"). Bibliography p. 37: [5], [10], [15].
- [5] É. Fouvry, E. Kowalski, Ph. Michel, "The Friedlander–Iwaniec character sum", note dated June 14, 2013, URL as
  given in [8]'s bibliography: https://people.math.ethz.ch/~kowalski/friedlander-iwaniec-sum.pdf. Not on arXiv (it
  is a note on the author's web page); fetched with curl into `/tmp/claude-0/hk186/s5.wroQ/`, HTTP 200, 5 pp.,
  SHA-256 `16ffe513e35e3ba9b6d2fcffc6ca5efed84879a9e217c993e1a0db1407f16f66`. All 5 pages read with `pdftotext
  -layout`; pp. 1 and 3 also as images. Used: p. 1 (definitions of S(α,β) and Kl2, Prop. 2), pp. 2-3 (proof of Prop.
  2: Lemma 3, Lemma 4), p. 3 (Prop. 6 and its proof).
- [15] D.H.J. Polymath, arXiv:1402.0811v3, from https://arxiv.org/pdf/1402.0811v3 into `/tmp/claude-0/hk186/s15.cTnx/`.
  SHA-256 `f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c` (matches earlier cards). Read: Lemma 4.4
  (p. 26), the normalisation FT_q(f)(h) = q^{-1/2} Σ f(x)e_q(hx), (4.11) (p. 29), Lemma 4.9 (pp. 29-30), (6.10),
  Prop 6.9, Rem 6.10, Prop 6.11 (pp. 68-69), Lemma 6.25 and its proof (p. 79, also as an image), Cor 6.26 and its
  proof (pp. 80-81).
- **Not opened:** [10] N. M. Katz, *Gauss sums, Kloosterman sums, and monodromy groups*, Ann. of Math. Stud. 116,
  Princeton UP, 1988. [8] gives no URL. It is a book, not open access, and no download was attempted. Its Thm 4.1.1 is
  used only through the [Cl] bounds above. [15] p. 69 and [5] p. 2 cite the same theorem for the same facts, but
  that is corroboration, not a reading. Added to `notes/sources-needed.md` (low priority).

Script: `code/oai186_hyperkloosterman_check.py`, run with `/usr/bin/python3 -I` (Python 3.13, standard library only).
Output: `code/oai186_hyperkloosterman_check.out`. **33 checks, 0 failures, 12 negative controls. Runtime 20 s.**
Exact checks work in Z[ζ_p] as integer exponent vectors (a vector is 0 iff it is constant), using p·Kl3 and K2 so
everything is integral, with products by Kronecker substitution in big integers. Composite-modulus identities are
compared in the group ring Z[Z/m], which is stronger than equality in C. The bounds are float (audit: rounding error < 1e-8 after normalisation, far below
every margin; B1, C5, C8 evaluate integer vectors with coefficients up to ~p^4).

## What [8] says (p. 33, [Lit], image read)

1. Normalisation Kl3(c;m) := m^{-1} Σ_{x1x2x3 ≡ c (m)} e_m(x1+x2+x3), "also for composite m". K2(c;p) := Σ_{u∈F_p^×}
   e_p(u + c/u), unnormalised.
2. **Lemma A.4.** For every prime p and nonzero c, A, B ∈ F_p: |Kl3(c;p)| ≤ 3 and (A.6). *Proof:* the first is
   [10, Thm 4.1.1(1)-(2), p. 49]: "rank three and weight two give the unnormalized bound 3p". "For the second,
   substitute u ↦ u^{-1} in [5, Prop. 2]. Its normalized sum is K2(c;p)/√p, so its bound 8√p gives the displayed
   bound. The two excluded poles are retained in both statements."
3. For ab ≠ 0, |C_p(a,b;h)| ≤ p if a = b and h = 0, and ≤ 9√p otherwise. "Indeed, orthogonality gives C_p(a,b;0) =
   p1_{a=b} − 1 − p^{-1} − p^{-2}. For h ≠ 0, [5, Props. 2, 6] give |C_p(a,b;h)| ≤ 8√p + p^{-2} with this
   normalization; the unit mask removes |Kl3(0;p)|² = p^{-2}. Orthogonality and [10, Thm. 4.1.1, rank two] also bound
   the unit-masked Fourier coefficients of v ↦ Kl3(av;p) by 3√p."
4. **Lemma A.5.** Let s, r1, r2 be squarefree with (s, r1r2) = 1 and a_i a unit mod r_i s. Put d = (r1,r2),
   u_i = r_i/d, q = s[r1,r2] and G = (a2u1³ − a1u2³, d)^{1/2}(a2r1³ − a1r2³, s)^{1/2}. For q, H ≤ x^{C0} and a smooth
   weight w_H (derivatives bounded by powers of log x): (A.7) |Σ_{(h,q)=1} w_H(h) Kl3(a1h; r1s) conj Kl3(a2h; r2s)| ≪
   x^ε(1 + H/q)√q G. *Proof:* s′ = sd; s′, u1, u2 are pairwise coprime, r_i s = u_i s′, q = s′u1u2. Apply [15, Lem.
   6.25] to (s′, u1, u2). Since (u1,u2) = 1, every unit-masked complete Fourier coefficient is
   ≪_η q^{1/2+η}(a2u1³ − a1u2³, s′)^{1/2} = q^{1/2+η}G, using a2r1³ − a1r2³ = d³(a2u1³ − a1u2³) and (s,d) = 1. For H ≥ 1,
   [15, Lem. 4.9(i)] gives completion cost O((1 + H/q)(log x)^C). For H < 1, use the O(1) support size and [15, Rem.
   6.10]. The case q = 1 is immediate.

What [5] says ([Lit]): p. 1, S(α,β) = Σ_{u∈F_p^×−{−1}} Kl2(α/u)Kl2(β/(1+u)) with Kl2(a) = p^{-1/2} Σ_{x∈F_p^×}
e((ax + x^{-1})/p), and Prop. 2: |S(α,β)| ≤ 8p^{1/2} for α, β ∈ F_p^×. Its proof (pp. 2-3) shows S = −tr(Fr | H^1_c)
for the rank-4 sheaf Kℓ2 ⊗ γ*Kℓ2 on U = P¹ − {0, −α, ∞}, and dim H^1_c = −(4·(−1) − 0 − 2 − 2) = 8. P. 3, Prop. 6:
Σ_{a∈F_p^×} Kl3(a) conj Kl3(αa) e(βa/p) = Σ_{t≠0,−β} Kl2(1/t)Kl2(α/(t+β)) − 1/p², with Kl3 normalised by 1/p, as in [8].

## Step table

| # | Step | Reconstruction | Status |
|---|---|---|---|
| 1 | Normalisations | [5]'s √p·Kl2(a) = Σ_x e_p(ax + 1/x) = K2(a;p) (x ↦ 1/x) [C: A1]. Kl3(0;p) = 1/p exactly, so \|Kl3(0;p)\|² = p^{-2}, matching [15] Rem 6.10 (q^{-(m-1)/2}, m = 3) [C: A2]. conj Kl3(c) = Kl3(−c), and K2 is real [C: A3]. [8]'s Kl3 has the same normalisation as [15] (6.10) and [5] Prop. 6 [Lit] | [P + C] |
| 2 | \|Kl3(c;p)\| ≤ 3 | Deligne/Katz **[Cl]** ([10] not opened; [15] p. 69 states \|Kl_m\| ≤ m with the same citation). "Rank 3, weight 2 ⇒ 3p" is the standard reading (3 Frobenius eigenvalues of modulus p for the unnormalised sum p·Kl3). Instances: max \|Kl3\| = 2.351 for p ≤ 61 [C float: A4]. With the wrong normalisation 1/√p the bound fails (18.4) [C: A4N, NEG] | [Cl]; [C] |
| 3 | (A.6) from [5] Prop. 2 | The (A.6) sum equals p·S(A,B) **with u = t literally**, the same two excluded points, exactly for all A, B ≠ 0 and p ≤ 61 [C: B2]. The only change is Kl2 = K2/√p (step 1). So \|Σ\| ≤ p·8√p. Reading "u ↦ u^{-1}" as the outer variable gives Σ_t K2(At)K2(Bt/(t+1)), which is the same sum reindexed [C: B3]. A genuinely different form (one argument inverted) is detected [C: B3N, NEG]. Instances: max \|Σ\|/(p√p) = 3.66 ≤ 8 [C float: B1]. Dropping the factor p fails [C: B1N, NEG] | [P + C] relative to [5] Prop 2 [Cl deep inputs]; finding 1 |
| 4 | Orthogonality C_p(a,b;0) | By hand: Mellin transform Σ_{c≠0}(pKl3(c))χ(c) = τ(χ)³, Parseval on F_p^×, \|τ(χ)\|² = p (χ ≠ χ0), τ(χ0) = −1: C_p(a,b;0) = (p−1)^{-1}[p^{-2} + p((p−1)1_{a=b} − 1)] = p1_{a=b} − 1 − p^{-1} − p^{-2}. Exact for p ≤ 61 [C: C1]. Wrong variants are caught: dropping −p^{-1} − p^{-2} [C: C1N, NEG]; the unmasked sum (which adds p^{-2}) [C: C1N2, NEG]. Scaling C_p(a,b;h) = C_p(1,b/a;h/a) [C: C4] | [P + C] |
| 5 | h ≠ 0 via [5] Props. 2, 6 | [5] Prop. 6 holds exactly in [5]'s variables for p ≤ 61, all α ≠ 0 and all β including β = 0 [C: C2]; its proof was read. With α = b/a, β = h/a and t = βu this gives the **exact identity C_p(a,b;h) = S(a/h, b/h) − p^{-2}** [C: C3]. Equivalently, the unmasked correlation over v ∈ F_p equals S(a/h,b/h) exactly, and the unit mask subtracts the v = 0 term \|Kl3(0)\|² = p^{-2}. This is precisely [8]'s sentence. a/h, b/h ≠ 0, so Prop. 2 applies: \|C_p\| ≤ 8√p + p^{-2} ≤ 9√p. A sign error (+p^{-2}) is caught [C: C3N, NEG]. Instances: max \|C_p\|/√p = 3.662 (h ≠ 0, p ≤ 61) [C float: C5] | [P + C] relative to [5] Prop 2; finding 2 |
| 6 | Case display | h = 0, a ≠ b: \|C_p\| = 1 + p^{-1} + p^{-2} ≤ 9√p. h = 0, a = b: 0 < C_p = p − 1 − p^{-1} − p^{-2} ≤ p [P, C: C6]. The diagonal really is of size p ("≤ 2√p" fails, 7.68√p at p = 61) [C: C6N, NEG] | [P + C]; finding 4 |
| 7 | Fourier coefficients ≤ 3√p | Exact identity (sum over x3 first): Σ_{v∈F_p^×} Kl3(av;p)e_p(hv) = K2(−a/h;p) − 1/p for h ≠ 0, and = −1/p for h = 0 [P; C: C7, p ≤ 61, all a, h]. A sign error in −a/h is caught [C: C7N, NEG]. With Weil \|K2\| ≤ 2√p **[Cl]** (the "rank two" of [8]) this is ≤ 2√p + 1/p ≤ 3√p. Instances: max 1.968√p [C float: C8] | [P + C] relative to Weil |
| 8 | Composite Kl3 (CRT) | m·Kl3(c;m1m2) = [m1Kl3(c·m̄2³; m1)]·[m2Kl3(c·m̄1³; m2)] in Z[Z/m], all c (units and non-units), 12 factorisations up to m = 35 [C: D1]. Without the cube it fails [C: D1N, NEG]. This is [15] Lemma 4.4 as used in the proof of Lemma 6.25 [Lit p. 79]. For units, \|Kl3(c;m)\| ≤ 3^{ω(m)} (instances, max ratio 0.53) [C float: D2] | [P + C] |
| 9 | Arithmetic of Lemma A.5's proof | s′ = sd, u1, u2 pairwise coprime; r_i s = u_i s′; q = s′u1u2; a2r1³ − a1r2³ = d³(a2u1³ − a1u2³); (a2u1³ − a1u2³, s′) = G² as printed. Exact, 11793 cases [C: D4]. The last identity uses (s,d) = 1 and fails without it [C: D4N, NEG] | [P + C] |
| 10 | [15] Lem. 6.25 applied to (s′, u1, u2) | Hypotheses: (s′,u_i) = 1 and a_i ∈ (Z/u_i s′)^× = (Z/r_i s)^× hold. Since [u1,u2] = u1u2 with (u1,u2) = 1, the factor (a2 − a1, n, u1, u2) is 1, and every prime of u1u2 divides exactly one modulus ([15]'s case d2 = 1, a Fourier coefficient: step 7). At p \| s′ the local sum is C_p(b1,b2;m) with b1 ≡ b2 ⇔ a1u2³ ≡ a2u1³ (mod p), since b_i = a_i·(u_i s′/p)‾³. By step 6 this is ≤ p when b1 ≡ b2 and m ≡ 0, and ≤ 9√p otherwise. Hence every unit-masked complete coefficient is ≤ 9^{ω(q)} q^{1/2}(a2u1³ − a1u2³, n, s′)^{1/2} ≤ 9^{ω(q)}q^{1/2}G, with 9^{ω(q)} ≪_η q^η. Float check of all coefficients F(n), 236 configurations (q ≤ 42 plus 5 more, up to q = 210, with d > 1 and s > 1), 88346 values: \|F(n)\| ≤ product of the local bounds (max ratio 0.975), and max \|F(n)\|/(√q G) = 3.27 [C: D5] | [P + C] relative to steps 5-7 |
| 11 | Why (s′, u1, u2) and not (s, r1, r2) | [15] Lemma 6.25 **as printed** has the factor (a2 − a1, n, r1, r2)^{1/2}, and this is false at primes of (r1,r2) when u1 ≠ u2. Family s = 1, r1 = 2p, r2 = 3p, a2 = 1, a1 ≡ 8/27 (p), n = 0: F(0) = (p − 1 − p^{-1} − p^{-2})/6 for all such p [P: C1 at p, C7 (h = 0) at 2 and 3; C float to 1e-9: D6], so \|F(0)\|/√q grows like √p while the printed factor is 1 (D6N only illustrates this for p ≤ 23; audit). This is already known to the project: `notes/drafts/2026-11-14-note-to-polymath8a-lemma-6-25.md`, `code/audit_sy236/pm8a_lemma625/`. [8]'s G is the corrected factor, and moving d into s′ uses Lemma 6.25 only in its correct (coprime) case. [8]'s G and [15] Cor 6.26's factor genuinely differ [C: D4N2] | [P + C]; finding 3 |
| 12 | Completion, H ≥ 1 | f(h) = 1_{(h,q)=1}Kl3(a1h;r1s)conj Kl3(a2h;r2s) is q-periodic, so the unit mask needs no Möbius step (unlike [15] Cor 6.26's proof). (4.12): \|Σ w_H f − (H′/q)Σ_{mod q} f\| ≪ q^{1/2}(log)^{O(1)} sup_{h≠0}\|FT_q f\|. With FT_q normalised by q^{-1/2} ((4.11)), this is ≪ (log)^{O(1)} q^{1/2+η}G. The main term is (H′/q)·\|F(0)\| ≪ (H/q)(log)^{O(1)}q^{1/2+η}G. Total ≪ x^ε(1 + H/q)√q G | [P] relative to Lem. 4.9 [Lit]; finding 5 |
| 13 | H < 1 and q = 1 | H < 1: w_H(h) = ψ((h − h0)/H) has O(1) integer points. Each term is ≤ ‖ψ‖_∞ 9^{ω(q)} (step 8) ≪ x^ε ≤ x^ε√q G. q = 1: Kl3(·;1) = 1, and Σ_h w_H(h) ≪ (1 + H)(log x)^{O(1)} | [P] relative to Rem. 6.10 [Cl] |

## Findings

**No ERROR and no GAP in [8] §A.3 through Lemma A.5.**

1. **FORM ([8] p. 33, proof of Lemma A.4).** "Substitute u ↦ u^{-1} in [5, Prop. 2]" is not needed. The (A.6) sum is
   literally p·S(A,B) of [5], with [5]'s own variable u = t [C: B2]. Both readings of the sentence are harmless. If u
   is read as the inner variable of Kl2, the substitution is the normalisation step (A1). If u is read as [5]'s outer
   variable, it is a reindexing of F_p ∖ {0,−1} that gives an equal sum [C: B3]. Only the normalisation
   Kl2 = K2/√p matters, and [8] states it.
2. **TERSE ([8] p. 33, C_p for h ≠ 0).** [8] does not give the change of variables. The exact statement is
   C_p(a,b;h) = S(a/h, b/h) − p^{-2} (Prop. 6 with α = b/a, β = h/a, then t = (h/a)u) [P + C: C2, C3]. It also leaves
   implicit that [5] Prop. 6 is itself already unit-masked, so the −p^{-2} there *is* the removed v = 0 term. [8]'s
   wording ("give ≤ 8√p + p^{-2}; the unit mask removes |Kl3(0;p)|² = p^{-2}") is correct under this reading
   [C: C1N2, C3].
3. **FORM ([8] Lemma A.5 versus [15]).** [8]'s factor G = (a2u1³ − a1u2³, d)^{1/2}(…, s)^{1/2} replaces [15] Cor
   6.26's (a2 − a1, r1, r2)^{1/2}(…, s)^{1/2}. This is the correct factor. [15] Lemma 6.25 as printed is false at
   primes of (r1,r2) [C: D6N]; this is known to the project, see step 11. [8] applies Lemma 6.25 only with coprime
   (u1, u2), where its statement and proof are correct (step 10). [8] does not say that it deviates from [15], so the
   correction is silent. This is a presentation point, not a defect of [8].
4. **FORM (case display).** The separate case "≤ p when a = b, h = 0" only matters for p > 81, since p ≤ 9√p
   otherwise. It is still needed for large p, because C_p(a,a;0) ≈ p [C: C6N].
5. **TERSE ([8] Lemma A.5, completion).** [15] Lemma 4.9 assumes derivative bounds log^{O(1)} M at M = H. [8]'s w_H
   has bounds in powers of log x. As in the masked-qvdc card (step 5), Lemma 4.9's proof only uses Fourier decay, so
   the cost is (log x)^{O(1)}. [8] writes "(log x)^C" and absorbs it into x^ε. This is fine but not argued.
6. **MISPRINT (in [5], not [8]; harmless).** [5] p. 3, proof of Lemma 4, writes χ_c = dim H^0_c − dim H^1_c +
   dim H^1_c (the last term should be H^2_c) and "characteristic us −1". The computation 4·(−1) − 0 − 2 − 2 = −8 is
   correct.

## Classification

**Proved relative to named inputs.** [8] §A.3 through Lemma A.5 reconstructs step by step ([P + C], steps 1-13):
- Lemma A.4 (A.6) is [5] Prop. 2 times p, exactly. It rests on Deligne's Weil II and Katz's Kloosterman-sheaf facts
  **[Cl]**; [5]'s Euler-characteristic count was read.
- |Kl3(c;p)| ≤ 3 is Deligne/Katz **[Cl]** ([10] not opened).
- The orthogonality formula and the identities C_p = S(a/h,b/h) − p^{-2} and FT = K2(−a/h) − 1/p are exact.
  They are proved by hand and verified for p ≤ 61. With [5] Prop. 2 and Weil **[Cl]** they give 9√p and 3√p.
- Lemma A.5 follows from these local bounds, the CRT factorisation, [15] Lemma 6.25 in its coprime case (proof
  read; here replaced by the explicit local bounds), and [15] Lemma 4.9 **[Lit]**.

Counts: 13 steps. 6 findings: 0 ERROR, 0 GAP, 2 TERSE, 3 FORM, 1 MISPRINT (in [5]).
Script: 33 checks, 12 negative controls (5 data-sensitive; audit), 0 failures, 20 s.

**Next first unresolved implication.** [8] p. 34, the rest of §A.3. Not checked here:
- Lemma A.6 (gcd average): Σ_{m∈I,n∈J}(D, c1m − c2n)^{1/2} ≤ τ(D)(L_I L_J + L_J√D) for (c1,D) = 1. This is
  elementary and finite-checkable.
- The application paragraph to [15] §7.3 (pp. 90-93):
  - a_i = A m̄_i, Δ = m1u1³ − m2u2³, T = d³Δ, and G = (d,Δ)^{1/2}(s,T)^{1/2} "after cancelling Am1m2";
  - Σ_{s≤K}(T,s)^{1/2} ≤ Kτ(|T|) off the diagonal T = 0;
  - Σ_{m1,m2≍M}(d, m1u1³ − m2u2³)^{1/2} ≪ x^{o(1)}(M² + M√d) via Lemma A.6;
  - "the replacement s′ = sd occurs only in the correlation estimate, leaving the scale S and dense divisor unchanged";
  - the assembly "together with Proposition 2.15 and Lemmas A.2 and A.3 … the application of [15, §7]" (the Type III
    estimate).
- In page order, the next implication is Lemma A.6 (elementary). The first substantive one is that [15] §7.3's
  diagonal/off-diagonal split, rerun with [8]'s G in place of [15]'s factor, still gives [15]'s final Type III bound (audit).

## Script summary

`code/oai186_hyperkloosterman_check.py` (33 checks; ids A1-A4, B1-B3, C1-C8, D1-D6; negative controls A4N, B1N, B3N,
C1N, C1N2, C3N, C6N, C7N, D1N, D4N, D4N2, D6N). Exact: A1-A3, B2, B3, C1-C4, C7, D1, D4. Float (D6 to 1e-9; audit), with the observed maximum ratio printed: A4 (2.351/3), B1 (3.662/8), C5 (3.662/9), C8 (1.968/3), D2
(0.527), D5 (0.975 against the local-bound product; 3.27 against √q G). Primes 3 ≤ p ≤ 61 in Parts A-C (C4: p ≤ 13).
Composite moduli q up to 210 in Part D. Runtime 20 s on one core.
