Verdict: holds (no errors or gaps that affect any enclosure; a few slips and style points below, none needing a rerun)

# Audit of certify_2D_2023.py and certify_I_2023.py (Session 96, fresh-context adversarial audit)

Scope: code/twinupper/certify_2D_2023.py (J5, G6, J8, H2Wu) and code/twinupper/certify_I_2023.py (I_9..I_15),
Lichtman arXiv:2309.08522v1 Sec. 7, theta = 7/32, alpha = 0, parameters (7.12). The audited scripts were not edited.
My own scripts are in the session scratchpad: a2d.py, om.py, chk_om.py, chk_nodes.py, indI.py.

## 1. certify_2D_2023.py

### Reductions (I redid the algebra)
- J5, G6: F((c-u)/rho')/(rho' t u) with F(s) = E/s gives E/(t u (c-u)). J8: F(c/u-1)/(t u^2) = E u/(c-u)/(t u^2)
  = E/(t u (c-u)). int du/(u(c-u)) = (1/c) log(u/(c-u)), valid while 0 < u < c. The three 1D formulas (lines 16-18)
  and g_J5 / g_G6J8 match.
- H2Wu: s = c/u - 1, ds = -c du/u^2. The range u in [eps, rho'] maps to s in [A, c/eps - 1] with A = c/rho' - 1.
  With H = h_k on (a_k, b_k] and F = E/s on [2,3]: int H F ds/c = (E/c) sum_k h_k log(b_k/max(a_k, A))_+. This needs
  c/eps - 1 >= 3, which is checked. g_H gives h_k log(b_k/A) + sum_{j>k} h_j log(b_j/a_j) when A is in [a_k, b_k]
  and the full sum when A <= 2. Both are correct. Pieces with A >= 3 would need P = 0, but they cannot occur because
  H_pieces raises unless A < 2 when no index matches. In fact A(mu) = 2.208 and A decreases in t.
- F(s) = 2e^gamma/s on (0,3] is the linear-sieve upper function. It agrees with sieve_functions.py, which the float
  programs use.
- H table: the 10 (a, b, h) triples are identical to lichtman2023_Gn.H47 (checked programmatically).

### checks()
For each t-strip, th_ball returns [min of the lower ends, min of the upper ends], which is a valid range for the min
of the lines. c = th - T overestimates the range, so the checks err on the safe side. s is decreasing in u, so the
extremes used are right: u = rho' and u = t for J5, u = rho' and u = tau1 for G6, u = rho' and u = tau1 for J8. With
my float values, smax is about 2.21 (J5, at t = mu), about 2.20 (G6 and J8), and smin is at least 1.5 (J5) and about
1.6 (G6 at tau3). All checks pass with margin.

### Pieces, lines and crossings
- Kinks: L0 = L1 at t = 0.233645 (active) and L0 = L2 at t = 0.25 (inactive, because L1 is lower there). L1 = L2 is
  at 0.2857, outside [mu, rho]. Splitting at the inactive kink does no harm. line_on picks L1 on both sides of it.
- H crossings t = (p - rho'(1+a))/(1-q) are right. The printed pieces are k = 2 on [0.21, 0.211968], k = 1 up to
  0.234433 (with the kink at 0.233645 inside), k = 0 up to 0.241011, then A < 2. I reproduced them with mpmath.
- Each piece's index is certified at the midpoint (strict inclusion) and at both endpoints. A is affine on each piece
  because the kinks are split points.

### Sliver handling
Each inexact split point x (radius at most 1e-45, enforced) is replaced by mid(x). On [mid(x), x] the formula may use
the wrong line or the wrong H-index. The error is at most 2 * sup|g| * rad(x). The code adds 4.04 * m * rad(x), where
m is the sup over all three lines and all eleven indices on a ball of radius 1e-30. That is sound, with a factor of 2
to spare.

### acb.integral
- The analytic flag is passed to every log that depends on t. The constant logs (full_above) are arb and need no
  flag. Division by a ball that contains 0 gives a non-finite value, so the integrator sees poles.
- The results are checked for finiteness and for an imaginary part containing 0.
- The domain ends mu, tau2, tau3 and rho are inexact arb balls (about 2^-200). I tested that python-flint 0.9.0's
  acb.integral carries endpoint radii into the result: int_0^1 1 with a = arb(0, 1e-10) gives radius 1.01e-10.
  Inexact endpoints are therefore handled rigorously.

### Independent check
I computed the original two-dimensional integrals in mpmath (30 digits). For J5, G6 and J8, u is integrated
numerically with F = E/s, without the closed form. For H2Wu I integrated directly over the u-intervals of each H step.
- J5 = 0.0396256389108359748152
- G6 = 0.636696128523338458523
- J8 = 0.0188301592924027544230
- H2Wu = 0.0193098468558704093277

All four lie inside the enclosures to every printed digit. Program 2 (indep2023/out_2d.json) agrees to about 2e-16.
Program 1 (parts2023.jsonl) is off by 2.6e-11 for G6 and 3.0e-11 for H2Wu. That is float-quadrature error in
Program 1, not a problem in the certificate.

### Issues
- slip, line 228: checks() is printed but not enforced. If it returned False, the enclosures would still be printed.
  It returns True, so nothing changes. Repair: `assert checks()` or raise.
- slip, lines 69-76 and 216-220: endpoint tolerances (1e-40 in line_on, 1e-35 in H_pieces) are not covered by an
  explicit error term. They are harmless: all pieces are longer than 1e-3 and the slopes of the lines differ by at
  least 0.37, so a wrong line cannot pass. Inside the tolerance the only misassignment is on the sliver already bounded
  (P(A) and th are continuous). The repair is one sentence in the docstring.
- style, lines 218/220 (and certify_I line 195): certification steps use `assert`, which `python -O` disables. Use
  `if not ...: raise`.
- style, lines 156/235: bounds pass through float(). Rounding to nearest could fall below the true bound by a factor
  of about 1e-16, which the factor 4 (only 2 needed) and the 1.01 absorb.

## 2. certify_I_2023.py

### Omega table (OmegaArb)
- s omega(s) = 1 + Om(s-1) for s >= 2. This follows from (s omega)' = omega(s-1) and 2 omega(2) = 1, which give
  1 + int_2^s omega(y-1) dy = 1 + Om(s-1).
- Delay equations: omega' = (omega(s-1) - omega(s))/s holds for every non-integer s > 1, including (1,2), where
  omega(s-1) = 0 gives -1/s^2. omega'' = (omega'(s-1) - 2 omega'(s))/s comes from differentiating
  s omega' + omega = omega(s-1). On (1,2) it gives 2/s^3, which is right.
- Trapezoid: the remainder -h^3/12 omega''(xi) is exact and has no sign issue, because d2[j] is a two-sided
  enclosure. omega is C^2 on each closed cell (one-sided at the ends), since the integers 1, 2, 3 are nodes for every N.
- Cell ranges: on cells >= 2N, wr = (1 + On[j-N] + [0,h] wr[j-N])/cell, which is valid because omega >= 0. It is then
  tightened by mean value, omega(s_j) + [0,h] omega'. The order of evaluation is valid: wn[j+1] and On[j+1-N] exist
  when they are used.
- _table: j is decreased until j/N <= lo is certain, and the cells run to floor(hi N) + 1, one more than needed. The
  Taylor form Om(x) = Om(s_j) + d omega(s_j) + d^2/2 omega'(xi) follows from the integral remainder
  int (x-y) omega'(y) dy with a non-negative weight. omega is absolutely continuous on [1, inf), so the jump of omega'
  at 2 is harmless. When d slightly includes negative values (s_j is not dyadic for N = 2000), d*d is still an
  enclosure.
- vals: when x straddles 1, it takes the hull with (0,0,0). That is correct for Om and omega. For omega' it leaves out
  the delta at 1, which matters only if a cell itself crosses X = 1 (see below).
- Pointwise check: I built an independent Buchstab function in mpmath (closed forms on [1,3], Chebyshev degree 60 on
  each later unit interval, 60 digits; omega(3) agrees with (1+log 2)/3 to 25 digits). OM.vals (N = 200) contained
  Om, omega and omega' at 33,660 sample points: random balls of radius 0 to 0.02 on [0.5, 6.9], and points within
  1e-6 and 1e-3 of every integer. There were 0 failures. The N = 2000 node values On and wn were all contained, with
  actual error at Om(6) of 2.7e-11 against a radius of 3.1e-11.

### u-integration and cells
- X = B/u - 1 and du/u^2 = -dX/B give [Om(Xa) - Om(Xb)]/B, where Xa >= Xb because X decreases in u. The integrand
  argument (1-t-u-v)/u is B/u - 1. B >= 0.45 > 0 everywhere. The largest Xa is about 4.1 (I12), below SMAX = 7.
- Cut lines: t = ulo and v = uhi fix the choice of ua and ub. t = v, t = uhi and v = ulo fix whether the u-range is
  empty. Xa = 1 and Xb = 1 are included for both choices of ua and ub. The forms A(...) encode
  1 - t - v - (k+1) ulo, 1 - (k+2)t - v, 1 - t - v - (k+1) uhi and 1 - t - (k+2)v, all correct.
- The exact vertex-sign assertion makes every form one-signed on the convex cell. So the structure read at the
  centroid holds on the whole cell, and zero cells are zero (empty u-range or Xa <= 1, which puts omega = 0 on the
  whole u-range).
- On a non-zero cell, Xa > 1 throughout and Xb stays on one side of 1. So G is C^1 on the cell, with second
  derivatives bounded almost everywhere (Om'' = omega' jumps only at X = 2).
- Hessian over the bounding box: the midpoint-rule remainder int_W int_0^1 (1-s)(p-c)^T Hess(c + s(p-c))(p-c) needs
  the Hessian only at points of W, because W is convex. The jet over the box uses the formula of W's structure. Its
  enclosure contains the formula's values at every point of W, where X is on a fixed side of 1. The missing delta lies
  on the box only where X crosses 1, never inside W. The bounding-box extension is therefore sound.
- Singular box evaluations come out non-finite and trigger a bisection. The cross term uses Cauchy-Schwarz:
  |int G_tv dt dv| <= sup|G_tv| sqrt(Mtt Mvv). J.tu is the full mixed partial (product rule checked), so the
  coefficient 1 is right.
- The (t,v) slots are used consistently: tj = J(T, 1, 0), vj = J(V, 0, 1), and poly_moments, bbox and bisect take the
  second coordinate as v.
- The domain matches lichtman_In.I3: t < u < v, with t in [tlo, thi], u in [ulo, min(uhi, v)] and the inner t-limit
  min(thi, u).

### Independent check of the I's
I wrote a separate float program on the reduced 2D form, using the mpmath-derived Om. It uses scipy quad, with
t-breakpoints at every structure line and v-breakpoints at all their pairwise and box intersections.

| n | independent value |
|---|---|
| 9 | 0.03302955523778505 |
| 10 | 0.024784925409061 |
| 11 | 0.008467029429730 |
| 12 | 0.016753526599941 |
| 13 | 0.056682755244937 |
| 14 | 0.026445921486523 |
| 15 | 0.013608829284748 |

The sum is 0.179772542692726. These agree with run23_In.log (P1) to about 1e-12. The tight N = 4000, 1e-6 runs
finished so far (I9, I12, I14, I15) contain these values, with |mid - mine| <= 3e-12 against radii of about 1e-9.

I also stressed the program:
- coarse run (N = 2000, budget 1e-4)
- N = 40, budget 1e-3
- N = 400, budget 0.5 (only 4 to 19 polygons per I)

All the enclosures contain the true values.

The notebook values (PrimeAPTwinTheta.nb) are rigorously excluded for I9, I12 and I14 (and for I10 by the coarse
run). The notebook is off by up to 2.4e-7, and its sum, 0.179772142537, is 4.0e-7 below the true sum. Use the
certified I's, not the notebook's.

### Issues
- style, line 195: certification by `assert` (see above).
- style, line 163: the mixed-partial bound passes through float with a 1.000001 margin. That is sound (NaN or inf
  give a non-finite rem and so a bisection), but an arb-native `abs(H.tu).upper()` would be cleaner.
- style, docstring item 3: "Xa = k, Xb = k (k = 1..5)". Only k = 1 is needed for validity. k = 2..5 only make the
  Hessian smaller (Om is C^1 across integers > 1). It is worth saying so, so that a later reader does not think KMAX
  must cover max Xa.

No errors and no gaps were found in either program.

## Repairs applied (main session, Session 96)
- Slip 1: certify_2D_2023.py now raises if checks() fails. Slip 2: docstring paragraph justifying the 1e-40 / 1e-35 endpoint tolerances (dyadic split points within 1e-45 of the exact points; the sliver is covered by sliver_bound). Style: certification asserts replaced by raises; KMAX note added to certify_I_2023.py. certify_2D_2023.out regenerated after the change (identical numbers).
