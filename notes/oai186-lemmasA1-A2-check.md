# Rung 186: [8] §A.1, Lemma A.1 (divisor bounds, via Shiu) and Lemma A.2 (zero frequency), (A.1)-(A.3)

2026-12-01, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the project's bound.
186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open. Audited 1 Dec 2026
(fresh context); see the block below.

## Audit (fresh context, 1 Dec 2026)

Adversarial re-check. [8] re-fetched into `/tmp/claude-0/aud-a12/pdf/` (SHA-256 `456f05e0...0b930`, matches), [15]
v3 into `/tmp/claude-0/aud-a12/pm/` (`f4b4556f...b65c`, matches). Re-read [8] pp. 5, 7, 31-32, 34-38 and [15] Lemma 1.3
(pp. 6-7), p. 19 (3.12)-step, p. 20 (Lemma 3.4(iii) proof), Cor 5.3 (p. 43), p. 49, §7.1-7.3. Independent code:
`code/oai186_lemmasA1_A2_audit_check.py` (`/usr/bin/python3 -I`, 4 s; output `.out`): Step 1 of the LWW card,
τ(n) ≤ 2^{2k−1}max_{d|n, d^k≤n}τ(d)^{2k}, on 17,700 (n, k) cases, k ≤ 5, n up to ~10^40 built from known
factorisations (primorials, prime powers 2^79, products of 1-9 large primes with and without a factor 2, n = 1,
all n < 3000, random mixed), exact divisor enumeration: 0 failures (max ratio 2^{−k}, e.g. at products of k − 1 distinct large primes; the
constant-1, exponent-(2k−1) variant fails 1130 times); Prop E middle form on 105 random (I, q, a, m ≤ 3, k ≤ 4)
with I of 100-5000 integers at heights 10^6-10^12 (τ by segmented factorisation): 0 failures.

Re-derived without change: Step 1 (t = n^{1/(2k)}; Ω(n_1) ≤ 2k − 1; closed greedy blocks in (t, t²], at most 2k − 1
of them; edge cases n = 1, n < 4^k (then n_2 = 1), prime powers, few large primes all fine); Prop E (CRT class mod dq,
count ≤ ⌊K/(dq)⌋ + 1, Σ τ^j/d ≤ (1 + log y)^{2^j}); its use in Lemma A.1 (k with 1/k < 1 − ϑ, mass ≤ (H/q)(log x)^M,
mean via the q = 1 case, D ≥ A + M + 2^{J+1}); Lemma A.2 with constant ⌊2cL/q0⌋ + 1; (A.3) from [15] p. 49 and the
ratio. "D chosen last" matches [8]'s only (A.1)-type use (p. 38: "Fix j ≥ 2 ... bounded by τ_j(n)L^{C0},
independently of the saving and mesh"; "Choose D, E after the desired saving"; Q ≤ x^{0.53}, so k = 3 works).
TERSE 5 confirmed: [15] §7 is the Type III argument (Thm 7.1); its only "zero frequencies" (p. 83, sketch) are the
completion main term, and there is no q0 = (q1, q2) or ℓr-shift sum to which Lemma A.2 could apply.

