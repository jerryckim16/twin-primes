# Rung 186: line-by-line check of the rest of [8] Prop 3.5 (residue averaging, Props 2.11/2.12(ii)/2.14, the coefficient sum (3.14)), with Prop 2.23 (2.27) and the counting in Props 3.10-3.11

2026-11-30, Session 68, helper agent. Status of [8] throughout: **Claimed (preprint)**. Nothing here changes the
project's bound. 186 stays **not adopted**, DHL[40,2] is not verified, and the twin prime conjecture is open.

Labels: **[Lit]** read in [8] at the page/equation given; **[P]** proved here, relative to the named inputs;
**[C]** computed exactly (script below); **[Cl]** claimed in [8], or cited by [8] from a source not opened here;
**[O]** open. Findings are tagged ERROR / GAP / TERSE / MISPRINT.

## What is checked

This card checks the first unresolved step named by `notes/oai186-lemma38-check.md` (§5). That is the rest of the proof
of Prop 3.5 (pp. 16-17), going from the sieve sum to the coefficient sum M(y,z):

- the common-mean/discrepancy split;
- the residue-class averaging via Prop 2.14, with loss [3(k−1)²]^t;
- the weight absorption via Prop 2.11;
- the endpoint shifts via Prop 2.12(ii);
- the diagonal evaluation (3.14) and the normalisation to P_x;
- the claim that (3.11) holds for the actual moduli W[D,E].

Two further items:

- Prop 3.11's inputs: the majorant (2.27) of Prop 2.23 (a finite check), and the Selberg/CRT counting of Lemma 3.9
  and Prop 3.10.
- The analytic number theory behind §2 ([15], [16], [18], [19], App. A) is **not** checked. Where a step uses it, the
  step says so.

## Sources

- [8] OpenAI, "Improved short gaps between primes", 30 Aug 2026,
  https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf.
  - Fetched 30 Nov 2026 with curl into the new empty directory `/tmp/claude-0/prop35/`.
  - SHA-256 `456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930`. This is identical to the SHA in
    `notes/oai186-lemma38-check.md` and `notes/oai186-finite-band.md`.
  - Read with `pdftotext -layout`. Printed pp. 13, 14, 16, 17 and 21 were rendered with `pdftoppm -r 150` and read as
    images, and every formula quoted below from those pages comes from the images. Printed pp. 7-9, 12, 22-23 were
    rendered but read from the text layer, which was legible there.
  - Pages used:
    - Def 2.5-2.9, Prop 2.10, (2.5): pp. 6-7.
    - **Prop 2.11** p. 7; **Prop 2.12** p. 8.
    - **Prop 2.14, (2.9)**: pp. 9-10.
    - Cor 2.19: p. 11. Props 2.21-2.22: pp. 12-13.
    - **Prop 2.23, (2.27)**: p. 14 (statement and proof).
    - (3.1)-(3.8): pp. 14-16. **(3.10)-(3.14) and Prop 3.5 with its proof**: pp. 16-17.
    - **Lemma 3.9, Prop 3.10**: pp. 21-22. (3.26)-(3.29): p. 22. Prop 3.11: p. 23.
    - Thm 4.5 hypotheses (1)-(4): p. 27.
- Not opened: [12] Maynard; [15] Polymath 8a (Lem. 1.3 divisor moments, Thm 2.8); [16] Polymath 8b §4.3, §4.5,
  Thm 3.6; [18] Shiu; [19] Stadlmann; [13] Mertens. Everything [8] takes from them is **[Cl]**. The following
  standard facts are used below without a citation and are labelled "standard" where they occur:
  - the prime number theorem for [x, 2x);
  - Mertens' product formula (3.5);
  - Σ_{q≤X} τ(q)^B/φ(q) ≪ (log X)^{O_B(1)};
  - Shiu's Brun-Titchmarsh bound for τ^C in progressions.

Script: `code/oai186_prop35_check.py`, run with `python3.13 -I code/oai186_prop35_check.py`. Output:
`code/oai186_prop35_check.out`.

