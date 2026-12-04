#!/usr/bin/env python3
"""Pilot data-consistency check of the printed trial data of Song-Yue arXiv:2612.03693v1
(claimed H_1 <= 176; status Claimed). Nothing here verifies the bound.

Input: `pdftotext -layout` output of the v1 PDF (SHA-256 6a1682b7...e46b0), path given as argv[1].
Parses App. C.6-C.10 (Lemmas C.14-C.18): the 22 signatures, the 26 knots, the 1452 dyadic
coefficients v_{a,sigma,j} (Lemmas C.15-C.17) and the two perturbation band tables (Lemma C.18).

Checks
 A. Parse: 22*22 rows (s,j), 3 (mantissa, exponent) pairs each = 1452 = 3*22*22 (Lemma 6.2);
    blocks of 462/462/528 (Lemmas C.15/C.16/C.17); no duplicates, no gaps; every token an integer
    (so every entry is an exact dyadic m*2^e); the worked example of Lemma C.15.
 B. Knots (Lemma C.14): 26 knots, nondecreasing => 22 cubic B-splines; last knot = S (Lemma 6.2);
    knot 324809441462533/344528493755500 equals a_C / rho* (a_C of Lemma C.18).
 C. Lemma 6.10: "230 distinct tuples theta" (sorted block sums of set partitions of sigma |_| tau
    over ordered signature pairs, Lemma 6.9) and "1150 cap and partition terms" = 5 caps * 230.
 D. Lemma 6.6: 1528139 zero atoms of 10*393178 (and 2403641 positive): compared with
    sum_{b>=1} c_{b-1} over the 10 sorted cap indices of Lemma C.14 (+141720, 177528 of Lemma 6.2).
    (Our reading: atom (j,b) is empty iff j < c_{b-1}.  Heuristic identification, exact match.)
 E. Lemma 6.10 implies N_plain = I38 / (I38/N_plain); N_plain = (h Z_plain)^38 with
    Z_plain = sum_{j<n} g((j+1/2)h)^2 (Lemma 6.2) is recomputed (mpmath, 40 digits) and compared
    with the interval implied by the two printed intervals.  This uses g, h, n only, NOT the
    coefficients.
 F. Perturbation tables: bands contiguous (u_i = l_{i+1}), increasing, row counts.
Negative controls for A-E.  No printed quantity that depends on the coefficient VALUES is
recomputed here (that needs the Lemma 6.9 contraction with Dickman cell masses; see notes).

usage: /usr/bin/python3 -I code/news/sy176_coeff_parse.py [pdftotext.txt] [--json out.json]
"""
import hashlib
import itertools
import json
import re
import sys
import time
from fractions import Fraction as Fr
from functools import lru_cache

T0 = time.time()
args = sys.argv[1:]
json_out = None
if "--json" in args:
    k = args.index("--json"); json_out = args[k + 1]; del args[k:k + 2]
path = args[0] if args else "/tmp/claude-sy176/txt/all.txt"
lines = open(path, encoding="utf-8").read().split("\n")

ok = True
def report(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))
def control(name, cond_should_fail):
    """negative control: the check must FAIL on corrupted input"""
    global ok
    ok &= (not cond_should_fail)
    print(("CTRL-OK  " if not cond_should_fail else "CTRL-BAD ") + name)

def find(pat, start=0):
    for i in range(start, len(lines)):
        if re.search(pat, lines[i]):
            return i
    raise SystemExit("marker not found: " + pat)

# ---------------------------------------------------------------- A. coefficients
iC15 = find(r"^Lemma C\.15 \(Dyadic data")
iC16 = find(r"^Lemma C\.16 \(Dyadic data", iC15)
iC17 = find(r"^Lemma C\.17 \(Dyadic data", iC16)
iC10 = find(r"^C\.10\s+The two perturbations", iC17)
ROW = re.compile(r"^\s*(\d+)\s+(\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s*$")

def parse_rows(lo, hi):
    out, odd = [], []
    for i in range(lo, hi):
        L = lines[i]
        m = ROW.match(L)
        if m:
            out.append(tuple(int(x) for x in m.groups()))
        elif re.match(r"^\s*\d+\s+\d+\s+-?\d", L):   # looks like a data row but did not parse
            odd.append((i + 1, L))
    return out, odd

