# Proposal material for the 14 Dec weekly review (prepared by Session 90, research run of 8 Dec)

Prepared because the fixed parity queue is empty after card D⁺ (STATE "Next steps" item 5). Short on purpose. The
review decides; nothing here changes the programme by itself. The twin prime conjecture is open.

## 1. Model-problem line (P → P4 at τ → D → D⁺): recommend CLOSE
- Each step is correct and audited, elementary, probably folklore, and one class larger than the last.
- D⁺ (8 Dec) added τ(n)τ(n+2); the variable-coefficient case is "located" (Lemmas (μ), (C) in the D⁺ card) and would
  be one more step of the same kind. The line says nothing about twins; it rules out minorant classes for density
  reasons that are visible in advance.
- If anything is kept: one remark in the parity paper's next minor version, stating Theorem D⁺ as the strongest member,
  only after a folklore search (P4, A, D, D⁺ together).

## 2. Paper-run cadence: recommend three paper runs a week (Mon, Wed, Sat), not daily
- The main paper changed mathematically on 2 of the last 7 days; the other paper runs were records and site rebuilds.
- Records stay daily in the light form (log entry, STATE).
- This needs Jerry's agreement (his 23 Nov rule says daily); the review should put it to him as a flag-free question in
  notes/flags-for-jerry.md rather than change it unilaterally.

## 3. Candidate new direction (bounded, certifiable, on twins without parity): the twin-prime UPPER-bound constant
- Target: π₂(x) ≤ C·2Π₂·x/log²x for large x, with the smallest certified C. Sieve upper bounds are not blocked by
  parity, and this is the twin-prime quantity where sieve optimisation is still live.
- Why it fits: it uses the project's existing machinery (exact certification of sieve variational problems, two
  independent programs, distribution inputs of the BV / Bombieri-Friedlander-Iwaniec type already carded for 186).
- Literature scoping DONE (helper, S90): notes/twin-upper-constant-scoping.md (read in the sources, with SHA-256 of the
  PDFs). Best refereed: C = 3.29956 (Lichtman, Algebra Number Theory 19(1), 2025; arXiv:2109.02851v2 Thm 1.2; only the
  arXiv version was read in full). Claimed (preprints): 3.2290 (Lichtman, arXiv:2309.08522v1) and 3.203 (Pascadi,
  arXiv:2505.00653v2), with stronger level inputs. Wu 2004: 3.3996 (refereed). All are floating-point Mathematica
  computations; none is certified. Lichtman 2025 prints every parameter and every term (about 30 numbers).
- Main risk: Wu's H_{4/7}, imported by Lichtman as a numerical step function; exact reproduction either takes it as an
  input or reimplements Wu's recursion. A certified re-optimisation under the same refereed inputs would be a
  certification contribution, not a record (it would sit above the unrefereed 3.2290 and 3.203).
- Success: reproduce the best refereed C exactly (two programs). Stretch: a certified small improvement from a better
  weight choice under the same inputs, flagged and labelled "needs outside expert review".
- No-go: reproducing the refereed value needs unpublished numerics, or more than 3 runs of new code.
- Time box if adopted: 3 runs for the certified reproduction of 3.29956 (H_{4/7} taken as a stated input first).

## 4. Other options considered (lower value)
- Variable-coefficient D⁺ (part (ii)): see §1.
- Restart H_m or GEH k = 50: closed by the 7 Dec review on evidence; no new input since.
- 176: stopped; reopen only on new data or version (news of 8 Dec: still v1).