- **47 checks, 0 failures**, of which **11 are negative controls** that fail as required. Runtime 23.6 s on one core.
- All arithmetic is exact (`fractions.Fraction` and integers). The toy models check, in finite form, the identities
  and inequalities that the proofs use. They do not check asymptotics.
- The toy model [A] for Prop 3.5:
  - k = 4, H = (0, 2, 6, 8), detected coordinate i = 0, W = 6, b0 = 5;
  - coefficient primes {5, 7, 11, 13}, so R_3 has 256 tuples;
  - random signed rational arrays y, z;
  - B_R = 7/3;
  - c is the prime indicator on [10^5, 1.3·10^5).

## Step table: Prop 3.5, pp. 16-17

Notation, as in [8]:
- Σ'_n means x ≤ n < 2x with n ≡ b0 (mod W) (p. 2, (1.5)).
- q = W∏_{j≠i}[d_j, e_j] = W[D, E] (3.10). t = ω(q/W).
- A_i is the set of classes a mod P_I with a ≡ b0 + h_i (mod W) and a mod p ∈ {h_i − h_j : j ≠ i} for p ∈ I, p ∤ W
  (p. 17).

| # | Step (restated) | Re-derivation / input | Status |
|---|---|---|---|
| 1 | Expand B_{y,i}B_{z,i}. A pair (d, e) contributes λ_d(y)λ_e(z) Σ_{m ≡ a_q (q)} c_x(m), where m = n + h_i. Pairs in which the [d_j, e_j] are not pairwise coprime contribute nothing. | Let p be a prime dividing [d_j, e_j] and [d_l, e_l]. Then p \| h_j − h_l. Since p > w0, this contradicts the largeness convention (p. 14: "every prime divisor of a nonzero h_i − h_j divides W"). So the congruence system is empty. The asterisk in M(y,z) therefore loses nothing. Exact identity on the toy [A1]. Control: dropping the asterisk changes M [NEG A1]. | [P] + [C] |
| 2 | The class a_q is primitive and lies in the image of A_i ("every class from a compatible coefficient pair extends to A_i"). | a_q ≡ b0 + h_i (mod W), and (b0 + h_i, W) = 1 by the choice of b0. For p \| [d_j, e_j], a_q ≡ h_i − h_j ≢ 0 (mod p), by the same convention. Extend by any class in A_p at the primes of I not dividing q. Checked [A2]. Control: with W = 2 and coefficient prime 3, which divides h_j − h_l, A_3 = {0, 1} has size 2 < k − 1 and contains the non-primitive class 0 [NEG A2]. | [P] + [C] |
| 3 | Common mean: Σ_{m ≡ a_q} c_x(m) = Σ_m c_x(m)/φ(q) + Δ(c_x; a_q mod q), where φ(q) = φ(W)∏φ([d_j, e_j]). "The support of c_x is coprime to every modulus." | Δ is defined with (n, q) = 1 in the mean ((2.3), p. 6). The support of c_x is coprime to q: for primes because R^ζ = x^{ρ*ζ} < x; for ϱ because ϱ is supported on x^{ξ*}-rough integers (Prop 2.21, p. 12, [Cl] from [19]) and ρ*ζ < ξ*. φ is multiplicative over the pairwise coprime factors. Exact on the toy [A4]. Control: for c = all integers the support is not coprime to the moduli, and the split with Σ_m c(m) fails [NEG A4]. | [P] (+ Prop 2.21 [Cl] for ϱ) |
| 4 | Counting pairs per modulus: "at each prime k−1 coordinate choices and three membership patterns". | Fix q. Each prime p \| q/W chooses a coordinate j ≠ i and whether p divides d_j only, e_j only, or both. So #{(d, e) ↦ q} = (3(k−1))^t exactly, and every such pair is compatible. The number of distinct classes a_q mod q is (k−1)^t = m(q). Exact for all 16 toy moduli [A3]. Control: (k−1)^t pairs is false [NEG A3]. | [P] + [C] |
| 5 | Prop 2.14 (2.9): Σ_q w(q) max_{a∈A}\|Δ(a mod q)\| ≤ \|A\|^{-1} Σ_a Σ_q w(q)m(q)\|Δ(a mod q)\|, with m(q) = ∏_{p\|q}\|A_p\| ≤ τ(q)^{log₂K}. | Proof (p. 10): A has m(q) images modulo q, each with \|A\|/m(q) preimages, by CRT. The max is at most the sum over the images. Re-derived; this is an exact identity plus max ≤ sum. Checked on M = 30030 with A = A_i (81 classes), for a random signed f and for f concentrated on one class [B]. Control: without m(q), (2.9) fails, 98.5 vs 15.0 [NEG B]. Here \|A_p\| = 1 for p \| W and k − 1 otherwise, so m(q) = (k−1)^t. "Essentially identical to [16, §4.3]" was not opened. | [P] + [C] |
| 6 | "The total loss is at most [3(k−1)²]^t, a fixed divisor power." | 3^t(k−1)^t pairs times the (k−1)^t of Prop 2.14. For k = 40: 3·39² = 4563, 2^12 < 4563 < 2^13, so the loss is ≤ τ(q/W)^13 [C]. Control: τ^12 does not suffice [NEG C]. Lemma 3.2 also gives \|λ_d(y)λ_e(z)\| ≪ (D/φ(D))(E/φ(E)) ≤ 4^t. [8] names Lemma 3.2 but does not include this factor in "total loss". The total weight is ≤ C·[12(k−1)²]^t ≤ C·τ(q/W)^15, still a fixed divisor power [C] (TERSE 1). | [P] + [C] |
| 7 | "Lemma 3.2, Prop 2.11, and (3.11) give an arbitrary logarithmic saving." | For each fixed a ∈ A_i, (3.11) gives Σ_{q∈Q_i}\|Δ(c_x; a mod q)\| ≪_L x(log x)^{−L}, uniformly in a. Prop 2.11 (p. 7), with a_q := a mod q, upgrades this to τ(q)^B weights. Its proof: Shiu [18] gives E(q) ≪ xφ(q)^{−1}(log x)^{O(1)} for q ≤ x^θ, θ < 1; divisor moments [15, Lem 1.3]; then Cauchy-Schwarz (Σ τ^B E)² ≤ (Σ E)(Σ τ^{2B}E). The Cauchy-Schwarz step is checked exactly [B]. Shiu and the divisor moments are standard but not opened. Average over A_i. The saving beats P_x = ρ*^{−(k−1)}x(log x)^{−k}(W/φ(W))^{k−1}/φ(W) ≥ x(log x)^{−k−1} for large x, since φ(W) ≤ W = (log log x)^{1+o(1)} [corrected in audit: previously written x^{1−o(1)}(…), and an unspecified x^{−o(1)} is not beaten by a log saving]. c_x = P or ϱ is a coefficient sequence; \|ϱ\| ≤ 1 + b ≪ 1 by Prop 2.21. | [P] relative to Prop 2.11's inputs [Cl: [18], [15]] |
| 8 | Endpoint shifts are negligible by Prop 2.12(ii). | Σ'_n runs over n ∈ [x, 2x), but c_x(n + h_i) needs n + h_i ∈ [x, 2x). So the actual m-range is [x + h_i, 2x), an O(1) shift. Discrepancy side: each Δ changes by x^{o(1)}(1 + O(1)/φ(q)), and summing over q ≤ x^θ with x^{o(1)} weights gives x^{θ+o(1)} = o(P_x). This is Prop 2.12(ii), whose proof (p. 8) is re-derived here. Main-term side: Σ c_x changes by O(1). The shift is independent of the class, so it can be applied after Prop 2.14. | [P] |
| 9 | M(y,z) = B_R^{−2(k−1)}Σ_r y_r z_r/∏φ(r_j) + O_{k,ζ}(B_R^{−(k−1)}‖y‖‖z‖Σ_{p>w0}p^{−2}) (3.14). | Inserting (3.2) factorises the inner Möbius sum prime by prime. A prime in neither r nor s gives 1. A prime in r_j only, or in s_l only, gives −1/(p−1). A prime in r_j and s_j gives (p²−p−1)/(p−1). A prime in r_j and s_l with j ≠ l gives −(p+1)/(p−1); the asterisk forbids the both-roots term. Divided by φ(p) per occurrence, these are exactly [8]'s moments −a^{−2}, a^{−1}+a^{−2}−a^{−3}, −a^{−2}−2a^{−3}, with a = p − 1. Checked against U_{p,j} averaged over n ≢ −h_i, for p = 5 to 101 [A5]. The local-factor formula equals the asterisk sum exactly on the toy [A5]. Telescoping \|∏w − ∏v\| ≤ Σ_p S1(p)∏_{q≠p}Smax(q) checked as an exact inequality on the toy: 1.02e−4 ≤ 5.48e−2 [A5]. Closed form S1(p) = 2(k−1)/a² + (k−1)(a−1)/a³ + (k−1)(k−2)(a+2)/a³, with a²S1 → k² − 1, so O_k(p^{−2}). Also Smax(p) = 1 + (k−1)/a + S1(p) identically [A6]. Mertens (3.5) (standard) gives ∏(1 + (k−1)/(p−1) + O(p^{−2})) ≪ (e^γζB_R)^{k−1}. Controls: M ≠ main term on the toy (the error is real); the O(p^{−2}) constant depends on k [NEG A5, A6]. | [P] + [C]; Mertens standard |
| 10 | Main term = μ_c x/(φ(W) log x)·B_R^{−(k−1)}(⟨y, z⟩ + o(1)) = P_x(μ_c⟨y, z⟩ + o(1)) (3.12). | Main = (Σ c_x/φ(W))·M(y,z) [A4, exact]. Σ_{x≤m<2x} c_x(m) = μ_c x/log x·(1 + o(1)): for primes this is the PNT (standard); for ϱ it is (2.23), [Cl] from [19]. Then B_R^{−2(k−1)}Σ yz/∏φ = B_R^{−(k−1)}⟨y, z⟩ by (3.3), and P_x = x B_R^{−(k−1)}/(φ(W) log x) by (3.1). The (3.14) error is o(1) relative to this, since Σ_{p>w0}p^{−2} → 0. [8] uses the PNT step without stating it (TERSE 2). | [P] |
| 11 | (3.13) from (3.12) via Lemma 3.3. | c_x(n + h_i) ≠ 0 forces n + h_i to be prime, or x^{ξ*}-rough when c_x = ϱ. In both cases n + h_i has no prime factor ≤ R^ζ, so A_u(n) = B_{u^(i),i}(n) (Lemma 3.3, checked in `notes/oai186-lemma38-check.md` [B]). u^(i) is a diagonal array on R_{k−1} (Lemma 3.3). The moduli are Q_i(u^(i), z), and no outer self-square modulus enters. | [P] |
| 12 | "Condition (3.11) follows from the distribution results of §2 when the actual moduli lie in a fixed finite union of the permitted residue-independent families, with fixed positive retreats ... The modulus to check is W[D, E], including the factor W." | This is a remark after the proof, not a step of it. (3.11) is a hypothesis of Prop 3.5, discharged by hypotheses (1)-(3) of Thm 4.5 (p. 27). The reduction is valid as a scheme, for four reasons. (a) Σ over a finite union ≤ Σ of the sums, and sup Σ ≤ Σ sup. (b) Q_i ⊆ {q \| P_I : q ∈ D^(r)(x^δ), q ≤ x^{1/2+2ω−ε}}, with \|Δ\| ≥ 0, so E_r of (2.5) dominates. E_r has a fixed class mod P_I and is uniform in it, which matches "sup over (a, P_I) = 1". (c) W is adjoined by Lemma 2.2's second assertion, since W is squarefree, x^δ-smooth and coprime to [D, E]. (d) The size bound follows because W = x^{o(1)} is absorbed by the retreat ε (p. 7). Each piece is an input whose status is open in this project. The distribution estimates (Cor 2.19, Prop 2.22, Prop 2.12(iii)) are [Cl], resting on [15], [19] and App. A. The membership W[D, E] ∈ D^(r)(x^δ) rests on Props 2.3/2.4 and Lemma 2.2 (via Lemmas 4.1-4.3 and Lemma 4.4); this project only re-read them (`notes/oai186-finite-band.md` step 4). Small moduli fall under BV ((2.10), (2.26)), also [Cl]. Note that Prop 3.5 needs (3.11) only for classes in A_i; [8] asks for all primitive classes (a stronger hypothesis than needed). | scheme [P]; inputs **[O]/[Cl]** |