rows, odd = parse_rows(iC15, iC10)
report("no unparsable data-like lines in C.15-C.17 region", not odd, str(odd[:3]))
report("row count 22*22 = 484", len(rows) == 484, "got %d" % len(rows))
keys = [(r[0], r[1]) for r in rows]
report("no duplicate (s,j)", len(set(keys)) == len(keys))
report("(s,j) covers exactly {0..21}x{0..21}", set(keys) == set(itertools.product(range(22), range(22))))
report("rows in table order (s, then j)", keys == sorted(keys))
ncoef = 3 * len(rows)
report("coefficient count 1452 = 3*22*22 (Lemma 6.2)", ncoef == 1452 == 3 * 22 * 22)

def block(lo, hi):  # rows whose s lies in [lo,hi]
    return 3 * sum(1 for r in rows if lo <= r[0] <= hi)
report("Lemma C.15: s=0..6 give 462", block(0, 6) == 462)
report("Lemma C.16: s=7..13 give 462", block(7, 13) == 462)
report("Lemma C.17: s=14..21 give 528", block(14, 21) == 528)
# physical location: s 0..6 rows before 'Lemma C.16' heading etc. (C.15 statement precedes its table)
pos = {}
for i in range(iC15, iC10):
    m = ROW.match(lines[i])
    if m: pos[(int(m.group(1)), int(m.group(2)))] = i
report("s=7..13 tables lie before Lemma C.16 statement and after s<=6 tables",
       all(pos[(s, j)] < iC16 for s in range(14) for j in range(22)))
report("s=14..21 tables lie between Lemma C.16 and Lemma C.17 statements",
       all(iC16 < pos[(s, j)] < iC17 for s in range(14, 22) for j in range(22)))

coef = {}
for r in rows:
    s, j = r[0], r[1]
    for a in range(3):
        coef[(a, s, j)] = (r[2 + 2 * a], r[3 + 2 * a])
val = {k: Fr(m) * Fr(2) ** e for k, (m, e) in coef.items()}
report("worked example: first entry = -1206650870225987*2^-45",
       coef[(0, 0, 0)] == (-1206650870225987, -45))
zeros = [k for k, (m, e) in coef.items() if m == 0]
report("zeros written as (0,0)", all(coef[k] == (0, 0) for k in zeros), "%d zero entries" % len(zeros))
maxm = max(abs(m) for m, e in coef.values())
nonodd = sum(1 for m, e in coef.values() if m != 0 and m % 2 == 0)
exps = [e for m, e in coef.values() if m != 0]
print("   info: max|m| = %d (< 2^53: %s); even nonzero mantissas: %d; exponents in [%d,%d]"
      % (maxm, maxm < 2 ** 53, nonodd, min(exps), max(exps)))
print("   info: every entry is m*2^e with integer m,e, hence an exact dyadic rational (by parse)")
canon = ";".join("%d,%d,%d:%d,%d" % (a, s, j, *coef[(a, s, j)]) for a in range(3) for s in range(22) for j in range(22))
sha = hashlib.sha256(canon.encode()).hexdigest()
print("   info: SHA-256 of canonical list 'a,s,j:m,e;...' (a=cap col 0..2) = " + sha)
print("   info: sum of all 1452 values = %.17g ; sum |v| = %.17g"
      % (float(sum(val.values())), float(sum(abs(v) for v in val.values()))))

# negative controls for A
r2 = rows[:100] + rows[101:]
control("drop one row -> count/coverage check fails",
        len(r2) == 484 and set((r[0], r[1]) for r in r2) == set(itertools.product(range(22), range(22))))
r3 = rows[:100] + [rows[99]] + rows[101:]
control("duplicate one row in place of another -> duplicate check fails",
        len(set((r[0], r[1]) for r in r3)) == len(r3))
bad = "               0 0 -1206650870225987 -45.5 -2413062584987635 -46 -603121253483115 -44"
control("non-integer exponent -> row rejected by strict integer parse", ROW.match(bad) is not None)
coef_p = dict(coef); m0, e0 = coef_p[(1, 5, 7)]; coef_p[(1, 5, 7)] = (m0 + 1, e0)
canon_p = ";".join("%d,%d,%d:%d,%d" % (a, s, j, *coef_p[(a, s, j)]) for a in range(3) for s in range(22) for j in range(22))
control("perturb one mantissa by 1 -> checksum differs (NB: no printed value-dependent quantity checked)",
        hashlib.sha256(canon_p.encode()).hexdigest() == sha)

