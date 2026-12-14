# Song-Yue "upper bound of 168" (Hexagon, 13 Dec 2026): scoping and data-consistency check (Session 107)

Label: **Claimed** (unrefereed preprint, AI-assisted per its disclosure; not verified by us). The twin prime
conjecture is open; nothing here bears on it beyond the claimed bounded-gaps constant.

**Source.** Zhao Song, Song Yue, "Bounded Gaps Between Primes: An Upper Bound of 168", hexagon:2612.01611v1
(https://hexagonmath.org/2612.01611v1; PDF https://hexagonmath.org/pdf/2612.01611v1; deposited 2026-12-13 08:15 UTC;
dated 11 Dec 2026; 300 pp.; CC BY 4.0 per the abstract page). PDF SHA-256
3ef871ff838c3c91647db86d3b13a6111ee34c136e9f6713acf2084729a2f729 (1,560,066 bytes). Not committed (kept in the
session scratchpad); read via pdftotext. Found by the S107 news helper (notes/news-2026-12-14.md).

## What was read (main session)
- Abstract, §1 (pp. 1-3), Definitions 3.3-3.9 and Lemma 3.10 (pp. 15-16, the "Trial A" classical region),
  Lemma 3.703 and Theorem 3.704 (pp. 297-298), the bibliography and the AI disclosure (p. 300). The other ~290 pp.
  were NOT read.

## Checked here (Computed; scripts in code/check168/)
1. **The tuple.** Theorem 3.704 lists 37 shifts {0, 2, ..., 168}. Two independent programs
   (admissible_a.py: residue coverage for p <= 37 plus the printed missed residues r_p; admissible_b.c: brute
   coverage for every prime p <= 200): k = 37, distinct, diameter 168, **admissible**; every printed r_p is indeed
   missed (admissible_a.out, admissible_b.out).
2. **Two printed arithmetic lines** (arith.out, exact rationals): Lemma 3.703's
   .99839587014872031 + 162211548469867/10^17 = 1.00001798563341898 (and ...864 -> ...895) hold exactly; the
   part (c) line (E + 4F)/5 - 1 = 0.0010215928 holds exactly.
These check transcription only, not the inputs E, F, the table entries or any lemma.

## What the claim rests on (from the pages read)
- The final criterion is a Maynard-type score P > 1 for k = 37 (Lemma 3.703, R = x^{0.296}); the printed relative
  margin in the first column is about **1.8e-5** (vs about 6e-8 for 176).
- It uses, by explicit citation, results of **[SY26b] = Song-Yue 176** (arXiv:2612.03693v1; 25 citations, incl.
  Lemmas 3.6-3.37, B.4-B.6 and the Type-III-style Lemmas 8.25-8.30), **[Ope26] = OpenAI short_gaps** (186; 7
  citations, incl. §3.3, Props. 2.11-2.16, 3.4-3.10) and Stadlmann arXiv:2608.31126 (4). So **168 is at most as
  secure as the unverified 176 and 186 inputs it imports**, plus ~290 pages of new estimates.
- AI disclosure (p. 300): Gemini 4.0 Neon and Grok 4.7 Expert; "assist with formal verification in Lean" (no Lean
  artefact located in what was read).

## Not checked
Everything analytic; all tables (Tables 42-59 etc.); whether k = 37 at diameter 168 is a minimal-diameter tuple
(irrelevant to validity); the companion code/data (none located).

## Decision (review §8)
Data-consistency only, as for 176. No reproduction. Flag (f) raised (notes/flags-for-jerry.md). The paper run updates
the records' "claimed" number to 168 (Hexagon preprint) with 176 (arXiv) beneath it; established stays 246; the
project's 236 (conditional) is unchanged.
