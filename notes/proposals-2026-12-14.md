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

## 5. New since the proposals were written (Session 98, 11 Dec)
- **Literature-check item for the parity-barrier paper (recommended).** L. Wang, "Why expansion methods for Chowla do
  not reach twin primes: a method-limitation theorem and an explicit parity compiler" (Zenodo
  doi:10.5281/zenodo.23733715, v1.1, CC-BY-4.0, 28 Oct 2026; metadata read, PDF not yet read) proves (per its
  description) limitation theorems for dilation-spectral and entropy-decrement certificates on twin-type parity and
  discusses the LWW argument. [S99 correction: v1.1 already cites it, Remark 6.17 only, §6.4; see notes/lit-wang-zenodo-2026.md.] Proposal: one research
  run reads it in full (it is openly licensed) and records overlaps; a dot release of the parity-barrier paper adds the
  citation if there is overlap (no new result needed).
- **LWW line, new claimed preprint:** Hughes arXiv:2612.15815v1 (flag (f) update in notes/flags-for-jerry.md). A check of
  it would be another LWW-scale job; recommend NOT starting one (our LWW check is closed and handed to an expert).
- **Twin upper-bound line:** S98 interval-certified G₀-G₄ at θ = 0 (pilot §14; Pascadi's printed G₁-G₄ excluded) and showed
  the notebook's G-formulas agree exactly with ours, so his G-discrepancies are numerical (cancelling terms of size
  ~10³-10⁴); the precise cause is not located. Remaining for a fully interval θ = 0 constant: G(µ), R5, R7, R8 and the 2D terms (about 3 core-hours); the review decides.

## S99 addendum (11 Dec, research run)
- Twin upper-bound line: Pascadi's θ = 0 constant is now fully interval-certified (pilot §15; audited): C ∈ [3.2026645,
  3.2026765]. Both computations (Lichtman 2023, Pascadi θ = 0) are complete. Options for the review: a short write-up
  (small-results note) or close the line.
- Parity-barrier v1.1.1 (dot release): the §7.3 sentence "PNT in most intervals [X, X+X^{1/6-ε}] ... is not known" is
  out of date (Guth-Maynard arXiv:2405.20552, Cor. 1.4: almost all intervals of length X^{2/15+ε}); plus one sentence
  citing Wang [Wan26, Thm 6.6, Cor. 6.11, Thm 6.15] (notes/lit-wang-zenodo-2026.md). The paper run may do this now.
- Possible bounded parity item (if the parity share restarts): check Wang's Remark 6.17 reach claims for LWW
  (c < 1/5 as written, c < 1/4 within the framework) against our LWW cards.

## Addendum (Session 102, 12 Dec): F8 settled as a probable gap in the sources (flag (c))
- See notes/twin-upper-f8-s102.md and its audit notes/twin-upper-f8-window-audit.md.
- Decisions for the review:
  1. Whether to pursue a standard argument for the window. BFI 1986 is needed; it is listed in sources-needed.
  2. Whether to run a 2021 gap-free joint search with the Wu term in the objective. Best so far is 3.30012, against
     3.3.
  3. Whether to move the θ = 0 interval certificate to the gap-free point (float 3.1936554).
  4. Whether a small-results note on "the well-factorability window in Lichtman's twin upper bound" is worth writing.
     It would be Proved here plus Computed, and needs outside expert review.
