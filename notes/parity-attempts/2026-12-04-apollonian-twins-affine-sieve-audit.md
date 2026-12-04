# Audit: route card N (Apollonian twins, affine sieve), fresh context, 2026-12-04

Target: [route card](2026-12-04-apollonian-twins-affine-sieve.md), `code/parity/apollonian_twins_check.py` / `.out`. Time box about 50 min.
The twin prime conjecture is OPEN; this audit changes no classification beyond scope wording.
I re-fetched all nine opened sources into /tmp/claude-audit7/ (curl, `pdftotext -layout`). All sha256 prefixes match the
card. I checked each cited page, re-ran the script with `/usr/bin/python3 -I` (63 PASS / 0 FAIL, 52 s, before the
fixes), and recomputed the Fuchs–Sanden constant independently. Findings: **1 error, 4 gaps, 4 overstatements,
6 slips, 1 style** (16). Changed passages are marked [audit].

- error: [Bou] p. 2 "different" was quoted as if contrasted with the affine sieve. It is contrasted with Sarnak's and
  [B-F2]'s Iwaniec-based arguments.
- overstatement: "every prime lower bound … avoids expansion". Supported only as "avoids the affine sieve" ([K14] p.
  26). [Bou] p. 2 points to spectral methods for the BK major arcs.
- overstatement: KO bounds called "right order". They are of the conjectured order; KO's "sharp" is relative to the
  conjectured asymptotic.
- overstatement: "expansion gives only Type I information" needed its scope: how expansion is used in the sources read,
  not a theorem. Bilinear structure in the group variable exists (BK) but there serves the Type I exponent.
- overstatement: "parity-limited like n² + 1", "only the middle rung avoids parity" and "same wall from the other side"
  were unlabelled. Now Heuristic.
- gap: the Bombieri–Vinogradov attribution is inference ([FHRSS] does not name BV). Now labelled.
- gap (script/claim): the parity-blindness evidence measured Ω on the curvatures q, not on the sieve target
  m = q + a. Its control was tautological (Ω(prime) = 1). Fixed: new checks give 0.4849 (a = 83) and 0.5713 (Z,
  p + 2 = x² + y², 30.5% of them prime).
- gap (script): the control "3N_P + 3 fails" was implied by the passing 3N_P − 6 check. The Coins test circles
  28789/22717/19069 saw only 3 tangent circles. Fixed: demoted to an info line; test circles now need ≥ 20 tangents
  (new: 733, 373, 877).
- gap: the known lower bound π₂_P(T) ≫ T/(log T)^{3/2} (one fixed circle) was not stated beside the open
  T^δ/(log T)² target. Added.
- slip: [FFH] Lemma 2.4.2 is on p. 13, not p. 12.
- slip: [FFH] p. 12 does not mention the Bourgain–Fuchs gap. Only [FHRSS] p. 4 does.
- slip: [FFH] Prop. 2.3.1 / [FHRSS] Prop. 1.2 as printed have no ± identification. "Exactly" holds only modulo ±.
- slip: the runtime 25–42 s is now 40–60 s; the PASS/control counts were updated (62 PASS, 9 controls).
- slip: [S09] carries a revision footer of Jan. 12, 2010.
- slip (source misprints not noted by the card): [S07] p. 8 refers to a nonexistent "(23)" (meaning (22)). [S09] p. 21
  prints "(1 − 2p(p − 1)⁻²)".
- style: "χ_D(ℓ) = −1" was replaced by [FHRSS]'s (k(D)/ℓ) = −1, ℓ ∤ 2DAΠ.

Confirmed: [S07] pp. 7–9 (fixed circle, Iwaniec 1974, (21) misprint B₀ = (a+d−c)/2 against (15)); [KO] Thm 1.4 and
Remarks p. 5, (2.4)/Lemma 2.5 p. 12; [FS] Conj. 1.2/1.3 pp. 3–4, (2.2)–(2.4) p. 6, Lemma 2.8 p. 14; c = 1.6493376891
(not 1.646), cL²/3 = 0.4612609 = Sarnak's β; the identity (1 − 2β + g)/(1 − 1/p)² = L_p²(1 − 2/(p(p−1)²)); [K14]
pp. 17, 26–28; [SGS] p. 2; [FHRSS] pp. 1–4, 10–13; [FFH] pp. 10–12, 14, 17–18, 40. Not opened (as in the card):
BGS 2010 and Iwaniec 1972/1974. The classification **located (no-go met)** stands with the scope corrections above.
Nothing here bears on the twin prime conjecture, which remains open.

## Script changes (re-run: 62 PASS, 0 FAIL, 40.9 s)
- Part C: the `3N_P + 3` control became an info line; non-root test circles need >= 20 tangent circles <= 3·10⁴.
- Part E: the `prime subset parity` control became an info line; two new checks look at Ω-parity of the sieve targets
  q + a (a = 83: 0.4849) and p + 2 = x² + y² (0.5713). Each must show both parities in at least 30% of cases.
- The docstring runtime was updated. The original script and output are kept only in /tmp/claude-audit7/ (not in the repo).