Thm 4.5's hypothesis (3) ("self-pair modulus from two L1 roots has both estimates") is Prop 3.5 with y and z taken
from the same domain. Nothing new arises there.

## Prop 3.11 inputs

| # | Step | Re-derivation / check | Status |
|---|---|---|---|
| 13 | Prop 2.23 (2.27): 0 ≤ ϱ^− = b ≤ (12/5)N2(n) for squarefree n ∈ [x, 2x). | Statement and proof p. 14 (rendered). Rank the five primes of n. E is the set of rank pairs whose product is < x^{a*}; E is a down-set, \|E\| = N2. The proof claims b1 ≤ 2·1_{(4,5)∈E} + 1_{(3,5)∈E} + 1_{(3,4)∈E} and b2 ≤ 2Σ_{(r,s)∈E}(r−1). Script [D]: of the 2^10 subsets of rank pairs, 16 are down-sets. For each, brute force over the 120 rank assignments, imposing the order constraints and the single pair constraint α1+α2 < a* (resp. α2+α4 < a*) of (2.20)-(2.21), reproduces both counts exactly; the b*-conditions (equivalent, since Σα = 1, to (p1, m5) ∈ E resp. (p4, p6) ∈ E) are dropped, so these are the paper's upper bounds, not exact values of b. The full definitions enter only in the realised-configuration check below [corrected in audit]. The case values 24 (\|E\| = 10), 16 (\|E\| = 9), ≤ 11 (\|E\| ≥ 6) and ≤ 2\|E\| hold. The bound ≤ (12/5)\|E\| holds for every down-set, and 12/5 is sharp, attained only at \|E\| = 10. Realised configurations: 6000 exact integer log-size vectors (units 10^{−5}, the constants a*, b*, ξ*, u* are exact 5-decimal numbers, Σα = 1) were drawn with all defining inequalities. b ≤ (12/5)N2 held in all 3470 with b > 0, and b = 24, N2 = 10 is realised, at α·10^5 = (20096, 19966, 20297, 20141, 19500), so 12/5 is attained. Controls: 11/5 fails [NEG D]; dropping ψ(m5, p4) changes the b1 count (5 vs 4) [NEG D]. Inputs: m5 is prime and all five factors are ≥ x^{ξ*}, by Prop 2.21 (6ξ* = 1.14228 > 1, by hand). Nonsquarefree count Σ_{p≥x^{ξ*}} 2x/p² ≪ x^{1−ξ*} (standard). | [P] + [C] |
| 14 | Lemma 3.9 (Selberg). | z_a = μ²(a)1_{a≤Z,(a,W)=1}/G_Z, λ_1 = 1, \|λ_d\| ≤ d/φ(d), and Σλλ/[d,e] = Σz_a²/φ(a) = 1/G_Z re-derived by Möbius inversion and checked exactly for W = 6, Z = 200 [E]. L_Z = 1 on x^ξ-rough integers when z < ξ [E]. Control: L_Z(7·211) = 0.2385 ≠ 1 [NEG E]. G_Z = (z + o(1))B_x is from [12, Lem 6.1] [Cl], not opened. | [P] + [C]; asymptotic [Cl] |
| 15 | Prop 3.10 counting. | The marked primes p, q ≥ x^ξ exceed Z = x^z and R^ζ, so L_Z((n + h_i)/pq) = L_Z(n + h_i) [E, 399 cofactors], and the CRT conditions at p, q factor off as density 1/(pq). Each opened term has count x/(W·modulus) + O(1). There are ≤ x^{s}·Z²·x^{2r_c+o(1)} terms with coefficients x^{o(1)} (Lemma 3.9, Lemma 3.2, divisor bound), so the error is x^{s+2r_c+2z+o(1)} = o(P_x) when s + 2r_c + 2z < 1. In Prop 3.11, s_j + 2r_c + 2z_j = 1 − 1/5000 (checked in the Lemma 3.8 card). The kernel K_p, the bound Σ\|K_p − D_p\| = O_k(p^{−2}) and the normalisation (x/W)B_R^{−d}/B_x = P_x were computed in `notes/oai186-lemma38-check.md` [G], [A]. The tensor bound: ∏_{p≤x^{max}}(1 + k/(p−1) + O(p^{−2})) ≍ B_x^k (Mertens), so B_R^{−2d}G_Z^{−2}B_x^k·o(1) = o(B_R^{−d}/B_x) with k = d + 1. Re-derived. | [P] relative to Mertens / [12, Lem 6.1] |
| 16 | Prop 3.11 assembly. | The pointwise majorant b·C² ≤ (12/5)Σ_j Σ_{bin j} 1_{pq\|n+h_i}L_{Z_j}(n + h_i)²C², outside nonsquarefree n + h_i. It holds because L_{Z_j} = 1 on the x^{ξ*}-rough support (z_j < ξ*), and the RHS ≥ 0 where b = 0. The bins (s_{j−1}, s_j] with s_0 = 2ξ*, s_1024 = a* cover all pairs: p < q forces log_x pq > 2ξ*, and N2 is strict at a*. Prop 3.10's hypotheses: ξ = ξ* > max{ρ*ζ', z_j}, with ζ' = min{ζ, ξ0/ρ*} so ρ*ζ' ≤ ξ0 < ξ*. Nonsquarefree n + h_i: count x^{1−ξ*} times weights x^{o(1)} = o(P_x). The numbers (3.32)-(3.35) were checked in the Lemma 3.8 card. | [P] |

