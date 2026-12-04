# Pilot: data-consistency check of the printed trial data (Song–Yue arXiv:2612.03693v1) — item (i) of sy176-scoping

Session 78 pilot (4 Dec 2026), time-boxed. Status of H_1 ≤ 176: **Claimed** (preprint v1, flag (f)). Nothing here
verifies the bound; no new record is claimed.

## Source
- PDF: arxiv.org/pdf/2612.03693v1, downloaded fresh to /tmp/claude-sy176/pdf/ (not in repo); SHA-256
  6a1682b7f33b62d9cdb73a2560a27c9bc43271be1c4ed6c7f0d1e786e35e46b0 (matches the scoping note). 324 pp.;
  printed page numbers equal PDF page numbers.
- Text: `pdftotext -layout` (whole file); spot cross-check with `pdftotext -raw -f 225 -l 235`.

## What was read (Literature, opened)
- §6.2, Lemma 6.2 and eq. (58), p. 51: k = 38, N = 393216, n = N − 38, S = 1379373467/1312494500, h = S/N,
  ρ* = 2624989/10^7, g(t), the three component caps 141720h, 177528h, 246256h, 1452 = 3·22·22 coefficients,
  ℓ38, and the definitions Z_plain := Σ_{j<n} g((j+1/2)h)², N_plain := (hZ_plain)^38. **No numerical value of
  Z_plain or N_plain is printed in Lemma 6.2.**
- §6.4, Lemmas 6.5–6.8, pp. 54–56 (common cap reference, ε, atom counts 2403641 positive / 1528139 zero).
- §6.5, Lemma 6.9, pp. 56–57 (partition identity: I_λ/H^38 = Σ_{c,θ,r} W_{c,θ}(r)[z^r](A_{c,0}^{38−|θ|}Π A_{c,e})).
- Lemma 6.10, p. 58 (eq. (66)): I38/N_plain ∈ [4.7986595980624831, …888]·10^-11 and
  I38 ∈ [3.7800704617437516, …561]·10^-74; "five caps … and 230 distinct tuples θ"; "1150 cap and partition terms".
- Lemma 7.7, p. 81 (Z_β, Z_0 = Z_plain at β = 0). Lemma 7.2 (V) located (p. 75) but not used: its rows need the
  98 outer predicates and the full contraction.
- App. C.6–C.10, pp. 224–239: Lemma C.14 (shell table, 26 knots), C.15–C.17 (coefficient tables, pp. 225–234),
  C.18 (G_s: 80 bands, G_h: 74 bands, a_C, ξ_C; pp. 235–238). NB: the scoping note's "(C.10)" and "(C.18)" are
  subsection C.10 and Lemma C.18.

## What was recomputed (Computed; `code/news/sy176_coeff_parse.py`, /usr/bin/python3 -I, mpmath; ~21 s;
## output `code/news/sy176_coeff_parse.out`; all checks PASS, all negative controls behave)
1. **Parse/count (Lemmas 6.2, C.15–C.17).** 484 rows (s, j) ∈ {0..21}², each with three (m, e) pairs: 1452
   coefficients; blocks 462/462/528 as stated; no duplicates, no gaps, rows in order, no unparsable data-like line;
   all tokens integers, so every entry is an exact dyadic m·2^e; the worked example −1206650870225987·2^-45 matches.
   No zero entries; every mantissa is odd and |m| < 2^53, exponents in [−77, −22] (Heuristic: the coefficients are
   IEEE binary64 values printed exactly). Canonical SHA-256 of the list: 360e9a6f…3a68e63 (in `.out`/json).
   Independent `pdftotext -raw` extraction of pp. 225–235 agrees on all 484 rows.
2. **Signatures.** The 22 signatures are exactly all partitions of 0..8 into parts ≥ 2.
3. **Knots (Lemma C.14).** 26 knots with multiplicity (nondecreasing) ⇒ 22 cubic B-splines, as used; last knot = S;
   the knot 324809441462533/344528493755500 equals a_C/ρ* exactly (a_C of Lemma C.18). The three right
   multiplicity-4 knots reproduce the Outer-shell breakpoints exactly: rmax = floor(knot/h) − 38 = 352698, 376450,
   (S ⇒ 393178, capped at n − 1 = 393177), consistent with "support decided at (r+38)h".
4. **Lemma 6.10 combinatorics.** Distinct sorted block-sum tuples θ of set partitions of σ⊔τ over ordered signature
   pairs: **230** (printed 230). Five caps {min(c_a, c_out)} = 141720, 177528, 186253, 196608, 246256 (printed);
   5·230 = 1150 (printed "1150 cap and partition terms").
