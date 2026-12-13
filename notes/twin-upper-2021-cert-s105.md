# Interval certificate of the repaired 2021 twin upper-bound point (Session 105, 13 Dec 2026)

**Labels.**
- The constant below is *Computed*: every input is an arb interval, from the scripts listed, and it is reproducible.
- The reduction of the F8 repair to Maynard I is *Proved here* (S104, §2 of notes/twin-upper-f8-repair-s104.md;
  short; possibly folklore).
- Lichtman's analytic inputs (Props. 5.4, 6.3, Lemma 6.4), Maynard I and II, and Wu's H-table are *Literature*. They are
  **not verified by us**.

**Status.**
- This is a parameter optimisation of someone else's method plus a repair of a probable gap (flag (c), S102).
- It is presumed wrong until fully checked and **needs outside expert review**.
- It is an upper bound for the number of twin primes only. It says nothing about whether infinitely many exist; the
  twin prime conjecture is open.

## Result

At (ρ, ρ′, τ₁, τ₂, τ₃, ε) = (0.27095, 0.12513, 0.16488, 0.2032, 0.24139, 0.002), Lichtman's (6.24) (arXiv:2109.02851v2
= ANT 19(1) 2025, Prop. 6.3 with the Wu refinement of Lemma 6.4), plus the S104 F8 repair cost R(τ₂), satisfies

  **C ∈ [3.29957545, 3.29957831] < 3.3** (margin ≥ 4.2169e-4).

- Both float programs give 3.29957687 (S104: Program 1 = Program 2 to 8e-11). Both lie inside the interval.
- Without the repair: C₀ ∈ [3.29930896, 3.29931182]. The repair costs R(0.2032) ∈ [2.664907629e-4 ± 2.4e-14].
- So the refereed headline π₂(x) ≤ 3.3 Π₂(x) survives the S102 window gap at this point, with every number certified,
  *given* the unverified analytic inputs (including Maynard I at level 11/21 on the bad region).

| input | interval (runs/s105/cert/) | float |
|---|---|---|
| G₁ | [38.452540234, 38.452543523] | 38.452541829 (P2) |
| G₂ | [−5.284286759, −5.284285621] | −5.284286200 |
| G₃ | [−3.581224738, −3.581223601] | −3.581224180 |
| G₄ | [−4.692991357, −4.692990220] | −4.692990799 |
| G₅ | [1.559689906, 1.559690482] | 1.559690194 |
| G₆ | 0.750973139530633 ± 2e-19 | 0.7509731395306333 (6e-17: float rounding) |
| G₇ | [0.447296583, 0.447296891] | 0.447296737 |
| G₈ | [0.770533035, 0.770533415] | 0.770533225 |
| G(1/5) | [5.992322551, 5.992332322] | 5.992327350 |
| H₂^Wu (t ∈ [1/4, ρ]) | 0.00730763544627 ± 2.4e-15 | 0.0073076179 (P1 quad; see below) |
| I₉ + … + I₁₅ + δ₁₆..₁₉ | [0.1612594544, 0.1612620735] | 0.1612607610 |
| R(τ₂) (repair) | 2.664907629e-4 ± 2.4e-14 | 2.66490757e-4 (L = 11/21 exactly) |

- H₂^Wu: the enclosure agrees with an independent closed-form mpmath evaluation to 30 digits. The float
  Program 1 value is 1.8e-8 off, because its quad integrates the discontinuous H. The effect on C is below 4e-9.
- The repair enclosure agrees with an independent mpmath quadrature (code/explore/f8_repair2021_s104.py at
  L = 11/21 − 1e-9) to every printed digit.

## How

- The 2021 term structure equals the S103 θ = 0 (Lichtman 2023 §7) structure with µ := 1/5. The S103 certifiers
  (audited, notes/twin-upper-gapfree-cert-audit-s103.md) were adapted by text substitution:
  code/twinupper/make_s105.py writes certify_R_s105.py, certify_Gbig_s105.py, certify_2D_s105.py, certify_I_s105.py and
  lichtman_delta_arb_s105.py. Each substitution is asserted to match exactly once. The changes are:
  - the 2021 level: th₁(s) = min((1+s)/2, (2−s)/3), and θ(t,u,v) = max((3−v)/5, th₁ of t, u, t+u, t+u+v, t+v, u+v). It
    agrees with the audited Program 1 lichtman_Gn.theta3 at 20 000 random points to 1.1e-16;
  - the Wu term only for t ≥ 1/4 (2021 Lemma 6.4). Its integrand (2e^γ/s)H(s) equals H(s)F(s) on s ≤ 3;
  - the parameters and float references.
- New scripts:
  - code/twinupper/certify_repair_s105.py: the exact inner integral and acb.integral. It certifies 0 < s ≤ 3 on the
    region and uses L = 11/21 − 1e-9 (R decreases in L);
  - code/twinupper/assemble_2021_s105.py: a copy of the audited S103 assembler. It re-checks the 2021 constraints in
    exact rationals (order, G₆ well-factorability, m = 1 forcing, 5τ₂ ≥ 1, I₂₀ and I₂₁ empty, ρ + 2ρ′ < th₁(ρ)). It
    recomputes the W allowance measure (3.4953e4·δ = 9.64e-8 ≤ 1e-7) and adds 1e-12 for the S104 audit's ε-level
    corner.
- Run time: about 25 minutes on 4 cores (runs/s105/cert/jobs.txt via xargs -P 4). The assembly takes about 10 s.

## Not checked

- Lichtman's analytic inputs, Maynard I's refereed status, and Wu's H-table.
- Whether a sharper Type II input would make the repair unnecessary.
- The search is local, so a lower value may exist.
- The audit of this note's code is in notes/twin-upper-2021-cert-audit-s105.md.

## Resume

From code/twinupper:
1. `python3 make_s105.py`
2. `OMP_NUM_THREADS=1 xargs -P 4 -I{} sh -c "{}" < ../../runs/s105/cert/jobs.txt` (about 25 min)
3. `python3 certify_2D_s105.py > ../../runs/s105/cert/2D.out`
4. `python3 certify_Gbig_s105.py 4000 20000 > ../../runs/s105/cert/Gbig.out`
5. `python3 certify_repair_s105.py > ../../runs/s105/cert/repair.out`
6. `python3 assemble_2021_s105.py`