| # | Class | Location | Finding | Fix (applied) |
|---|---|---|---|---|
| A1 | OVERSTATEMENT | Finding 1; "Use in Lemma A.1" | "covers everything [8] takes from Shiu" lists only the two direct citations (pp. 7, 31) and Cor 5.3. [8] also imports (1.4) at p. 38 ("Convolution closure [15, proof of Lem. 3.4(iii)]"; [15] p. 20 applies (1.4) to Σ_{d≡b(r)}α(d) with r ≤ log^B x) and inside [15] results kept as deep inputs ([15] p. 19, Lemma 1.3 for q ≤ x^{1/2+2ϖ} on short intervals; p. 49, Finding 4). The ones read are in Prop E's range q ≤ y^{1−η}, primitive class, so they are covered, but the [15]-internal uses were not all located. Prop E does not give (1.4) in its full stated range (q up to y, + x^{o(1)}); nothing read needs that | Finding 1 and the "Use" paragraph reworded (scope: direct citations, Cor 5.3, [15] Lemma 3.4(iii); not a census of [15]) |
| A2 | GAP (card coverage) | Sources say pp. 35-38 read as "uses of A.1/A.2"; not analysed | [8] p. 35 ("By [15, §5.3, Cor. 5.3] and Lemma A.1, discard moduli whose part on primes ≤ D0 exceeds exp((log x)^{2/3})") and p. 37 (Lemma 2.20: "Lemmas A.1 and A.2 for the exceptional ... terms"): the exceptional set saves only a power of log (Lemma 5.2 of [15]), so the trivial bound must lose only (log x)^{O(1)}; Lemma A.1's stated x^ε(N/q + 1) would not do. The needed bound is [15] (1.4) (Shiu) or Prop E. Separately, p. 38 applies Lemma A.1 to majorants ≤ τ_j(n)L^{C0}, which are coefficient sequences, not divisor-bounded (Def 2.5) | New Finding 6: TERSE in [8] pp. 35, 37, 38 (outside §A.1), repaired by Prop E; "Use" paragraph notes the L^{C2} factor costs only D ≥ A + M + 2^{J+1} + C2 |
| A3 | SLIP | Classification | "all three coprimality hypotheses shown necessary on data [C: B3N2, B3N3]": the controls cover (b2, q0) and (r, q0) only | Reworded: (b1, q0) follows by the symmetry n ↔ n + ℓr, b1 ↔ b2, ℓ ↔ −ℓ |
| A4 | STYLE | Header | "Not yet audited" | Updated |

Counts: 0 ERROR, 1 GAP (card coverage; does not affect any [P] claim), 1 OVERSTATEMENT, 1 SLIP, 1 STYLE. **Verdict:**
Step 1 and Prop E are correct; Prop E's use in Lemma A.1 stands, and D can be chosen last as [8] does. "No error or
gap in [8] §A.1 (pp. 31-32)" stands. Outside §A.1, [8]'s pp. 35/37 citations of Lemma A.1 need a log-power
progression bound that Lemma A.1 as stated does not contain (TERSE; Prop E or [15] (1.4) supplies it).

