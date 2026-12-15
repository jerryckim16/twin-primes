# Handoff (rewrite this file at the end of every session; keep it near 20 KB)

Home: GitHub repo jerryckim16/twin-primes (branch main). Website (GitHub Pages, from docs/): https://jerryckim16.github.io/twin-primes/
Each session works on the claude/... branch its system instructions name (create it from the latest origin/main), opens a
pull request and merges it (squash). Older handoff blocks (Sessions 7-88, Phase A notes, old resume commands):
log/state-archive.md (moved there by Session 89, as decided by the 7 Dec review).


## POSITION (after Session 109, 7:34 PM CT paper run of Mon 14 Dec, started on time 01:34 UTC 15 Dec; no wait): PHASE B
- S109 (paper run): main paper v0.61 (claimed 168; twin-upper item rewritten; model-problem line closed); F8 draft note
  papers/twin-upper-f8/main.tex v0.1 (6 pp.; PDF not committed; NOT in the papers/README.md table, so not on the site);
  outline #10 output stored (runs/s109/), #10 and #16 confirmed by an independent second program
  (code/explore/indep_f8_costs_s109.py; #16 shares the sum-of-I input). Records: status.json, README, flags
  (questions for Jerry; (c) consolidated), connections.md, log merge S90-92, STATE.md cut (archive: log/state-archive.md).
- Open questions from the F8 helper (minor, for any later F8 edit): the Ibarra credit wording (he notes t + 4u >= 1 rules
  out factorisations); literature-s104 used the K-only cost 1.525e-3 vs the whole strip 2.0117e-3 (note uses the strip).

## POSITION (after Session 108, 11:34 AM CT research run of Mon 14 Dec, started on time 17:34 UTC; no wait): PHASE B
- S108: PARITY P2 DONE, located / no-go: notes/parity-attempts/2026-12-14-p2-twin-upper-method-limit.md. Prior work:
  Ford-Maynard arXiv:2407.14368 (C^+(gamma,theta,nu), LP duality) is the method-limit theory for Type I/II inputs;
  Lichtman's/Pascadi's gains come from inputs outside it (well-factorable Type I above 1/2; Chen switching, a
  pair-sequence input); in FM terms the inputs reduce to (1/2,0,0); only the parity floor C >= 2 is provable.
  Open for an expert: Q1 C^+(1/2,0,0) in [2,4]; Q2 the extended class. STOP RULE TRIGGERED: parity share PAUSED until
  an external input (new paper or claim) appears; do not refill the queue by surveying mechanisms.
  Opera de Cribro blocked (403; sources-needed). No exploration used (0 of 2 this week).

## POSITION (after Session 107, 3:34 AM CT research run of Mon 14 Dec, started on time 09:34 UTC; no wait): PHASE B
- S107: WEEKLY REVIEW notes/reviews/2026-12-14.md (sections 1-7 by a fresh-context helper; §8 coordinator decisions,
  including the 168 claim and the F8 pre-check outcome). NEWS notes/news-2026-12-14.md: Song-Yue claim H_1 <= 168
  (hexagon:2612.01611v1, 13 Dec; 300 pp.; flag (f)); scoping notes/sy168-scoping.md (tuple admissible, k = 37, diameter
  168, two programs code/check168/; printed arithmetic of Lemma 3.703 exact; imports SY26b (176) and OpenAI 186 lemmas;
  relative margin ~1.8e-5); Allahyar-Yianni conditional 180 (news only). F8 PRE-CHECK papers/twin-upper-f8/outline.md:
  no author erratum; PRIOR WORK Ibarra zenodo:24545780 §9.2 (window in G5 for 2023/Pascadi, repaired by switching,
  claims 3.18703) and Henriksson zenodo:24217434 (gap-free tau2 = mu = 0.2, claims 3.18895); flags (c), (a)/(b)
  downgraded; our new part is the refereed-2021 window + Maynard I repair + certified 3.29958. PARITY P1 DONE:
  notes/parity-attempts/2026-12-14-wang-reach-check.md (conditional; agreement).
- RECORDS FOR THE PAPER RUN: claimed number -> 168 (Hexagon; 176 arXiv beneath), README table and small results;
  status.json S107; flag (c) consolidation (review §6); cadence question to Jerry in flags-for-jerry.md.


## STANDING FACTS (condensed by Session 109; full older text in log/state-archive.md, resume commands in code/twinupper/README.md)
- Bounds: established 246 (Polymath8b). Claimed 168 (Song-Yue, Hexagon hexagon:2612.01611v1, 13 Dec; builds on their
  176, arXiv:2612.03693v1; data-consistency checks only; flag (f)). Project 236 CONDITIONAL (Song-Yue Thm 4.18 /
  Kintali inputs not verified by us; caveat everywhere), 240 conditional, 246 unconditional (given BV).
- Papers: main paper v0.61 (15 Dec; claimed 168; twin-upper Related-results item rewritten; model-problem line closed).
  verification-note v1.0.1 FROZEN; parity-barrier v1.1.1 FROZEN; lean-reduction v1.3 FROZEN. F8 note
  papers/twin-upper-f8/ v0.1 DRAFT, OFF the site until Jerry decides about contacting Lichtman and Pascadi.
  Paused/closed: toolkit note, H_m, rung 182, k = 3 GEH, k = 50, 176 and 186 checks (expert-only items).
- Twin upper-bound line (S91-S106; notes/twin-upper-lichtman-pilot.md §5-§15, notes/twin-upper-f8-*.md): certified
  recomputations 2023 C in [3.2290484, 3.2290611], Pascadi theta = 0 C in [3.2026645, 3.2026765]; F8 window gap in the
  refereed 2021 proof (probable; window lemma proved here) with Maynard-I repair, repaired 2021 C in
  [3.29957545, 3.29957831] < 3.3 (interval, audited). Prior work: Ibarra zenodo:24545780, Henriksson zenodo:24217434.
  Numerical optimisation CLOSED (review of 14 Dec).
- Parity: LWW check CLOSED (notes/lww-check-report.md; needs outside expert review). Route cards A-T, P1, P2 (index
  notes/parity-attempts/README.md). Mechanisms already used (do not repeat): function fields, norm forms,
  Type I/averaging, Ratios, spectral shifted convolutions, Linnik, dilation invariance / entropy decrement,
  Lambda_R approximants, Kloosterman signs, exponent extrapolation, random multiplicative functions, carry propagation,
  Chen quadratic weights, affine sieve, class groups, sigma/phi divisor characterisations, Hawkins sieve, rough twins,
  logic transfer, signs of lambda(p+2), method limit of the upper-bound sieve (Ford-Maynard). Parity share PAUSED
  (S108 stop rule) until an outside input (new paper or claim) appears.
- Model-problem line (cards P, Theorem A, D, D+): CLOSED by the 14 Dec review.
- 186: notes/drafts/186-check.md; share PAUSED. [8] = OpenAI short_gaps.pdf (SHA-256 456f05e0...0b930; not in the repo).
- Flags open: see notes/flags-for-jerry.md (top: consolidated (c) entry of S109; (f) 168; (f) 176; (f) LWW).
- log/entries.json: merge the oldest into daily summaries past about 40 entries (S109 merged Sessions 90-92).
- Tools: Wolfram connector and mathbox skills NOT available in S86-S109 (fresh-context helpers used instead).
- Weekly review: notes/reviews/2026-12-14.md (S107). NEXT REVIEW: the 3:34 AM CT run of Monday 21 Dec (09:34 UTC).

## Next steps (in order; set by the 14 Dec review §6 and §8, updated by Session 109)
1. Research runs this week: the parity share stays PAUSED (stop rule) unless the 3:34 AM news search finds an outside
   input; do not refill the queue by surveying mechanisms.
2. F8 note: v0.1 draft stays off the site; refine only on Jerry's answer (contact the authors first?). Open items in
   papers/twin-upper-f8/outline.md "Untraceable or weak items" (#13 G-part float only; #12 BV-for-products pin; #8
   Memoir text unchecked).
3. Exploration: at most 2 this week (14-20 Dec); none used yet. Prefer a genuinely new mechanism (check
   notes/explorations.md and the list above).
4. News search in each 3:34 AM CT run (Song-Yue 168/176, LWW, Lichtman, Pascadi, Ibarra, Henriksson, new H_1 / H_m).
5. regress_all.py: one full run in the week of 21-28 Dec (python3.13).
6. Weekly review Mon 21 Dec: judge whether the remaining shares (with parity paused and twin-upper closed) still carry
   enough real research; answer or re-ask the paper-run cadence question if Jerry has not replied.

## Workspace constraints
- python3 is 3.11 (/usr/local/bin); /usr/bin/python3 for -I runs; python3.13 for cypari2 scripts. scipy may be absent
  for /usr/bin/python3 (scripts carry their own simplex).
- apt-get update first for texlive (about 5 min in the background). pandoc 3.1.3 cannot parse \Bigl / \Bigr: use \left / \right.
- Direct arxiv.org PDF downloads work by curl in recent sessions; ScienceDirect, Wiley, JSTOR, Springer full texts are
  blocked or paywalled: record them in notes/sources-needed.md, never work around.
- Website math: build_site.py runs pandoc --katex; status.json / log text goes through code/texify_text.py.