## Findings

**No ERROR. No GAP** in the steps checked. All the steps that are internal to [8] close, relative to the literature
inputs named above.

1. **TERSE (loss factor, p. 17).** "The total loss is at most [3(k−1)²]^t" counts the 3^t(k−1)^t pairs per modulus
   and the (k−1)^t of Prop 2.14. The coefficient sizes (D/φ(D))(E/φ(E)) ≤ 4^t from Lemma 3.2 are a separate factor.
   [8] names Lemma 3.2 but does not multiply the factor in. The full weight is ≤ C·[12(k−1)²]^t ≤ C·τ(q/W)^15 for
   k = 40, still a fixed divisor power, so nothing changes.
2. **TERSE (main-term mass).** The step from (Σ c_x/φ(W))·M(y,z) to P_xμ_c uses Σ_{x≤m<2x}c_x(m) = (μ_c + o(1))x/log x:
   the PNT for primes and (2.23) for ϱ. [8] only defines μ_c by reference to κ_true.
3. **TERSE (compatibility).** "A compatible coefficient pair" is not defined. That incompatible pairs (non-coprime
   [d_j, e_j]) have empty congruence systems, and that compatible classes are primitive, both rest on the largeness
   convention of p. 14 and the choice of b0. Neither is said at this point (steps 1-2).
