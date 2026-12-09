# Independent recomputation of the G-integrals of Lichtman arXiv:2309.08522v1, §7.1–7.2 (Program 2)

This is the twin-prime case: alpha = 0, theta = 7/32, and the parameters of (7.12):
rho=0.275, tau3=0.24589, mu=0.210, rho'=0.12313, tau2=0.211, tau1=0.163, eps=0.002.
The code was written from the paper only. It does not use Program 1 (`../lichtman*.py`) or
the old `../indep/` engine. The old `sievefun.py` is used only as a comparison inside
`sieve2.py`'s self-test.

## Files
| file | content |
|---|---|
| `sieve2.py` | F-1 and f-1 (linear sieve), stored as piecewise Chebyshev series in deviation form. The self-test checks them against mpmath to about 1e-16. |
| `level.py`  | vt(t) from (6.2) and vt(t,u,v) from (6.4)/(7.3), with all 8 terms, the psi cut-offs and both w terms, plus variants for the ambiguous second w term. The self-test compares it with a direct scalar transcription of the formula. |
| `check_args.py` | Checks that every 1/eps-weighted F or f has argument >= 87 on its whole domain, so these terms can be done in closed form. |
| `tri.py`    | Triple-integral engine. It uses nested Gauss–Legendre with exactly located breakpoints (see below). |
| `twod.py`, `run2d.py` | 2-d integrals: Gbar(c), the 2-d parts of G5 and G8, G6, and H2^Wu. Output goes to `out_2d.json`. |
| `run3d.py`  | Triple integrals TA,TB,TC,T0,T5,T7,T8,TD. Output goes to `out_3d.jsonl`. |
| `assemble.py` | Combines the pieces into the table and writes `results.json`. |

## How to run (about 25 min wall time on 2 cores)
```
export OMP_NUM_THREADS=1
python3 sieve2.py; python3 level.py; python3 check_args.py      # self-tests
python3 run2d.py 10 16 24                                       # ~10 s
python3 run3d.py 10 printed TA TB TC T0 T5 T7 T8 TD &           # ~21 min
python3 run3d.py 7  printed TA TB TC T0 T5 T7 T8 TD             # ~11 min
python3 run3d.py 7  derived TA TB TC T0 T5 T7 T8; python3 run3d.py 7 none TA TB TC T0 T5 T7 T8
python3 assemble.py
```

