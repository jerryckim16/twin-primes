# Draft: the project's check of the 186 rung (companion and main paper [8])

Status: **working draft (notes, not a paper).** Started 30 Nov 2026 (Session 69, paper run) when the detail of
Remark `rem:186-status` of the main paper was moved here (review of 30 Nov, §5 and §8). Whether this becomes
verification-note v1.1 (a frozen paper; needs the 3j test) is decided in a later paper run.

[8] = OpenAI, *short gaps* 186 paper (short_gaps.pdf, SHA-256 456f05e0...0b930; not in the repository); [14] = its
numerical companion (`code/third_party/openai186/short_gaps_numerics.pdf`). 186 is **Claimed** and is **not adopted** by this project, even conditionally. All statements
below are relative to the named inputs; the analytic theorems of [8] are not verified by us.

## 1. Numerical halves of the criterion (both re-evaluated by two programs)
- Main terms I_H, J_{λ,H}: recomputed, inside the published enclosures (main paper, Prop. `prop:oai186-main`).
- Loss bound L^+: raw bounds re-evaluated by two programs for all but 1.2e-6 of the loss; agreement 1e-12 on the
  components; the 10.6% resting on one program cannot change the sign of the margin above 1/50000 (Prop.
  `prop:oai186-budget`). Margin: the loss may be 1.84% too small before μ ≤ 1/50000 and 12.8% before μ ≤ 0.

## 2. The companion's lemmas (each verified as stated; Computed unless said)
| Item | First program | Second program | Note |
|---|---|---|---|
| Lemma 1.4 (order-three failures, max(A,C) ≤ 7L/3 on 19 rows) | 81 exact checks | 1.46e6 | `notes/oai186-lemma14-check{,2}.md` |
| Lemma 1.5 (full-radius factor W_r, 61 low bins) | 44 | 5.1e5 | `notes/oai186-lemma15-check{,2}.md` |
| Lemma 1.6 (containment of 61 low-witness intervals; 7050 failing roots) | 42 | 1.8e5 | needs "assigned" = bin of a witness of the failing source row |
| Lemma 1.7 (rank-two bins; 30 × 98264 pairs; 23996 failing configurations) | 36 | 2.2e7 | needs "physical cell" = owner coordinate's total incl. largest fragment |
| Lemma 2.3 (Eulerian cell kernels; 1842 cells) | 41 | 3.8e6 | 20 bins delay kernel, 41 renewal; holds either way |
| Lemma 2.4 (Palm envelopes; 155 end-to-end instances, tightest 0.949) | 36 | 1.9e6 | `notes/oai186-lemma24-check{,2}.md` |
| Lemma 2.2 (delay recurrence enclosing ρ(j/M)) | Proved here; 2736 checks, 134 caps | – | printed 6c^{-3} holds; 5c^{-3} would do |
| Contractions (2.16)-(2.21) | 127 | 1999 | `code/oai186_contractions_check{,2}.py` |
| Directed arithmetic §2.3, (2.26) for r ≤ 98264, renewal majorant (2.3) | 31 checks, 19 controls | – | `notes/oai186-directed-check.md` |
| Lemma 1.1 hypotheses on all 67 rows (margins ≥ 1e-6) | 196, 17 controls | – | `notes/oai186-lemma11-analytic.md` |
| Cap forms (2.12)-(2.15) (k ≤ 5 exact; k = 40 vs authors' engine on reduced grids) | 400 (+16 misreadings caught) | 89 (engine) | `notes/oai186-capforms-check.md` |

## 3. The analytic chain of [8] (Sessions 64-68; each card fresh-context audited, corrections applied in place)
Each item: proved relative to the named inputs; no ERROR or GAP found in [8].
- Finite-band realisation, [8] §4.2.4 and Lemma 4.4 (S67): `notes/oai186-finite-band.md`, 53 checks. Only strict
  positivity of the margin is consumed (supports the "margin > 0" reading of `notes/oai186-restoration-threshold.md`).
- [14] Lemma 2.8 (S67): `notes/oai186-lemma28-check.md`, 119 checks, bound 9.517e-6 < 1/50000.
- [8] Lemma 3.8 (S68): `notes/oai186-lemma38-check.md`, 50 checks; relative to (3.22) for smooth profiles, Props. 3.4, 3.5.
- Rest of Prop. 3.5 (S68): `notes/oai186-prop35-check.md`, 47 checks.
- Dense-divisibility chain, Def. 2.1 → Prop. 4.2 (S68): `notes/oai186-dense-div-check.md`, 52 checks; elementary.
- Instantiation of Polymath8a / Stadlmann, Cor. 2.19, Props. 2.16-2.18, 2.22 (S68): `notes/oai186-distinputs-check.md`, 83 checks.
- App. A.4 (S68): `notes/oai186-appA4-check.md`, 54 checks. App. A.6, Lemmas A.8-A.9 (S68): `notes/oai186-appA6-check.md`, 88 checks.
- Lemma A.3 and Stadlmann's mass integrals (S68): `notes/oai186-mass-A3-check.md`, 44 checks; κ_true = 9.334e-6 < 1/50000
  (rigorous arb); a misprint in Polymath8a Cor. 4.16 (N ≥ d missing), repaired in [8].
- The masked q-van der Corput rerun inside Lemma A.3 (S69): `notes/oai186-masked-qvdc-check.md`, 63 checks, 7 controls;
  proved relative to Weil ([15] Lemma 4.2, Claimed here) and [15] Lemma 4.9; audited (0 errors, 0 gaps in [8]). Found on the
  way: a minor GAP in [15]'s proof of Cor 4.16 (the CRT identity fails on one residue class at degenerate shared primes;
  statement unaffected, sketch). Next unresolved: [8] §A.3 hyper-Kloosterman correlations (p. 33; Lemma A.4 (A.6), A.5).
