# Audit: the 2023 G's under Kim-Sarnak θ (pilot note §9, Session 93)

Fresh-context adversarial audit, 9 Dec 2026. Target: notes/twin-upper-lichtman-pilot.md §9. It claims that in
Lichtman arXiv:2309.08522v1 §7 the notebook's G₀ is low by 1.69e-4 and G(µ) high by 2.21e-4, and that (7.13) is
≥ 3.229050 rather than 3.2290. Sources read here: the paper PDF (curl from arxiv.org/pdf/2309.08522v1;
SHA-256 665693af…55b5, the same file as §9), §6 ((6.1)-(6.12)) and §7 ((7.1)-(7.13)), read in pdftotext. The
notebook arxiv.org/src/2309.08522v1/anc/PrimeAPTwinTheta.nb was fetched to /tmp, read as text and not run.

**Verdict: holds with repairs.** The G-table of §9 is right. My own code gives G(µ) = 5.90066 ± 1e-5 (three outer rules; see
the numbers below), so the notebook's 5.900437 and the printed bound G(µ) ≤ 5.90044 are wrong. G₀ agrees with both
programs to 6e-8. The final number "C ≥ 3.229050" is off by one unit in the last digit (F2). Also, the G
corrections by themselves *lower* C (F1). The move above 3.2290 comes entirely from the four-prime terms (§8).

## Findings
1. **Overstatement (framing).** §9 and its summary read as if the G-recomputation shows that 3.2290 is not
   reached. It does not. The G's alone take (7.13) from 3.2289991 to 3.2289359 (−6.3e-5). Most of this is from
   ΣG₁..G₈: the true value 27.708045 is below the printed bound 27.7086, which therefore holds. The only printed
   G-inequality that fails is G(µ) ≤ 5.90044. Its effect on C is just **+4.5e-6**
   (2.2e-4 × ΣI / 5e^γ). The "> 3.2290" conclusion rests wholly on the m = 1 four-prime terms of §3/§8
   (+1.72e-4 in ΣI). The note's own table does show this. But the headline "G-integrals off ⇒ C ≥ 3.229050"
   should read "G's corrected (net −6e-5); four-prime terms corrected (+1.14e-4); net C ≥ 3.229049".
2. **Slip (arithmetic, last digit).** I recomputed "C ≥ 3.229050" from parts2023.jsonl, run23_In.log and
   lichtman_delta_arb_2023.out. It is not a lower bound:
   - with the certified lower bound Σδ₁₆..₁₉ ≥ 1.074740039e-3 it gives **C = 3.2290492**;
   - 3.2290503 comes out only if the certified excess 1.7213e-4 is added to the notebook's *unrounded* I₁₆..I₂₁
     (9.04148e-4). But that excess was measured against the *printed, rounded* values (9.02610e-4).
   Repair: "C ≥ 3.229049" (margin 4.9e-5 over 3.2290). The upper end with the δ upper bound is 3.2290602, and
   the float midpoint 3.2290547 is confirmed. The same "3.229050" appears in notes/flags-for-jerry.md:10.
3. **Integrands, regions and level function: verified, no error.**
   - I re-transcribed (6.2), (6.4)/(7.3), w and ψ from the PDF. Program 1's `theta3`/`theta_segments` match term
     for term: ψ(ϑ(t+v), t+2u+v), ψ(ϑ(u+v), 2t+u+v), w(t,u,v) = ψ(min{…(v), 1−2u}, (1+t)/2), and w(t,v,u).
   - The regions in the Gn.py docstring match (7.5)-(7.9) exactly. Program 1 uses µ = 0.210 for the limits and
     µ₀ = 25/107 for the kink of ϑ, which is right ((7.2) uses µ_α).
   - The notebook, read in the source, uses **the same integrand** (cell 17): it omits 1−3t/2 and (5−3v)/8.
     Proved here that neither can bind. 1−3s/2 < the second branch of ϑ only for s > 2/7. There, ϑ(t) =
     (1+t)/2 > 4/7 already dominates both ϑ(s) readings, since s ≤ 3t; the same holds for t+u, t+v and u+v. Also
     (5−3x)/8 is the smaller branch of w only for x > 1/7, and then w = 0 under both readings, because
     (1+t)/2 > 4/7 > both branches.
   - So the programs and the notebook integrate the identical function over identical regions. A *shared
     misreading* cannot explain the 1e-4 gaps; they are numerical (NIntegrate, default PrecisionGoal).