# ---------------------------------------------------------------- signatures
iS = find(r"^\s*s\s+σ\s+s\s+σ", iC15)
sig = {}
for i in range(iS, iS + 20):
    for m in re.finditer(r"(\d+)\s+(∅|\([\d,\s]+\))", lines[i]):
        s = int(m.group(1)); t = m.group(2)
        sig[s] = () if t == "∅" else tuple(int(x) for x in re.findall(r"\d+", t))
report("22 signatures parsed (s=0..21)", sorted(sig) == list(range(22)))
report("signatures distinct partitions into parts >=2 of degree <= 8",
       len(set(sig.values())) == 22 and all(all(p >= 2 for p in t) and sum(t) <= 8 for t in sig.values()))
allp = set()
def partitions(n, mn=2):
    if n == 0: yield (); return
    for p in range(mn, n + 1):
        for q in partitions(n - p, p): yield (p,) + q
for d in range(0, 9): allp |= set(partitions(d))
report("signatures = ALL partitions of 0..8 into parts >= 2 (count 22)",
       set(tuple(sorted(t)) for t in sig.values()) == allp and len(allp) == 22)

# ---------------------------------------------------------------- B. knots
iK = find(r"Knot\s+Multiplicity", find(r"^Lemma C\.14"))
iKe = find(r"For consecutive knots", iK)
# knots are printed as stacked fractions: numerator line, denominator line (+ multiplicity)
nums = []
for i in range(iK, iKe):
    L = lines[i].strip()
    if re.fullmatch(r"\d+(\s+\d+)?", L):
        nums.append([int(x) for x in L.split()])
knots, k = [], 0
while k < len(nums):
    if len(nums[k]) == 1 and k + 1 < len(nums) and len(nums[k + 1]) == 2:
        knots.append((Fr(nums[k][0], nums[k + 1][0]), nums[k + 1][1])); k += 2
    elif len(nums[k]) == 1 and k + 1 < len(nums) and len(nums[k + 1]) == 1 and k + 2 < len(nums) and len(nums[k + 2]) == 1:
        knots.append((Fr(nums[k][0], nums[k + 1][0]), nums[k + 2][0])); k += 3
    else:
        print("   knot parse: skipped stray integer line %s (page number)" % nums[k]); k += 1
S = Fr(1379373467, 1312494500); N = 393216; n = N - 38; h = S / N
rho_star = Fr(2624989, 10 ** 7)
a_C = Fr(324809441462533, 1312495000000000)
kv = [x for x, mult in knots for _ in range(mult)]
print("   knots (value, multiplicity):", [(str(x), m) for x, m in knots])
report("26 knots with multiplicity => 22 cubic B-splines", len(kv) == 26 and len(kv) - 4 == 22)
report("knots nondecreasing", all(kv[i] <= kv[i + 1] for i in range(25)))
report("first knot 3/20 (mult 4), last knot = S (mult 4)", knots[0] == (Fr(3, 20), 4) and knots[-1] == (S, 4))
report("knot 324809441462533/344528493755500 = a_C / rho* exactly (a_C of Lemma C.18)",
       any(x == a_C / rho_star for x, _ in knots))
print("   info: knots in grid-index units x/h - 19 (spline argument (r+19)h):",
      [round(float(x / h - 19), 3) for x, _ in knots])
control("knot list missing one multiplicity -> 22-spline check fails", len(kv[:-1]) - 4 == 22)
ell = Fr(3155293372280045, 288230376151711744)
report("l38 denominator is 2^58 (dyadic)", 288230376151711744 == 2 ** 58, "l38 = %.17g" % float(ell))

# ---------------------------------------------------------------- C. 230 thetas
def setparts(lst):
    if not lst: yield []; return
    f, rest = lst[0], lst[1:]
    for p in setparts(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] + f] + p[i + 1:]
        yield p + [f]
@lru_cache(None)
def thetas(t):
    return frozenset(tuple(sorted(p)) for p in setparts(list(t)))
def theta_count(sigs):
    T = set()
    for a in sigs:
        for b in sigs:
            T |= thetas(tuple(sorted(a + b)))
    return len(T)
nth = theta_count(list(sig.values()))
report("Lemma 6.10: 230 distinct tuples theta", nth == 230, "computed %d" % nth)
caps_comp = {141720, 177528, 246256}; caps_out = {246256, 196608, 186253}
five = sorted({min(a, b) for a in caps_comp for b in caps_out})
report("Lemma 6.10: five caps 141720,177528,186253,196608,246256 = {min(c_a, c_out)}",
       five == [141720, 177528, 186253, 196608, 246256])
