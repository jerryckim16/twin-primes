# Audit v13: Remark rem:s2cop (MaynardS2Coprime.lean) in papers/lean-reduction/main.tex

Fresh-context referee, 30 Nov 2026. Scope: rem:s2cop; the abstract's "Not formalised" list; the paragraph
after thm:s2y; hyp:s2; Section "Reproducing the checks"; history item 1.3. Sources read:
lean/TwinPrimes/MaynardS2Coprime.lean (all 768 lines), notes/lean-s2-coprime.md, Maynard arXiv:1311.4600v3
(downloaded, pdftotext, pp. 11-12, (5.18)-(5.27)).

## Verified as correct
- Item 1: `sigmaPrime_eq_s2Restr` takes exactly hW ((d_i,W)=1 on the support) and hpw ((d_i,d_j)=1, i!=j,
  on the support), and no hsq. `pwCop` is "W coprime to every [d_i,e_i]" plus "[d_i,e_i],[d_j,e_j] coprime for
  i!=j", so "W,[d_1,e_1],...,[d_k,e_k] pairwise coprime" with d_m=e_m=1 (the filters) matches Maynard (5.18).
- Item 2: `maynard_S2_coprime_mobius` has no hypotheses on lambda. The display matches `sTerm`/`s2Detect`:
  filters d_m=e_m=1, `sDvd` = (s_{i,j} | d_i and s_{i,j} | e_j), outer sum over `box R (offd k).length`,
  that is {1..R}^{k(k-1)} (`offd` has k(k-1) pairs by definition; `lamC_offd` shows the 6 pairs for k=3).
- Item 3: `sTerm_one_eq_diag` (hsq only) gives the s=1 term; `maynard_S2_coprime_y` / `sTerm_eq_sTermY`
  take hsq and hodd, not hR. `aV` uses `rowL` (pairs with p.1=i), so a_i = [u_i, s_{i,j} : j!=i]. This is
  Maynard's a_j = u_j prod_{i!=j} s_{j,i} (first index fixed). The "a" side is right.
- "Not formalised" sentence: (5.25) and the Sigma* reduction are disclaimed in the remark, the abstract,
  the paragraph after thm:s2y, hyp:s2 and the file header. I found no claim that (5.25) is proved.
- Non-vacuity: R=k=3, m=0, W=2. `lamC_sigmaPrime`: Sigma'=1 (decide). `lamC_values`: s2Restr=1, s2Unr=3/2.
  `lamC_rest_direct`: s2Rest=-1/2 by `decide +kernel` over `box 3 6` (3^6 choices of s). I checked by
  hand: the diagonal pairs give 1/2+1/2 and the two cross pairs give 1/4 each, which they lose because (3,3)=3.
- Maynard: (5.21) is the phi-splitting, (5.22) the s-expansion, (5.24) the y^(m) form, and (5.25)
  ≪ .../(W^{k-1} D_0 log N), so the "loss 1/D_0" wording is right.
- Counts: 27 files in TwinPrimes/ and 8608 lines (`cat TwinPrimes/*.lean | wc -l`). Reduction + 11
  Maynard* + 2 Mu* = 5431 lines (wc). Audit.lean has 402 `#print axioms` lines, 65 of them for this file,
  which matches its 65 def/theorem declarations. grep finds no sorry, native_decide or axiom. Not re-run:
  `lake` is not installed in this sandbox, so I could not check "30 jobs" or the 240/92/34/36 split. A
  build artifact MaynardS2Coprime.olean does exist.

## Findings
1. OVERSTATEMENT (item 3, "each term takes the shape of (5.24) ... with a_i=[...] in place of Maynard's
   products"). Maynard's (5.24) has the weights mu(u_i)^2/g(u_i) and mu(s_{i,j})/g(s_{i,j})^2, with s
   restricted by Sigma*. `sTermY` is prod mu(s) sum_u prod g(u_i) * y_a mu(a)/g(a) * y_b mu(b)/g(b), with no
   Sigma* restriction. So the lcm is not the only difference: the weights differ until the (unformalised)
   rewriting mu(a_j)=mu(u_j)prod mu(s_{j,i}) is done. The Lean docstring and the note both say "(5.24)
   before the Sigma* simplification". Fix: "each term takes the form prod mu(s_{i,j}) sum_u prod g(u_i)
   (y^(m)_a mu(a)/g(a))(y^(m)_b mu(b)/g(b)), i.e. (5.24) before Maynard's Sigma* simplification, with
   a_i=[u_i, s_{i,j}: j!=i], b_j=[u_j, s_{i,j}: i!=j] in place of his products".
2. SLIP (b omitted). Only a_i is defined, so b in "the shape of (5.24)" is left undefined. Fix: add
   b_j=[u_j, s_{i,j} : i!=j] (`bV`/`colL`), as in finding 1.
3. SLIP (hR). The lead says "for every R, k and m", but `maynard_S2_coprime_decomp` (and `_decomp_y`,
   `s2Restr_sub_s2Unr`) also assume hR : 1 <= R. Fix: in item 3, "for R>=1 and squarefree support".
4. GAP (hyp:s2 / paragraph after thm:s2y). "The bound for the terms with some s_{i,j}!=1 ... (their exact
   decomposition is Remark rem:s2cop)" suggests the Lean s!=1 terms are Maynard's. They are not
   termwise: the Lean ranges over all s in {1..R}^{k(k-1)} in lcm form; Maynard's range over Sigma* in
   product form. Only the totals agree, both being Sigma' minus the s=1 term, and then only under hW, hpw
   via item 1. To transfer (5.25) one still needs the vanishing of the non-Sigma* terms, and s_{i,j}
   coprime to W so that s!=1 forces s>D_0. Fix: after "is not formalised" in the remark, add: "the Lean
   s!=1 sum equals Maynard's as a total (under the hypotheses of (1)); identifying it termwise with his
   Sigma* terms is part of that reduction".
5. STYLE ("the good-pair form of Theorem thm:s2y(3)"). Thm s2y(3) is the unrestricted form. Fix: "the
   good-pair (restricted) version of the left side of Theorem thm:s2y(3), without the factor X_N/phi(W)".
6. STYLE (non-vacuity). Say m=1 (Lean m=0, the first coordinate) and lambda=1 at (1,3,1) and (1,1,3).
   Optionally cite `lamC_sigmaPrime`, `lamC_rest_direct`, and `lamC_sterms` (two individual terms of -1/4).
7. STYLE (dates). History 1.3 is dated 29 Nov but the audit run is "30 November 2026". Harmless if
   intended; otherwise align them. Item 1.3 should also record this audit once it is applied, as 1.1 and
   1.2 do.
8. STYLE (credit). (5.21) is proved for all d, e in the box (`inv_tphiLcm`, no squarefreeness), whereas
   Maynard states it for squarefree d_i, e_i. This could be noted in item 2 or 3. Optional.

## Counts
error 0; gap 1; overstatement 1; slip 2; style 4.
Top fixes: (1) say item 3 is "(5.24) before the Sigma* simplification" and give the actual weights; (2) define
b_j=[u_j,s_{i,j}:i!=j]; (3) add R>=1 to item 3; (4) say the s!=1 terms match Maynard's only as a total,
under hW and hpw.
