# Literature check for restart option (D1): H_2 under GEH at k = 50 (Session 76, 3 Dec 2026)

Purpose: the literature check that notes/proposals/2026-12-02-restart-options.md (D1) asks for before any scan. The scan is
for the 7 Dec weekly review to decide on; nothing was computed here. This bears on H_2 (three primes in a bounded window,
conditionally on GEH), not on twin primes.

## Sources read
- Polymath8b, arXiv:1407.4897v4 (SHA-256 4085a675…86a7; read as text, not committed).
  - Thm 1.4 (PDF p. 2–3): under GEH[ϑ] for all ϑ < 1, (xii) H_1 ≤ 6 and (xiii) H_2 ≤ 252. Under EH, (vii) H_2 ≤ 270.
    Unconditionally, (ii) H_2 ≤ 398 130.
  - Thm 3.12 (PDF p. 15): with ε < 1/(k−1) under GEH[ϑ], M_{k,ε} > 2m/ϑ gives DHL[k, m+1].
  - The remark after Thm 3.12: "due to the continuity of M_{k,ε} in ε, the strict inequalities in (i), (ii) of this
    theorem may be replaced by non-strict inequalities".
  - Thm 3.13 (xiii): M_{51,1/50} > 4.00156 (computed at degree d = 22, §7.2, PDF p. 60). H(51) = 252 (Fig. 2, PDF p. 73-74).
  - §8 (PDF p. 72), "possible avenues" item 1: they mention lowering k to 49 for H_1 and M_53 > 4 (EH; 270 → 264). They do **not**
    mention trying k = 50 for H_2 under GEH. Nothing in §7.2 or §8 records a failed k = 50 GEH computation.
- One web search (3 Dec) for later improvements of H_2 ≤ 252 under GEH found none. The scope is small, and the Polymath
  wiki was unreachable (DNS failure for asone.ai), so this is not a complete search.

## Findings
1. **Correction to the proposal (D1).** Because of the non-strict remark, ε = 1/(k−1) = 1/49 is admissible at k = 50,
   not only ε < 1/49. The scan should use ε = 1/49 itself; the proposal's 48/2401 is unnecessarily small.
   - Since ϑ < 1, one needs M_{50,1/49} > 4 strictly, and then ϑ close enough to 1.
   - M_{k,ε} is nondecreasing in ε (the support grows), so M_{50,1/49} ≥ M_{50,1/50} ≥ 3.97761. The latter is our D = 20
     value (paper/main.tex Table tab:eps; Computed).
2. **Novelty.** No source we read claims H_2 ≤ 246 under GEH or records an attempt at k = 50. If M_{50,1/49} > 4 were
   certified, "H_2 ≤ H(50) = 246 under GEH" would be new, as far as this check goes (possibly folklore or unpublished).
   It is a small, conditional improvement: 252 → 246.
3. **Knife edge.** Extrapolating the 1/50 column gives about 4.000 ± 0.002 (Heuristic; proposal (D1)). The move from
   ε = 1/50 to 1/49 enlarges the simplex by a factor 1.0004 in the coordinate sum. Its effect on M is not estimated here.
   PM8b needed d = 27 at ε = 1/25 to clear 4 by 0.004.

## Recommendation for the review
If (D1) is restarted, scan ε = 1/49 (not 48/2401) at D = 20 to 27, one job at a time (memory), with the existing
code/scan_eps.py. Any value > 4 must be re-certified exactly by a second program before anything is written.