report("Lemma 6.10: 1150 cap and partition terms = 5*230", 5 * nth == 1150)
control("drop signature (2,2,2,2) -> theta count != 230", theta_count([t for t in sig.values() if t != (2, 2, 2, 2)]) == 230)

# ---------------------------------------------------------------- D. atoms
iT = find(r"Shell\s+D\s+rmin\s+rmax\s+m", find(r"^Lemma C\.14"))
shell = []
for i in range(iT + 1, iT + 16):
    m = re.match(r"^\s*(Outer|Base|Enlarged|Full|Subtraction)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$", lines[i])
    if m: shell.append((m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))))
report("Lemma C.14 shell table: 12 rows", len(shell) == 12)
for nm in ("Outer", "Base", "Enlarged", "Subtraction"):
    rr = [x for x in shell if x[0] == nm]
    report("shell %s: index ranges contiguous from 0" % nm,
           rr[0][2] == 0 and all(rr[i][3] + 1 == rr[i + 1][2] for i in range(len(rr) - 1)))
report("Outer shell ends at n-1 = 393177", [x for x in shell if x[0] == "Outer"][-1][3] == n - 1)
caps10 = sorted({x[4] for x in shell} | caps_comp)
mult4 = sorted(x for x, mult in knots if mult == 4)[1:]   # interior/right knots of multiplicity 4
outer = [x for x in shell if x[0] == "Outer"]
# (r+38)h <= knot  <=>  r <= floor(knot/h) - 38 ; the last knot S gives 393178 = n, capped at n-1 by 0 <= r < n
pred = [min(int(kk / h) - 38, n - 1) for kk in mult4]
report("Outer shell rmax = min(floor(knot/h) - 38, n-1) for the 3 right mult-4 knots (shell at (r+38)h)",
       [x[3] for x in outer] == pred, str(pred))
report("ten cap indices (Lemma 6.6: 10*393178 atoms)", len(caps10) == 10, str(caps10))
zero_atoms = sum(caps10[:-1])
report("Lemma 6.6: 1528139 zero atoms = sum of the 9 smallest caps (reading: (j,b) empty iff j < c_{b-1})",
       zero_atoms == 1528139, "computed %d" % zero_atoms)
report("Lemma 6.6: 2403641 + 1528139 = 10*393178", 2403641 + 1528139 == 10 * n)
control("use only 9 caps (drop 177542) -> zero-atom count != 1528139",
        sum(sorted(set(caps10) - {177542})[:-1]) == 1528139)

# ---------------------------------------------------------------- E. N_plain from Lemma 6.10
import mpmath as mp
mp.mp.dps = 40
def Zplain(nterms, offset=mp.mpf(1) / 2, hh=None):
    hh = mp.mpf(h.numerator) / h.denominator if hh is None else hh
    c1 = mp.mpf(2659) / 25000
    Z = mp.mpf(0)
    for j in range(nterms):
        t = (j + offset) * hh
        g = c1 / (1 + t / 100) + (1 - c1) / (1 + 709 * t / 4)
        Z += g * g
    return Z, hh
Z, hm = Zplain(n)
Np = (hm * Z) ** 38
I_lo, I_hi = mp.mpf("3.7800704617437516e-74"), mp.mpf("3.7800704617437561e-74")
q_lo, q_hi = mp.mpf("4.7986595980624831e-11"), mp.mpf("4.7986595980624888e-11")
Np_lo, Np_hi = I_lo / q_hi, I_hi / q_lo
print("   Z_plain = %s ; h Z_plain = %s ; N_plain = %s" % (mp.nstr(Z, 25), mp.nstr(hm * Z, 25), mp.nstr(Np, 20)))
print("   implied by (66) and I38 interval: N_plain in [%s, %s]" % (mp.nstr(Np_lo, 20), mp.nstr(Np_hi, 20)))
print("   computed/implied endpoints - 1: %s , %s" % (mp.nstr(Np / Np_lo - 1, 5), mp.nstr(Np / Np_hi - 1, 5)))
report("Lemma 6.10: (hZ_plain)^38 lies in printed I38 / printed (I38/N_plain)", Np_lo <= Np <= Np_hi)
Zb, _ = Zplain(N)
control("n = N instead of N-38 -> outside interval", Np_lo <= (hm * Zb) ** 38 <= Np_hi)
Zl, _ = Zplain(n, offset=mp.mpf(0))
control("left endpoints jh instead of midpoints -> outside interval", Np_lo <= (hm * Zl) ** 38 <= Np_hi)
Zr, _ = Zplain(n, hh=hm * (1 + mp.mpf(10) ** -15))
control("h perturbed by 1e-15 relative -> outside interval", Np_lo <= (hm * (1 + mp.mpf(10) ** -15) * Zr) ** 38 <= Np_hi)

