# Audit of route card J (exponent extrapolation), 2026-12-03

Fresh-context adversarial audit of `2026-12-03-exponent-extrapolation.md` and `code/parity/exponent_extrapolation_{check,twins,model}.py`.
Source checked: Ford, arXiv:math/0401215v1, pp. 1–4 (text copy).

**What checks out.**
- Reruns: `check.py` gives 29 PASS, 0 FAIL in 24.6 s, and its output matches the .out file. `twins.py 10000000` reproduces every 1e6 and 1e7 line of `twins.out` exactly.
- The P4 table matches the .out files in all 21 cells, and the model numbers quoted in P4 match `model.out`.
- P2(a): re-derived. λ(dm)μ(d) = μ(d)²λ(m), so the identity holds.
- P2(b): λΛ_k = μ²⋆(λ log^k) is correct. The Dirichlet series (ζ(s)/ζ(2s))(−1)^k G^(k)(s) is correct, and so is the residue (6/π²)(−1)^k G^(k)(1). M_0 = 0 and M_1 = −ζ(2) are also correct.
- M_2 and M_3: recomputed independently with a Cauchy integral of G on |s−1| = 0.3, with no Stieltjes constants. This gives M_2 = −5.649156439493 and M_3 = −32.935043993597, which agree with the card.
- The contour sketch is honest. G^(k) is analytic in the zero-free region, and ζ(s)G^(k)(s) has only the simple pole at s = 1.
- q_N: the identity, sup = N^N/(N+1)^(N+1), the bound < 1/(eN) (equivalent to (1+1/N)^(N+1) > e) and the ℓ¹ norm 2^N − 1 were all checked by hand. The resulting inequality is correct.
- ‖σ_x[λ]‖ = (L/x)Σ_{n≤x} 2^{ω(n)} ∼ (6/π²)L² is correct.
- Every other Ford attribution checks out: (1.2), (1.3), Selberg's example and Bombieri's "equal weight" characterisation.

## Findings
1. **error**: P3(c), B3 "Heuristic: it tends to Σ_j |M(j)|/j²". This constant is wrong. Σ|M(j)|/j² ≈ 1.592 (partial sum to 1e7). Since #{m : ⌊x/m⌋ = j} ≈ x/(j(j+1)), the limit of TV/L is Σ_j |M(j)|/(j(j+1)), whose partial sum to 1e7 is 1.0142 and matches B3's 1.014. **Fix:** replace j² by j(j+1). With M(y) ≪ y·exp(−c√log y) this can be proved, not just stated as a heuristic.
2. **error (logic)**: P3(c) last bullet and the Classification ("bounded variation never holds … ≍ L already for a_n = 1 … not something sieve information could supply. This is the no-go").
   - If (1.3) holds with H > 0, then ‖σ_x[a]‖ → ∞ automatically, because |∫β^k dσ| ≤ ‖σ‖ while the moments tend to kH. So B3 is a triviality and has nothing to do with sieve information. On polynomials the limit of σ_x[a] is f ↦ H·f′(1), which is not a measure either.
   - The lemma is useful only for a *difference* σ_x[a] − σ_x[b] against a reference b (e.g. b_n = 1). That difference can have bounded variation (trivially when a = b), so "never holds" is false.
   - The valid no-go is the one in the first bullet of P3(c): Selberg's 1 + λ satisfies R(ν) for all ν < 1, yet ‖σ_x[1+λ] − σ_x[1]‖ ∼ (6/π²)L². So R(ν) cannot force bounded variation of the difference.
   - **Fix:** state (b) for σ = σ_x[a] − σ_x[b]. Recast B3 as "single measures are always unbounded (one line)". Base the no-go on Selberg's difference.
