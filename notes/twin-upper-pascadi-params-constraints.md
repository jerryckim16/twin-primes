# Proof constraints on the sieve parameters, checked at X (adversarial check)

**Question.** At theta = 0, is the Lichtman/Pascadi sieve inequality valid at X = (rho, tau3, tau2, mu, tau1, rho') = (0.275, 0.25193, 0.20994, 0.20894, 0.16889, 0.12955), where a float run gives C ≈ 3.1955? Pascadi's (7.12) point gives 3.20254.

**Sources.** I downloaded these myself on 2026-12-10 and converted them with `pdftotext -layout`: arXiv:2109.02851v2 (L21), 2309.08522v1 (L23) and 2505.00653v2 (P). From them I read L21 §6.1–6.3 (Lemma 6.2, (6.1)–(6.24), Lemma 6.4) and §5.1–5.2 (Prop 5.4, Prop 5.5, Cor 5.6); L23 §6 (Prop 6.1 with the end of its proof, Prop 6.6) and §7.1–7.2; and P §5.2 ((5.7), (5.8), Thm 5.4, Prop 5.5, Lemma 5.6 statement) plus the proof of Cor 1.4 on p. 32.
**Not opened:** Wu 2004 (Lemma 4.2, H-function tables), Fouvry–Grupp, Maynard, Iwaniec §12.4 (the λ̃ construction), and the proof of P Lemma 5.6. I say nothing about their content.
Scripts: `.../scratchpad/chk_scripts/{pointwise,dwell,h2}.py`.

## Constraints found (X vs (7.12))

| # | Constraint (source) | X | (7.12) |
|---|---|---|---|
| 1 | 0.1 ≤ rho' ≤ tau1 < mu ≤ tau2 < tau3 ≤ rho ≤ 0.3 (L23 Prop 7.1) | ok (mu ≤ tau2 by 0.0010) | ok (by 0.001) |
| 2 | mu ≤ mu_alpha = 1/4; Thm 5.4 (P) level theta(t1,t2,t3) needs t1 ≤ 1/4 and r ≥ 3. This is used only in G(c), c ≤ mu (t ≤ mu) | ok | ok |
| 3 | 3/10 ≥ rho ≥ tau3 > tau2 > tau1 ≥ rho' ≥ 1/20 (L21 Lemma 6.2) | ok | ok |
| 4 | Lemma 6.2 itself (5 S(A,x^rho) ≤ Σ Γ_n), checked pointwise (see below) | **holds** | holds |
| 5 | G(c) uses the c ≤ mu formula for c = rho', tau1, and the c > mu formula (7.6) for c = tau2, tau3, rho. G8 needs tau1 ≤ mu ≤ tau2 (L23 (7.4)–(7.8); L21 analogue "c ∈ [eps,1/5]") | ok | ok |
| 6 | p² < D at level theta(t) for t > mu, i.e. 2t < 1 − 1.5t, so rho < 2/7 (L21 p.31: "c, c' ∈ [1/5, 2/7]") | 0.275 < 0.2857 | same |
| 7 | Wu: H_theta ≥ H_{4/7} needs theta(t) ≥ 4/7 on [mu, rho], i.e. rho ≤ 2/7 (L21 Lemma 6.4; L23 (7.9)) | ok | ok |
| 8 | theta(t) ∈ [1/2, 5/8] (P Lemma 5.6, L23 Lemma 6.3: theta < 5/8), i.e. t ≤ 1/3 | ok | ok |
| 9 | Γ9 switching: m has ≤ 7 prime factors because tau1 > 0.1; switched sets need fixed eps_i ≥ eps (L21 (6.18), Cor 5.6) | ok | ok |
| 10 | Γ20 and Γ21 empty (tau2 + 4tau3 > 1, 6tau3 > 1); omega-argument < 1 on D16–D19. These are computational, not proof hypotheses | 1.218; ok | 1.195; ok |

**Item 4 (independent check).** Every Γ_n counts n = q1 ⋯ qk (squarefree up to a negligible error, all t_i ≥ rho') with an explicit integer weight. I enumerated every assignment of sorted t_i to the bins [rho',tau1), [tau1,tau2), [tau2,tau3), [tau3,rho), [rho,1] for k ≤ 7 with Σt_i = 1, used an LP to keep only feasible ones, and checked Σ weights − 5·1[t1 ≥ rho] ≥ 0.
- Result: 0 violations at X, at (7.12) and at L21 (6.21).
- Control: deleting Γ9 produces 13 violating patterns at X, so the checker does detect failures.
- So Lemma 6.2 holds at X without relying on Wu's unread hypotheses.

**Items 1–10: I found no constraint that separates X from (7.12).** The one qualitatively new feature of X is tau3 = 0.25193 > 1/4. tau3 enters only through G4 and G6 (level theta(t) from Thm 5.4's first part, which has no restriction on t1) and the switched I_n (no level enters). L21's remark "the only parameter ≥ 1/4 is rho, so we only refine G2" is an observation, not a hypothesis.

## Shared formal gaps (hold equally at X and (7.12), not X-specific)

**(a) Dwell hypothesis on the fixed primes.** Thm 5.4 (P) and Prop 6.6 (L23) need (P1,…,Pr) ∈ D^well(x^theta), i.e. 2t1 < theta, t1 + 2t2 < theta, t1 + t2 + 2t3 < theta.
- `dwell.py` scans every G sub-integral. The condition fails only in the G5 corner (t, u ≈ mu ≈ tau2 ≈ 0.21, where 3t > (1+t)/2).
- Share of each piece lying in the failing region:

  | G5 piece | X | (7.12) |
  |---|---|---|
  | F-part, t < mu | 0.52% | 0.51% |
  | 3-prime f-part | 0.59% | 0.57% |
  | F-part, mu < t < tau2 | 9.8% | 9.5% |

- The same corner already occurs in L21 (G5 over [1/5, tau2]). It plausibly survives through case (i) of the factorization (b = p1 alone in the critical interval). I did not verify this.

**(b) Wu savings H2 at levels above 7/12.** L21 p.34 applies Lemma 6.4 only where theta(t) ≤ 7/12 (t ≥ 1/4), "valid up to level x^{7/12}". L23 (7.9) integrates over t from mu, where theta(t) reaches about 0.605.
- My H2 code reproduces L23's 0.019309 at theta = 7/32.
- At theta = 0, the part with t < 1/4 contributes ΔC = 0.00149 at X and 0.00115 at (7.12).
- Dropping that part would give about 3.1970 at X and about 3.2037 at (7.12). The latter exceeds Pascadi's stated 3.203.

**(c) Switched sets B.** Neither L23 nor P states the products-of-primes analogue of L21 Cor 5.6 at level theta(·). The argument implicitly assumes it. This does not depend on the parameters.

## Conclusion
**(ii) I found no violated constraint at X in the parts read.**
- X satisfies every explicit hypothesis and every implicit one I could extract (items 1–10).
- Lemma 6.2 is verified directly at X.
- The only gaps found, (a)–(c), apply equally to Pascadi's own point and do not single out X.
- Even under the most conservative reading of (b), X stays at about 3.197.
- Caveats: the Wu H-tables (Wu 2004) and the internals of the λ̃ weights were not checked. The float value 3.1955 itself was not re-derived here.
- Pascadi explicitly omitted parameter optimization, so a gain of about 0.007 from re-tuning is plausible.