4. **TERSE (endpoint).** Σ'_n is over n ∈ [x, 2x), while c_x(n + h_i) is restricted on m = n + h_i. The resulting
   O(1) shift of the m-interval is what "fixed endpoint shifts" refers to. It has to be applied after the Prop 2.14
   averaging; this is legitimate because the bound is independent of the class (step 8).
5. **TERSE (proof of (3.14)).** "Inversion expresses M(y,z) as a sum of products of these functions" is the
   prime-by-prime local-factor identity of step 9. The paper gives the moments but not the local factors or the
   telescoping inequality. Both are supplied and checked here.
6. **TERSE/scope (3.11 for actual moduli).** The closing paragraph of p. 17 is a deferral, not a proof. The actual
   discharge is Thm 4.5 (1)-(3) together with the source predicates of §4 (step 12).
7. **Formulation difference (not an error).** (3.11) asks for sup over all classes a mod P_I with (a, P_I) = 1. The
   proof uses only a ∈ A_i, so a weaker hypothesis would do.

MISPRINTs: none found in (2.9), Prop 2.11, Prop 2.12, (3.10)-(3.14), the moments, (2.27), Lemma 3.9 or Prop 3.10. All
were read on the rendered pp. 14, 16, 17, 21, except (2.9) and Props 2.11/2.12, which were read from the legible text
layer of pp. 7-9. The pdftotext layer garbles (2.27) as "N2(n) 5" with "12" on the previous line. The rendered page
reads (12/5)N2(n).