4. **Exact reductions: all proved here (gap closed).** I proved each one by hand, writing f = 1 − (1−f) and
   ∫_ε^u v⁻²dv = 1/ε − 1/u:
   - G(c) = 1/c + R(c), G₀ = −log(µ/ρ′)/ρ′ + R₀, Ḡ(c) = −log(c/µ)/ρ′ + ∫∫(F−1)/(tu²);
   - G₅ = A²/(2ρ′) + J₅ + R₅, G₇ = A₇/ρ′ − 1/ρ′ + 1/τ₁ + R₇, G₈ = a(1/ρ′ − 1/τ₁) + J₈ + R₈.
   - Every 1/ε-weighted argument is ≥ (0.5 − 0.105 − 0.21)/0.002 ≈ 92, because ϑ(t,u,v) ≥ (1+t)/2. So F = f = 1
     there to < 1e-14.
   - The assembly in lichtman2023_assemble.py matches (7.4) and (7.10): G₁ = 4G(ρ′)+G(τ₁), G₂..₄ = G₀ + Ḡ(ρ, τ₂,
     τ₃), with −H₂^Wu and the factor 1/(5e^γ).
5. **Independence: adequate, with one caveat (gap, minor).** Program 2 (indep2023/) has a different engine (plane
   arrangement, explicit vertex breakpoints, its own Chebyshev F, f) and imports nothing from Program 1.
   - Caveat: both programs were written in the same session, from the same paper, and with the same reduction
     idea. Their agreement to 1e-12 therefore tests the code, not the transcription.
   - My transcription (from the PDF) and the notebook's (Lichtman's own) agree with theirs (F3), which closes that.
6. **Paper-side observation (outside §9's claim; possible misprint, already noted in §9).** The derivation of
   case (iv) gives w(t₂,t₁,t₃), not the printed w(t₁,t₃,t₂).
   - Proved here: w(t₂,t₁,t₃) ≤ max(ϑ(t₁), w(t₁,t₂,t₃)) always, so the derived term never binds.
   - Program 2 finds that the printed term never binds either (1e-12). Harmless for the numbers.
7. **Style.** §9 labels the notebook gap a "probable cause" (ψ jumps). My runs (below) show a further trap: the
   u-integrand has a **kink at u = µ₀ − t** (ϑ(t+u) peaks for all v at once). Generic composite rules converge
   badly across it. This supports the hypothesis but does not prove it.

## Independent numbers (own code; nothing from the repo imported except for a one-off F, f comparison)
- `code/twinupper/audit2023/sieve_audit.py`: own F, f (DDE, Chebyshev per unit interval). It agrees with
  f(3), f(4) in closed form to 2e-16 and with the repo's sieve_functions to 3e-15.
- `R_audit.py`: own transcription of ϑ(t,u,v). The inner v-integral uses a state signature on a 1500-point log
  grid, vectorised bisection to every state change, and 16-point Gauss-Legendre per piece. It agrees with a
  4·10⁶-point trapezoid to 1e-8 at 4 test points.
- Outer integration and results:

| run (cd code/twinupper/audit2023; OMP_NUM_THREADS=1) | R | G | repo (P1 = P2) | notebook |
|---|---|---|---|---|
| `python3 run_gl.py Rmu 12 12` (GL 12×12 panels, no u-breaks) | 1.1387543 | G(µ) 5.9006591 | 5.9006573 | 5.9004365 |
| `python3 run_gl.py Rmu 24 24` | 1.1387427 | G(µ) 5.9006475 | | |
| `python3 -W ignore run_q.py 12` (u: quad with break at µ₀−t) | 1.1387620 | G(µ) 5.9006667 | | |
| `python3 run_gl.py R0 12 12` | 0.2609675 | G₀ −4.0748306 | −4.0748307 | −4.0746618 |

- **G(µ).** My three outer rules scatter by ±1e-5 around **5.900657**: 5.900659, 5.900647 and 5.900667, all
  within 1e-5 of the programs' value. The notebook's 5.900437 lies 2.1e-4 below all three, about 20 times the
  scatter. So **5.900657 is right and 5.900437 is wrong**; the printed bound G(µ) ≤ 5.90044 is false. The 1e-6
  target was **not reached**. The outer (t,u) integrands have kinks: one is u = µ₀ − t, and others in t were not
  located. With composite rules that do not split at them, convergence is erratic at the 1e-5 level. A 24-panel
  run_q was killed for time.
- **G₀.** It agrees with P1 = P2 to 6e-8, and the notebook is 1.69e-4 high (that is, the notebook's G₀ is less
  negative). Confirmed.
- **Constant.** (7.13) recomputed from the repo parts by a one-off python one-liner: 3.2289991 (notebook inputs),
  3.2289359 (our G's), 3.2290492 / 3.2290547 / 3.2290602 (certified low / midpoint / high four-prime terms).

## Not checked
- The analytic inputs: Prop. 6.6, the Kim-Sarnak θ and the Wu H-table (Literature).
- Whether (7.10) is the right inequality, and the m = 1 four-prime analysis of §3/§8 (audited in S91/S92; here I
  only re-did the arithmetic).
- I₉..I₁₅ (I used run23_In.log as given). G₁, G₂..G₈ other than via G₀, H₂^Wu, and Ḡ.
- The notebook was not run (no Mathematica), so the NIntegrate-error explanation remains a hypothesis.
- Nothing is interval-certified.
- Compute used: about 80 core-minutes, above the 60-minute budget. Most of it went on two scipy-nquad attempts at
  tol 1e-10, which I killed because they would not finish in time.
