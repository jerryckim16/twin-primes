# Scoping: constant C in pi_2(x) <= (C+o(1)) 2 Pi_2 x/(log x)^2

Date 8 Dec 2026, ~30 min. Normalisation checked: Wu's Pi(x) = Cx/(log x)^2 with C = 2 prod_{p>2}(1-1/(p-1)^2)
(0705.1652 p.3); Lichtman/Pascadi use 2x/(log x)^2 prod_{p>2}(1-2/p)/(1-1/p)^2. Both equal 2 Pi_2 x/(log x)^2.
PDFs read with pdftotext (SHA-256): 0705.1652v1 41d432dd..; 2109.02851v2 9abce2d6..; 2309.08522v1 665693af..;
2505.00653v2 2d0ba499... "S" = read in the source. "Sec." = only seen quoted in a later paper (secondary, not verified).

## 1. Table

| C | Author(s), year | Status | Inputs | Where |
|---|---|---|---|---|
| 4 | Bombieri-Davenport 1966 | refereed | BV, level 1/2; C = 2/theta | Sec. (Lichtman 2109.02851v2 p.2 table) |
| 3.9171 | Chen 1978 | refereed | switching / double sieve, BV | Sec. (same table) |
| 34/9 | Fouvry-Iwaniec 1983 | refereed | bilinear level past 1/2 | Sec. (same table) |
| 64/17 | Fouvry 1984 | refereed | - | Sec. (same table) |
| 3.5 | Bombieri-Friedlander-Iwaniec 1986 | refereed | well-factorable level 4/7, Iwaniec's well-factorable linear sieve; 2/(4/7) | Sec. (2109.02851v2 p.3; 2309.08522v1 p.3) |
| 3.454 / 3.418 / 3.406 | Fouvry-Grupp 1986 / Wu 1990 / Cai-Lu 2003 | refereed | level 4/7 + switching | Sec. (tables); Wu 1990 = Acta Arith. 55, 365-394 |
| 3.3996 (proof gives 3.39951) | Wu 2004 | refereed, Acta Arith. 114(3) 215-273 (arXiv 0705.1652v1) | Chen double sieve + iterated weighted sieve; level 4/7 (BFI, his Lemmas 2.7/2.9) | S: Thm 3 p.4; Sec. 8 p.32: 3.5(1-0.0287117) <= 3.39951, H(2.1) >= 0.0287118 |
| 3.29956 (proof 3.299552) | Lichtman | refereed: Algebra Number Theory 19(1) (2025), doi 10.2140/ant.2025.19.1 | modified linear sieve, level 10/17 (Maynard 7/12 for well-factorable sieve weights); Fouvry-Grupp weighted sieve with 21 terms Gamma_n; switching; Wu's H_{4/7} | S: arXiv 2109.02851v2 (14 Feb 2024, "incorporated referee comments") Thm 1.2 p.2, (6.21)-(6.24) pp.32-35 |
| 3.2290 (proof 3.22899) | Lichtman 2023 | preprint, 2309.08522 v1 only; no journal found | same sieve; level from Deshouillers-Iwaniec / Kim-Sarnak theta=7/32 (triply well-factorable 66/107; variable theta(t)) | S: Thm 1.1 p.2; (7.12)-(7.13) pp.31-32 |
| 3.203 (proof 3.20254) | Pascadi 2025 | preprint, 2505.00653v2 (29 Jun 2025), no journal ref on abs page | Lichtman 2023 sieve with theta=0 (Selberg-free, via his exceptional-Maass large sieve + Watt); fixes typo in Lichtman (6.4) | S: Cor. 1.4 p.3; proof of Cor. 1.4 p.32 |

Consistency notes: Lichtman's 2023 table lists Wu 2004 as 3.3996 and his own as "2022, 3.2996"; Wu's Thm 3
says 3.3996, his proof 3.39951. Searches (arXiv API, web) found nothing for 2026 that goes below 3.203.

Not accessed: original papers of Bombieri-Davenport, Chen 1978, Fouvry-Iwaniec, Fouvry, BFI, Fouvry-Grupp, Wu 1990,
Cai-Lu (not tried, out of time). BFI Acta Math. 156 was blocked earlier (Incapsula challenge page, see
notes/sources-oq3-level.md). The ANT published PDF (msp.org/ant/2025/19-1/ant-v19-n1-p01-s.pdf, HTTP 200) is a
2-page sample. It shows the title, abstract and Sec. 1 opening but not Thm 1.2. So "3.29956 refereed" rests on
arXiv v2 plus the ANT listing; I did not read it in the printed version.

## 2. Reproducibility from published data
- Wu 2004: the last step (3.5(1-H(2.1))) is trivial. H itself needs Wu's recursion (Psi_1, Psi_2, Tables 1-2,
  pp.30-32, with parameters s_i, s'_i, kappa_{j,i}). The parameters are printed, but you have to rebuild his
  formulas from Sections 3-8. That is a large job; I have not checked that the paper is fully explicit.
- Lichtman ANT 2025: explicit. The 21-term inequality is Lemma 6.2. The integrals I_n are 3- to 6-dim Buchstab
  integrals (6.1). Parameters (6.21): rho=0.27195, rho'=0.12313, tau1=0.16288, tau2=0.20867, tau3=0.24589,
  eps=0.002. The paper tabulates every G_n and I_n and gives H_{4/7} as a step function. Mathematica ancillary
  files LinearTwin.nb and SieveFunctions.m are on arXiv v1 (none listed on v2). G_n is defined in Prop. 6.3
  (not transcribed here). This is the best candidate for an exact recompute. F*(s) <= 1.000081 F(s) is only used
  to get the level; the twin bound goes through Lemma 6.4/H.
- Lichtman 2023 / Pascadi 2025: parameters (7.12) and G_n/I_n tables are printed. Ancillary files
  PrimeAPTwinTheta.nb, PrimeAPGoldbach.nb and SieveFunctions.m are on 2309.08522v1. Pascadi changes only theta and
  one typo, and prints new G_1..G_8. Recomputable, but the inputs are unrefereed.
- None of these is certified. They are floating-point Mathematica (Galway's SieveFunctions.m). Lichtman says he
  "chose simplicity over full optimization", and Pascadi says he "omitted various parameter optimizations".

## 3. Assessment
Reproducing 3.29956 exactly with two independent programs looks feasible in ~3 runs. The formulas, parameters and
per-term values are all printed, and the target is a table of about 30 numbers. You need the linear-sieve
functions F, f, the Buchstab omega, and nested integrals in up to 6 dimensions (I_20 and I_21 are tiny). Making
them certified (interval arithmetic for the delay-differential functions and the integrals) is the expensive part.
The main risk is the Wu term H_{4/7}. Lichtman imports it as a numerical step function from Wu's tables and does
not rederive it, so "exact reproduction" either takes it as an input or means reimplementing Wu's 60-page
recursion. A second risk is novelty. Re-optimising the parameters under the same refereed inputs could plausibly
give a small certified gain, given the authors' own remarks about not optimising. But that number would sit above
the unrefereed 3.2290 and 3.203, which use stronger level inputs. So such a result is mainly a verification or
certification contribution, not a record.