Our formulation compared with [8]: the same, except that (a) the (3.14) error is written as an exact local-factor
telescoping rather than "replace the averages by independent ones", and (b) Prop 2.23's bound is checked over all
order-ideal patterns E rather than by the four-case analysis. Both reproduce [8]'s numbers exactly (moments; 24, 16,
≤ 11, ≤ 2|E|; 12/5).

## Classification

**Rest of Prop 3.5's proof: proved relative to stated inputs.** The inputs are Prop 2.11 (Shiu [18] and divisor
moments [15], standard, not opened), the PNT and Mertens (standard), Prop 2.21's support and mass for ϱ ([19], [Cl]),
and the hypothesis (3.11) itself. Prop 2.14 and Prop 2.12(ii) are re-derived. Their content is elementary, and their
finite identities and inequalities are checked exactly.

**Prop 2.23 (2.27): proved, with 12/5 sharp, relative to Prop 2.21's structure of b.**

**Lemma 3.9 and the Prop 3.10 counting: proved relative to [12, Lem 6.1] and Mertens.**

**The claim "(3.11) holds for the actual moduli W[D, E]": Open in this project.** The reduction scheme is valid
(step 12). It depends on unverified inputs: the dense-divisibility membership (Props 2.3/2.4, Lemma 2.2, Lemmas
4.1-4.3, only re-read) and the distribution estimates (Cor 2.19, Prop 2.22, App. A; [15], [19] not opened).