# ---------------------------------------------------------------- F. perturbations
iC18 = find(r"^Lemma C\.18", iC10)
i2 = find(r"The second table specifies", iC18)
iC11 = find(r"^C\.11\s+Support rows", i2)
BR = re.compile(r"^\s*(\d+)\s+(\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s*$")
def bands(lo, hi):
    return [tuple(int(x) for x in BR.match(lines[i]).groups()) for i in range(lo, hi) if BR.match(lines[i])]
Gs, Gh = bands(iC18, i2), bands(i2, iC11)
print("   G_s: %d bands [%d, %d); G_h: %d bands [%d, %d)" % (len(Gs), Gs[0][0], Gs[-1][1], len(Gh), Gh[0][0], Gh[-1][1]))
for nm, B in (("G_s", Gs), ("G_h", Gh)):
    report("%s bands contiguous (u_i = l_{i+1}) and nonempty" % nm,
           all(B[i][1] == B[i + 1][0] for i in range(len(B) - 1)) and all(l < u for l, u, *_ in B))
    report("%s bands inside 0 <= r < n" % nm, B[0][0] >= 0 and B[-1][1] <= n)
outer_breaks = {x[3] + 1 for x in shell}
print("   info: shell breakpoints (rmax+1) that are G_h band endpoints:",
      sorted(outer_breaks & ({b[0] for b in Gh} | {b[1] for b in Gh})))
control("delete one G_h row -> contiguity fails",
        all(B2[i][1] == B2[i + 1][0] for B2 in [Gh[:10] + Gh[11:]] for i in range(len(B2) - 1)))

# ---------------------------------------------------------------- JSON
if json_out and ok:
    data = {
        "citation": "Song-Yue, arXiv:2612.03693v1 (324 pp.), App. C, Lemmas C.14-C.18 (PDF pp. 224-239); "
                    "transcribed by pdftotext -layout from PDF SHA-256 6a1682b7f33b62d9cdb73a2560a27c9bc43271be1c4ed6c7f0d1e786e35e46b0. "
                    "Data of a preprint whose claim (H_1 <= 176) is unverified (status: Claimed).",
        "convention": "coeffs[s][j][a] = [m, e] meaning m*2^e = v_{a,sigma_s,j} BEFORE multiplication by "
                      "38^(sum(sigma)-|sigma|); a = 0,1,2 <-> component caps 141720, 177528, 246256 (units of h); "
                      "j = cubic B-spline index on the knot vector below; spline argument (r+19)h.",
        "S": [S.numerator, S.denominator], "N": N, "k": 38, "rho_star": [rho_star.numerator, rho_star.denominator],
        "ell38": [ell.numerator, ell.denominator],
        "g": "g(t) = (2659/25000)/(1+t/100) + (1-2659/25000)/(1+709t/4)",
        "knots": [[x.numerator, x.denominator, mult] for x, mult in knots],
        "signatures": [list(sig[s]) for s in range(22)],
        "component_caps": [141720, 177528, 246256],
        "shells": [list(x) for x in shell],
        "canonical_sha256": sha,
        "coeffs": [[[list(coef[(a, s, j)]) for a in range(3)] for j in range(22)] for s in range(22)],
        "G_s": {"scale": "1.8965", "fragment_cap_physical": "140306*Delta", "bands_l_u_a_b_c": [list(b) for b in Gs]},
        "G_h": {"scale": "93/100", "a_C": [a_C.numerator, a_C.denominator],
                "xi_C": ["8846112955390255276843140923", "622754755532498559600000000000"],
                "bands_l_u_a_b_c": [list(b) for b in Gh]},
    }
    with open(json_out, "w") as f:
        json.dump(data, f, indent=None, separators=(",", ":"))
        f.write("\n")
    print("   wrote " + json_out)

print("ALL OK" if ok else "SOME CHECK FAILED", "(%.1f s)" % (time.time() - T0))