- §A.3 hyper-Kloosterman correlations, Lemmas A.4-A.5 (S70): `notes/oai186-hyperkloosterman-check.md`, 33 checks, 0 failures
  (exact in Z[zeta_p] for 3 <= p <= 61; p = 2 by the auditor's independent run), 5 data-sensitive controls; (A.6) = p S(A,B) of
  Fouvry-Kowalski-Michel [5] Prop. 2 exactly; C_p(a,b;h) = S(a/h,b/h) - p^{-2}; 9 sqrt(p) and 3 sqrt(p) bounds follow given
  Deligne/Katz/Weil (Claimed). Audited (0 errors, 0 gaps in [8]). Next unresolved: [8] p. 34, Lemma A.6 and its use in [15] §7.3.
- Lemma A.6 and its use in [15] §7.3 (S70): `notes/oai186-lemmaA6-check.md`, 15 checks (exhaustive for D <= 500), 7 controls;
  Lemma A.6 [P]; exactly three displays of [15] pp. 91-93 change, Type III bound unchanged. Audited (0 errors, 0 gaps in [8]).
- Lemmas A.1-A.2, (A.2)-(A.3) (S70): `notes/oai186-lemmasA1-A2-check.md`, 26 checks, 9 data-sensitive controls; Lemma A.1 [P]
  WITHOUT Shiu via an elementary Prop E (divisor-power sums in progressions; worse log power, harmless since D is chosen last;
  possibly folklore); (A.2) [P]; (A.3) [P] relative to [15] p. 49. Audited (0 errors; Prop E re-derived and re-checked
  independently, code/oai186_lemmasA1_A2_audit_check.py). TERSE in [8]: pp. 35/37 uses need a log-power bound (Prop E or [15] (1.4)).
  Next unresolved: [15] §5.3 set-up from (5.19) to the Σ'_0 display (p. 49), and Stadlmann [19] Lemmas 23-24.

- Polymath8a [15] §5.3 set-up, (5.19) to the Σ'_0 display, p. 49 (S71): `notes/oai186-pm53-setup-check.md`, 45 checks, 14 controls;
  every step re-derived; [8]'s parameters meet all ten hypotheses used. MISPRINTS in [15]: p. 47 "support of β" → α; p. 45
  "case (i)" → (iv). TERSE: (5.22) needs implicit coprimality; the p. 49 ℓ-sum carries τ(rq0)^{O(1)} (repaired by averaging; [8]
  avoids it via Lemma A.2). Audited (0 errors, 0 gaps, 2 overstatements, 4 slips, 2 style; applied).
- Stadlmann [19] Lemmas 23-24 and the proof of Lemma 26 (S71): `notes/oai186-stadlmann-L23-24-check.md`, 26 checks, 8 controls;
  [8] uses them only through [19] Lemma 3. Lemma 24 is FALSE AS PRINTED for h-ranges B ≥ q (periodicity; q = B = 1 gives a factor
  3); it holds for B ≤ q − qM^{-1+ε}; in [8]'s use B/q ≍ x^ε/M (exact check A4c). (A.5) misprint (q2 → q0q2). Lemma 24 proved here
  in corrected form; Lemma 26 relative to Lemmas 23, 25; Lemma 23 stays Claimed. Audited (0 errors, 0 gaps, 2 overstatements,
  2 slips, 2 style; applied). Minor flag (notes/flags-for-jerry.md, S71).
- Baker-Irving [2] Lemma 3 as used in [8] §A.5 (S71): `notes/oai186-baker-irving-L3-check.md`, 29 checks, 11 controls
  (arXiv:1505.01815v1, SHA eafa5de7...a5ef9e); proof = [15] §5.3 to (5.28) + [15] Cor 4.16 (first bound, Claimed); [8]'s §A.5
  parameters meet its hypotheses ((2.17) margin infimum 3.19996e-5). New MISPRINT in [2] p. 6 (31ε → 33ε; harmless). TERSE in [8]:
  RQ² ≪ x (used once, ℓ = 0 diagonal; holds with room) and q0 = 1 or q0 ≥ D0 (from [15] Cor 5.3, resting on Shiu, Claimed).
  Audited (0 errors, 0 gaps, 2 overstatements, 3 slips, 4 style; applied).
  Next unresolved: [15] Cor 5.3 / (1.4) (Shiu in progressions; exceptional moduli shared by A.4.2 and A.5), or [2] Lemma 5 via [8]
  footnote 4.
- Polymath8a [15] Lemma 5.2 / Cor 5.3 and (1.4) as used in [8] A.4.2 and A.5 (S72): `notes/oai186-pm-cor53-check.md` +
  `code/oai186_pm_cor53_check.py` (/usr/bin/python3 -I, 9 s; 26 checks: 19 positive, 7 negative controls; 0 failures; re-run
  here identical). In [8]'s explicit text, Cor 5.3 is used only to drop the exceptional moduli (5.8) and move the primes <= D0
  from q to r ("q0 = 1 or q0 > D0"); that step is [P] and elementary (Lemma 5.2 = a tau-count plus Markov), and the per-modulus
  bound Cor 5.3 takes from Shiu's (1.4) follows from Prop E with k = 3 (primitive classes; moduli <= x^{1/2+2ω-ε}, ω < 1/72 in
  A.4.2, < 1/28 in A.5). No error, gap or misprint in [8] or [15]; 3 TERSE, 2 FORM. Audited (0 errors, 1 gap (A.5 small-prime move,
  closed by the auditor's row R13), 1 overstatement, 4 slips, 3 style; applied). CAVEAT (audit U1): Cor 5.3 / Shiu also enter
  through deep inputs [8] cites ([15] Thm 2.8(ii),(iv) for A.4.2's larger-γ range; [19] Lemmas 3-9; [2] Lemma 3), so Shiu is
  avoided only in [8]'s own text. Next unresolved: [2] Lemma 5 via [8] footnote 4 (skipped for time).
- Baker-Irving [2] Lemma 5 and [8] footnote 4 (S73): `notes/oai186-baker-irving-L5-check.md` +
  `code/oai186_baker_irving_L5_check.py` (/usr/bin/python3 -I, ~9 s; 24 checks, 8 negative controls, 0 failures; re-run here
  identical). [8] cites [2] Lemma 5 only in footnote 4 (p. 13), a remark on Stadlmann's route ([19] Lemma 18(I)); [8]'s Prop 2.22
  replaces each of Lemma 5's three cases by its own inputs, so Lemma 5 is NOT a proof step of [8]. Lemma 5 itself: proved here
  relative to [2] Lemma 3 (S71 card), [15] Thm 2.8(iii)-(iv) (Claimed) and [15]'s Type 0 argument; constants re-derived exactly;
  the three cases cover every N. Every checkable claim of footnote 4 is right. No error or misprint; 1 TERSE (SW use in case 2),
  FORM items, and (audit X1) a support technicality (f = α∗ψ not supported in [x, 2x]; standard, [8] Lemma A.8 handles it).
  Audited (0 errors, 1 gap (closed as minor finding F5), 2 overstatements, 1 slip, 5 style; applied).
  With this, the explicit App. A inputs of [8] are all carded; the 186 share PAUSES (remaining: deep inputs, e.g. [15]
  Cor 4.16 / Prop 4.12, Deligne/Katz, and the restoration margin, for an expert).

## 4. Not checked (stays Claimed / Open)
- The deep inputs: Deligne/Katz (Lemma A.4), Polymath8a §5.3 and Lemma 4.9, [15] §5.3 beyond Σ'_0 (set-up to p. 49 checked S71; Lemmas A.1-A.2 checked S70), [15] Cor 5.3 / Shiu inside the deep inputs (its use in [8]'s own text checked S72), Bombieri-Vinogradov,
  Polymath8a Thm 2.8, Prop. 3.7's (3.22) for smooth profiles (Mertens, Dickman), Prop. 3.4 = [12, Lem 5.1].
- (3.11) for the actual moduli: **Open** until those are accepted.
- The production run, (2.22)-(2.26) at full size, the Dickman pushforward, [14] Lemma 2.5's integrals.
- The restoration step: reading "needs only margin > 0" (12.8% slack) is one reader's, for an expert.

## 5. Regression
`code/cap6/regress_all.py` full run 30 Nov (S68): 18/19 identical; one job differs only in an Arb error radius.