5. **Lemma 6.6 atom count.** Ten cap indices of Lemma C.14 (+ component caps); reading "atom (j,b) is empty iff
   j < c_{b−1}" gives Σ of the 9 smallest caps = **1528139** zero atoms (printed 1528139); 2403641 + 1528139 =
   10·393178. (The identification of the zero pattern is our reading — Heuristic, but the match is exact.)
6. **N_plain from Lemma 6.10 (the one printed norm computable here).** Dividing the printed I38 interval by the
   printed I38/N_plain interval gives N_plain ∈ [7.87734654750254908·10^-64, 7.87734654750256781·10^-64].
   Recomputed (40 digits): Z_plain = 8173.822926067712715163…, hZ_plain = 0.021846326487634557241…,
   N_plain = 7.8773465475025585832·10^-64: **agrees** (inside, 1.2·10^-15 from each end of a ±1.2·10^-15 window).
   Controls: n = N instead of N − 38, left endpoints instead of midpoints, or h·(1+10^-15) all fall outside.
   Caveat: this uses g, h, n only — **not the 1452 coefficient values.**
7. **Perturbations (Lemma C.18).** G_s: 80 bands covering [100318, 352664); G_h: 74 bands covering [93142, 371592);
   both contiguous (u_i = l_{i+1}) and inside 0 ≤ r < n. Seven shell breakpoints (334255, 336276, 343165, 343171,
   352699, 355049, 359898) are G_h band endpoints (info only). a, b, c printed as integers (G before /2048).
8. Extracted data saved to `code/news/sy176_coeffs.json` (citation, conventions, knots, signatures, shells,
   coefficients as [m, e], both band tables), written only because every check passed.

## What could not be decided (Open)
- **No printed quantity that depends on the coefficient values was recomputed.** The only such numbers found are
  I38/N_plain (66) and downstream forms (q*, Lemma 7.2's V, §6.6 erasures). Even the simplest, (66), needs the
  Lemma 6.9 contraction: Dickman cell masses r_b(j) for 10 caps on n = 393178 cells (Lemma 6.3 recurrence),
  the generating series A_{c,e}(z) for e ≤ 16, signed weights W_{c,θ}(r) from the coefficients and B-splines,
  and 1150 truncated power products of length-393178 series. The paper also needs the "1_HO" mask and the root
  radial index ranges, which we have not read closely. It is not a 38-dimensional integrator (Lemma 6.9 makes it
  1-dimensional), but it is a new contraction code with real reading risk.
- Value-level transcription errors (a wrong digit inside a mantissa) are **not** detectable by any check above;
  the parse checks only shape, and the checksum is our own. The -raw cross-extraction rules out layout-mode
  splitting errors, not errors in the PDF's own text layer.

## Transcription caveats
- pdftotext warns "Mismatch between font type and embedded font file" (whole PDF); digits in the tables parse cleanly.
- Knots are stacked fractions; parsed from numerator/denominator line pairs (a page number "224" is skipped).
- Signature indices follow the Lemma C.15 table (∅, (2), (3), (4), (2,2), (5), (2,3), (6), …, (2,2,2,2)).
- Column a = 0, 1, 2 ↔ component caps 141720, 177528, 246256; values are before the factor 38^{Σσ−|σ|}.

## Runtime
Download + extraction < 1 min; script ~21 s (Z_plain loop in mpmath dominates); pilot total well under 2 h.

## Recommendation for the 7 Dec review (Heuristic estimates)
- The printed data are internally consistent at every point we could test: counts, structure, knots vs shells,
  a_C/ρ*, θ and atom counts, and N_plain to 15 digits. That is evidence the appendix is a faithful dump of a real
  computation, not evidence that the bound holds.
- A **float-precision reproduction of (66)** (I38/N_plain ≈ 4.79866·10^-11) is the natural next step and would be
  the first check that uses the coefficient values: Dickman masses (reuse `sy176_lemma63_check.py` logic), the 230
  θ-tuples (done here), FFT/NTT convolutions (≈ 3390 products of length 2^19–2^20; minutes in numpy). Estimate: 1–2
  runs of coding/reading, mostly to pin down 1_HO, root ranges and W_{c,θ}. Risk: cancellation in the signed sum
  may need extended precision (mpmath or integer NTT on the 2^-96 grid as the paper does); a 6–10 digit match
  would already confirm the coefficients and eq. (58) as read. It cannot reach the 6·10^-8 margin question.
- Do not go further (Lemma 7.2's V, §7 losses, §8) without an expert; the claim stays **Claimed**.

## Main-session re-check (Session 79)
- Script re-run here on the same pdftotext output: output identical apart from timing (25.1 s vs 20.7 s).
- Four randomly chosen coefficients (s, j, a) = (10,4,1), (20,1,0), (17,3,1), (18,1,2) located by hand in the independent
  `pdftotext -raw` extraction: each mantissa occurs exactly once, in the row (s, j) and column a stated. No discrepancy.