Labels: **[Lit]** read in the source at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed with the script below (exact unless marked float); **[Cl]** claimed in a source, proof not checked
here; **[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT / FORM.

## What is checked

The "next first unresolved implication" of `notes/oai186-lemmaA6-check.md`: [8] §A.1, pp. 31-32, i.e.
- Lemma A.1: the bounds Σ|v|² ≪ N(log x)^C and Σ_{n≡a(q)}|v(n)| ≪_ε x^ε(N/q + 1) for coefficient sequences, and (A.1)
  Σ_{q≤x^ϑ} τ(q)^J max_{(a,q)=1}|Δ(u; a mod q)| ≪_A x(log x)^{-A} for divisor-bounded u on short intervals;
- Lemma A.2: (A.2) Σ_{|ℓ|≪L} Σ_n |β(n)β(n+ℓr)|C(n,ℓ) ≪ (1 + L/q0) Σ|β|², and (A.3) |Σ'_0| ≪ MN(log x)^C(1 + N/(RD0)),
  with its ratio O((log x)^C(R/N + D0^{-1})) to MN²/R;
- whether the project's elementary divisor bound (`notes/parity-attempts/2026-11-29-lww-divisor-bound.md`) covers
  what [8] takes from Shiu [18].

## Sources

- [8] fetched with curl on 1 Dec 2026 from https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf
  into the new empty directory `/tmp/claude-0/a12/src.8Z83/`. SHA-256 `456f05e0...0b930` (matches). Pp. 31-32 read
  with `pdftotext -layout` and as images (`pdftoppm -r 130`); also p. 5 (Defs 2.5-2.6, (2.3)), p. 7 (Prop 2.11 proof),
  p. 34 (closing sentence), pp. 35, 36, 37 (the uses of A.1/A.2), p. 37 (bibliography [15], [18], [19]).
- [15] Polymath8a, arXiv:1402.0811v3, fetched into `/tmp/claude-0/a12/pm.OJk3/`. SHA-256 `f4b4556f...b65c` (matches).
  Read: Lemma 1.3 and its proof (pp. 6-7); Lemma 5.2, Cor 5.3 (p. 43); §5.3 from (5.19) to (5.26) (pp. 46-49).
  Also text-searched §§7.1-7.3 (pp. 84-94) for q0, D0 and ℓr-shifts.
- [19] Stadlmann, arXiv:2309.00425v3, fetched into `/tmp/claude-0/a12/st.PJnG/`. SHA-256 `d356514b...a399` (matches the
  value in `notes/oai186-distinputs-check.md`). Read: Appendix A, Lemmas 23-25 (pp. 39-40).
- [18] Shiu 1980: **not opened**. Already listed in `notes/sources-needed.md` (not duplicated). Not needed below.

## What [8] says ([Lit], pp. 31-32, image read)

- Lemma A.1 (Divisor bounds in progressions). "Fix 0 < ϑ < 1 and the coefficient bounds. Uniformly for coefficient
  sequences v at polynomially bounded scales N, one has Σ_n|v(n)|² ≪ N(log x)^C and Σ_{n≡a(q)}|v(n)| ≪_ε x^ε(N/q+1).
  If a divisor-bounded sequence u is supported in [cx, Cx] and in a fixed number of intervals of total length
  O(x(log x)^{-D}), with coefficient bounds independent of D, then for fixed J, A and sufficiently large D, (A.1)."
- Proof: [15, Lem 1.3(i),(ii)] and the count O(N/q + 1); enlarge each interval to length ≍ H = x(log x)^{-D}; Shiu
  [18, Thm 1, (2.1)-(2.2)] for "a fixed divisor-power majorant" bounds the progression mass and the reduced-residue mean
  by Hφ(q)^{-1}(log x)^C, its length conditions holding for q ≤ x^ϑ with 0 < α < min{1/2, 1 − ϑ}; q = 1 has zero
  discrepancy; finally Σ_{q≤x^ϑ} τ(q)^J/φ(q) ≪ (log x)^{C'}.
- Lemma A.2 (Zero frequency). (b1b2r, q0) = 1, 0 ≤ C(n,ℓ) ≤ 1 bounded by 1[(b1−b2)n + b1ℓr ≡ 0 (q0)], L ≥ 1, β finitely
  supported: (A.2). "In the dispersion reduction of [15, §5.3] and [19, Appendix], the noncoprime zero-frequency
  contribution satisfies" (A.3), D0 := exp((log x)^{1/3}). Proof: 2|uv| ≤ |u|² + |v|²; one class of ℓ mod q0 for fixed n,
  and, with m = n + ℓr, (b1−b2)m + b2ℓr ≡ 0, one class for fixed m; then "insert L ≍ N/R in [15, §5.3, preceding
  (5.26)]; harmonic summation over q0 ≥ D0 and Σ|β|² ≪ N(log x)^C give (A.3)"; R/N ≪ x^{-2ε} in the applications.
- Definitions (p. 5): Δ(f; a mod q) := Σ_{n≡a(q)} f(n) − φ(q)^{-1}Σ_{(n,q)=1} f(n) (2.3); divisor-bounded:
  |α(n)| ≪ τ(n)^C (Def 2.5); coefficient sequence: |α(n)| ≪ τ(n)^{C1}(log x)^{C2}, finitely supported (Def 2.6).

## Step table

| # | Claim | Argument | Status |
|---|---|---|---|
| 1 | Σ_n\|v\|² ≪ N(log x)^C | \|v\|² ≤ τ^{2C1}L^{2C2} on [cN, CN]; Σ_{n≤y}τ(n)^j ≤ Σ_{n≤y}τ_{2^j}(n) ≤ y·H_y^{2^j−1} (τ^j ≤ τ_{2^j}; Σ_{n≤y}τ_M(n) ≤ yΣ_{e≤y}τ_{M−1}(e)/e ≤ yH_y^{M−1}); log N ≪ log x | [P] + [C: A2, A3] |
| 2 | Σ_{n≡a(q)}\|v\| ≪_ε x^ε(N/q+1), any class a | τ(n)/n^ε ≤ ∏_{p<2^{1/ε}} max_j (j+1)p^{-jε} = O_ε(1); N ≤ x^{O(1)}; at most (C−c)N/q + 1 terms | [P] |
| 3 | q = 1 has zero discrepancy | (2.3) with φ(1) = 1 | [P] + [C: A6a] |
| 4 | Shiu bound Hφ(q)^{-1}(log x)^C for mass and mean, q ≤ x^ϑ | [18] not opened | [Cl], **replaced by step 5** |
| 5 | Elementary replacement (Prop E below) | LWW card Steps 1-2 plus a divisor count in a progression | [P] + [C: A1-A5] |
| 6 | Σ_{q≤y}τ(q)^J/φ(q) ≤ (1+log y)^{2^{J+1}} | q/φ(q) ≤ 2^{ω(q)} ≤ τ(q), then step 1's sum | [P] + [C: A4a, A4] |
| 7 | (A.1) | \|Δ\| ≤ mass + mean; steps 5, 6; D ≥ A + M + 2^{J+1} chosen after J, A, ϑ, C | [P] + [C: A6 model] |
| 8 | One class of ℓ per n, per m | (b1r, q0) = 1, resp. (b2r, q0) = 1; identity (b1−b2)(m−ℓr) + b1ℓr = (b1−b2)m + b2ℓr | [P] + [C: B1, B2] |
| 9 | (A.2), explicit: LHS ≤ (⌊2cL/q0⌋+1)Σ\|β\|² for \|ℓ\| ≤ cL | ½ΣΣ(\|β(n)\|² + \|β(n+ℓr)\|²)C; step 8 for each half | [P] + [C: B3] |
| 10 | Hypotheses of (A.2) hold in [15]/[19] | [15] p. 47: b1, b2 coprime to P_I; p. 48 "q0 is coprime to rb1", q0 = 1 or q0 ≥ D0. [19] Lemma 23 (p. 40): (b1b2, P(x^δ)) = 1, q_i r \| P(x^δ) squarefree, so (r, q0) = 1, and (q_i, P(D0)) = 1 | [Lit] + [P] |
| 11 | Σ'_0 set-up | [15] p. 49 display: Σ'_0 ≪ (M log^{O(1)}x/R)Σ_{r≍R}Σ_{\|ℓ\|≪L}Σ_{1≠q0≪Q}q0^{-1}Σ_{q1,q2≍Q/q0}(q1q2)^{-1}Σ_n …C(n), L := N/R (p. 47); [8] keeps \|β(n)β(n+ℓr)\| in place of [15]'s (τ(n)τ(n+ℓr))^{O(1)} | [Lit] (not re-derived from Lemma 4.9(ii)) |
| 12 | (A.3) | Step 9 per (r, q0, q1, q2): ≪ (1 + N/(Rq0))N(log x)^C; Σ_{q1,q2}: weight ≤ 4/q0 [C: C1]; Σ_{D0≤q0≪Q} q0^{-1}(1 + N/(Rq0)) ≤ H_Q + (N/R)/(D0−1) [C: C2]; gives MN(log x)^{C+1}(1 + N/(RD0)) | [P] relative to step 11 |
| 13 | Ratio O((log x)^C(R/N + D0^{-1})) | exact identity | [P] + [C: C3] |
| 14 | "every fixed logarithmic saving" | R/N ≪ x^{-2ε} ([8] (A.10) p. 35; p. 37 display) and D0^{-1} = exp(−(log x)^{1/3}) | [Lit] + [P] |

**Prop E (elementary, [P]).** For integers m, k ≥ 1, X ≥ 1, an integer interval I ⊆ [1, X] with K elements, q ≥ 1 and
(a, q) = 1:
  Σ_{n∈I, n≡a(q)} τ(n)^m ≤ 2^{m(2k−1)} Σ_{d^k≤X, (d,q)=1} τ(d)^{2km}(⌊K/(dq)⌋ + 1) ≤ 2^{m(2k−1)}(1+log X)^{2^{2km}}(K/q + X^{1/k}).
Proof. Step 1 of the LWW card gives τ(n) ≤ 2^{2k−1}τ(d*)^{2k} with d* | n, d* ≤ n^{1/k}, so τ(n)^m ≤
2^{m(2k−1)}Σ_{d|n, d^k≤n}τ(d)^{2km}. Swap sums. If d | n and n ≡ a (q) with (a,q) = 1 then (d,q) = 1, and the n form one
class mod dq, at most ⌊K/(dq)⌋ + 1 of them. Finally Σ_{d≤y}τ(d)^j/d ≤ (1+log y)^{2^j} (LWW card Step 2) and
Σ_{d≤y}τ(d)^j ≤ y(1+log y)^{2^j}. ∎ (The middle form is what the script checks: [C: A5, A5b].)

**Use in Lemma A.1 ([P]).** Take m = ⌈C⌉ for |u| ≪ τ^C (Def 2.5) and fix k = k(ϑ) with 1/k < 1 − ϑ. Each enlarged
interval has K ≍ H = x(log x)^{-D}, X ≤ 2Cx, and for q ≤ x^ϑ, X^{1/k} ≪ x^{1/k} ≤ x^{1−ϑ}(log x)^{-D} ≤ H/q for
x ≥ x0(D). So mass ≪ (H/q)(log x)^{M} and mean = φ(q)^{-1}Σ_{n∈I,(n,q)=1}τ^m ≪ (H/φ(q))(log x)^{M} (q = 1 case of
Prop E), M = 2^{2km}. Summing with step 6: Σ_q τ(q)^J max_a|Δ| ≪ x(log x)^{M+2^{J+1}−D}. M depends on ϑ and the
coefficient bound only, so D ≥ A + M + 2^{J+1} gives (A.1). The log power is far worse than Shiu's, which is
irrelevant: D is chosen last. The same Prop E gives Prop 2.11's input E(q) ≪ xφ(q)^{-1}(log x)^{O(1)} for q ≤ x^θ,
θ < 1 (p. 7, [Lit]: interval of length ≍ x), and [15]'s "trivial bound" |Δ(α⋆β; a (d))| ≪ xD^{-1}τ(d)^{O(1)}log^{O(1)}x
in Cor 5.3 (p. 43, from (1.4)) for d ≤ x^{1−η}, since |α⋆β| ≤ τ^{1+2C1}(log x)^{2C2}. If u is only a coefficient sequence
(|u| ≪ τ^{C1}(log x)^{C2}, as for [8]'s p. 38 majorants τ_j(n)L^{C0}), the same argument needs D ≥ A + M + 2^{J+1} + C2
(audit A2). This is the direct Shiu content of [8], not a census of [15]'s internal uses (audit A1).

## Findings

1. **TERSE (Lemma A.1, Shiu citation).** "[18, Thm. 1, (2.1)-(2.2)]" and the condition 0 < α < min{1/2, 1 − ϑ} cannot be
   matched against [18] (not opened). Only the arithmetic is checkable: with Y = H, k = q ≤ x^ϑ, a condition of the form
   q ≤ Y^{1−α} holds for large x iff α < 1 − ϑ. **Resolved for the project** by Prop E: Lemma A.1, as stated, is [P]
   without Shiu. This answers the task question: the 2026-11-29 LWW argument, extended from the single progression ℓh − 2
   to a general primitive progression and to τ^m, covers [8]'s two direct citations of Shiu (Lemma A.1,
   Prop 2.11's proof), [15] (1.4) in the range d ≤ x^{1−η} used by Cor 5.3, and the (1.4) step of [15] Lemma 3.4(iii)
   imported at [8] p. 38 (audit A1). [15]-internal uses of (1.4) inside results kept as deep inputs were not all
   located; those read are in Prop E's range. It does not give Shiu's log power, nor (1.4) for q close to y.
2. **FORM (Lemma A.1 statement).** "Fix 0 < ϑ < 1" is needed only for (A.1); the first two bounds are standard divisor
   estimates, and the second holds for every residue class a, not only primitive ones. The order of choices (J, A, ϑ,
   coefficient bounds, then D, then x large) is stated correctly ("coefficient bounds independent of D").
3. **FORM (Lemma A.2 contains a second, non-self-contained statement).** (A.3) is not a consequence of the lemma's
   hypotheses; it is a statement about the term Σ'_0 of [15] p. 49 (and [19] Lemma 25, p. 40), whose set-up (step 11)
   is taken from [15] as read, not re-derived. The harmonic sum Σ_{D0≤q0≪Q}1/q0 ≪ log x costs one more log, absorbed
   in C. Relative to step 11, (A.3) is correct [P].
4. **FORM (relation to [15]).** [8]'s route is substantively cleaner than [15]'s. [15] p. 49 bounds
   Σ_{|ℓ|≪L} τ(n+ℓr)^{O(1)} 1[ℓ in one class mod q0] ≪ (1 + L/q0)log^{O(1)}x "by Lemma 1.3"; but Lemma 1.3(iii) (p. 6)
   concerns initial segments d ≤ y and carries τ(q)^{O(1)} and + x^{o(1)} terms, while here the progression n + ℓr has
   modulus rq0 and starts at n. The outcome in [15] survives (an x^{o(1)} loss on the MN term is beaten by
   R ≪ x^{−3ε}N), so this is **TERSE in [15]**, not in [8]. [8]'s 2|uv| step needs only Σ|β|² ≪ N(log x)^C (step 1).
   [19] Lemma 25 cites [15] p. 2126 for the same pointwise bound.
5. **TERSE (p. 34 closing sentence, [8]).** "Together with Proposition 2.15 and Lemmas A.2 and A.3, these estimates give
   the application of [15, §7]." [15] §§7.1-7.3 contain no q0 = (q1, q2), no D0 and no ℓr-shift correlation (text
   search of pp. 84-94; the first q0 after §5.3 is in §8.1, p. 94). Where Lemma A.2 enters the Type III argument is not
   stated, and we could not locate it. Since Lemma A.2 is true ([P]), citing it cannot make the argument wrong; but
   if [8] meant a different zero-frequency term in §7, that term is not covered by this card.

6. **TERSE ([8] pp. 35, 37, 38; outside §A.1; added by audit A2).** p. 35 and p. 37 cite Lemma A.1 for discarding
   moduli with a large D0-smooth part; that set saves only powers of log x ([15] Lemma 5.2), so the trivial bound may
   lose only (log x)^{O(1)}, which Lemma A.1's x^ε(N/q + 1) does not give. [15] (1.4) (via Cor 5.3, also cited) or
   Prop E does. p. 38 applies Lemma A.1 to majorants ≤ τ_j(n)L^{C0}, coefficient sequences rather than divisor-bounded
   ones; Prop E covers this at the cost of C0 in D.

No ERROR, no GAP, no MISPRINT in [8] pp. 31-32. Counts: 14 steps; 5 findings: 0 ERROR, 0 GAP, 2 TERSE (1, 5), 3 FORM
(2, 3, 4), 0 MISPRINT (finding 4 records a TERSE point in [15], not [8]). The audit added finding 6 (TERSE in [8] outside
§A.1).

## Classification

**Lemma A.1: proved here [P], unconditionally (elementary), as stated.** Shiu [18] is not needed; Polymath's divisor
bound (1.2) is replaced by the standard τ(n) ≪_ε n^ε argument (step 2). **Lemma A.2, (A.2): proved here [P]**, with
the explicit constant ⌊2cL/q0⌋ + 1, and the hypotheses (b2, q0) = 1, (r, q0) = 1 shown necessary on data [C: B3N2, B3N3]; (b1, q0) = 1
follows by the symmetry n ↔ n + ℓr, b1 ↔ b2, ℓ ↔ −ℓ (audit A3).
**(A.3) and the ratio: [P] relative to** the dispersion set-up of [15] §5.3, pp. 46-49 (step 11: the formula for Σ_0
after completing the m-sum by [15] Lemma 4.9(ii)), which is [Lit], not re-derived. With this card, "Lemmas A.1-A.2"
can be dropped from `notes/drafts/186-check.md` §4's deep-input list, replaced by "[15] §5.3 set-up (pp. 46-49)".

**Next first unresolved implication.** In the A.2/A.3 chain: [15] §5.3 from (5.19) to the Σ'_0 display on p. 49,
i.e. expanding the dispersion square (5.20), the ℓ = 0 diagonal T(b1,b2) bound (p. 47), (5.22), and the completion
by Lemma 4.9(ii) that produces Σ_0 with the factor (Σ_m ψ_M(m))/(r[q1,q2]); and the same for [19] Lemmas 23-24
(p. 40, "essentially a summary of pages 2118 to 2125"). Separately, finding 5 (where Lemma A.2 enters [15] §7) needs
an answer from [8]'s text or authors. The remaining deep inputs of §4 (Deligne/Katz, [15] Lemma 4.9, Bombieri-
Vinogradov, [15] Thm 2.8, Prop 3.7 (3.22), Prop 3.4) are unchanged.

