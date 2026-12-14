# Sources needed (one entry per source; status 'needed' or 'received')

## Shiu: "A Brun-Titchmarsh theorem for multiplicative functions", J. reine angew. Math. 313 (1980), 161-170 (doi:10.1515/crll.1980.313.161)
- Why: input I1 of the Lü-Wang-Wu check, the divisor bound (4.9) on p. 17 of arXiv:2610.20242v2
  (sum over h of tau(l h - 2)^2 << X L^3 / Y uniformly in odd l of size Y = x^{o(1)}); LWW derive it from Shiu's theorem
  (notes/parity-attempts/2026-11-27-lww-p23-27-reduction.md, 2026-11-28-lww-p15-16-reduction.md). Only a weaker bound
  (X/Y) exp(o(L^{1/10})) is needed, so an elementary proof may avoid the source.
- Tried: https://doi.org/10.1515/crll.1980.313.161 redirects to degruyterbrill.com, which returned HTTP 202 with an
  empty body (bot challenge); the /pdf URL also returned 202, empty. 28 Nov 2026, Session 62.
- Status: needed (low priority since 29 Nov, Session 63: bypassed by an elementary bound that suffices for LWW's uses,
  notes/parity-attempts/2026-11-29-lww-divisor-bound.md; still useful to confirm LWW's L^3 form)

## Baker, Harman: "Shifted primes without large prime factors", Acta Arith. 83 (1998), 331-361
- Why: the record exponent 0.677 for the largest prime factor of p + a, used as the comparison point in the Session 39
  route card on Lü-Wang-Wu (notes/parity-attempts/2026-11-20-lww-orbit-test.md) and in the main paper (bib BH98).
  Currently cited through R. Li, arXiv:2508.18285v3, p. 2, and Ding, arXiv:2510.04026v2, p. 1 (both opened).
- Tried: the ICM Acta Arithmetica archive (matwbn.icm.edu.pl, volume 83 issue 4): guessed file names returned other
  articles (e.g. aa8343.pdf is Zaïmi's paper); no index page fetched. 20 Nov 2026, Session 39. Low priority.
- Status: needed

## Song, Yue: "Bounded Gaps Between Primes: An Upper Bound of 236", IACR ePrint 2026/1893
- Why: rung 236 (witness, reference integers, Remark 4.23).
- Tried: ePrint server returned HTTP 403 to us (session 8).
- Status: received (supplied by Jerry, 13 Nov 2026; notes in notes/sources-236-song-yue.md, data in code/cap6/songyue236_*.json).

## Trial-function data of the claimed 182 (GPT-6 Astra / R. Sharifi): repository romyar1/prime-gaps-lean
- What: the 726 rational coefficients of the 182 trial function (file `formal/TrialData182.lean`, or the `independent_components` JSON, commit b77bf175...; SHA-256 of the trial file is in notes/sources-182.md), and, if available, the 43 + 55 source-row tables and the low-witness / Chernoff kernel parameters of the restoration step, and the exact value of T0.
- Why: rung 182. The expository bundle (https://www.math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf, read in Session 14, notes/sources-182.md) does not print the coefficients; without them neither I nor J can be recomputed.
- Tried: the bundle's directory lists no data files. The data sit in a GitHub repository outside this session's permitted scope, so I did not fetch them (Session 14, 14 Nov 2026).
- Status: received (formal/TrialData182.lean pasted by Jerry Kim, 14 Nov 2026, Session 14 follow-up; verbatim copy in code/data182/ with integrity checks code/sharifi182_data.py). The restoration-step tables (source-row inequalities) are covered by its source rows; Chernoff/witness kernel parameters still to be located.

## OpenAI, "Numerical certificate for prime gaps at most 186" (short_gaps_numerics.pdf), Section 2.4 and Tables 2.1-2.7
- What: the forms (2.16)-(2.29) of the support-failure loss L^+ (outer components R_j, V_j, inner components (2.19)) and the parameters of the 97 components, to reproduce L^+/I_H <= 696075110e-12.
- Why: rung 186. Session 14 reproduced the main terms I_H and J_{lambda,H} of its Lemma 2.5 (paper Prop. prop:oai186-main); the loss bound is the remaining numerical ingredient. notes/sources-186-forms.md transcribes only Sections 1-2.3 and the final values.
- Tried: earlier sessions read the PDF from the GitHub repository openai/PrimeGaps186; the local copy was not kept (copyright), and this session's GitHub access is limited to jerryckim16/twin-primes, so I did not fetch it again (Session 14, 14 Nov 2026).
- Status: received (PDF supplied by Jerry Kim, 14 Nov 2026, in the Session 14 follow-up; not committed). Tables 2.1-2.6 transcribed to code/oai186_tables_2_1_to_2_6.json and checked (code/oai186_tables_check.py); source data (1.13)-(1.24) recomputed exactly (code/oai186_support_data.py); loss-cover forms transcribed in notes/sources-186-loss.md.

## OpenAI 186 numerical companion (short_gaps_numerics.pdf): group data for the remaining loss components
- What: for each loss group, the radial interval (b_G, t_G] of (1.22) and the row cores c_t and thresholds V_t used by the clipping (1.26); and the acceptance test that selects the delay recurrence vs the renewal majorant (2.3) for the low kernels. A transcription of these (or the PDF again) is enough.
- Why: rung 186. Session 15 reproduced the 7 raw bounds of group I2old (code/oai186_loss_I2old.py) but had to infer the radial interval and the delay/renewal choice from the table; for the 5/2 groups the clipping (1.26) is active and cannot be inferred. notes/sources-186-loss.md does not contain these items.
- Tried: the PDF supplied in the Session 14 follow-up was not committed (copyright) and is not available to later runs; its GitHub repository (openai/PrimeGaps186) is outside this session's GitHub scope (Session 15, 14 Nov 2026).
- Status: received (14 Nov 2026: the coordinator session fetched the public, Apache-2.0 repository openai/PrimeGaps186 at commit 61340d0b at Jerry's request; the PDF itself, which the licence allows us to redistribute, and the authors' certificate script are now committed in code/third_party/openai186/ (see its README). The group data are (1.22), (1.26) with Lemma 1.6, and (2.3) in the PDF, and build_inputs() in the script. Use the script only as a reference, not as one of our two independent programs.)

## Polymath8b, journal version: "Variants of the Selberg sieve, and bounded intervals containing many primes", Res. Math. Sci. 1 (2014), Art. 12, doi:10.1186/s40687-014-0012-7
- Why: to see whether Remark 8.1's weight (printed in arXiv v4 as a product over 0 <= i <= i' <= H, identically zero; see notes/flags-for-jerry.md, 15 Nov) was corrected in the published version. Low priority.
- Tried (Session 18, 15 Nov 2026): curl https://link.springer.com/content/pdf/10.1186/s40687-014-0012-7.pdf and https://resmathsci.springeropen.com/counter/pdf/10.1186/s40687-014-0012-7.pdf: both HTTP 200 but an HTML "Client Challenge" page instead of the PDF (bot check). Not worked around.
- Status: received (14-15 Nov 2026, coordinator session: the journal version is Open Access, CC-BY 4.0; fetched from https://link.springer.com/content/pdf/10.1186/s40687-014-0012-7.pdf, HTTP 200, 83 pp. Its Remark 45 (= arXiv v4 Remark 8.1) prints the same weight, product over 0 <= i <= i' <= H with (n+i,3) = (n+i',3) = 1 and i' - i <= 4; so the slip is in the published text too. Not committed; notes only.).

## Heath-Brown, "Primes represented by x^3 + 2y^3", Acta Math. 186 (2001), 1-84, doi:10.1007/BF02392715
- Why: parity paper thread 2 (results that break or sidestep parity): the exact theorem, which sieve it uses (Harman's, according to X. Li, arXiv:2111.05403, p. 2), and the structure of its bilinear (Type II) estimate (Lemmas 3.1, 5.1, 9.3, 13.1 as cited by Li), plus any remark on the limits of the method.
- Tried (Session 19, 15 Nov 2026, helper): no arXiv copy found (arXiv math/0007012 is a different paper); intlpress.com Acta archive: HTTP 403; projecteuclid.org: Incapsula bot-challenge page; link.springer.com: paywall (preview only); people.maths.ox.ac.uk/hbrown/: HTTP 404. A third-party mirror was not used. Not worked around.
- What we have: secondary descriptions only (Maynard arXiv:1507.05080v2; X. Li arXiv:2111.05403v1), in notes/sources-hb-x3-2y3.md. Nothing from Heath-Brown's paper enters the parity paper until the primary source is read.
- Status: received (journal scan uploaded by Jerry Kim, 15 Nov 2026, Session 19 follow-up; SHA-256 96ffd7eb...ec10ae, not committed; notes in notes/sources-hb-x3-2y3.md, used in parity paper v0.4).

## Murty, Vatwani: "Twin primes and the parity problem", J. Number Theory 180 (2017), 643-659, doi:10.1016/j.jnt.2017.05.011
- Why: parity paper v0.5, Prop. prop:ss-split. It is essentially their Thm 1.1 (as quoted by Cantarini, arXiv:2607.09110v1, p. 2).
  We need the exact statement, its hypotheses, and whether the unconditional BV-level form is in it.
- Tried (bonus run, 15 Nov 2026): https://mast.queensu.ca/~murty/TwinPrimes-Parity.pdf returned HTTP 200, but the content was an HTML page
  (the Queen's website), not the PDF. No arXiv version found (one standard web search). Not worked around.
  Re-tried 16 Nov 2026 (Session 26): same URL, HTTP 200, 24767 bytes of HTML (homepage redirect), no PDF.
  Re-tried 25 Nov 2026 (Session 54, news search): same URL, HTTP 200, 24767 bytes of HTML (Queen's homepage), no PDF.
- Status: needed.

## Bombieri, Friedlander, Iwaniec: "Primes in arithmetic progressions to large moduli", Acta Math. 156 (1986), 203-251, doi:10.1007/BF02399204
- Why: parity paper open question 3 (fixed-residue level beyond 1/2: "Theorem A" and Theorem 10, known to us only as quoted by Maynard and Lichtman).
- Tried (bonus run, 15 Nov 2026, helper): doi.org redirects to projecteuclid.org, which returned a 1157-byte Incapsula challenge page. Not worked around.
- Status: needed (low priority; the secondary quotes are enough for the open question).


## Restoration-step data of the claimed 182 (GPT-6 Astra / R. Sharifi): repository romyar1/prime-gaps-lean, `inputs/source_certificates/` (the three `independent_components` arrays) or any file listing the 197 restoration components
- What: for each of the 197 source components of the support restoration (Thm 8.1, (8.6); 60 outer, 137 inner; families G1-G6 and C of the bundle's Sec. 9.1), the values A_j and M_j, the low-witness bin windows, the Chernoff parameter beta, the count prefixes R and the dyadic scale Q. These are the inputs of the 197 restoration integrals, the last unchecked numerical piece of rung 182.
- Why: rung 182. The cap quotient (I, J0, J+, T, kappa_true) is reproduced by two programs and the printed restoration arithmetic is re-done exactly (Session 21), but the restoration loss sum (2 sum sqrt(A_j M_j) etc., about 155e-6 of the 211e-6 total) cannot be recomputed without the per-component data, which the expository bundle says are "in the digital supplement".
- Tried: TrialData182_part1..3.lean (in code/data182/) contain the trial function, the 43 + 55 source rows and T0, but no A_j, M_j, beta, R, Q or witness windows (grep for chernoff / witness / beta / window: no hits; Session 22, 15 Nov 2026). The repository is outside this session's GitHub scope, so it was not fetched.
- Status: needed.

## Heath-Brown, "Prime twins and Siegel zeros", Proc. London Math. Soc. (3) 47 (1983), 193-224, doi:10.1112/plms/s3-47.2.193
- Why: parity paper v0.10, Section sec:siegel quotes Heath-Brown's theorem only as stated in Tao-Teraeväinen, arXiv:2109.06291v2, Thm 1.5(i). The original would let us state its exact hypotheses and see how its proof uses the exceptional character at small primes (the first unresolved implication of the 16 Nov route card).
- Tried (Session 25, 16 Nov 2026): curl https://doi.org/10.1112/plms/s3-47.2.193 -> redirected to doi.wiley.com, HTTP 403, a Cloudflare "Just a moment..." challenge page; https://londmathsoc.onlinelibrary.wiley.com/doi/pdf/10.1112/plms/s3-47.2.193 -> HTTP 403, same challenge. Not worked around. No arXiv copy (1983). One standard web search found only secondary statements.
- Status: needed (low priority; the secondary statement is enough for the current section).
- 2026-12-03 (Session 75): tried again for route card I (Kloosterman signs): `curl -L https://doi.org/10.1112/plms/s3-47.2.193` -> HTTP 403 at doi.wiley.com. Still needed (low priority; Drappeau-Maynard's account of the mechanism, read in full, suffices for the card).

## OpenAI, "Ordinary two-point correlations of multiplicative functions", OpenAI Math Release preprint, 2026 (Sept 24 version, 87 pp.)
- Cited as [18] by Lichtman, arXiv:2611.28392v1 (p. 1: two-point Chowla "recently resolved ... by OpenAI").
- Why needed: to check the claim that the binary Chowla conjecture is resolved before our notes/papers state it, and to
  compare its Type II mechanism with Lü–Wang–Wu's.
- Tried (24 Nov 2026, Session 51): one web search for the exact title; no result (no URL known). Not tried: OpenAI website.
- Date: 2026-11-24. Status: received 2026-11-30 (Session 68) (low priority; secondary quotes suffice for the news note).
- Located 2026-11-30 (Session 68): github.com/openai/math, CONTENTS.md item 007; PDF preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf (SHA-256 ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a; Apache-2.0 repository; not committed here). Lean scope note lean/docs/007.md. Found via an extended web search (hit: sites.pitt.edu OpenAI math catalogue).

## Murty, Vatwani: "A remark on a conjecture of Chowla", J. Ramanujan Math. Soc. 33 (2018), no. 2, 111-123 (LWW's ref. 16, p. 75), Proposition 3 (Bombieri–Vinogradov for μ, LWW's (3.1))
- Why needed: LWW Prop. 3.1 (Type I) takes (3.1) from [16, Prop. 3]; our card 2026-11-29-lww-prop31.md treats it as "standard, not read in the source".
- Tried (2026-11-29, Session 65 helper): arXiv API searches (au:Vatwani; au:Vatwani AND au:Murty; title) — no matching paper; Crossref — no matching DOI; https://mathjournals.org/jrms/2018-033-002/2018-033-002-001.pdf returns HTTP 200 with an HTML institutional-login page (LibLynx), not the PDF; the abstract page opens.
- Date: 2026-11-29. Status: needed (low priority: the statement is the standard BV theorem for μ).

## Montgomery, Vaughan: "Hilbert's inequality", J. London Math. Soc. (2) 8 (1974), 73-82, doi:10.1112/jlms/s2-8.1.73 (LWW's ref. 13, Corollary 3)
- Why needed: LWW Lemma 5.1 (5.3) cites [13, Cor. 3] (mean value theorem for Dirichlet polynomials); our card 2026-11-29-lww-s51-lemmas51-52.md uses the standard form (read in Matomäki–Radziwiłł's Lemma 6, which misprints 2T as T).
- Tried (2026-11-29): https://doi.org/10.1112/jlms/s2-8.1.73 → http://doi.wiley.com/... → HTTP 403 (confirmed twice).
- Date: 2026-11-29. Status: needed (low priority; standard textbook result).

## Iwaniec, Kowalski: "Analytic Number Theory", AMS Colloquium Publ. 53 (2004), Corollary 8.13 and Theorem 8.4 (LWW's ref. 6)
- Why needed: LWW use [6, Cor. 8.13] (second-derivative test) and [6, Thm 8.4] (with a fixed k) in the proof of (5.4)-(5.5); our card replaces Thm 8.4 by the standard k-th derivative test with k chosen by subrange, so only the exact printed form of Thm 8.4 is unverified.
- Tried (2026-11-29): book, not open access; no copy found.
- Date: 2026-11-29. Status: needed (low priority).

## Koukoulopoulos: "The Distribution of Prime Numbers", AMS Graduate Studies in Mathematics 203 (2019) (LWW's ref. 7; Siegel–Walfisz as used in LWW Section 6)
- Why: LWW's Section 6 (Theorem 2) cites it for the Siegel–Walfisz input; our card (2026-11-30-lww-s6-thm2.md) used the
  standard statement instead.
- Tried: nothing beyond the reference list (commercial textbook; no open copy known). Not a blocking item.
- Date: 2026-11-30 (Session 67, from the consolidated LWW report). Status: needed (low priority).

## Sarajian, Weingartner: journal version, J. Number Theory 280 (2026), doi:10.1016/j.jnt.2025.08.013 ([17] of OpenAI's 186 paper)
- Why needed: [8] cites [17, Prop. 1] and the densely-divisible class; our card notes/oai186-dense-div-check.md read the arXiv version 2504.02699v2 instead (matches what [8] cites; Prop. 1 is stated there without proof, and [8] proves the step it needs itself).
- Tried (2026-11-30, Session 68 helper): the DOI resolves to linkinghub.elsevier.com, HTTP 200 but only an HTML meta-refresh redirect page, no article text.
- Date: 2026-11-30. Status: needed (low priority; arXiv v2 used).

## Baker, Weingartner: "A ternary Diophantine inequality over primes", Acta Arith. 162 (2014) ([3] of OpenAI's 186 paper; Lemma 14)
- Why needed: [8] Lemma A.8 and Stadlmann's Lemma 19 cite its Lemma 14 (a divisor-splitting step). Our card notes/oai186-appA6-check.md re-derived the step and checked it exhaustively on an integer model instead.
- Tried (2026-11-30, Session 68 helper): arXiv API searches (au:Weingartner AND ti:Diophantine; au:"Baker R" AND au:Weingartner) returned empty feeds (HTTP 200); a DOI guessed by the helper returned HTTP 502 (not a confirmed DOI).
- Date: 2026-11-30. Status: needed (low priority; nothing depends on the citation).

## Katz: "Gauss sums, Kloosterman sums, and monodromy groups", Ann. of Math. Studies 116, Princeton UP, 1988
- Why: [8] (OpenAI 186 preprint) Lemma A.4 cites Thm 4.1.1(1)-(2), p. 49 for |Kl3(c;p)| <= 3 ("rank three, weight two")
  and Thm 4.1.1 "rank two" for the 3 sqrt(p) Fourier bound (notes/oai186-hyperkloosterman-check.md). Used only as a
  Claimed deep input (Deligne/Katz); Polymath8a p. 69 and Fouvry-Kowalski-Michel p. 2 cite the same theorem.
- Tried: no URL in [8]'s bibliography; a book, not open access; no download attempted. 1 Dec 2026.
- Status: needed (low priority)

## Lean / code repositories of the Chen-weight Goldbach preprints: github.com/WestriverOfJLU/goldbach-1745928 (arXiv:2612.04863) and github.com/Nero-17/goldbach-below-two (arXiv:2612.04463)
- Why: route card M (notes/parity-attempts/2026-12-04-chen-quadratic-weight.md) would inspect their Lean formalisation and
  axiom list (2612.04463's explicit threshold cites an external, unverified "Lean proof of the Riemann Hypothesis").
- Tried (4 Dec 2026, Session 79 helper): curl -> HTTP 403 "GitHub access to this repository is not enabled for this
  session" (this session's GitHub scope is limited to the project repository). The Zenodo supplement
  doi:10.5281/zenodo.24676274 resolves (HTTP 200) but was not downloaded.
- Status: needed (low priority; nothing in the card depends on them).

## Bourgain, Gamburd, Sarnak: "Affine linear sieve, expanders, and sum-product", Invent. Math. 179 (2010), 559-644
- Why: route card N (notes/parity-attempts/2026-12-04-apollonian-twins-affine-sieve.md) describes what the affine sieve
  inputs are (level of distribution from expansion); the card uses Kontorovich's survey arXiv:1406.1375 and Kontorovich-Oh
  instead.
- Tried (4 Dec 2026, Session 80 helper): arXiv API search by author/title found no arXiv version; Sarnak's Princeton page
  (web.math.princeton.edu/sarnak/) has no link; publications.ias.edu/sarnak and math.ias.edu/~sarnak -> HTTP 403.
- Status: needed (low priority; secondary accounts suffice for the card).

## Iwaniec: "Primes of the type φ(x, y) + A where φ is a quadratic form", Acta Arith. 21 (1972), 203-234 (and Acta Arith. 24 (1974), 435-459)
- Why: route card N; the second prime in Sarnak's tangent prime pairs comes from this theorem (read secondhand in
  Fuchs et al. arXiv:2504.20289, pp. 10-13).
- Tried (4 Dec 2026, Session 80 helper): pldml.icm.edu.pl search page returned HTML without article links.
  Sarnak's "Primes_and_Orbits.pdf" and "Affine sieve summer 2010.pdf" downloaded (HTTP 200) but are scans with no text layer (not read).
- Status: needed (low priority).

## Biró: "Yokoi's conjecture", Acta Arith. 106 (2003), 85-104, and "Chowla's conjecture", Acta Arith. 107 (2003), 179-194
- Why: route card O (notes/parity-attempts/2026-12-05-class-groups-richaud-degert.md): class-number-one results for
  Richaud-Degert families; used there only secondhand (through Biró-Lapkova arXiv:1508.05644 and Kopp-Lagarias
  arXiv:2512.11311v3). Not needed for the card's classification.
- Tried: arXiv full-text searches (no version); guessed matwbn.icm.edu.pl/ksiazki/aa/aa106/aa10616.pdf: HTTP 404;
  a guessed impan.pl article URL returned HTTP 200 but an unrelated article. 5 Dec 2026, Session 81 (helper).
- Status: needed (low priority)

## Fouvry, Klüners: "On the 4-rank of class groups of quadratic number fields", Invent. Math. 167 (2007)
- Why: route card O, the 4-rank distribution averaged over all discriminants (used secondhand via Smith
  arXiv:1702.02325v2 and Koymans-Pagano arXiv:1909.13871v2). Not needed for the card's classification.
- Tried: arXiv title search (only Pagano-Sofos arXiv:1710.07587 found); guessed Springer link: HTTP 404; guessed DOI:
  "DOI Not Found"; Klüners' homepage: proxy "CONNECT tunnel failed, response 502". 5 Dec 2026, Session 81 (helper).
- Status: needed (low priority)

## Hawkins random sieve sources (route card Q, Session 83): Heyde, Proc. AMS 56 (1976); Heyde, Ann. Probab. 6 (1978); Hawkins, Math. Mag. 31 (1957/58) and "Random sieves II", J. Number Theory 6 (1974); Lorch-Ökten (2007); Lorch, "Generalized Hawkins sieve and prime k-tuplets", Rocky Mountain J. Math. 37(2) (2007); Neudecker, Math. Proc. Camb. Phil. Soc. 77(2), doi:10.1017/S0305004100051185
- Why: route card Q (notes/parity-attempts/2026-12-05-hawkins-random-sieve.md); background and priority of the a.s. results.
  The card's classification rests on Bui-Keating arXiv:math/0607196v2 and Wunderlich, Acta Arith. 26 (1974), which were
  read. Lorch 2007 is the most relevant (it may build the singular series into the random model).
- Tried (5 Dec 2026, Session 83, helper): Heyde 1976 https://www.ams.org/journals/proc/1976-056-01/S0002-9939-1976-0404177-X/S0002-9939-1976-0404177-X.pdf
  HTTP 403; Heyde 1978 Project Euclid aop/1176995435 bot-protection page; Hawkins 1958 https://www.jstor.org/stable/3029322
  landing page only; Lorch-Ökten https://sugaku.net/oa/W2054517364 HTTP 403; Lorch 2007 Project Euclid bot-protection page;
  Neudecker: abstract only (paywall); Hawkins 1974: no open URL found.
- Status: needed (low priority)
## Iwaniec: "Almost-primes represented by quadratic polynomials", Invent. Math. 47 (1978), 171-188, doi:10.1007/BF01578070
- Date: 2026-12-06 (Session 84, route card R). Why: the original level-beyond-x argument for n^2+1 = P_2; used only as quoted in Lemke Oliver. Tried: Springer link returned HTTP 200 HTML redirecting to the landing page with error=cookies_not_supported; the geodesic.mathdoc mirror has metadata only.
- Status: needed (low priority; not needed for the card's classification).
## Duke, Friedlander, Iwaniec: "Equidistribution of roots of a quadratic congruence to prime moduli", Ann. of Math. 141 (1995), 423-441
- Date: 2026-12-06 (Session 84, route card R). Why: background for root equidistribution at prime moduli. Tried: JSTOR returned a "Client Challenge" page.
- Status: needed (low priority; no claim in the card rests on it).
## Diamond, Halberstam, Richert: "Combinatorial sieves of dimension exceeding one", J. Number Theory 28 (1988), 306-346 (and the Diamond-Halberstam sieve monograph)
- Date: 2026-12-06 (Session 84, route card R). Why: primary source for the sifting limit beta_2 = 4.2664 (used as quoted in Kao arXiv:1606.03505 and Franze-Kao arXiv:1812.11280, and recomputed by the card's script). Tried: two web searches, no open copy found.
- Status: needed (low priority).


## R. M. Robinson: "Undecidable rings", Trans. Amer. Math. Soc. 70 (1951), 137-159
- Why: route card S (notes/parity-attempts/2026-12-06-logic-transfer.md), S6: the standard citation for F_q[T]
  interpreting arithmetic. Used only conditionally; the card's classification does not rest on it.
- Tried: https://www.ams.org/journals/tran/1951-070-01/S0002-9947-1951-0041081-9/S0002-9947-1951-0041081-9.pdf returned
  HTTP 403 (28560-byte HTML page). 6 Dec 2026, Session 85.
- Status: needed (low priority)

## J. Ax: "The elementary theory of finite fields", Ann. of Math. 88 (1968), 239-271; J. Ax, S. Kochen: "Diophantine problems over local fields I", Amer. J. Math. 87 (1965)
- Why: route card S, S1(c) and S5 (pseudofinite fields; Ax-Kochen transfer). Currently used only through
  Hrushovski arXiv:1911.01096v3 and Denef arXiv:1601.03607v1 (both opened).
- Tried: doi:10.2307/1970573 and doi:10.2307/2373060 resolve to JSTOR landing pages (HTTP 200, full text paywalled).
  6 Dec 2026, Session 85.
- Status: needed (low priority)

## AIM Problem List "Sarnak's conjecture", Problem 5.2 (https://aimpl.org/sarnakconjecture/5/)
- Why: route card T (notes/parity-attempts/2026-12-07-liouville-shifted-primes.md): Lü–Wang–Wu attribute the open bound
  Σ_{p≤x} λ(p+h) ≤ (1−ε)π(x) to this problem; used only as LWW quote it.
- Tried (7 Dec 2026, Session 86 helper): WebFetch HTTP 503 twice; curl "SSL certificate problem: certificate has expired".
- Status: needed (low priority; the card's classification does not rest on it)

## Hildebrand: "On consecutive values of the Liouville function", Enseign. Math. 32 (1986) / Proc. LMS (3) 59 (1989), doi:10.1112/plms/s3-59.2.209
- Why: route card T, the pairing λ(qn) = −λ(n) behind sign-pattern results; used only as quoted in
  Matomäki–Radziwiłł–Tao arXiv:1509.01545v2 Thm 1.4.
- Tried (7 Dec 2026, Session 86 helper): doi.wiley.com returned HTTP 403.
- Status: needed (low priority)

## Y. Cai: "On Chen's theorem (II)", J. Number Theory 128(5) (2008) 1336-1357, doi:10.1016/j.jnt.2007.04.010; and Y. Cai: "A remark on Chen's theorem (II)", Chinese Ann. Math. Ser. B 29(6) (2008) 687-698, doi:10.1007/s11401-007-0234-8
- Why: the refereed record for #{p <= x : p+2 = P_2} (1.123 and 1.13 times Π(x), after Wu 2004's 1.104), the threshold of
  the twin Chen re-tune (notes/parity-attempts/2026-12-07-chen-twin-retune.md, run 2). Only the CAM-B abstract was read
  (it says 1.13 improves Wu's 1.104); the units and the method were not read.
- Tried (8 Dec 2026, Session 89 helper): https://www.sciencedirect.com/science/article/pii/S0022314X07001217 returned
  HTTP 403; the Springer page for the CAM-B paper shows the abstract only ("This is a preview of subscription content").
- Status: needed (low priority; the re-tune item is closed as inconclusive)

## Bombieri, Friedlander, Iwaniec: "Primes in arithmetic progressions to large moduli", Acta Math. 156 (1986), 203-251 (doi:10.1007/BF02399204)
- Why: F8 / window obstruction (notes/twin-upper-f8-s102.md). Theorem 10 (level 4/7, well-factorable weights) is quoted
  by Maynard (arXiv:2006.07088v1, Theorem A, opened) and Lichtman 2021. Neither quote covers moduli p1 p2 c with
  t + 2u > 4/7. We need to check whether BFI's *proof*, or another theorem in the paper (e.g. for moduli with a fixed
  factor), covers them. If it does, the gap in the Lichtman/Pascadi twin upper-bound proofs may close.
- Tried: https://link.springer.com/content/pdf/10.1007/BF02399204.pdf returned an HTML page (HTTP 200), not a PDF.
  The Project Euclid article URL also returned an HTML page. 12 Dec 2026, Session 102.
- Tried again (14 Dec 2026, Session 107 helper): OpenAlex lists it as open access (bronze), oa_url
  https://projecteuclid.org/journals/acta-mathematica/volume-156/issue-none/Primes-in-arithmetic-progressions-to-large-moduli/10.1007/BF02399204.pdf;
  curl returned HTTP 200 text/html, 1167 bytes (a bot-challenge page with META ROBOTS NOINDEX), not the PDF. A browser
  may get it.
- Status: needed.

## J. Maynard: "Primes in arithmetic progressions to large moduli I: Fixed residue classes", Mem. Amer. Math. Soc. 306 (2025), no. 1542 (doi:10.1090/memo/1542; arXiv:2006.06572)
- Why: the F8 repair (notes/twin-upper-f8-repair-s104.md) and the certified repaired 2021 constant
  (notes/twin-upper-2021-cert-s105.md) rest on Thm 1.1 of the arXiv version (opened). The S104 audit (finding 8) left
  its refereed status open. OpenAlex metadata, and the bibliography of arXiv:2611.29075v2, give the Memoirs record. We
  need to confirm that Thm 1.1 ((1.3)-(1.5), absolute values, no coprimality between q1 and q2) is unchanged in the
  published version. arXiv v2 says "Corrected statement of Lemma 18.1 (main results unchanged)".
- Tried (14 Dec 2026, Session 107 helper): https://bookstore.ams.org/memo-306-1542 and https://www.ams.org/books/memo/1542/
  both returned HTTP 403 ("Verifying your connection"); the api.crossref.org query returned HTTP 429. OpenAlex
  (api.openalex.org) returned the record: Memoirs of the AMS, vol. 306, issue 1542, 2025.
- Status: needed (low priority; the arXiv statement was opened)

## Google Scholar "cited by" lists for Lichtman arXiv:2109.02851 (ANT 19(1) 2025), Lichtman arXiv:2309.08522, Pascadi arXiv:2505.00653
- Why: the F8 note pre-check (papers/twin-upper-f8/outline.md §3). Is the well-factorability window or the non-D^well
  G5 range acknowledged by any citing work? Semantic Scholar and OpenAlex were used instead. They found Ibarra
  zenodo:24545780 and Henriksson zenodo:24217434, but may miss journal-only or non-indexed citers.
- Tried (14 Dec 2026, Session 107 helper): https://scholar.google.com/scholar?... returned HTTP 403 ("Error 403
  (Forbidden)!!1").
- Status: needed (low priority)

## Friedlander, Iwaniec, *Opera de Cribro*, AMS Colloquium Publications 57 (2010)
- Why: folklore search for parity queue P2 (notes/parity-attempts/2026-12-14-p2-twin-upper-method-limit.md): chapters on
  the parity problem and the optimality of the linear sieve, i.e. whether the method limit of the level-1/2 upper-bound
  sieve for primes (Q1 there, C^+(1/2,0,0) in [2, 4]) is recorded. Ford-Maynard arXiv:2407.14368 was read instead.
- Tried (14 Dec 2026, Session 108): https://bookstore.ams.org/coll-57 and https://www.ams.org/books/coll/057/ both
  returned HTTP 403. A copyrighted book; no open copy sought.
- Status: needed (low priority)
