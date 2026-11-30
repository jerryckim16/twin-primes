# Audit: LWW Section 6 (Prop. 6.1, proof of Theorem 2) route card (2026-11-30)

Target: notes/parity-attempts/2026-11-30-lww-s6-thm2.md, code/parity/lww_s6_thm2_check.py (.out).
Fresh-context adversarial audit. Source: LWW arXiv:2610.20242v2, SHA-256 re-computed
`7ac341311b4a648c32c2b23b3029e1f4a3202258b55614a33ba7e8282423d000` (matches); pp. 71-72 read from the page images
(every display); pp. 3-4 (Theorems 1, 2, the remarks after them) from pdftotext.

**Verdict: no error in LWW and none in the card. 0 errors, 0 gaps, 1 overstatement, 3 slips, 2 style.**

## Step-by-step re-derivation (all agree with the card)
- Local factors: l ∤ h: l² | p+h ⟺ p ≡ −h (mod l²), a reduced class, density 1/φ(l²) = 1/(l(l−1)). l | h: l² | p+h
  forces l | p, so p = l (finitely many). So no l = 2 factor for h = 2; A_2 = 2A_1. Correct.
- (6.2): μ²(n) = Σ_{d²|n} μ(d) needs n ≥ 1 (kept as p+h ≥ 1); p ∤ h implies (d, h) = 1. Correct. W1 (the "n + h ≥ 1"
  typo; LHS of (6.2) drops p+h ≥ 1 while RHS keeps it) confirmed on the image.
- (6.3): the image has absolute values. Σ_{d>y} ⌊N/d²⌋ ≤ N(1/d0 + 1/d0²) with d0 = ⌊y⌋+1 > y, so the card's
  N(1/y + 1/y²) is right; ×L at y = L^{B+2} gives x/L^{B+1}. Counting integers n ≤ x+|h| suffices. Correct.
- (6.4): modulus d² ≤ L^{2B+4}, class −h reduced since (d, h) = 1; SW with C = 2B+4. Correct. The SW sum includes
  primes p | h; card W2 notes it. W2's cost O_h(L^{B+2} log|h|) is loose but valid (actually O_h(1):
  Σ_{p|h} log p · #{d : d² | p+h}).
- (6.5): error L^{B+2} · xL^{−2B−4} = xL^{−B−2}; with (6.3) total ≪ xL^{−B−1}. Correct.
- (6.6): φ(d²) = dφ(d), d/φ(d) ≤ 2^{ω(d)} ≤ τ(d); Σ_{d>y} τ(d)/d² ≪ (log y)/y, log y = (B+2)log L. Correct.
- (6.7): multiplicative, absolutely convergent, Euler product ∏_{l∤h}(1 − 1/(l(l−1))); every factor ≥ 1/2, so A_h > 0.
- (6.8): partial summation with B = 2 gives A_2 li(x) + O(x/L³) (+ a constant); PNT gives (A_2+o(1))π(x). Correct.
- Sign identity 1_{μ(m)=κ} = (μ²(m) + κμ(m))/2: three cases, correct. Theorem 1 as stated on p. 3 is exactly
  Σ_{p≤x} μ(p+2) = o(π(x)), matching its use. The ratio statement (p. 4) needs A_2 > 0: card covers it.
- Intro's Σ Λ(n)μ²(n+2) ~ A_2 x vs Prop. 6.1 over primes: differ by O(√x log x). Card right that it is not a slip.

## Script
Re-ran `/usr/bin/python3 -I code/parity/lww_s6_thm2_check.py` (3.3 s): output identical to the .out except runtime;
23 PASS, 5/5 controls fail as expected, 0 unexpected. Controls are genuine: N1 (A_1), N4 (A_2 vs h = 1 data) and the
data they are compared with are computed; N2 = 6/π², N3 = (6/π²)/(3/4) are formula constants compared against the
sieved h = 2 data (margins 0.14, 0.06 > 0.05); N5 is evaluated on actual μ values (m < 100 only, but it fails there).
No PASS is a hard-coded boolean. Sieve, μ, φ, τ and the r² | m root table were read and are correct.

## Findings
- **O1 (overstatement, card line 9 and I1).** "the o(1) inherits Siegel's ineffectivity through I1": (6.8) needs
  only an o(x) error, which follows from PNT in APs for fixed moduli d² ≤ y² with y → ∞ slowly (effective), plus
  (6.3) and (6.6). Prop. 6.1 with arbitrary B is ineffective via SW, but Theorem 2's ineffectivity comes only from
  Theorem 1. Fix: "Theorem 2 has no effective rate because Theorem 1 does not (Siegel, through BV-type inputs);
  the SW use in Prop. 6.1 is ineffective but not needed for the o(1) in (6.8)."
- **S1 (slip).** Card I3 / "Inputs": Theorem 1 "carded ... in the Sessions 54-65 chain"; README says Sessions 53-65.
  Fix: 53-65.
- **S2 (slip).** S7 says the (B) data match A_h "to < 10^{−3}"; true for the printed values (max 4.9·10^{−4}), but
  the script's tolerance is 2·10^{−3}. Fix: say "observed < 10^{−3} (script tolerance 2·10^{−3})".
- **S3 (slip).** Statement section attributes the ratio statement (relative density 1/2) to p. 3; it is on p. 4.
- **T1 (style).** "p+2 prime is a set of density 0 inside it": true unconditionally, but give the reason (Brun/Selberg
  upper bound #{p ≤ x : p+2 prime} ≪ x/(log x)²).
- **T2 (style).** Check (D) "tail" is the sum over y < d ≤ 2·10^5 (truncated, a lower bound for the true tail); the
  .py docstring and card should say so. Harmless (the gap to (log y)/y is ≥ 2.4×).

## Overstatement check (requested)
The card does not claim Theorem 1 is verified (it is "carded", relative to listed inputs, open items named) and
says plainly that Theorem 2 concerns the sign of μ(p+2), not twin primes. Classification "proved here relative to
Theorem 1, SW, PNT" is accurate. [7, Thm 12.1] not opened (stated by the card); I1 in standard form is fine.

Conclusion: Section 6 is correct as printed up to the typos W1/W3; no error in LWW; the card needs only the
small fixes O1, S1-S3, T1-T2.