3. **overstatement**: Classification "works exactly when the moment measures have bounded variation". The lemma gives sufficiency only, and necessity is neither claimed nor proved. **Fix:** "works whenever".
4. **overstatement**: P2(d) "no continuity or analyticity argument in z sees k = 1 from the right" and "Real z adds nothing". The discontinuity comes from normalising by L^(z−1). The card's own A5 shows that the order-x coefficient c(z) = lim Σλ(n)Λ_z(n)/x passes continuously through z = 1 (−0.824, −0.999, −1.272). **Fix:** add "at leading order". Note that continuity of the order-x term in z is exactly what the "first unresolved" item would exploit.
5. **overstatement**: P3(c) "needs N ≫ L², so moments known to precision about 2^(−L²)". This applies only to the particular q_N.
   - Markov's inequality allows degree ≍ L for error ≍ L^(−2).
   - Auditor heuristic (harmonic measure of [0,1] near its endpoint): any approximant from span{β², β³, …} needs ℓ¹ coefficient norm about e^(cL) = x^c. So the requirement is plausibly power-saving precision, not 2^(−L²).
   - **Fix:** say "for this q_N" and add the weaker general statement. The conclusion (far beyond L^(−A)) is unchanged.
6. **gap**: P3(a) "the limit functional is f ↦ −f′(0) … a distribution". Convergence is shown only on polynomials. Because ‖σ_x[λ]‖ ∼ L², it does not follow for C¹ or C^∞ test functions, so "distribution" should not suggest weak convergence. The restriction "vanishing at 0" is unnecessary, since ∫1 dσ_x[λ] = L/x → 0. Worth adding: the atom of σ_x[a] at β = 0 is (L/x)Σa_nμ(n) = (L/x)P(x), which is Ford's parity bias (1.5). **Fix:** "on polynomials", and add the P(x) remark.
7. **slip**: P1, second bullet "Theorems 1–2 … (1.3) can fail for every k". Ford's Theorem 2 (p. 3) fails only for k ≥ 2, and its sequences *satisfy* (1.3) at k = 1 (with (1.6)). This bears directly on the card's question: for fixed ν, k = 1 and k ≥ 2 decouple. **Fix:** state Theorems 1 and 2 separately.
8. **slip**: P2(c) "T_k(1+λ) = 1 + (6/π²)M_k/(kL^(k−1)) + o(1)". The displayed term is itself o(1) and is dominated by the O(1/L) secondary term of ΣΛ_k. **Fix:** write it as an exact order-x statement about Σλ(n)Λ_k(n) only, as in P2(b).
9. **gap**: "First unresolved: S_z with error o(x) for some z > 1". It is not shown that this would determine S_1. Selberg's example shows only that it is *necessary* to go beyond R(ν). Moments to precision o(L^(1−k)) are far too weak for the lemma. **Fix:** call it "the first order at which the parity ambiguity is visible", not an implication that suffices for S_1.
10. **slip**: P2(a) "for every real z". Notation defines Λ_z only for z > 0. z = 0 works with 0⁰ = 1, but for z < 0 the term log^z 1 is undefined. **Fix:** "for every real z ≥ 0 (0⁰ = 1)".
11. **slip**: P4 "agree at 1e6 and 1e7". Section D of `check.py` uses x = 9999997, not 1e7. The values still agree to the printed digits. **Fix:** note the x used.
12. **style**: P4 quotes only the y = 30 model. The y = 1000 run is also informative: twists −0.176 and −0.040, D/x −3.74 and −20.4, but T_1 = 0.964. Also cite Ford p. 2: Bombieri's twin-prime bounds 1 − c_k ≤ T_k ≤ 1 + c_k under ν < 1/2 with c_k → 0. This is the existing literature on how sieve information depends on k.

Labels are otherwise appropriate. Nothing implies progress on twin primes, and the card says so explicitly.

**Count: 2 errors, 2 gaps, 3 overstatements, 4 slips, 1 style (12 findings).**
**Verdict:** "located (no-go)" stands, but only after findings 1–2 are fixed. The no-go has to rest on Selberg's difference measure (variation ∼ (6/π²)L² while R(ν) holds), not on a_n = 1. The card remains a restatement of the parity barrier, as it says.