Counts: 16 steps. 6 findings (TERSE), plus 1 formulation difference. 47 checks, 11 negative controls, 0 failures.

**Next first unresolved implication (in Thm 4.5's proof order):** the membership W[D, E] ∈ D^(r)(x^δ) for the actual
mixed and self-pair moduli. This means a line-by-line check of Prop 2.3 (p. 4), Prop 2.4 (pp. 4-5, including the
order-two insertion step [17, Prop 1]), Lemma 2.2's second assertion (p. 4), and their use in Lemmas 4.1-4.3 / Prop
4.2 (pp. 24-25). These are elementary and finite-checkable. After that come the distribution inputs Cor 2.19 / Prop
2.22 and App. A, which rest on [15] and [19].

## Audit (fresh-context, Session 68)

Auditor: fresh-context helper, 2026-11-30. [8] re-fetched with curl into the new empty directory
`/tmp/claude-0/audit-p35/`; SHA-256 `456f05e0…0b930` matches the card; 39 pages; pp. 7-10, 11-14, 16-17, 21-23 read in
the `pdftotext -layout` layer (Props 2.11, 2.12, 2.14, 2.21, 2.23, (3.1)-(3.14), Prop 3.5 with proof, Lemma 3.9,
Prop 3.10, (3.26)-(3.32)). `python3.13 -I code/oai186_prop35_check.py` reproduces `code/oai186_prop35_check.out`
line for line except runtime (47 checks, 0 failures, 23.9 s). Script not changed; .out not regenerated.

**Verdict: the card's classification survives.** No ERROR, no GAP, no OVERSTATEMENT. 2 SLIP, 2 STYLE.

Re-derived independently:
- **TERSE 1 (4^t) is harmless.** For a pair (d, e) with modulus q, |λ_d(y)λ_e(z)| ≪ (D/φ(D))(E/φ(E)) ≤ 2^{ω(D)+ω(E)}
  ≤ 4^t (in fact ≤ (1+1/w0)^{2t}, all primes exceeding w0). The factor depends only on t = ω(q/W), so the total weight
  C·4^t·(3(k−1))^t·(k−1)^t is a function of q bounded by C·τ(q)^15 (k = 40). Prop 2.14's last assertion and Prop 2.11
  accept any fixed B, and no later inequality in [8] uses the exponent (13 or 15) numerically. Nothing downstream breaks.
  The paper's sentence names Lemma 3.2 right after the "total loss", which is where this factor enters; "TERSE" is
  the right label (arguably generous to the paper's wording only in that "total" is not total).
- **Local factors and moments correct.** By hand: Möbius local factors 1, −1/(p−1), (p²−p−1)/(p−1), −(p+1)/(p−1)
  (both-roots term removed by the asterisk); divided by φ(p) per occurrence they equal [8]'s −a^{−2},
  a^{−1}+a^{−2}−a^{−3}, −a^{−2}−2a^{−3} (a = p−1), which also follow directly from averaging U_{p,j} over the p−1
  classes a ≢ −h_i. S1 and Smax closed forms, a²S1 → k²−1, Smax = 1+(k−1)/a+S1 re-derived. (3.14)'s error order
  B_R^{−2(k−1)}·B_R^{k−1}·Σ_{p>w0}p^{−2} confirmed.
- **(2.27) independently confirmed** with a separate script written from (2.20)-(2.21) as printed (all
  permutations of the five α's, exact rationals): 200 000 random realised configurations, max b/N2 = 12/5 (b1 = 4,
  b2 = 20, N2 = 10; also b1 = 2, b2 = 22), no violation.
- Prop 3.11 bin numbers: s_j + 2r_c + 2z_j = 1 − 1/5000; z_j ∈ [4499/200000, 0.034508] ⊂ [·, 863/25000) re-checked.
- Status labels: nothing [Cl] is presented as checked. (2.23) mass, G_Z ~ zB_x ([12, Lem 6.1]), Shiu/divisor moments,
  and every input of (3.11) for W[D, E] remain [Cl]/[O] as stated.

Mutation tests (copies of the script in a scratch directory): replacing the off-diagonal local factor (adding the
both-roots term) fails A5; perturbing the 'diff' moment fails A5 and A6; weakening b1's formula fails three D checks;
11/5 in the realised check fails D; 2^14 in the 4^t check fails C. Not vacuous.

Findings:
1. **SLIP (card, step 13; corrected in place).** The brute force `brute_b1`/`brute_b2` imposes only the order
   constraints and one pair constraint, not the b*-conditions; it reproduces [8]'s *upper* bounds, which is all the
   proof needs. The card said it used "the order and E-constraints" and reproduced "both counts exactly". Consistent
   with this, dropping the b*-condition from the realised b2 leaves every check passing.
2. **SLIP (card, step 7; corrected in place).** P_x was written x^{1−o(1)}(log x)^{−k}(W/φ(W))^{k−1}; a log saving does
   not beat an unspecified x^{−o(1)}. Exact form from (3.1) and the bound P_x ≥ x(log x)^{−k−1} now given.
3. **STYLE (weak check).** The A5 telescoping inequality holds with ~540× slack on the toy (1.02e−4 ≤ 5.48e−2); only
   dividing S1 by 1000 makes it fail. It is a sanity check; the argument is the telescoping proof itself.
4. **STYLE (over-cautious label).** Step 3/7 cite Prop 2.21/[19] as [Cl] for the x^{ξ*}-roughness of supp ϱ and
   |ϱ| ≪ 1. Both are immediate from definitions (2.20)-(2.22) (all α_j ≥ ξ*, ϱ = P − b, bounded multiplicities);
   only the mass (2.23) needs [19].

Classification unchanged: rest of Prop 3.5 proved relative to stated inputs; (2.27) proved with 12/5 sharp;
Lemma 3.9 / Prop 3.10 proved relative to [12, Lem 6.1] and Mertens; (3.11) for the actual moduli W[D, E] **Open**.
