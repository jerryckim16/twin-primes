"""Song-Yue arXiv:2612.03693v1 (claims H_1 <= 176; status Claimed): Lemma 7.4 radial ceiling and the
Lemma 7.3 piece masses, by the exact 2^-256 contraction of code/news/sy176_eq66_check.py restricted to
radial index ranges.  Data consistency / sanity only; nothing here verifies the bound.

  ceiling  := int 1{r >= 352699} |F|^2 dnu^38 / I      (Lemma 7.4, p. 79; not printed in the paper)
  piece G1a := r in [352699, 376450] (outer cap 196608) ; G1b := [376451, 376488] ; G2 := [376451, 393177]
               (Lemma 7.3 piece table, p. 78), each / I.
Compared with Lemma 7.2's printed V = 0.000016238421666689 and its eight event rows (p. 77).

Run: /usr/bin/python3 -I code/news/sy176_radial_ceiling.py   (first run ~25 min, ~7 GB; cache in
$SY176_SCRATCH, default /tmp/claude-sy176/run, file moments_ext_P256.pkl)
"""
import os, sys, pickle, time
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:]]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sy176_eq66_check as M
import mpmath as mp

ok_all = True
def report(name, cond, extra=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (("  " + extra) if extra else ""), flush=True)

EXTRA = 376489            # end of the G1 second piece (376451-376488) is not a breakpoint of the eq. (66) run
segs = sorted(set(M.segments(M.n, M.h)))
cut = [s for s in segs if s[0] < EXTRA < s[1]]
assert len(cut) == 1
L0, U0 = cut[0]
segs = sorted([s for s in segs if s != cut[0]] + [(L0, EXTRA), (EXTRA, U0)])
print("segments: %d (eq. (66) segments + split at %d)" % (len(segs), EXTRA), flush=True)

SCR = os.environ.get("SY176_SCRATCH", "/tmp/claude-sy176/run")
os.makedirs(SCR, exist_ok=True)
mf = os.path.join(SCR, "moments_ext_P%d.pkl" % M.EXP)
t0 = time.time()
if os.path.exists(mf) and "--recompute" not in sys.argv:
    MOM, nconv = pickle.load(open(mf, "rb"))
else:
    MOM, nconv = M.exact_moments(segs)
    pickle.dump((MOM, nconv), open(mf, "wb"))
print("products: %d, %.0f s" % (nconv, time.time() - t0), flush=True)

def restricted(lo, hi):
    """contraction over segments with lo <= L and U-1 <= hi (segments never straddle the ranges used)."""
    sel = [i for i, (L, U) in enumerate(segs) if lo <= L and U - 1 <= hi]
    for i, (L, U) in enumerate(segs):
        if i not in sel:
            assert U - 1 < lo or L > hi, (L, U, lo, hi)
    MM = {c: {th: [mv if i in sel else [0] * len(mv) for i, mv in enumerate(v)] for th, v in MOM[c].items()}
          for c in MOM}
    val, ab, per, errb = M.exact_W_contract(MM, segs, M.D["coeffs"])
    return val, ab, errb

t1 = time.time()
tot, abt, ebt = restricted(0, M.n - 1)
mp.mp.dps = 40
# same normalisation correction as the eq. (66) script is a common factor and cancels in every ratio below;
# the absolute check against L uses it:
import numpy as np
from fractions import Fraction as Fr
_hh = np.longdouble(M.S.numerator) / np.longdouble(M.S.denominator) / np.longdouble(M.N)
_t = (np.arange(M.n, dtype=np.longdouble) + np.longdouble(0.5)) * _hh
_g = (np.longdouble(2659) / np.longdouble(25000)) / (1 + _t / np.longdouble(100)) + \
     (1 - np.longdouble(2659) / np.longdouble(25000)) / (1 + np.longdouble(709) * _t / np.longdouble(4))