## Exact reductions (no 1/eps cancellation is done numerically)
On every domain, the arguments of the 1/eps-weighted F and f are at least 87
(`check_args.py`; this also follows from vt(t,u,v) >= vt(t) = (1+t)/2 for t <= 25/107).
At such arguments |F-1| and |f-1| are below 1e-30, so those terms equal their F=f=1 values.
Write f = 1 + (f-1) in the triple integrals and F = 1 + (F-1) in the eps..rho' integral of (7.6).
All 1/eps terms then cancel exactly, which leaves:

    T[D] := ∫∫∫_D (f(s)-1)/(t u v^2),   s = (vt(t,u,v)-t-u-v)/v
    G(c)   = 1/c - T{eps<v<u<t<c}                                   (c <= mu)
    G0     = -log(mu/rho')/rho' - T{rho'<t<mu, eps<u<rho', eps<v<u}
    Gbar(c)= -log(c/mu)/rho' + ∫_mu^c∫_eps^rho' (F((vt(t)-t-u)/u)-1)/(t u^2)
    G5     = log(mu/rho')^2/(2rho') + (1/rho')∫_mu^tau2∫_rho'^t F((vt(t)-t-u)/rho')/(tu) - T{rho'<u<t<mu, eps<v<rho'}
    G7     = log(tau1/rho')/rho' - (1/rho' - 1/tau1) - T{rho'<u<t<tau1, eps<v<u}
    G8     = log(mu/tau1)(1/rho'-1/tau1) + ∫_mu^tau2∫_rho'^tau1 F((vt(t)-t-u)/u)/(tu^2) - T{tau1<t<mu, rho'<u<tau1, eps<v<u}
    G6, H2^Wu: computed directly (no cancellation).

The integrands that remain are O(1) quantities: f-1, F-1, or F.

## Quadrature
* F is singular (non-smooth) only at odd integers >= 3, and f only at even integers >= 2.
  Both are analytic in between. |f-1| < 1e-16 for s >= 14, and that region is dropped.
* vt(t,u,v) is a max of 8 terms. Each term is a min of affine functions, some multiplied
  by an indicator (psi). So the integrand is analytic on the cells cut out by 329 candidate
  planes: equalities of two affines, psi switches, and s = 2,4,6,8,10,14 for each affine.
* Innermost variable (v): all candidate planes are intersected with the v-segment. The
  integrand "state" (which affine attains vt, and which s-interval) is evaluated on every
  piece. Equal neighbouring pieces are merged, and each piece gets m-point Gauss–Legendre.
  Pieces with s < 2 (f = 0) are integrated in closed form.
* Middle variable (u) at fixed t: the breakpoints are the pairwise intersections of
  candidate lines with each other and with the v-bounds. Outer variable (t): the
  breakpoints are the triple intersections of candidate planes and bound planes. An
  intersection is kept only if every plane through it really separates two different
  states in the 2^d cells around the point. So only genuine vertices of the
  non-smoothness set are kept, including the psi jump surfaces.
* Error estimate: compare m=7 with m=10 Gauss–Legendre points per piece (3-d), and m=10,
  16 and 24 (2-d). Consistency check: T{B}+T{C} = T0+T7+T8+TD holds to 1e-15. These four
  domains have quite different breakpoint structures.

## Results (variant "printed"; m=10; error = |m10 - m7|)
| quantity | this program | est. error | paper |
|---|---|---|---|
| G(rho') | 8.138294343481 | 1e-14 | |
| G(tau1) | 6.368273568568 | 3e-14 | |
| G(mu)   | 5.900657256550 | 1e-12 | <= 5.90044 |
| G0      | -4.074830695062 | 4e-13 | (-4.07466 implied by G2..G4) |
| Gbar(rho), Gbar(tau2), Gbar(tau3) | -1.729992890995, -0.033915978689, -1.096001375346 | 2e-16 | |
| G1 | 38.921450942492 | 1e-13 | 38.9215 |
| G2 | -5.804823586057 | 4e-13 | -5.80465 |
| G3 | -4.108746673751 | 4e-13 | -4.10858 |
| G4 | -5.170832070409 | 4e-13 | -5.17066 |
| G5 | 1.876819247043 | 8e-13 | 1.87682 |
| G6 | 0.636696128523 | 3e-16 | 0.636696 |
| G7 | 0.428798817689 | 5e-15 | 0.428799 |
| G8 | 0.928681920841 | 5e-13 | 0.928682 |
| sum G1..G8 | 27.708044726370 | 3e-12 | <= 27.7086 |
| H2^Wu | 0.019309846856 | 4e-18 | >= 0.019309 |

Quadrature error is clearly below 1e-10. The remaining uncertainty is about interpretation (below).

See `DIAGNOSTICS` at the end for the term-knockout study.

## Ambiguities and how they were resolved
1. **The second w term.** (6.4), (6.10) and (7.3) print `w(t1,t3,t2)` (that is,
   w(t,v,u)). Case (iv) of the proof of Prop. 6.1 (and Lemma 6.4) gives the condition
   "t2 <= v and 2 t1 <= 1-theta". This corresponds to
   psi(min{A(t3),B(t3),1-2t1}, (1+t2)/2), which is w(t2,t1,t3) and not w(t1,t3,t2).
   I used the printed version and also computed 'derived' and 'none' (second w term
   dropped). **All three give identical results to about 1e-12**, so the second w term
   never attains the maximum where f(s) != 1, and the ambiguity does not matter.
2. **vt_eps** in the first term of (7.5) and in G7 is not defined in the paper. Any value
   in [0.4, 1] gives F = 1 exactly (argument >= 87), so it does not matter. I read the G7
   term as F((vt_eps - t - u)/eps).
3. **mu vs mu_alpha.** I took mu = 0.210 (7.12) as the integration limit, and vt(t) uses its
   own kink at mu_0 = 25/107 (the min of three terms in (6.2), all three kept; the third
   term 1-3t/2 is inactive for t < 2/7).
4. **Typo in the formula for F.** The paper's formula F(s) = 2e^γ/s·[1+∫_2^{s-1} f] is a
   typo. The correct relation is sF(s) = 2e^γ + ∫_2^{s-1} f(t)dt, or equivalently
   2e^γ/s·[1+∫_2^{s-1} log(t-1)/t dt] for 3<=s<=5. I used the standard delay-differential
   definition given in the task.
5. **H^Wu step function.** Used exactly as printed, with breakpoints 2.0..3.0 and 0 outside [2,3].

## Comparison with the paper
* G1, G5, G6, G7, G8 and H2^Wu agree with all printed digits.
* G2, G3 and G4 are each lower than the paper by 1.7e-4. All three share G0. The Gbar
  values are consistent with the paper: G3-G2 and G4-G2 agree to the printed digits. So
  the difference is entirely in **G0**: -4.0748307 here, against -4.07466 implied by the
  paper.
* **G(mu) = 5.9006573 here exceeds the paper's bound G(mu) <= 5.90044 by 2.2e-4.**
* sum G = 27.7080447, which is 5.6e-4 *below* the paper's 27.7086, so the paper's bound
  on the sum holds.
* Net effect on (7.13): (sum G - H2^Wu + G(mu)·ΣI)/(5e^γ) changes by about
  (-5.6e-4 + 2.2e-4·0.18)/8.9 ≈ -6e-5. So 3.22899 would become about 3.22893 (smaller),
  and the theorem is unaffected.

## DIAGNOSTICS: term-knockout study (m=5; the m=5 values agree with m=10 to 1e-12)
This shows how much each term of vt(t,u,v) contributes. The table gives the change in
T when one term is removed. G0 = ... - T0, and G(mu) = ... - (TA+TB+TC) with
TC = T0|_{t>tau1} + T8 + TD.

| term dropped | dT0 | dTB | dTD |
|---|---|---|---|
| vt(t) | -2.2e-2 | 0 | -1.2e-2 |
| vt(u) | 0 | 0 | 0 |
| vt(t+u) | -1.4e-3 | -1.4e-3 | 0 |
| vt(t+u+v) | -8.7e-7 | -8.7e-7 | 0 |
| w(t,u,v) | -2.1e-6 | -1.4e-5 | -7.4e-4 |
| w(t,v,u) (2nd w, any reading) | 0 | 0 | 0 |
| psi(vt(t+v), t+2u+v) | -1.2e-2 | -9.4e-3 | -3.9e-4 |
| psi(vt(u+v), 2t+u+v) | -1.5e-2 | -1.1e-2 | -2.0e-3 |

To match the paper's G0, T0 would have to be 1.7e-4 *more negative*. To match its G(mu)
bound, the t in (tau1,mu) part of T would have to be 2.2e-4 *less negative*. No single
reading of a term gives both shifts, and the terms that matter are also tested by
G(tau1), G7 and G8, which agree with the paper. My best explanation is that the paper
has a numerical-integration inaccuracy of about 2e-4 in G0 and G(mu). Its integrands have
jump discontinuities (the psi cut-offs), which are hard for generic adaptive quadrature.
This is not proven.
