# F8 note: outline, claims table and pre-check (Session 107, 14 Dec 2026)

Working title: *A well-factorability gap in the twin-prime upper-bound sieve of Lichtman, and a repair* (amsart, at most
10 pp., author Jerry Kim). This is a draft skeleton. It is not on the site, and it stays that way until Jerry decides
whether to contact Lichtman and Pascadi first (review of 14 Dec, §7).

**Honesty.** Everything here is about *upper* bounds for π₂(x). None of it bears on whether infinitely many twin
primes exist; the twin prime conjecture is open. The gap is *probable* (one auditor, about 85%), and it may be covered
by an argument the authors did not write down. All of it needs outside expert review.

Labels: **P** Proved here · **CI** Computed (interval, arb) · **CF** Computed (float) · **L** Literature (opened, theorem
number quoted) · **Cl** Claimed (unrefereed, not verified by us). All paths are relative to the repo root. Every
listed file was checked with `ls` this session.

## 1. Claims table

| # | statement / number | label | backing file(s) | certificate / audit |
|---|---|---|---|---|
| 1 | **Window lemma.** If p₁ = x^t ≥ p₂ = x^u, t + 4u > 1 and N = x^λ with (1 − t − 2u)/2 < λ < u, then no d divisible by p₁p₂ factors as d₁d₂d₃ with d₁ ≤ N, N²d₂d₃² ≤ x, N d₁d₂⁵d₃² ≤ x². This holds at every level and for every θ. | P | notes/twin-upper-f8-s102.md §2; code/explore/f8_corner_lp.py (exact elimination) | notes/twin-upper-f8-window-audit.md item 2 (holds) |
| 2 | N in the window cannot be avoided: the Heath-Brown configuration (x^λ, x^{(1−λ)/2}, x^{(1−λ)/2}) forces Type II at N = x^λ. | P | s102 §2; window-audit item 2 | same |
| 3 | 2021: G₅'s 2-d term over t ∈ (1/5, 0.20867] uses Prop. 5.4 at level θ(t) = (2−t)/3 where 2t + 3u > 1, i.e. outside D^well (5.18). The proof gives only "Similarly, we obtain" for (6.16). | L | arXiv:2109.02851v2 L1414, L1645, L1764, L1945, L2031; **same text in the published ANT 19(1) PDF**: G₅ p. 31, (6-16) p. 33, (6-21) τ₂ = 0.20867 (checked this run) | window-audit item 1 |
| 4 | The same lapse appears in 2023 ((7.12): µ = 0.210, τ₂ = 0.211) and in Pascadi θ = 0 (copies Lichtman's computation; Thm 5.4 assumes D^well). | L | window-audit item 1; s102 §3 | — |
| 5 | BFI Thm 10 (as quoted) and Maynard II Thm 1.1 / Prop. 8.2 do not cover the window moduli; they would need Q ≥ t + 2u > 3/5. | P (on L statements) | notes/twin-upper-f8-literature-s104.md (b), (c) | BFI itself **not opened** (blocked; notes/sources-needed.md) |
| 6 | Lichtman 2022 Thm 1.4 (arXiv:2211.09641v1, p. 2, (1.2): QR < x^{1/2+ε}, QS² < x^{1/2−2ε}, S² < R < x^{1/32−ε}) covers only part of the sieve support. | P + L | literature-s104 (e); Thm 1.4 re-read this run | — |
| 7 | **Repair.** On the non-D^well strip, use level 11/21 − ε via Maynard I Thm 1.1 (absolute values, q₁ ≤ x^{1/21}, q₂ = p₁p₂d₂ ≤ x^{10/21}; injective map; classical Rosser weights). | P (modulo L) | notes/twin-upper-f8-repair-s104.md §2 | notes/twin-upper-f8-repair-audit-s104.md findings 1–4 (holds, 2 minor repairs) |
| 8 | Maynard I is now published: Mem. Amer. Math. Soc. 306 (2025), no. 1542, doi:10.1090/memo/1542. | L (metadata only) | OpenAlex record (this run); also cited this way in arXiv:2611.29075v2 [19] | AMS page blocked (403). Whether Thm 1.1 is unchanged in the Memoir is **unchecked** |
| 9 | Repair cost formula R(τ₂) = (2/5)∬[1/(L−t−u) − 1/(θ(t)−t−u)] du dt/(tu), independent of ρ′. | P | repair-s104 §2 | repair-audit finding 4 |
| 10 | R(0.20867) = 2.0117e-3 at L = 11/21, so the printed (6.21) parameters with the repair give ≈ 3.3016 > 3.3. Window-only at L = 1/2: 2.5359e-3. | CF | code/explore/f8_repair2021_s104.py (modes full/K) | two codes (the audit's scipy copy was in a scratchpad, not the repo); **no stored run output** |
| 11 | **Certified repaired 2021 constant**: C ∈ [3.29957545, 3.29957831] < 3.3 at (ρ, ρ′, τ₁, τ₂, τ₃, ε) = (0.27095, 0.12513, 0.16488, 0.2032, 0.24139, 0.002); C₀ ∈ [3.29930896, 3.29931182]; R(0.2032) ∈ 2.664907629e-4 ± 2.4e-14. | CI (conditional on L inputs) | code/twinupper/make_s105.py, certify_{R,Gbig,2D,I}_s105.py, lichtman_delta_arb_s105.py, certify_repair_s105.py, assemble_2021_s105.py; runs/s105/cert/assemble_2021_s105.out, runs/s105/cert/repair.out | notes/twin-upper-2021-cert-audit-s105.md (holds); float P1 = P2 = 3.29957687 (runs/s104/p1_final/result.json) |
| 12 | ε-level corner {t + 2u > (3−ε)/5, t ≤ 1/5} is also outside D^well. Repair at level 1/2 costs ≈ 0; the assembler adds 1e-12. | P + CF | repair-audit finding 6; assemble_2021_s105.py | Needs a BV theorem for products of primes (standard; **no open source pinned**) |
| 13 | Recomputation (2021 printed): our G's with the true I₁₆..I₂₁ give 3.299434 (two slips that cancel: G₁ is low by 7e-4 in the paper; I₁₈ printed too small). The headline 3.29956 holds. | CF; δ₁₆..₁₉ CI | code/twinupper/lichtman_assemble.out; lichtman_delta_arb.out (Σδ ∈ [5.786, 5.873]e-4) | notes/twin-upper-lichtman-pilot.md §5, §8; notes/twin-upper-delta-arb-audit.md. **The G-part is float only** |
| 14 | Recomputation (Lichtman 2023, θ = 7/32): C ∈ [3.22904840, 3.22906112], so the stated 3.2290 is not reached by the printed computation. | CI | code/twinupper/assemble_full_2023.py/.out | notes/twin-upper-interval-audit-s96.md (and the s95, interval-audit, 2023-G audits). **Prior art for the I-block slip: Henriksson (Cl), see §3** |
| 15 | Recomputation (Pascadi θ = 0): C ∈ [3.20266453, 3.20267646]. 3.203 holds; the printed 3.20254 is excluded. Pascadi's G₁ is off by ≥ 5.69e-4 (cause not located). | CI | code/twinupper/assemble_full_pascadi.py/.out; assemble_G1_G0_pascadi_s98.out | notes/twin-upper-pascadi-interval-audit-s98.md, -s99.md |
| 16 | Repair at Pascadi's printed parameters: +3.00e-3 at L = 11/21 (+4.93e-3 at 1/2). So 3.203 survives only through a re-tune. | CF (one code) | code/explore/f8_corner_cost_level.py; runs/s104/f8_corner_cost_L0.523810.json (dC = 0.0030028); runs/s102/f8_corner_cost.json | **Not independently recomputed** (the window-audit item 4 says so) |
| 17 | θ = 0 gap-free re-tune (τ₂ = 1/5): C ∈ [3.19364791, 3.19366288]. One caveated remark only. | CI (conditional) | runs/s103/cert/assemble_retune_s103.out; code/twinupper/*_s103.py | notes/twin-upper-gapfree-cert-audit-s103.md (holds). **Not new: Henriksson's τ₂ = µ = 0.2 baseline is 3.196717, with claims down to 3.18895** |
| 18 | θ = 0 repair + re-tune: 3.1935688 (gain 8.7e-5). | CF (one program) | code/explore/f8_repair_theta0_s106.py; runs/s106/theta0_repair_pts.jsonl | none. Leave out of the note, or give one clause |
| 19 | 2021 gap-free (τ₂ = 1/5): best ≈ 3.30012 > 3.3 (3.300922 without Wu, minus Wu savings 8.009e-4). | CF | runs/s102/search2021_t2_02.jsonl; runs/s102/wu_savings_2021.txt | none; local search |
| 20 | At claimed higher levels the repair cost is R(0.20867) / R(0.2032) = 1.9029e-3 / 2.524e-4 (10/19), 1.6215e-3 / 2.159e-4 (8/15), 1.3253e-3 / 1.773e-4 (13/24). So 3.3 is still not recovered at (6.21). | CF this run | **scratchpad only (levels.py), not in repo** | none. Rests on Cl theorems plus an unchecked reduction |
| 21 | "85% the gap is genuine." | opinion | window-audit item 5 | Do not put in the note as a number |

**Untraceable or weak items.**
- #10 has no stored output file; the script must be re-run.
- #13's G-part is float only; no full interval certificate exists at the 2021 printed point.
- #16 is single-code.
- #18 and #19 are float only.
- #20 lives in the scratchpad; copy it to code/explore/ if the note uses it.
- #12 has no open-source pin for the BV-for-products input.
- #8 rests on metadata only.

## 2. Proposed sections (≤ 10 pp.)

1. **Introduction** (1 p.). The history of C in π₂ ≤ (C + o(1))Π₂: BFI, Wu, Lichtman 3.29956, the 3.2290 and 3.203 preprints.
   - What we do: a gap, a repair and certified numbers.
   - The parity-free scope: upper bounds only.
2. **Setup** (1.5 pp.). Lichtman's Lemma 6.2 inequality, the G₅ term, Prop. 5.4 and D^well (5.18), and the conditions (3.7).
3. **The window lemma** (1.5 pp.). Statement and proof (#1); unavoidability (#2); non-coverage by BFI Thm 10, Maynard II and Lichtman 2022 (#5, #6).
4. **Where it bites** (1 p.). 2021 (#3); 2023 and Pascadi (#4); the ε-level corner (#12). Credit Ibarra (§3 below) for already noticing the non-D^well range in the 2023/Pascadi setting.
5. **Repair via Maynard I** (1.5 pp.). The lemma (#7, #8) and the cost formula (#9, #10).
   - Remark: Ibarra's switching alternative.
   - Remark: Li's claimed 10/19, 8/15 and 13/24 (#20). None reaches θ(t) ≈ 0.597.
6. **The certified repaired 2021 constant** (1.5 pp.). The method (arb, adaptive boxes, closed forms) and the table of enclosures (#11).
7. **Recomputations of the printed constants** (1 p.). #13–#16, with credit to Henriksson for the 2023 I₁₆..I₂₁ block.
8. **Remarks and limits** (0.5 p.). The θ = 0 re-tune in one caveated sentence (#17), noting stronger claims by others; what is not checked; a code and data statement.

## 3. Findings of the pre-check (Session 107 helper, 14 Dec 2026)

### Task 1: erratum or acknowledgement

**Opened, with results.**
- **arXiv abs pages** (curl, HTTP 200):
  - 2109.02851: v1 7 Sep 2021, v2 14 Feb 2024; comment "36 pages, incorporated referee comments".
  - 2309.08522: v1 only, 30 Aug 2023; comment "Appendix with Sary Drappeau, 55 pages" plus the admin overlap note.
  - 2505.00653: v1 1 May 2025, v2 29 Jun 2025; comment "... v2: Corrected a few typos".
  - 2211.09641: v1 only.
  - v3 of 2109.02851, v2 of 2309.08522 and v3 of 2505.00653 all return HTTP 404 (no newer versions).
  - None of the pages has a journal-ref field.
- **ANT article page** msp.org/ant/2025/19-1/p01.xhtml (200):
  - Received 8 May 2022, revised 9 Jan 2024, accepted 13 Feb 2024, published 4 Dec 2024; CC BY.
  - No erratum is linked.
  - The **published PDF** (ant-v19-n1-p01-s.pdf, 200) is identical to arXiv v2 at every F8-relevant point: G₅ (p. 31), "Similarly, we obtain … (6-16)" (p. 33), τ₂ = 0.20867 (6-21), Prop. 5.4 on D^well_r (5-18).
  - Acknowledgments: Maynard, Pomerance, Pratt and the referee; no mention of the issue.
- **Lichtman's homepage** web.stanford.edu/~jdl18/Research.html (200): it lists the twin paper as "Algebra & Number Theory, 19 (2025), 42 pp." and 2309.08522 / 2211.09641 as "submitted". No erratum.
- **Pascadi's homepage** sites.google.com/view/alex-pascadi: it lists 2505.00653 as "Preprint (2025)". No corrections or errata on the page.
- **Citing papers.**
  - Semantic Scholar API: 2109.02851 has 9 citers, 2309.08522 has 22, 2505.00653 has 12. The first query for 2505.00653 returned HTTP 429; it succeeded on retry.
  - OpenAlex `cites:W4405090004`: 11 citers.
  - Google Scholar: **HTTP 403**.
  - Read: the abstracts of the arXiv citers 2611.29075, 2608.13299, 2612.09096 and 2510.10853, and the full texts of the two twin-relevant Zenodo citers below.

**Conclusion: no erratum or acknowledgement by the authors.** Two unrefereed Zenodo preprints, both dated *before* our S102 finding
(12 Dec 2026), do touch it:
- **Ibarra, "Four sieve bounds for Goldbach representations and twin primes", zenodo:24545780 (26 Nov 2026)** (Cl), §9.2
  "A pair range requiring switching":
  - Quote: "In G₅ … The range t + 2u ≥ D(t) can occur in the positive pair sum, although the estimates for extending
    the prefix require t + 2u < D(t)." This defines the exceptional range E, with t* = 1/5 for twins.
  - It repairs E by switching, with cost L_T < 0.016609302 in G-units (≈ 1.87e-3 in C), at Pascadi's parameters, and
    claims 3.18703.
  - It also notes that the x^{.002} terms may use absolute BV (our audit finding 6).
  - It does **not** state the window lemma (that no factorisation exists for *any* modulus), and it does **not**
    discuss the refereed 2021 paper's G₅ (τ₂ = 0.20867).
- **Henriksson, "An improved upper bound for twin primes via iterated Buchstab expansions", zenodo:24217434
  (14 Nov 2026, labelled "a v1 AI-generated draft")** (Cl):
  - It picks τ₂ = µ = 0.2 and checks t + 2u ≤ (1+t)/2 = ϑ(t) explicitly (proof/base-sieve.tex). This is our gap-free
    route; the baseline is 3.196717 and the claim is 3.18895.
  - It independently reports the I₁₆..I₂₁ notebook error ("piecewise Buchstab function whose default value is 1"):
    an enclosure of (.0010403, .0011283) against ≈ .00090, and +.000089 to .000155 in C. These numbers agree with our
    #14 (our certified Σδ ∈ [1.0747, 1.0913]e-3 lies inside his interval).
  - It does not mention the window.

**Consequence for the note.**
- The review's no-go ("an erratum already covers the window") is **not** triggered.
- The following remain new as far as we can see: the window lemma; the refereed-2021 gap; the Maynard I repair; and
  the certified 3.29957 < 3.3.
- The 2023/Pascadi part must credit Ibarra (switching repair) and Henriksson (gap-free τ₂ = 1/5; the I-block slip).
- The θ = 0 re-tune remark should say that stronger claims exist.

### Task 2: coverage above 11/21

- **Lichtman 2022 = arXiv:2211.09641** ("Primes in arithmetic progressions to large moduli, and shifted primes without
  large prime factors"; to appear in Math. Ann. per arXiv:2611.29075 [17]). Thm 1.4 (p. 2) reaches 17/32 only for
  quadrilinear forms with R < x^{1/32}. It is **partial**, as in literature-s104 (e); re-read this run.
- **Runbo Li, arXiv:2611.29075v2 (21 Nov / 5 Dec 2026), Thm 1.1** (Cl, unrefereed, opened):
  - (I) Absolute values: Q₁²Q₂ ≤ x^{1−ε}, Q₁⁷Q₂¹² ≤ x^{4−ε}, Q₁¹⁷Q₂¹⁸ ≤ x^{9−ε}. This reaches **10/19**
    ((Q₁, Q₂) = (x^{9/19}, x^{1/19})), and the reduction #7 carries over verbatim (p₁p₂d₂ ≤ x^{9/19}).
  - (II) Bilinear, 8/15.
  - (IV) Bilinear, Q₂ ≤ x^{1/4}, Q₁⁶Q₂ ≤ x², 13/24. Put p₁ in q₂ and p₂ in q₁, with Iwaniec's well-factorable weights
    split accordingly.
  - The applications of (II) and (IV) are **Proposed, not checked**.
  - The multilinear Theorems 10–14 (up to 73/127, and 5/8 as k → ∞) have slot-size conditions that we did not check
    against p₁ ≈ p₂ ≈ x^{0.2}.
- **Conclusion.**
  - There is coverage above 11/21 **only via Claimed preprint results**: 10/19, and 8/15 or 13/24 via unchecked
    reductions.
  - Nothing reaches θ(t) ≈ 0.597.
  - With the best of them (13/24) the cost at (6.21) is 1.33e-3 > 4.4e-4, so the printed parameters still fail. At the
    S105 point the repair falls by at most 9e-5 (#20).
  - No refereed or opened result changes the note's repair. Mention Li in one remark.
- Other citers checked by abstract:
  - 2608.13299 (Yang; 5/8 for a special convolution class, shifted primes);
  - 2612.09096 (Piatetski-Shapiro, level < 1/2);
  - zenodo:23615525 (Zhang; Iwaniec weights at level up to (5 − 7/32 − 3u)/8 for a Goldbach-type sum, no fixed p₁p₂ factor).

  None covers the window moduli.

### Access errors (exact)

- Google Scholar `scholar.google.com/scholar?...`: HTTP 403 "Error 403 (Forbidden)!!1".
- AMS `bookstore.ams.org/memo-306-1542` and `www.ams.org/books/memo/1542/`: HTTP 403 "Verifying your connection".
- `api.crossref.org/works?query.bibliographic=...`: HTTP 429.
- Semantic Scholar: HTTP 429 once ("Too Many Requests"), then 200.
- Zenodo file `.../files/twin_prime_upper_bound_note.pdf/content`: HTTP 504 "Gateway Time-out"; the `?download=1`
  URL then worked.
- BFI on Project Euclid (the OpenAlex oa_url, …/10.1007/BF02399204.pdf): HTTP 200 but a 1167-byte HTML bot page,
  not the PDF.

Recorded in notes/sources-needed.md.