## Script summary

`code/oai186_lemmasA1_A2_check.py` (`/usr/bin/python3 -I`, standard library, seed 20261201, 10 s on one core),
output `code/oai186_lemmasA1_A2_check.out`: **26 checks, 26 PASS, 0 FAIL.** All verdicts are exact integer or Fraction
comparisons; floats appear only in printed "max ratio" figures (A1 0.500, A3 0.700, A5 1.19e-2, B3 1.000 —
equality occurs, e.g. q0 = 1 with constant β) and the A6 display value.
- Part A (Lemma A.1, Prop E): A1 pointwise step n ≤ 10^5, k ≤ 3; A2 τ^m ≤ τ_{2^m} at p^j, j < 200, m ≤ 8; A3
  Σ_{d≤y}τ^j/d ≤ H_y^{2^j}, y ≤ 400; A4a q/φ(q) ≤ 2^ω ≤ τ, q ≤ 2·10^5; A4 Σ τ^J/φ ≤ H_y^{2^{J+1}}; A5/A5b Prop E
  (middle form) on 240 random (I, q, a, m, k), K ≤ 2·10^4, q ≤ 3000; A6a, A6: a model of (A.1) with u = τ on two
  intervals in [10^5, 2·10^5], 2 ≤ q ≤ 400, exact max_a|Δ| against the Prop E bound. A6 tests the bookkeeping only;
  no asymptotic statement is tested numerically.
- Part B (A.2): B1 substitution identity; B2 class counts, all n mod q0, q0 ≤ 30 (1.87M cases); B3 (A.2) with explicit
  constant on 400 random cases (signed β, spikes, unit restrictions).
- Part C ((A.3) assembly): C1 the 4/q0 weight, Q ≤ 60; C2 the q0-sum; C3 the ratio identity.
- Negative controls (11): data-sensitive A1N (no 2^{2k−1}; fails at primes), A2N (τ_{2^m−1}), A4N (exponent 2^J),
  A5N (count without +1), B3N1 (no "1+"), B3N2 ((b2, q0) ≠ 1, spike: 9660 > 6400), B3N3 ((r, q0) ≠ 1), C1N (weight
  1/q0²), C2N (L/(2D0)) = **9**; B1N and C3N only show that the comparator separates two formulas (not counted).
