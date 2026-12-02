# Route card F: automorphic shifted convolutions, and what Λ lacks (2026-12-02, helper agent)

Bounded attempt (about 90 minutes). The twin prime conjecture stays OPEN. Nothing here breaks parity or proves
anything about twin primes. Labels: Computed / Proved here / Literature / Claimed / Open / Heuristic, as in the
project rules. Audited (fresh context, 2 Dec 2026; see the Audit section below) [corrected in audit].

**Classification: located (no-go for *fixed* finite-rank GL(2) decompositions in the class 𝒜₀ of P2; the HL(2)
equivalence is a formal identity, the substantive content is the non-automorphy/non-rigidity P1, P3; elementary
bookkeeping plus literature; possibly folklore).** [corrected in audit]

## Audit (fresh context, 2 Dec 2026)
Adversarial referee, fresh context. All five PDFs re-downloaded from arxiv.org into the empty directory
/tmp/claude-0/aud72-sc/; all five SHA-256 match the card (MRT's full hash is e93924c5a97b…f6e2fd11a9493a1). Text
extracted with pdftotext; [Ha] p. 12 also rendered to an image to rule out a lost minus glyph. Script re-run with
`/usr/bin/python3 -I` (9.6 s): output identical to the committed .out except timings; 56 PASS, 0 FAIL. Every
Literature quotation was checked against the PDFs: all quoted words are present; page slips are listed below.
DFI's paper itself was not opened (not on arXiv), so the origin of the [Ha] misprint (thesis or DFI) is undetermined.

| # | Class | Where | Finding | Fix (applied) |
|---|---|---|---|---|
| 1 | error (minor) | P2, first unresolved implication | "Σ ΛΛ(+2) = Σ EE(+2) + K_A X + o(X) with K_A explicit" treats K_A as a constant. For A with a τ-component the A-terms are X·(polynomial of degree 2 in log X) (DFI main term ~ c²σ₋₁(2)ζ(2)⁻¹X log²X, ABL Thm 1.1 gives X log X terms). As written the display is false for half of 𝒜₀. | K_A replaced by K_A(X), an explicit polynomial in log X (constant 2c − c² when A has no τ-part). The equivalence is unaffected. |
| 2 | gap | P3, last paragraph | The claim that every residual E = Λ − A, A ∈ 𝒜₀, is non-rigid is justified only for A ∈ span{1, τ} (Voronoi: Var of A's twists is O(X^{−A})). For cusp A the twists of A have Var ≪ X^{1+ε} only (Wilton), which does not beat X^{1−2ε}, so the triangle-inequality argument fails. | Run step 2 on E directly: the Mellin transform of Σ E(n)χ(n)w(n/X) is (−L'/L(s,χ) − c·L(s,χ) − Σ b_φ L(s, φ⊗χ)… )·w̃(s); the A-part is holomorphic at every ρ with Re ρ ≥ 1/2 (entire, or a pole only at s = 1), so the pole of −L'/L survives. Same for τ (L(s,χ)²). Written into P3. |
| 3 | gap (closed here) | P3, "sketch", needs w̃(ρ) ≠ 0 | The hypothesis "w̃(ρ) ≠ 0 at some zero with Re ρ ≥ 1/2" was left open. It always holds for w ≠ 0: w̃(s) = ∫₁² w(t)t^{s−1}dt is entire of exponential type, so (Jensen) has O(R) zeros in |s| ≤ R, while L(s,χ) has ≫ R log R zeros in |s| ≤ R, at least half of them (ρ ↦ 1 − ρ̄, functional equation) with Re ρ ≥ 1/2. The Mellin/Landau step is otherwise complete. | P3 upgraded from "sketch" to "Proved here relative to standard facts (functional equation, N(T,χ) ~ (T/π)log T, Jensen)"; added to P3. |
| 4 | gap | P2, AA terms (τ×τ and cusp×cusp) | [Ha] Thm 1.3 and Thm 3.1 are stated for weights f satisfying (1.18) (smooth). "The sharp cutoff is standard and confirmed numerically" — numerics confirm nothing asymptotic. The fix is easy but must be stated: smooth over a transition of length X^{1−η}, take P = X^η. For τ×τ the cost is ≪ X^{1−η+ε} by d(n) ≪ n^ε; for cusp×cusp one needs Σ_{x<n≤x+H}|λ_φ(n)|² ≪ H for H ≥ X^{1−η} (Rankin–Selberg with a power-saving error; standard, not in the sources read), or Deligne for holomorphic φ. | Sentence added in P2 with this argument; "confirmed numerically" demoted to "illustrated (§B)". |
| 5 | overstatement | top paragraph, P2, "No-go criterion is met" | The equivalence "HL(2) ⟺ Σ EE = (2C₂ − K_A)X + o(X)" is correct in both directions, but it is a tautology: Σ EE = Σ ΛΛ − (A-terms) identically, and the A-terms are known. It holds for *any* A whose A-terms are computable, automorphic or not, and carries no information about the spectral mechanism. Nor can success be refuted unconditionally (that would need a lower bound for Σ Λ(n)Λ(n+2)). The no-go is met only formally; its content is P1/P3 (E is not automorphic, not rigid), which is a definitional obstruction, not a proof that no spectral argument can estimate Σ EE. | Classification and "no-go met" sentences reworded; P2 labelled "formal identity". |
| 6 | overstatement | headline "no-go for finite-rank GL(2) decompositions" | 𝒜₀ is tiny: fixed A in span{1, τ} or span{1} ⊕ cusp of fixed level. It excludes dilates 1_{d|n}τ(n/d), χ₁∗χ₂, r₂, mixed τ×cusp, and above all the level-growing approximants Λ_R(n) = Σ_{d|n, d≤R} μ(d)log(R/d) (each 1_{d|n} is an Eisenstein-type coefficient of level d). Those are the decompositions actually used (Selberg/GPY), and there the residual problem is the level-of-distribution/parity problem, which this card does not touch. | Headline restricted to fixed A ∈ 𝒜₀; scope sentence added after P2. |
| 7 | overstatement | top item 5, H1 last bullet | "Heuristic, partly Computed: the mechanism fails for 1 + λ and λ." The script computes no twist variance for λ or 1 + λ; §C only computes Σ λ(n)λ_f(n+2), which says nothing about rigidity. Audit scratch check (not in the repo): V/X at X = 5·10⁵ is 5.6·10⁻⁵, 3.3·10⁻⁵, 9.2·10⁻⁵ for λ at c = 7, 30, 101, identical for 1 + λ, the same order as Λ. Moreover the claim is provable: Σ λ(n)χ(n)n^{−s} = L(2s,χ²)/L(s,χ) has a pole at each zero ρ of L(s,χ) with Re ρ ≥ 1/2 (L(2s,χ²) ≠ 0 or has a pole there), so the P3 argument applies verbatim. | Item 5 relabelled "Proved here (P3 argument) for λ and 1 + λ; not in the script". |
| 8 | overstatement | H1, Overlap with 2026-11-21 Linnik ladder | "This route stops before parity, for a different reason than 'Type I/II averaging stops near log X'." The degree picture (Λ ≈ d_k with k unbounded, MRT p. 2, already quoted in the Linnik card item 3; rigidity range c ≤ X^{1/k} collapsing as k → ∞) is the Linnik card's H1 ("depth j ≍ log X with errors uniform in j") in Voronoi language. Genuinely new here: P3 (non-rigidity at fixed modulus via zeros), the M1/M2 exposition, and the [Ha] misprint. | Overlap paragraph and H1 reworded. |
| 9 | slip | top item 3 vs P3 step 3 | Top says "every fixed modulus c ≥ 3"; P3 proves only c having a primitive character, i.e. c ≢ 2 (mod 4). The script uses c = 30, 210 ≡ 2 (mod 4). The claim is true for all c ≥ 3: for c = 2m (m ≥ 3 odd) use χ induced from a primitive χ* mod m; τ(χ̄) = μ(2)χ̄*(2)τ(χ̄*) ≠ 0, and n with (n,c) > 1 contribute O(log²X). | Added to P3. |
| 10 | slip | M1 | "W_τ(y) ≪ y^{1/2−ε} ([BH] (4))": (4) is a bound for the *spectral integral* ∫ λ̃_τ^c |y^a W_τ^{(a)}(y)| dτ, not pointwise. | Reworded. |
| 11 | slip | M1, Sources ("Selberg … per [BH] p. 4") | Selberg 1965 is on [BH] p. 3 (footnote 1 on p. 4); Good, Jutila, Sarnak, Motohashi are on pp. 3–4. | Pages corrected. |
| 12 | slip | M3 | MRT p. 5 says "sieve theoretic methods (see e.g. [60, Corollary 3.14])", over X < n ≤ 2X; it does not say Brun–Selberg. | Reworded. |
| 13 | slip | M4 | ABL p. 1 mentions "spectral methods of automorphic forms", combinatorial identities, Poisson summation, Kloosterman sums; Kuznetsov is named on p. 5, not p. 1. | Page corrected. |
| 14 | style | M2 "Possible sign slip" | The card is right and too cautious. The q = 1 term of g alone is f(x,y)(log x − λ₁)(log y − λ₁) with c₁(h) = 1; with the printed λ₁ = 2γ it asserts that τ has mean density log x − 2γ, contradicting Dirichlet's Σ_{n≤x} τ(n) = x log x + (2γ − 1)x + O(√x). No normalisation is available: [Ha] p. 11 itself says "the τ(n)'s generate ζ²(s)". Deriving the density of τ(m)e(um/q) on x = am gives ((a,q)/q)(log x − [log(aq²/(a,q)²) − 2γ]): the printed a- and q-dependence is right and only the sign of 2γ is wrong. Audit scratch check: Σ_{n≤10⁶} τ(n)e(n/q)/X matches (log X + 2γ − 1 − 2log q)/q to 10⁻⁴ for q = 1, 3, 5, 7, 12, and misses the printed sign by 20–25%. Verdict: a genuine misprint in [Ha] Thm 1.3 as printed (certainty about 97%; the residual doubt is only an unstated convention γ := −Euler's constant, for which nothing in the thesis gives evidence). Whether DFI's paper has the same sign: undetermined. | Flag upgraded to "misprint (Proved here, elementary)". |
| 15 | style | script §C, §D | §C thresholds (|s| < 5X^{0.6}, |s|/X < 0.02) cannot realistically fail and test no exponent; §D's d₃ rigidity check has a single qualifying modulus (c = 7). Controls in §B are meaningful (they separate the correct and printed constants by > 50·X^{2/3}); the §B fit uses λ_q derived a priori from Estermann's density, not tuned. | Noted in Computation; script not edited (audit scope). |
| 16 | style | P1 | 𝒜 ⊂ 𝒩 and 𝒩 is closed under addition, so "Λ ∉ 𝒜 + 𝒩" is just "Λ ∉ 𝒩"; 𝒩 should require convergence in some half-plane. "Rigid" is never defined (use: Var_a = O(X^{1−η}) for some η > 0). | Noted in P1 and P3. |

Counts: 1 error (minor), 3 gaps (one closed in the audit), 4 overstatements, 5 slips, 3 style.
**Classification stands: located**, with the narrowed wording above. Literature quotations: all present at the
cited places apart from the page slips 11–13. Twins untouched.

1. Literature. Spectral theory computes Σ a(n)b(n+h) when a and b are Fourier coefficients of automorphic
   forms. The shifted sum is then a Fourier coefficient, along a closed horocycle, of the product φ₁φ₂ ∈ L²(Γ\G).
   The spectral decomposition of that product gives the saving.
2. Its arithmetic shadow is the Voronoi formula: additive twists by e(an/c) have a dual sum of length about c²/X.
3. Proved here: Λ has neither property. Λ is not a finite combination of automorphic coefficients (P1). At every
   fixed modulus c ≥ 3, the smooth twists of Λ by e(an/c) are not rigid in a (P3; for c ≡ 2 mod 4 via an
   imprimitive character, see P3) [corrected in audit].
4. Proved here, relative to the Literature inputs listed in P2: for every fixed A in the classes 𝒜₀ below,
   writing Λ = A + E and computing every term that contains A by the known methods leaves exactly
   Σ E(n)E(n+2). That sum is the twin problem shifted by a known amount. This is a formal identity: it holds for
   any A whose A-terms are known, automorphic or not [corrected in audit].
5. The non-rigidity is parity-blind: Proved here (the P3 argument, via L(2s,χ²)/L(s,χ)) for Selberg's fake weight
   1 + λ(n) (λ = Liouville) and for λ, as for Λ. Not computed in the script; an audit scratch check agrees
   [corrected in audit]. Heuristic: the obstruction therefore comes *before* parity.

**First unresolved implication (Open; equivalent to HL(2), the Hardy–Littlewood asymptotic for h = 2).** Fix A
in 𝒜₀. The open statement is

  Σ_{n≤X} (Λ − A)(n)(Λ − A)(n+2) = (2C₂ − K_A) X + o(X).

Here K_A(X)·X + o(X) is the sum of the A-containing terms, all known (P2); K_A(X) is an explicit polynomial in
log X of degree ≤ 2 (the constant 2c − c² when A = c + cusp part) [corrected in audit]. For each such A this holds if
and only if Σ_{n≤X} Λ(n)Λ(n+2) ~ 2C₂X; the equivalence is a tautology (Σ EE = Σ ΛΛ − A-terms identically) and
holds for any A with computable A-terms [corrected in audit]. The spectral method cannot be pointed at the residual
E = Λ − A: by P3 the residual is not automorphic, in the precise Voronoi sense. This is a definitional obstruction,
not a proof that no spectral argument can estimate Σ EE [corrected in audit]. So the route gives no new input.

The success criterion is **not** met. The no-go criterion is met only in the stated, formal form, for fixed
A ∈ 𝒜₀; level-growing approximants such as Λ_R are outside its scope (see after P2) [corrected in audit].

## Question
Why do Σ_{n≤X} τ(n)τ(n+h) and Σ λ_f(n)λ_f(n+h) have asymptotics or power savings? Here τ = d is the divisor
function and f is a Hecke cusp form. Which structural property does Λ (or λ) lack? State the answer as a precise
first unresolved implication. The mechanism must differ from "Type I/II averaging stops near log X".

## Criteria (fixed before work)
- **SUCCESS:** exhibit an automorphic-type object A (a finite combination of GL(2) Fourier coefficients, cusp or
  Eisenstein, of bounded level) with Σ Λ(n)Λ(n+2) = Σ A(n)A(n+2) + (terms computable by known methods) + o(X).
  The leftover must be *provably* negligible.
- **NO-GO:** prove that every such decomposition leaves a residual correlation whose evaluation is equivalent to
  a known-open statement (HL(2)). Also prove that the spectral mechanism itself cannot be applied to that
  residual.

## Sources read
PDFs are in the scratchpad under dl/ and are not committed. Text was extracted with pdftotext; nothing was
executed.

- **[BH]** V. Blomer, G. Harcos, *The spectral decomposition of shifted convolution sums*, arXiv:math/0703246v2,
  SHA-256 e528586db07b9f205ef6026606133d330c0f888041b62a3d06ca5e850b6ca3e5. Read pp. 1–5 (Thms 1–2, (3)–(8),
  Remarks 1–2, history) and §4 pp. 10–11 (proof of Thm 1).
- **[Ha]** G. Harcos, *New bounds for automorphic L-functions* (Princeton thesis), arXiv:math/0305299v1, SHA-256
  f9a785eb8cf16686128c2ed68873e725f045fe0866e610ad0b3f03415941b5e9. Read:
  - p. 3: analytic continuation of Λ(s, π);
  - §§1.5–1.6, pp. 10–15: the circle method, DFI Thm 1.3, and the Rankin–Selberg/Poincaré unfolding (1.20)–(1.21);
  - §3.1 pp. 30–31 (Thm 3.1, Remark 3.1);
  - p. 35, Prop. 3.1 (uniform Wilton bound).
- **[Ho]** R. Holowinsky, *A sieve method for shifted convolution sums*, arXiv:0809.1669v1, SHA-256
  087584ad36477b8e4d93fac0a881278699f06a6e03f810be622b82ec9a9ebf8b. Read pp. 1–5 (abstract, Thm 1, Remarks 1–4,
  §1.1).
- **[ABL]** E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915v1, SHA-256
  a7a0a12d7c53f69bf267384c1d72a9078f5bdf0c4f3e5d451743f5964af1a357. Read pp. 1–4 (Thms 1.1–1.3, 2.1–2.2 and the
  history).
- **[MRT]** Matomäki–Radziwiłł–Tao, arXiv:1707.01315v3, SHA-256 e93924c5…9493a1 (the same file as in the
  2026-11-21 Linnik card). Re-read pp. 2–6: Conjecture 1.1, Remark 1.2 (Ingham's leading term), and footnote 4.
- **Not opened (secondary only):**
  - Ingham 1927 and Estermann 1932: only as quoted in MRT Remark 1.2.
  - Duke–Friedlander–Iwaniec: only as quoted in [Ha] Thm 1.3.
  - Selberg 1965, Good, Sarnak, Jutila, Motohashi: only as quoted in [BH] pp. 3–4 (Selberg on p. 3)
    [corrected in audit].
  - Pitt, JAMS 26 (2013): only as quoted in [ABL] (1.5).
  - Searches: 2 WebSearch queries, used to locate arXiv ids only.

## The mechanism (Literature, as read)
**M1. Spectral route ([BH] §4, [Ha] (1.21)).** Let φ₁, φ₂ be cusp forms on Γ with Whittaker vectors W₁, W₂.
Then

  Σ_{m+n=h} λ₁(|m|)λ₂(|n|)/√|mn| · W₁(m/Y)W₂(n/Y) = ∫₀¹ (φ₁φ₂)(n(x)a(Y⁻¹)) e(−hx) dx.

That is, the shifted sum is the h-th Fourier coefficient of φ₁φ₂ along the closed horocycle at height 1/Y.

- One decomposes φ₁φ₂ = ∫ ψ_τ dτ in L²(Γ\G). The projection of each piece ψ_τ onto the h-th coefficient is
  λ_τ(h)h^{−1/2}W_τ(h/Y) ([BH] (3)).
- Sobolev norms and Weyl's law give ∫_{τ≠τ₀} λ̃_τ^c |y^a W_τ^{(a)}(y)| dτ ≪ min(y^{1/2−ε}, y^{1/2−b−ε}) ([BH] (4);
  a bound for the spectral integral, not pointwise) [corrected in audit].
- With the Kim–Sarnak bound |λ_τ(h)| ≤ d(h)h^θ, θ = 7/64, this gives ≪ h^θ Y^{1/2}(hY)^ε ([BH] (5)), against a
  trivial bound of ≍ Y.
- In the Dirichlet-series form ([Ha] (1.21); Selberg, per [BH] p. 3) [corrected in audit] one has D(s) = ⟨y^k φ(az)φ̄(bz), P̄_h(·,s)⟩
  with the Poincaré series P_h. The spectral expansion continues D(s) to Re s > 1/2.

The three inputs are:
- **(Aut)** the generating function Σ a(n)e(nz) is automorphic for a congruence group;
- **(L²)** the product lies in L²(Γ\G) with Sobolev control (cuspidality); for Eisenstein inputs the main term
  "arises, because E(z,s) is not cuspidal" ([Ha] p. 11);
- **(Gap)** bounds on the spectrum (θ = 7/64).

**M2. Circle-method route ([Ha] pp. 11–12, 30–31, 35).**
- Kloosterman's Farey dissection, or the DFI δ-method, applies "Voronoï-type summation formulae for the relevant
  exponential generating functions (which in turn reflect modular transformation properties)" "at all
  frequencies". The error terms become Kloosterman sums, bounded by Weil–Estermann.
- For cusp forms the uniform Wilton bound Σ_{m≤M} λ_φ(m)e(αm) ≪ M^{1/2+ε} holds for every α ([Ha] Prop. 3.1).
- For τ = d, the DFI asymptotic is ([Ha] Thm 1.3) ∫ g(x, ∓x ± h)dx + O(P^{5/4}(X+Y)^{1/4}(XY)^{1/4+ε}), with
  g = f(x,y) Σ_q (ab,q)/(abq²) c_q(h)(log x − λ_aq)(log y − λ_bq).
- **Misprint in [Ha] Thm 1.3 (Proved here, elementary; Computed) [corrected in audit].** The thesis prints λ_aq = 2γ + log(aq²/(a,q)²); pdftotext -raw
  confirms that reading of the PDF. Read literally, this main term is off by about 30% (script §B). With
  λ_q = −2γ + 2log q, i.e. the density (log x + 2γ − 2 log q)/q of d(n)e(an/q), the formula matches the computed
  sums to within 0.04–0.92·X^{2/3}, for h ∈ {1, 2, 3, 6, 12} and X ∈ {10⁵, 10⁶}.
  - [corrected in audit] It is a misprint, not a convention: the q = 1 term (c₁(h) = 1) with λ₁ = 2γ would give τ
    the mean density log x − 2γ, contradicting Dirichlet's Σ_{n≤x} τ(n) = x log x + (2γ − 1)x + O(√x), and [Ha]
    p. 11 fixes τ by "the τ(n)'s generate ζ²(s)". The density of τ(m)e(um/q) in x = am is
    ((a,q)/q)(log x − [log(aq²/(a,q)²) − 2γ]), so the printed a- and q-dependence is right and only the sign of 2γ
    is wrong. Certainty about 97%. Whether DFI's paper has the same sign is undetermined (DFI not opened).
  - The leading coefficient Σ_q c_q(h)/q² = σ_{−1}(h)/ζ(2) is Ingham's leading term, as quoted in MRT Remark 1.2.
    It is checked to 10⁻⁷ in script §A.

**M3. Holowinsky's sieve route ([Ho] pp. 1–3).** This route bounds Σ|λ(n)λ(n+ℓ)| ≪ x/(log x)^δ with no
cancellation, using only the fact that |λ_f(p)| < 1 on average together with an upper-bound sieve. For Λ the
analogue is the sieve upper bound Σ_{X<n≤2X} Λ(n)Λ(n+h) ≪ S(h)X ("sieve theoretic methods", MRT p. 5)
[corrected in audit]. This is parity-irrelevant and is not
pursued.

**M4. Λ against one GL(2) factor ([ABL] pp. 1–4).**
- Σ_{Y<n≤X} Λ(n)τ(σn+f) has an asymptotic with error O_A(X(log X)^{−A}), uniformly in f (Thm 1.1).
- Σ Λ(n)(χ₁∗χ₂)(σn+f) likewise (Thm 2.2).
- Σ Λ(n)λ_φ(σn+f) ≪_φ X^{1−δ} for every cuspidal newform φ on Γ₀(N) (Thm 1.3; this generalises Pitt).
- The method (p. 1): combinatorial identities decompose Λ into divisor-like functions, then come progressions,
  Poisson summation, Kloosterman sums, and spectral methods (Kuznetsov is named on p. 5) [corrected in audit].

So when spectral theory touches Λ, it does so through a Type I/II decomposition of Λ, with the automorphy
carried entirely by the *other* factor.

## Findings
**P1 (Proved here, relative to [Ha] p. 3 and standard facts on ζ and L(s,χ), not re-read). Λ is not
automorphic of finite rank.** Let 𝒜 be the C-span of the following sequences (d ≥ 1):
- n ↦ 1_{d|n} λ_π(n/d), with π cuspidal on GL_m (any m and conductor);
- n ↦ 1_{d|n}(χ₁∗χ₂)(n/d), and its log-weighted variants such as 1_{d|n} Σ_{ab=n/d} χ₁(a)χ₂(b)(log a)^i;
- constants.

Then Λ ∉ 𝒜. The same holds for Λ ∉ 𝒜 + 𝒩, where 𝒩 is the set of sequences whose Dirichlet series continues
meromorphically to C with finitely many poles (and converges in some half-plane). Since 𝒜 ⊂ 𝒩 and 𝒩 is closed
under addition, this is just Λ ∉ 𝒩 [corrected in audit].

*Proof.*
1. Each generator has Dirichlet series of one of these forms: d^{−s}L(s,π), entire except for π = |det|^{it}
   ([Ha] p. 3); or d^{−s} times a product, or a derivative of a product, of two Dirichlet L-functions. In every
   case the poles are finitely many, at s = 1 or s = 1 − it.
2. −ζ'/ζ has a pole at each non-trivial zero of ζ, and there are infinitely many of these (standard).
3. A finite sum cannot match infinitely many poles. ∎

This is weak by design: it forbids an *identity*, not a correlation-level approximation. P2 and P3 deal with that.

**P2 (Proved here, bookkeeping, relative to [ABL] Thm 1.1/1.3, [Ha] Thm 1.3 and Thm 3.1, [Ha] Prop. 3.1, and
Dirichlet's divisor problem). Every fixed finite-rank decomposition returns the twin problem.**

Let 𝒜₀ be either span{1, τ} or span{1} ⊕ span{λ_φ : φ a cuspidal newform of fixed level N}. Mixed τ×cusp pairs
are excluded because Σ τ(n)λ_φ(n+2) was not read here. Let A ∈ 𝒜₀ be fixed as X → ∞, with real coefficients, and
put E = Λ − A. Expand Σ_{n≤X} Λ(n)Λ(n+2) = Σ (A+E)(n)(A+E)(n+2). The A-containing terms are known, as follows.
- **AA terms.**
  - τ×τ: DFI. [Ha] Thm 1.3 is stated for smooth weights. Sharp cutoff [corrected in audit]: smooth over
    transitions of length X^{1−η} with P = X^η; the cost is ≪ X^{1−η+ε} by d(n) ≪ n^ε, and the DFI error is
    P^{5/4}X^{3/4+ε}. Illustrated (not confirmed) numerically in §B.
  - cusp×cusp: o(X) by [Ha] Thm 3.1, any level, or [BH] (5) at level 1 (smooth weights; the sharp cutoff needs
    Σ_{x<n≤x+H}|λ_φ(n)|² ≪ H for H ≥ X^{1−η}, i.e. Rankin–Selberg with a power-saving error, standard but not
    in the sources read, or Deligne for holomorphic φ) [corrected in audit].
  - 1×cusp: Wilton at α = 0.
  - 1×τ: Dirichlet's divisor problem.
  - 1×1: trivial.
- **Cross terms.** AE + EA = AΛ + ΛA − 2AA (all shifted by 2). AΛ and ΛA are given by [ABL] Thm 1.1 for τ
  (σ = +1, f = ±2), by Thm 1.3 for cusp forms (≪ X^{1−δ}), and by the PNT for constants.

Hence Σ ΛΛ(+2) = Σ E(n)E(n+2) + K_A(X)X + o(X), with K_A(X) an explicit polynomial in log X of degree ≤ 2
[corrected in audit]. HL(2) ⟺ Σ E E(+2) = (2C₂ − K_A(X))X + o(X). ∎ (Both directions are immediate; the
statement is a formal identity and uses nothing about automorphy beyond the computability of the A-terms
[corrected in audit].)

Scope [corrected in audit]: 𝒜₀ is small. It excludes dilates 1_{d|n}τ(n/d), χ₁∗χ₂, r₂, mixed τ×cusp, and above
all approximants of growing level such as Λ_R(n) = Σ_{d|n, d≤R} μ(d)log(R/d) with R = X^θ (each 1_{d|n} is an
Eisenstein-type coefficient of level d). Those are the decompositions used in practice (Selberg, GPY), and there the
residual problem is the level-of-distribution/parity problem, which P2 does not address.

- The A that minimise the residual are trivial. For example, A = c (a constant) gives a residual of
  (2C₂ − 2c + c²)X, which is minimised at c = 1 with value (2C₂ − 1)X ≈ 0.32X (Heuristic: it uses HL(2)).
- Any fixed multiple of τ makes AA of size X log²X, so it cannot cancel anything of size X.

**P3 (Proved here, relative to standard facts not re-read: the functional equation of L(s,χ), N(T,χ) ~
(T/π)log T, Jensen's formula; completed in audit [corrected in audit]). Λ is not Voronoi-rigid at any fixed
modulus.** Here "rigid" means Var_a = O(X^{1−η}) for some η > 0 [corrected in audit].

Let w ∈ C_c^∞(1,2) and S(a/c) = Σ_n Λ(n)e(an/c)w(n/X).
1. By orthogonality over reduced a, Var_a S(a/c) ≥ (c/φ(c)²)|Ψ_w(X,χ)|² for every primitive χ mod c, where
   Ψ_w(X,χ) = Σ Λ(n)χ(n)w(n/X).
2. Its Mellin transform is −(L'/L)(s,χ)·w̃(s). So Ψ_w(X,χ) = O(X^{1/2−ε}) for all large X is impossible whenever
   w̃(ρ) ≠ 0 at some zero ρ with Re ρ ≥ 1/2. [corrected in audit] Such ρ always exists for w ≠ 0: w̃(s) =
   ∫₁² w(t)t^{s−1}dt is entire of exponential type, so it has O(R) zeros in |s| ≤ R (Jensen), while L(s,χ) has
   ≫ R log R zeros there, at least half with Re ρ ≥ 1/2 (ρ ↦ 1 − ρ̄).
3. Hence for every fixed c ≥ 3 that has a primitive character, Var_a S(a/c) ≠ O(X^{1−2ε}). [corrected in audit]
   For c = 2m, m ≥ 3 odd (no primitive character), use χ mod c induced from a primitive χ* mod m: the Gauss-sum
   identity holds for (n,c) = 1 with τ(χ̄) = μ(2)χ̄*(2)τ(χ̄*) ≠ 0, and n with (n,c) > 1 contribute O(log²X). So
   the conclusion holds for every c ≥ 3.

For contrast, the Voronoi formula for τ (standard; not re-read) gives Var_a Σ τ(n)e(an/c)w(n/X) = O_A(X^{−A}) for
c ≤ X^{1/2−ε}: the dual sum has length about c²X^{ε−1} < 1. [corrected in audit] The residual E = Λ − A, A ∈ 𝒜₀,
is not rigid either: run step 2 on E directly. The Mellin transform of Σ E(n)χ(n)w(n/X) is −(L'/L)(s,χ)w̃(s) minus
the A-part (c·L(s,χ), c'·L(s,χ)², Σ b_φ L(s, φ⊗χ), times w̃), which is holomorphic at every ρ with Re ρ ≥ 1/2, so
the pole survives. (For cusp A, the triangle inequality alone would not do: Wilton gives only Var ≪ X^{1+ε}.) The
same argument covers λ and 1 + λ, whose χ-twisted series is L(2s,χ²)/L(s,χ) (plus L(s,χ)).

So (Aut) fails for Λ and for every residual Λ − A, A ∈ 𝒜₀. The spectral identity of M1 has nothing to act on.
This is an obstruction to the mechanism as stated, not a theorem that Σ EE cannot be estimated by other means
[corrected in audit].

**H1 (Heuristic). The degree picture, and why this is not the level-of-distribution obstruction.**
- Under GRH the explicit formula writes S(a/c) as a sum over the zeros of L(s,χ), χ mod c, at height ≤ X^ε. That
  is about c·X^ε "dual terms", against about c²/X for τ and about c³/X for d₃.
- So the twists of Λ are rigid for no c ≥ 3, while those of d_k are rigid for c ≤ X^{1/k−ε}.
- MRT p. 2: Λ "behaves similarly in many ways to the divisor functions d_k for k moderately large". In this
  picture Λ is an object of unbounded degree, and its GL(k) rigidity range collapses as k → ∞.
- MRT p. 4 also records that already d₃d₃ (automorphic, degree 3) is "a notorious open problem". Automorphy
  alone is not sufficient; bounded degree 2 is what the spectral route uses.
- The obstruction does not see parity. The fake weight 1 + λ(n) fails (Aut) and rigidity just as Λ does, and so
  does λ (proved by the P3 argument; not in the script) [corrected in audit]. This route therefore stops *before*
  the parity barrier. [corrected in audit] The degree picture above is, however, the 2026-11-21 Linnik card's H1
  ("depth j ≍ log X with errors uniform in j") in Voronoi language, so it is not a genuinely different reason
  from "the decomposition of Λ needs unbounded depth"; what is new is the fixed-modulus statement P3. It does not
  explain parity, and it does not get around it.

**Relation to the function-field card (2026-12-01, Pellet).** A GL(2) coefficient has additive twists that are
again of bounded complexity: a Voronoi dual with conductor c². This is the integer analogue of "λ on short
intervals as a bounded-conductor trace function", the unresolved step of the S41 and S70 cards. P3 shows that Λ
has no such representation at fixed modulus. That is a weaker, fixed-modulus form of the same missing ingredient.

## Computation (Computed)
`code/parity/shifted_conv_check.py`. Standard library only; `/usr/bin/python3 -I`; about 9 s; **56 PASS, 0 FAIL**.
Output in `code/parity/shifted_conv_check.out`.
- **§A.** Σ_{q≤20000} c_q(h)/q² = σ_{−1}(h)/ζ(2) to 2·10⁻⁷, for h ∈ {1, 2, 3, 6, 12}.
- **§B.** Σ_{n≤X} d(n)d(n+h) against the DFI main term with λ_q = −2γ + 2log q: |S − M| ≤ 0.92·X^{2/3} in all
  10 cases (relative error ≤ 9·10⁻⁵). Negative controls:
  - the leading term alone is off by 1–18%, which is > 50·X^{2/3} in every case;
  - the printed +2γ constant is off by 28–36%;
  - using the h = 1 main term for h = 2 is off by 29%.
- **§C.** The newform 11a, computed as η(z)²η(11z)² to n ≤ 6·10⁴.
  - Internal checks pass: a₂ = −2, a₃ = −1, a₅ = 1, a₇ = −2; multiplicativity; a_{p²} = a_p² − p; the Hasse bound.
  - With λ_f = a_n/√n: Σλ_f² ≈ 0.590X (control); Σ λ_f(n)λ_f(n+1) = −0.2 and Σ λ_f(n)λ_f(n+2) = −96 (= −0.39 √X).
  - Σ Λλ_f = 0.92√X; Σ Λ(n)λ_f(n+2) = −1.37√X; Σ λ_Liou(n)λ_f(n+2) = −0.32√X.
  - Controls: Σ Λ(n)Λ(n+2)/X = 1.312 (2C₂ = 1.320); μμ and λλ at shift 2 are ≤ 3.2·10⁻⁴X;
    Σ Λ(n)r₂(n+2)/4 = 0.667X, a parity-blind Eisenstein main term.
- **§D.** Smooth twists over (X, 2X), measured by V = Var over reduced a mod c, at X = 5·10⁵:
  - V_d/V_Λ = 10⁻²¹, 3·10⁻¹², 4·10⁻⁶ and 6·10⁻⁵ at c = 7, 30, 101 and 210 (c²/X ≤ 0.09). At c = 331
    (c²/X = 0.22) it rises to 10⁻²: leakage as the dual length approaches 1.
  - For d₃, V_{d₃}/V_Λ = 7·10⁻⁷ at c = 7, then 10⁻² at c = 30 and ≥ 3.5 for c ≥ 101: the rigidity range is
    shorter (degree 3).
  - V_Λ grows like X^{0.93} (mean exponent over c, from X = 10⁵ to 5·10⁵); the random ±1 control gives X^{0.98}.
  - This illustrates P3 and H1 numerically; it proves nothing asymptotic.
- [corrected in audit] Weak spots: the §C thresholds (|s| < 5X^{0.6}, |s|/X < 0.02) cannot realistically fail and
  test no exponent; §D's d₃ check has one qualifying modulus (c = 7); λ and 1 + λ are not in §D. The §B controls
  are meaningful, and λ_q there is derived a priori from Estermann's density, not fitted.

## Overlap with existing cards
- **2026-11-21 Linnik ladder.** That card records that d₂d₂ and Λd₂ are known and parity-blind. This card says
  *why* they are known (M1/M2: automorphy, Voronoi, Kuznetsov), and shows that Λ itself cannot enter the
  mechanism (P1, P3). The rungs d'_j with j ≥ 3 match H1's degree ladder. No duplication of the change-of-basis
  argument. [corrected in audit] H1's degree picture (MRT p. 2, Λ ≈ d_k for large k) is already in that card
  (item 3 and its H1, depth ≍ log X); the new items are P3, the M1/M2 exposition and the [Ha] misprint.
- **2026-11-23 Kátai–BSZ.** No overlap: no dilation criterion is used.
- **2026-12-01 f2-structure.** P2's cross terms Σ Λ(n)A(n+2) are instances of "structured second factor" sums
  that are known. Here the structure is automorphy and the input is [ABL].
- **2026-11-30 Ratios route.** H1's "dual = zeros" heuristic is the same object that the Lee and GWX ratios route
  treats with a conjectured second moment.
- **2026-12-01 function-field card.** See the paragraph on the function-field card above.

## Files
- `notes/parity-attempts/2026-12-02-shifted-convolutions.md` (this card).
- `code/parity/shifted_conv_check.py`, SHA-256 b9c5456c65c0139688e9735e1e18df046070e02b139cef031537c437791a3dd0.
- `code/parity/shifted_conv_check.out`, SHA-256 09bf2830e6eda6592088bde2d6284ee5198ee4343c4555050862893f8a93cc75.
- The README index was not edited (helper instruction).

## Honesty notes
- P1–P3 are elementary and probably folklore. No literature search for prior statements was made.
- P2 deliberately excludes mixed τ×cusp sums, which were not read.
- P3 was a sketch; the audit closed the w̃(ρ) ≠ 0 step (Jensen) and the residual and c ≡ 2 (mod 4) cases. It
  uses the standard facts flagged above [corrected in audit].
- The [Ha] sign misprint is settled by the q = 1 term and Dirichlet's divisor theorem; the DFI paper itself was
  not opened, so its own sign is unknown [corrected in audit].
- H1 is not a theorem.
- Twins untouched.