_g2 = _g * _g
Z0ld = Fr(*_g2.sum(dtype=np.longdouble).as_integer_ratio()); Zex = sum(Fr(*v.as_integer_ratio()) for v in _g2)
corr = (mp.mpf(Z0ld.numerator) / Z0ld.denominator / (mp.mpf(Zex.numerator) / Zex.denominator)) ** 38
print("total (all r) = %s ; /L - 1 = %s" % (mp.nstr(tot * corr, 25), mp.nstr(tot * corr / M.L_IN - 1, 4)), flush=True)
report("control: split-segment total reproduces printed L to 1e-16", abs(tot * corr / M.L_IN - 1) < 1e-16)

V = mp.mpf("0.000016238421666689")
rows = {"G1 rank": "0.000000126109755807613602", "G2 rank": "0.000014341250845281609644",
        "G2 high": "0.000000528296626434587582", "G1 low": "0.000000343466223699730079",
        "G1a high": "0.000000000130470969899475", "G1b high": "0.000000000176805412382655",
        "G2 low <= 21/500": "0.000000068014532186504011", "G2 low > 21/500": "0.000000830976406896269148"}
rows = {k: mp.mpf(v) for k, v in rows.items()}
report("eight printed rows sum below printed V", mp.fsum(rows.values()) < V,
       "sum = %s" % mp.nstr(mp.fsum(rows.values()), 26))
G1rows = rows["G1 rank"] + rows["G1 low"] + rows["G1a high"] + rows["G1b high"]
G2rows = V - G1rows

res = {}
for name, lo, hi in [("ceiling r>=352699", 352699, M.n - 1), ("G1a piece 352699-376450", 352699, 376450),
                     ("G1b piece 376451-376488", 376451, 376488), ("G2 piece 376451-393177", 376451, 393177),
                     ("complement r<=352698", 0, 352698)]:
    v, ab, eb = restricted(lo, hi)
    res[name] = (v / tot, ab / abs(tot), eb / abs(tot))
    print("  %-26s mass/I = %s   (sum|WP|/I = %s, grid-rounding bound/I = %s)"
          % (name, mp.nstr(v / tot, 20), mp.nstr(ab / abs(tot), 5), mp.nstr(eb / abs(tot), 3)), flush=True)
c = res["ceiling r>=352699"][0]
report("additivity: ceiling = G1a + G2 pieces (to 1e-25)",
       abs(c - res["G1a piece 352699-376450"][0] - res["G2 piece 376451-393177"][0]) < mp.mpf(10) ** -25)
report("additivity: ceiling + complement = 1 (to 1e-25)", abs(c + res["complement r<=352698"][0] - 1) < mp.mpf(10) ** -25)
for k in res:
    report("mass of %s is positive (F^2 >= 0)" % k, res[k][0] > 0)
report("G1b piece contained in G2 piece (mass <=)", res["G1b piece 376451-376488"][0] <= res["G2 piece 376451-393177"][0])
print("  printed V = %s ; ceiling/V = %s" % (mp.nstr(V, 17), mp.nstr(c / V, 8)))
print("  G1 printed rows total = %s vs G1 pieces mass = %s (ratio %s)"
      % (mp.nstr(G1rows, 12), mp.nstr(res["G1a piece 352699-376450"][0] + res["G1b piece 376451-376488"][0], 12),
         mp.nstr(G1rows / (res["G1a piece 352699-376450"][0] + res["G1b piece 376451-376488"][0]), 6)))
print("  G2 printed rows total = %s vs G2 piece mass = %s (ratio %s)"
      % (mp.nstr(G2rows, 12), mp.nstr(res["G2 piece 376451-393177"][0], 12),
         mp.nstr(G2rows / res["G2 piece 376451-393177"][0], 6)))
print("  (informative, not a test of the paper: if a piece mass were below its printed rows, the trivial bound would beat them)")
print("ALL OK" if ok_all else "SOME FAIL", "(%.0f s contraction)" % (time.time() - t1))
