# Audit: Pascadi theta = 0 recomputation (Session 97, commit 3d46572)

Fresh-context adversarial audit, 10 Dec 2026. Scope: the diff of `code/twinupper/lichtman2023_Gn.py`,
`code/twinupper/indep_pascadi/` (copy of `indep2023/`), and `code/twinupper/assemble_pascadi.py`, checked against Pascadi
arXiv:2505.00653v2 (5.7), (5.8), proof of Cor. 1.4 (p. 32), and Lichtman arXiv:2309.08522v1 (6.2), (6.4), (6.9), (6.10),
(7.1)-(7.13). Scratch checks: `/tmp/claude-0/-home-user-twin-primes/57862ee1-280c-5361-a857-808f72f7202d/scratchpad/audit/chk.py`
and `/tmp/claude-0/-home-user-twin-primes/57862ee1-280c-5361-a857-808f72f7202d/scratchpad/audit/qmc.py`.

**Verdict: holds, with gaps** (one open gap: Program 1 has not yet produced the 3-d terms; no errors found).

## Answers
(a) **Level.** At alpha = theta = 0, Lichtman (6.2) is min{(1+t)/2, 1-3t/2, 1-3t/2}, which is Pascadi (5.7)
min{(1+t)/2, (2-3t)/2}. Lichtman's w at theta = 0 is psi(min{(5-3t3)/8, (5-3t3)/8, 1-2t2}, (1+t1)/2), which is Pascadi's
w without the delta. The eight terms of (5.8) are the eight terms of (6.4), except that the sixth is w(t2,t1,t3) instead
of w(t1,t3,t2). Lichtman's own case (iv) (l23.txt ~1565-1572: "(1+t2)/2 <= theta <= min{..t3.., 1-2t1}") gives
w(t2,t1,t3), so Pascadi's correction is right. The balance point is mu_0 = (1-0)/(4-0) = 1/4, the "t1 <= 1/4" of Thm 5.4.
The 2delta in psi and in 1-2t2-2delta only moves boundaries by O(delta), a null set as delta -> 0. With (t,u,v) = (t1,t2,t3),
the code's `w(u,t,v)` = psi(min(lin(v), 1-2t), (1+u)/2) = Pascadi's w(t2,t1,t3). Both programs encode it correctly:
P1 `lichtman2023_Gn.py:61,119-122`, P2 `indep_pascadi/level.py:57` `w_affines(U_, V_, T_)`.
(b) **Parameters.** (7.12) is used unchanged (`lichtman2023_Gn.py:31`, `assemble_pascadi.py:17`), which is what Pascadi
says he did ("very closely follow ... [32, Sections 7.1 and 7.2]"). Nothing breaks at theta = 0:
mu = 0.210 <= mu_0 = 1/4; the case split in (7.5)/(7.6) is structural; every 1/eps-weighted F/f argument is >= 87
(`indep_pascadi/check_args.py` rerun, all variants); on (mu, rho), theta(t) >= 0.5875 >= 4/7, so H_{4/7}^Wu stays a
valid lower bound. Raising theta pointwise only increases the level, so it changes no reduction.
(c) **I_n.** (7.1) depends on rho, rho', tau1..tau3 and omega only, with no theta, so reusing the Session 96 I's is
legitimate.
(d) **Constant.** C = (sum G_n - H2Wu + G(mu) sum I_n)/(5e^gamma) is (7.10)/(7.13). Plugging in Lichtman's notebook inputs
reproduced 3.2289991 (S93). Pascadi's printed G's, with our H2Wu and G(mu) and the notebook I's, give 3.2025392, so his
3.20254 is internally consistent.

## Findings
1. **Gap.** The two programs cross-check only the 2-d parts so far (Gbar, J5, G6, J8, H2Wu agree to <= 1e-11). The
   R-terms (G1, G0 and so G2-G4, G5, G7, G8, G(mu)) currently come from Program 2 alone: `parts_pascadi_a/b.jsonl` are
   missing, and the P1 jobs (pids 869, 871, env `LICHTMAN_TH=0 LICHTMAN_W=derived` confirmed) are still running.
   Partial repair (this audit): I wrote an independent scrambled-Sobol QMC with a fresh level function written from
   (5.7)/(5.8) (`qmc.py`, 2^22 points, 2 seeds). It gives G1 = 38.89951-38.89954 at theta = 0, against P2's 38.8995204.
   The same code at theta = 7/32 gives 38.92146-38.92147, against the certified 38.9214509, which validates it.
2. **Gap / finding about the source.** Pascadi's G1 = 38.8989 is 6.2e-4 below our value. The QMC check above rules that
   value out, and the gap is far larger than his 6-digit rounding. G2-G4 are 1.6-1.7e-4 below ours, the same G0 offset that
   Lichtman's notebook shows at theta = 7/32 (S93 table), so it is likely the same NIntegrate defect. The net effect on C
   is +1.4e-5: our G's with the notebook I's give 3.2025529, and with the S96 I-interval 3.202665-3.202676. This stays
   below the stated 3.203. Record it as a float correction, not a certificate.
3. **Slip (finding, not a bug).** The w-correction makes no numerical difference. Over 2e5 random points of
   eps < v < u < t < mu, neither w(t2,t1,t3) nor the printed w(t1,t3,t2) ever strictly exceeds the other seven terms
   (`chk.py`). P2's 'printed' and 'derived' logs agree to <= 1e-15 for all seven triple integrals
   (`indep_pascadi/out_3d.jsonl`). The same was true at theta = 7/32 (S93). Any write-up should say "immaterial here".
4. **Code check, no bug found.** P1's `theta3` matches the fresh (5.8) formula exactly on 2e5 points. P1's
   `theta_segments` (derived branch) matches it to 2.2e-16 on 3000 (t,u,v). The P2 `X23` guard is correct: at theta = 0
   the 2nd and 3rd pieces of (6.2) coincide (1-1.5t), so the old formula is 0/0, and putting the break at MU0 = 1/4 is
   harmless (`indep_pascadi/level.py:127`).
5. **Style.** There are stale comments. `indep_pascadi/level.py:126` says "= 25/107" (it is 1/4 now).
   `indep_pascadi/twod.py:6` says "kinks of vt (25/107, 2/7)". `indep_pascadi/check_args.py:4` says "t <= 25/107"; the
   claim still holds at theta = 0, for t <= 1/4. The `lichtman2023_Gn.py:6,8` docstring cites `check_nb()`/`check_args()`,
   which do not exist in that file (pre-existing). In `assemble_pascadi.py:51` the variable `m` is unused.
6. **Gap (out of scope, carried over).** Wu's H_{4/7} table, Pascadi's Thm 5.4 and Lichtman's Prop. 7.1 remain
   Literature, not verified. Pascadi does not optimise the parameters: mu could rise to 1/4 at theta = 0. That is not an
   error.
