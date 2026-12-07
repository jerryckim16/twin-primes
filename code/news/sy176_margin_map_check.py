#!/usr/bin/env python3
"""Arithmetic checks for the Section 7 margin map of Song-Yue, arXiv:2612.03693v1 (claims H_1 <= 176; status
Claimed).  Companion of notes/sy176-margin-map.md.  Data and reading only: every input below is a number printed
in the PDF (SHA-256 6a1682b7...e46b0; printed page = PDF page), taken from `pdftotext -layout` (scalars typed by
hand; the four Lemma D.36 tables on pp. 322-323 pasted programmatically from the extracted text).
Nothing here recomputes an integral; it re-adds, re-rounds and re-substitutes printed numbers in exact rational
arithmetic (fractions.Fraction) or mpmath at 60 digits, and reports finite-difference sensitivities (Heuristic).

usage:  python3 -I code/news/sy176_margin_map_check.py        (stdlib + mpmath; < 5 s)
"""
from fractions import Fraction as Fr
import math
import mpmath as mp

mp.mp.dps = 60
F = lambda s: Fr(str(s))
ok = True
def rep(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))
def info(name, extra):
    print("INFO " + name + "  " + extra)
mpf_ = lambda x: mp.mpf(x.numerator) / x.denominator
def e(x, n=6):
    return mp.nstr(mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else x, n)

rho = Fr(2624989, 10**7)                      # rho_* (Def 3.24, p. 27)
kappa = Fr(46653544162031, 5 * 10**17)        # kappa (Def 3.24 p. 27; Lemma B.20/B.24 pp. 202-206)
R38 = Fr(3926265, 10**6)                      # Lemma 6.19, p. 65
Kstar = Fr(1097, 500)
l38 = Fr(3155293372280045, 2**58)             # eq. (58) context, p. 51
S = Fr(1379373467, 1312494500); N = 393216; h = S / N

print("== A. Lemma 7.2 (p. 77): outer removed mass V ==")
grp = ["0.00000000224208340550908035", "0.00000000010279588220777998", "0.00000000107747863311451183",
       "0.00000001163426300761647500", "0.00000002062129670874126196", "0.00000006560604498934095913",
       "0.00000018882832860305984051", "0.00000027262113629783314196", "0.00000026824297936884609699"]
sg = sum(map(F, grp))
rep("9 G2-low group rows sum to printed 0.00000083097640689626914771", sg == F("0.00000083097640689626914771"))
ev = dict(G1rank="0.000000126109755807613602", G2rank="0.000014341250845281609644",
          G2high="0.000000528296626434587582", G1low="0.000000343466223699730079",
          G1ahigh="0.000000000130470969899475", G1bhigh="0.000000000176805412382655",
          G2low_a="0.000000068014532186504011", G2low_b="0.000000830976406896269148")
ev = {k: F(v) for k, v in ev.items()}
sev = sum(ev.values())
rep("8 event rows sum to printed 0.000016238421666688596196", sev == F("0.000016238421666688596196"))
V = F("0.000016238421666689")
rep("sum < V = 0.000016238421666689", sev < V, "slack %s" % e(V - sev, 3))
info("largest event G2 rank share of V", e(ev["G2rank"] / V, 6))
# Lemma D.36 (p. 317) group ceilings g1,g0,gr (units 1e-30) = 'appropriate disjoint ceilings of Lemma 7.2'
g1 = ev["G1rank"] + ev["G1low"] + ev["G1ahigh"] + ev["G1bhigh"]
g0 = ev["G2high"] + ev["G2low_a"] + ev["G2low_b"]
gr = ev["G2rank"]
# Lemma 7.2 rows are rounded UP to 24 dp; D.36 prints the group sums at 30 dp, so expect 0 <= rows - D.36 < k*1e-24
for nm, gs, k, pr in [("g1 (G1 rank+low+high a,b)", g1, 4, 469883255889625809274395),
                      ("g0 (G2 high + both G2 lows)", g0, 3, 1427287565517360740209329),
                      ("gr (G2 rank)", gr, 1, 14341250845281609643290234)]:
    d_ = gs - Fr(pr, 10**30)
    rep("D.36 %s = %se-30 matches Lemma 7.2 rows up to their 24-dp rounding" % (nm, pr), 0 <= d_ < Fr(k, 10**24), "rows-D.36 = %s" % e(d_, 3))
rep("D.36: gr lies in (7V/8, 15V/16], so min(g,v_i)=g for i=4,5 (explains equal S^h columns 4,5)",
    Fr(7, 8) * V < Fr(14341250845281609643290234, 10**30) <= Fr(15, 16) * V)

# Lemma D.7 (p. 261): class masses m_C used in the projection charges C_F,i, C_G,i are the Lemma 7.2 rows
G = [F(x) for x in grp]
d7 = [("G2 rank", gr, 14341250845282), ("G2 low 43-45", G[5], 65606044990), ("G2 low 46-48", G[6], 188828328604),
      ("G2 high and low 49-52", ev["G2high"] + G[7] + G[8], 1069160742102), ("G1 rank", ev["G1rank"], 126109755808),
      ("G1 low", ev["G1low"], 343466223700), ("G2 low through 21/500", ev["G2low_a"], 68014532187),
      ("G2 low 0-29", G[0] + G[1], 2344879288), ("G2 low 30-42", G[2] + G[3] + G[4], 33333038350),
      ("G1 high", ev["G1ahigh"] + ev["G1bhigh"], 307276383), ("G1 all (hered.)", g1, 469883255890),
      ("G2 high and low 0-52 (hered.)", ev["G2high"] + ev["G2low_b"], 1359273033331)]
for nm, val, pr in d7:
    rep("D.7 ceil(1e18 m_C) for %s = %d from Lemma 7.2 rows" % (nm, pr), math.ceil(val * 10**18) == pr)
KG2 = Fr(6186797315704, 10**15); mG2 = Fr(14341250845282, 10**18)
info("D.6/D.7 sensitivity of C_F to the G2-rank mass (Heuristic, sqrt branch)", "dC_F/dm = K/(2 sqrt m) = %s; "
     "p0 carries -2 C_F" % mp.nstr(mpf_(KG2) / (2 * mp.sqrt(mpf_(mG2))), 5))
print("== B. Lemmas 7.31-7.36 (pp. 105-112): inner deletion rows ==")
L731 = F("0.0000000125993074673453") + F("0.0000132867087881329478")
rep("L7.31 two ranges sum < 0.000013299308095601 (111)", L731 < F("0.000013299308095601"), "sum=%s" % e(L731, 20))
L732 = F("0.0000000001079099449763") + F("0.0000000743906335401371")
rep("L7.32 sum < 37249271743/(5e17) = 0.000000074498543486 (112)", L732 < Fr(37249271743, 5 * 10**17)
    and Fr(37249271743, 5 * 10**17) == F("0.000000074498543486"))
L734 = F("0.0000000166858779616196") + F("0.0000004218362890922274") + F("0.0000006274034324564578")
rep("L7.34 three rows sum < 0.000001065925599511", L734 < F("0.000001065925599511"), "sum=%s" % e(L734, 20))
high = dict(G3="0.000000001134642", G4="0.000001823079606", G5="0.000000085274201", G6="0.000006533876105",
            C="0.000000016869643")
rank = dict(G3="0.000000708892632", G4="0.000006100355868", G5="0.000007879338714", G6="0.000016646529423",
            C="0.000003788359458")
high = {k: F(v) for k, v in high.items()}; rank = {k: F(v) for k, v in rank.items()}
sh, sr = sum(high.values()), sum(rank.values())
info("L7.33 displayed high rows sum", "%s (text: exact sum < 0.000008460234196; rows rounded up, so "
     "consistent only if total rounding-up >= %s)" % (e(sh, 16), e(sh - F("0.000008460234196"), 3)))
info("L7.33 displayed rank rows sum", "%s (text: exact sum < 0.000035123476092; needs rounding-up >= %s)"
     % (e(sr, 16), e(sr - F("0.000035123476092"), 3)))
rep("L7.33 displayed-row excesses are each < 5 rows x 1e-15 (possible from row rounding)",
    sh - F("0.000008460234196") < Fr(5, 10**15) and sr - F("0.000035123476092") < Fr(5, 10**15))
b14 = F("3.056e-15") + F("1.6979e-23")
rep("L7.14 first-bin terms: rho*/135*1.5712e-12 ~ 3.056e-15 and rho**6.468e-23 ~ 1.6979e-23",
    abs(rho / 135 * F("1.571200e-12") - F("3.056e-15")) < F("1e-18") and abs(rho * F("6.4680e-23") - F("1.6979e-23")) < F("1e-26"))
bcov_need = F("0.000008460234199") - F("0.000008460234196")
info("L7.33 b_covered = high + first bins", "needs exact high sum < %s; printed bound only gives < %s"
     % (e(F("0.000008460234199") - b14, 16), "0.000008460234196 (+3.056e-15 = 0.000008460234199056)"))
G6aff = [218083649474289, 652927110376236, 223437189732824, 357931459619527, 212244607854574, 28925209888]
sG6 = Fr(sum(G6aff), 10**20)
rep("L7.33 six affine G6 rank integers x1e-20 sum < 0.000016646529423", sG6 < F("0.000016646529423"), "sum=%s" % e(sG6, 16))
info("L7.33 G6 rank: affine vs constant hull", "0.000016646529423 replaces 0.000099195417023 (diff %s)"
     % e(F("0.000099195417023") - F("0.000016646529423"), 6))
borig = F("0.000008460234196") + F("0.000035123476092") + Fr(37249271743, 5 * 10**17) + F("0.000013299308095601") + F("0.000001065925599511")
rep("L7.36 b_original: high(<..196)+rank(<..092)+G4low+G6low+L7.34 < 0.000058023442527",
    borig < F("0.000058023442527"), "sum of printed bounds=%s slack %s" % (e(borig, 18), e(F("0.000058023442527") - borig, 3)))
borig2 = borig - F("0.000008460234196") + F("0.000008460234199")
info("L7.36 if b_covered (..199) were used instead of high only", "%s (> bound by %s; text says first bins are "
     "inside the group lows, so ..196 is the right input)" % (e(borig2, 18), e(borig2 - F("0.000058023442527"), 3)))
UC = F("0.000004432632532274631000")
rep("L7.35 bC = C high + C rank + C low ~ 0.0000044326325322746",
    abs(high["C"] + rank["C"] + F("0.0000006274034324564578") - UC) < Fr(3, 10**15),
    "displayed rows give %s" % e(high["C"] + rank["C"] + F("0.0000006274034324564578"), 20))

print("== C. Lemma D.31 (p. 311): which Sec. 7 rows enter the final ratio ==")
fo135 = F(".000000001134642") + F(".000000708892632") + F(".000000016685877962") + F(".000001823079606") \
    + F(".000006100355868") + F(".000000074498543486")
fn = F(".000000085274201") + F(".000006533876105") + F(".000007879338714") + F(".000016646529423") \
    + F(".000000421836289093") + F(".000013299308095601")
rep("fo/135 terms = L7.33 G3,G4 high+rank, L7.34 G3 low (rounded up), L7.32 G4 low",
    F(".000000016685877962") >= F("0.0000000166858779616196") and F(".000000016685877962") - F("0.0000000166858779616196") < F("1e-18"))
rep("fn terms = L7.33 G5,G6 high+rank, L7.34 G5 low (rounded up), L7.31 G6 low",
    F(".000000421836289093") >= F("0.0000004218362890922274") and F(".000000421836289093") - F("0.0000004218362890922274") < F("1e-18"))
info("fo/135, fo, fn", "%s, %s, %s" % (e(fo135, 12), e(135 * fo135, 12), e(fn, 12)))
info("C (subtraction) rows of L7.33-7.35 are NOT in fo/fn", "C high+rank+low = %s" % e(UC, 8))
# Un = s(fn) + b s(gn), s(y) = ceil(1e18 sqrt y)/1e18 ; p0 contains -Un^2
b = Fr(93, 100)
gn = Fr(452804311758783793, 10**24); go = Fr(181932946510236705, 10**24); g = Fr(193125219761527292, 10**24)
sfn, sgn = mp.sqrt(mp.mpf(fn.numerator) / fn.denominator), mp.sqrt(mp.mpf(gn.numerator) / gn.denominator)
Un2 = (sfn + mp.mpf(0.93) * sgn) ** 2
dUn2 = 1 + mp.mpf(0.93) * sgn / sfn          # d(Un^2)/d(fn)
info("Un^2 = (s(fn)+b s(gn))^2 (charged in every p0,i)", "%s ; d(Un^2)/dfn = %s" % (mp.nstr(Un2, 10), mp.nstr(dUn2, 6)))

print("== D. Lemma 4.2 / D.35 / Thm D.1 / Thm 4.1 (pp. 36-37, 256, 320-321) ==")
p0 = [9116365875675627517, 9116261647766760386, 9116216978114910111, 9116195964633083831, 9116176681711723122]
A = [475468015625130, 484332552375600, 488212186836352, 490049707204028, 491828053485566]
D = [917428246400466, 917420127189632, 917416067584216, 917414037781507, 917413022880153]
J = [5579662513408078, 5579569883098013, 5579528713631295, 5579509081710748, 5579490001289266]
H = [170031348708, 167852489662, 166942785178, 166814953369, 166736357104]
num42 = ["0.917433828231241342", "0.917422020404673611", "0.917416990528983941", "0.917414925469108533", "0.917413077334914134"]
den42 = ["0.917428246400466", "0.917420127189632", "0.917416067584216", "0.917414037781507", "0.917413022880153"]
qD1 = [1000006084215084, 1000002063629285, 1000001006026382, 1000000967597578, 1000000059356865]
fr = [Fr(1, 2), Fr(3, 4), Fr(7, 8), Fr(15, 16), Fr(1)]
corr = F("-0.082571753599534899")
Nn = []; Ss = []; marg = []
for i in range(5):
    Nint = p0[i] + A[i] + 10 * J[i] + 10**4 * H[i]
    Si = Fr(Nint, 10**19); Di = Fr(D[i], 10**15)
    Nn.append(Nint); Ss.append(Si)
    rep("row %d: p0+A+J+H = Lemma 4.2 numerator (rounded down at 1e-18)" % (i + 1),
        Fr(math.floor(Si * 10**18), 10**18) == F(num42[i]), "S=%s" % e(Si, 20))
    rep("row %d: D_i = Lemma 4.2 denominator" % (i + 1), Di == F(den42[i]))
    vprev = (fr[i - 1] if i else Fr(0)) * V
    Dcalc = Fr(math.ceil((1 - vprev + corr) * 10**15), 10**15)
    rep("row %d: D_i = ceil15(1 - v_{i-1} - 0.082571753599534899)" % (i + 1), Dcalc == Di)
    rep("row %d: floor(1e11 N/d) = Thm D.1 integer %d" % (i + 1, qD1[i]), (10**11 * Nint) // D[i] == qD1[i])
    marg.append(Si - Di)
r5 = F(num42[4]) / F(den42[4])
rep("Thm 4.1: 0.917413077334914134/0.917413022880153 > 1.000000059356864", r5 > F("1.000000059356864"),
    "ratio-1 = %s" % e(r5 - 1, 10))
for i in range(5):
    info("row %d (v<=%s V) absolute margin S-D" % (i + 1, fr[i]), "%s  relative %s" % (e(marg[i], 6), e(marg[i] / Fr(D[i], 10**15), 6)))
# Heuristic: finite-difference slopes in v of the printed rows (numerator evaluated at v_i, denominator at v_{i-1})
vi = [f * V for f in fr]
for i in range(1, 5):
    dv = vi[i] - vi[i - 1]
    info("slope dS/dv between rows %d,%d" % (i, i + 1), "%s ; dp0/dv %s ; dA/dv %s ; dJ/dv %s ; dH/dv %s" % (
        e((Ss[i] - Ss[i - 1]) / dv, 5), e(Fr(p0[i] - p0[i - 1], 10**19) / dv, 5), e(Fr(A[i] - A[i - 1], 10**19) / dv, 5),
        e(Fr(J[i] - J[i - 1], 10**18) / dv, 5), e(Fr(H[i] - H[i - 1], 10**15) / dv, 5)))
slope = (Ss[4] - Ss[3]) / (vi[4] - vi[3])
info("row 5 margin if D used v=V instead of v_4=15V/16 (Heuristic)", "%s (= margin + V/16)" % e(marg[4] + V / 16, 6))
# row-5 margin as function of V (both endpoints scale): S5(V') ~ S5 + slope*(V'-V), D5 = 1-15V'/16+corr
dV = marg[4] / (-slope - Fr(15, 16))
info("V' at which row 5 margin vanishes, holding the 5-interval scheme (Heuristic, linear)",
     "V + %s (relative +%s)" % (e(dV, 4), e(dV / V, 4)))
info("tolerance of row 5 to an error in fn (Heuristic)", "dfn = %s (relative %s of fn)" % (
     mp.nstr(mp.mpf(marg[4].numerator) / marg[4].denominator / dUn2, 4),
     mp.nstr(mp.mpf(marg[4].numerator) / marg[4].denominator / dUn2 / (mp.mpf(fn.numerator) / fn.denominator), 4)))
J5 = Fr(J[4], 10**18); H5 = Fr(H[4], 10**15); A5 = Fr(A[4], 10**19); P5 = Fr(p0[4], 10**19)
info("row 5 components / margin", "p0 %s, A %s, J %s, H %s; margin %s" % (e(P5, 12), e(A5, 8), e(J5, 10), e(H5, 8), e(marg[4], 6)))
info("relative tolerance on each credit (margin/credit)", "A: %s  J: %s  H: %s" % (e(marg[4] / A5, 4), e(marg[4] / J5, 4), e(marg[4] / H5, 4)))

print("== E. Lemma 7.37 (p. 112-113): u, uC, capped k, four score rows ==")
Kt = F("2.187439558730"); rT = F("0.997508051832530206")
U0 = borig  # proxy: exact original-cover sum not printed; use printed bound
k0 = F("0.000093307088324062")
for name, k, uprt, uCprt in [("Original", k0, "0.000058010188185", "0.000004419378190707"),
                             ("Capped", F("0.000093763992699531"), "0.000058031828912", "0.000004441018917778")]:
    c = (k / k0) * (Kt / Kstar)
    uC = c * UC; u = (F("0.000058023442527") - UC) + c * UC
    rep("%s: uC = ceil(c*UC) at 1e-18" % name, Fr(math.ceil(uC * 10**18), 10**18) == F(uCprt), "c*UC=%s" % e(uC, 20))
    info("%s: u from the printed bound for U0" % name, "(U0-UC)+c*UC = %s vs printed %s: consistent only if exact U0 < "
         "printed-bound sum - %s (U0 itself not printed; undecidable here)" % (e(u, 16), uprt, e(u - F(uprt), 3)))
rep("Capped k = k0 + upper(deltaGamma) rounded up", Fr(math.ceil((k0 + F("0.000000456904375468003")) * 10**18), 10**18)
    == F("0.000093763992699531"))
j0m, j0p = F("3.761461815464"), F("3.761461816895"); jpm, jpp = F("0.026929008632"), F("0.026929008664")
jDm, jDp = F("0.02771158692139204280"), F("0.02771158692464980185"); taup = F("0.034586428830")
l = Fr(1, 135)
def score737(k, uC, vbar, bbar):
    be = 1 - l; al = (1 - k) ** 2; d = k * (1 / l - 1); eps = d * Kt; de = be * (1 - al)
    qm = rho * (j0m + be * jpm + be * al * jDm - d * rT * taup)
    B = rho**2 * R38 * (j0p + be**2 * jpp + (be * al)**2 * jDp + d**2 * Kt * rT * taup)
    eta = be * (2 * al - 1) - 2 * eps * (1 - al)
    L = -rho * R38 * (de + eps); qT = qm - bbar; Aa = qT - L
    Vv = B - rho * R38 * eta * bbar + rho * R38 * (eta + eps) * uC - qT**2
    mpf = lambda x: mp.mpf(x.numerator) / x.denominator
    return mpf(L) + (mp.sqrt(mpf(Aa * (1 - vbar))) - mp.sqrt(mpf(Vv * vbar / Aa)))**2, Vv > 0
rows737 = [("Original", k0, F("0.000004419378190707"), "0.00001630", "0.0001033", "1.000000142400051033"),
           ("Original", k0, F("0.000004419378190707"), "0.00001650", "0.0000948", "1.000000186460652668"),
           ("Capped", F("0.000093763992699531"), F("0.000004441018917778"), "0.00001630", "0.0001027", "1.000000165402005684"),
           ("Capped", F("0.000093763992699531"), F("0.000004441018917778"), "0.00001650", "0.0000943", "1.000000107026218247")]
for nm, k, uC, vb, bb, sc in rows737:
    s, posV = score737(k, uC, F(vb), F(bb))
    rep("L7.37 %s v=%s b=%s: our reading of the proof reproduces printed score %s" % (nm, vb, bb, sc),
        posV and 0 <= s - mp.mpf(sc) < mp.mpf("1e-18"), "ours %s" % mp.nstr(s, 20))
# Lemma 7.19 (96) at l = 1/135 and l38, kappa-bar read as kappa
def l719(l):
    d = kappa * (1 / l - 1); al = (1 - kappa)**2; vbar = F("0.000188665107427017")
    jDm2, jDp2 = F("0.045308227507"), F("0.045308227513"); taum = F("0.034586428824")
    L = -rho * R38 * d * Kstar
    qm = rho * (j0m + (1 - l) * (jpm + al * jDm2) - d * taup)
    Bp = rho**2 * R38 * (j0p + (1 - l)**2 * (jpp + al**2 * jDp2) + d**2 * Kstar * taup)
    Vp = Bp - qm**2; Aa = qm - L
    mpf = lambda x: mp.mpf(x.numerator) / x.denominator
    return mpf(L + Aa * (1 - vbar) + Vp * vbar / Aa) - 2 * mp.sqrt(mpf(Vp * vbar * (1 - vbar)))
for l_, tgt in [(l38, "1.001558314831995350"), (Fr(1, 135), "1.001579840214706206")]:
    s = l719(l_)
    rep("L7.19 eq. (96) at l=%s reproduces printed lower endpoint %s" % ("l38" if l_ == l38 else "1/135", tgt),
        abs(s - mp.mpf(tgt)) < mp.mpf("1e-17"), "ours %s" % mp.nstr(s, 22))

print("== F. Lemma 7.9 (pp. 83-85) with v-bar = 0.000188665107427017 ==")
U = rho * R38
rep("U = rho* R38 = 1.0306402436085 (to 13 dp)", abs(U - F("1.0306402436085")) < F("1e-13"), "exact %s" % e(U, 20))
mpf = lambda x: mp.mpf(x.numerator) / x.denominator
qp = F("0.994448424480"); vb = F("0.000188665107427017")
Phi = mpf(qp + (U - 2 * qp) * vb) + 2 * mp.sqrt(mpf(qp * (U - qp) * vb * (1 - vb)))
rep("Phi(q+, vbar) in (0.999478755874422, 0.999478755874423)", mp.mpf("0.999478755874422") < Phi < mp.mpf("0.999478755874423"), mp.nstr(Phi, 20))
Th = (mp.sqrt(mpf(U - qp)) - mp.sqrt(mpf(qp * (U - 1))))**2 / mpf(U)**2
rep("Theta_free(q+) in [0.000231593572945593, ...594]", mp.mpf("0.000231593572945593") <= Th <= mp.mpf("0.000231593572945594"), mp.nstr(Th, 20))
m90 = ((mp.sqrt(1 - mpf(vb)) - mp.sqrt(mpf((U - 1) * vb)))**2 - mpf(qp)) / mpf(rho)
rep("eq. (90) threshold in (0.002135280833775964, ...965)", mp.mpf("0.002135280833775964") < m90 < mp.mpf("0.002135280833775965"), mp.nstr(m90, 20))
info("L7.9/7.16/7.19/7.27 v-bar vs Lemma 7.2 V", "vbar/V = %s (vbar is cited 'by Lemma 7.2' but Lemma 7.2 prints V)" % e(vb / V, 6))

print("== G. Lemmas 7.28-7.30 (pp. 100-105) ==")
a = F("0.41361"); lam = 1 - 2 * a; t = F("0.38")
rep("hinge rows 11.8008, >=7.6476, 3.7344", 120 * (3 + 3 * lam - 9 * t) == F("11.8008") and
    120 * (3 + 3 * lam - (a + F("0.001")) - 8 * t) >= F("7.6476") and 120 * (2 + 4 * lam - 7 * t) == F("3.7344"))
rc = rho * S
rep("(1-a-1e-3)/2 - rho*S - 1e-4 = 0.0167203066...", abs((1 - a - F("0.001")) / 2 - rc - F("0.0001") - F("0.0167203066")) < F("1e-10"),
    e((1 - a - F("0.001")) / 2 - rc - F("0.0001"), 12))
u = Fr(1361, 10**5)
P2L = Fr(11725300746813692548268910637027834184016850594739, 3476760648361049789568752025600000000000000000000)
kb = 5**5 * u**4 * (Fr(125, 864) + P2L)
rep("L7.29(b) 5^5 u^4 (|P1|+|P2,L|) > 0.000377115138895444", kb > F("0.000377115138895444"), e(kb, 20))
Gm = F("0.466"); C = 6 * a - 2 - Gm
rep("L7.30 C = 6a-2-Gamma = 783/50000 and 2Gamma-7a+2 = 0.03673", C == Fr(783, 50000) and 2 * Gm - 7 * a + 2 == F("0.03673"))
verts = [[".17278", ".17278", ".17278", ".24083", ".24083"], [".178", ".178", ".178", ".233", ".233"],
         [".17278", ".18061", ".18061", ".233", ".233"], [".176695", ".176695", ".18061", ".233", ".233"],
         [".178", ".178", ".178", ".23039", ".23561"]]
verts = [[F(x) for x in v] for v in verts]
rep("L7.30 vertices sum to 1", all(sum(v) == 1 for v in verts))
f = lambda y: 1 / (y[0] * y[1] * y[2] * y[3] * y[4])
cen = [sum(v[i] for v in verts) / 5 for i in range(5)]
lo = C**4 / 432 * f(cen); hi = C**4 / 2160 * sum(f(v) for v in verts)
rep("L7.30 (110) lower = C^4 f(centroid)/432 = 1087610306484375/2381738148498026369849", lo == Fr(1087610306484375, 2381738148498026369849), e(lo, 20))
rep("L7.30 (110) upper C^4/2160 sum f(v_j) < 0.000000456904375468003", hi < F("0.000000456904375468003"), e(hi, 20))
rep("L7.30 printed lower 0.000000456645625452254 < exact lower", F("0.000000456645625452254") < lo)
rep("L7.37 capped (Gamma=233/500) equals L7.30 Gamma=0.466", Fr(233, 500) == Gm)

print("== H. Lemmas 7.3, 7.4, 7.15 index arithmetic (pp. 75-79, 88-89) ==")
a0 = Fr(324809441462533, 344528493755500)
a1 = Fr(16262888471886818524688913778251703267, 16161921199408696007503616565983946000)
rep("L7.4: smallest r with (r+38)h > a0 is 352699", math.floor(a0 / h) - 38 + 1 == 352699, "floor(a0/h)=%d" % math.floor(a0 / h))
rep("L7.3 piece G1/G2 boundary: floor(a1/h) = 376488 and floor(a1/h)-37 = 376451",
    math.floor(a1 / h) == 376488 and math.floor(a1 / h) - 37 == 376451)
rep("L7.2: 376526 < 4*98304", 376488 + 38 < 4 * 98304)
T1 = Fr(1262625033, 1312494500)
R50 = math.floor((T1 + Fr(1, 50)) / h) - 37; R25 = math.floor((T1 + Fr(1, 25)) / h) - 37
rep("L7.15 R_1/50 = 367380, R_1/25 = 374863", (R50, R25) == (367380, 374863), str((R50, R25)))
rep("L7.15 T1 ends the old domain: floor(T1/h)-37 = 359897", math.floor(T1 / h) - 37 == 359897, str(math.floor(T1 / h) - 37))
rep("L7.26 7483 cells", 367380 - 359898 + 1 == 7483)
rep("L7.33 0.001346799299530 - 0.000058023442527 = 0.001288775857003",
    F("0.001346799299530") - F("0.000058023442527") == F("0.001288775857003"))

print("== I. Lemma D.36 (pp. 321-323): inner credit J_i and excluded-root credit H_i from the printed tables ==")
SJ = [34314957583086255518, 46758855722519541979, 61660976939038899554, 76835849092478392347, 94494133138785409240,
      105875146477500601042, 113697412691642314732, 134110227381869198830, 145005781421903357637, 162462402567186658975,
      176723309441663592284, 192124441641811108862, 207133288899731438234, 218838490419101134366, 231191527948056106679,
      245143613748169514521, 258745291014133327240, 269978334029792982019, 280599766695726445137, 293242740592629564139,
      305517136217940721223, 316173198549961182018, 325169419446227360960, 336500901124359843086, 347499581552344086585,
      357522842796119362730]                                   # 1e22 S_j (p. 322)
CJ = [  # 1e15 C_ij, rows j = 1..26, columns i = 1..5 (p. 322)
    [1562734815184,1563456344594,1563778212581,1563931927579,1564081460751],
    [2354451131138,2355206813240,2355543111622,2355703558491,2355859545935],
    [3269733072829,3270589407419,3270970558778,3271152422761,3271329244578],
    [4197020101298,4197913200030,4198310760722,4198500468440,4198684926513],
    [5288537166198,5289431932354,5289829811361,5290019584323,5290204053782],
    [6030453000076,6031330483882,6031720661216,6031906757831,6032087652061],
    [6626357163120,6627220039593,6627603729764,6627786734287,6627964624166],
    [8081686565308,8082531904519,8082907647740,8083086831639,8083260989550],
    [8911992289159,8912827321284,8913198425898,8913375386156,8913547375872],
    [10236941275832,10237781416511,10238154485532,10238332319295,10238505119795],
    [11417369816023,11418175878511,11418533970251,11418704697341,11418870612219],
    [12930786650427,12931584632819,12931939039361,12932107989857,12932272166427],
    [14650098078235,14650875649172,14651221012091,14651385656131,14651545650896],
    [16229048477318,16229816100504,16230157014801,16230319531931,16230477456186],
    [18233955347981,18234722167647,18235062607116,18235224873509,18235382539382],
    [21703430906965,21704174997690,21704505422042,21704662930791,21704815983633],
    [25582726540440,25583465916517,25583794170345,25583950628581,25584102651063],
    [28994239438936,28994957847625,28995276865580,28995428936931,28995576706206],
    [32608249554612,32608963385759,32609280332865,32609431409238,32609578206967],
    [37565190092667,37565902230273,37566218332691,37566368987242,37566515363494],
    [42678615196799,42679304984345,42679611265752,42679757260478,42679899121930],
    [48167511061564,48168194533039,48168497982926,48168642622412,48168783163656],
    [53085226356608,53085909304282,53086212460815,53086356947886,53086497333423],
    [59557292786313,59557958584173,59558254186342,59558395085176,59558531991784],
    [65964053135424,65964711860452,65965004290275,65965143670398,65965279097344],
    [71907181687950,71907814890884,71908096074880,71908230112758,71908360359878],
]
SHt = [  # 1e22 S^h_ij, rows j = 1..16, columns i = 1..5 (p. 323)
    [4546699295577034671,4490160262823441833,4466585922798548764,4465128656039360511,4465128656039360511],
    [4786924006884474305,4729157904652023217,4705052000104016281,4703561451102015905,4703561451102015905],
    [5026372955105487275,4967402072637309320,4942774323043440078,4941251101657306670,4941251101657306670],
    [5265096254741847818,5204941502414059313,5179801030044018912,5178245708742476654,5178245708742476654],
    [5503149230229566566,5441830319087160040,5416185726637403992,5414598845357240609,5414598845357240609],
    [5740589440865659265,5678124962304599851,5651984367322462915,5650366435621937730,5650366435621937730],
    [5977474357483555989,5913881843479280702,5887252904393236490,5885604403080665548,5885604403080665548],
    [6213858944605913549,6149154918395241486,6122044856435820112,6120366238941370618,6120366238941370618],
    [6449793083352681041,6383993103495251957,6356408721769524853,6354700415339228529,6354700415339228529],
    [6685318816493600388,6618437516082775011,6590385216564947008,6588647623324628242,6588647623324628242],
    [6920467054499605872,6852518173400995010,6824003970918634133,6822237468750008929,6822237468750008929],
    [7155253735028411680,7086250136231707548,7057279665588739885,7055484608576233109,7055484608576233109],
    [7389675541620293665,7319629242919340658,7290207772660443691,7288384491953807144,7288384491953807144],
    [7623704975688284753,7552627172211133205,7522759614435218027,7520908418865094240,7520908418865094240],
    [7857283914265678525,7785184991167033825,7754875907092341704,7752997083520031644,7752997083520031644],
    [8090315622415153128,8017205161076162337,7986458763804397558,7984552577296557184,7984552577296557184],
]
CHt = [  # 1e18 C^h_ij, rows j = 1..16, columns i = 1..5 (p. 323)
    [90776700020136,92817965736873,93711967665341,94135521788693,94545510848951],
    [102960580021080,105107971923606,106048289008787,106493753972802,106924933377635],
    [115261625089049,117509253932620,118493302863663,118959453674995,119410636931297],
    [127653292828721,129996924144683,131022865791300,131508834059866,131979182291890],
    [140107826724627,142542693098544,143608433252744,144113225351835,144601775836370],
    [152609031018928,155131717834891,156235773686715,156758689562614,157264766105780],
    [175885291749793,179605967683629,181232952855078,182003263052157,182748597748700],
    [202630183635009,206921849840217,208797580041663,209685467638964,210544451322726],
    [231958701674093,236806044796991,238926470842144,239930534600694,240902113870884],
    [1704616225765444,1855535046690251,1921431954540877,1952611375898717,1982767798446336],
    [3783789243667917,4025369332114681,4130913074169775,4180863128112487,4229181015154499],
    [6125256244550881,6429069555886357,6562232572901731,6625338161160981,6686431276815147],
    [8667474108546009,9010572058259170,9160733441604139,9231852811616162,9300680054269696],
    [11401850035930407,11787376843463188,11956214908273103,12036202094463008,12113624732709799],
    [14261709651911613,14683586375066157,14868327162539565,14955845746550390,15040557029292070],
    [17224413754177263,17680083309944580,17879609320287526,17974130236276170,18065618235730675],
]
def credit(Sv, Cv, su, cu):
    """Lemma D.36 rule: s_j = max_{k<=j} S_k, c_j = min_{k>=j} C_k^2; upper concave hull of (c_j, s_j) from (0,0)
    (equal abscissae: keep last); on a hull segment of slope d, w = 1e-4[floor(1e4 sqrt d) - 1e4]_+ ; t = w/(1+w);
    credit = rho* sum_j ((t_j - t_{j+1}) s_j - (w_j - w_{j+1}) c_j)."""
    n = len(Sv)
    s_ = [Fr(max(Sv[:j + 1]), su) for j in range(n)]
    c_ = [Fr(min(Cv[j:]), cu)**2 for j in range(n)]
    pts = [(Fr(0), Fr(0))] + list(zip(c_, s_)); hull = [0]
    for j in range(1, n + 1):
        while hull[-1] != 0 and pts[hull[-1]][0] == pts[j][0]: hull.pop()
        while len(hull) >= 2:
            (x1, y1), (x2, y2), (x3, y3) = pts[hull[-2]], pts[hull[-1]], pts[j]
            if (y2 - y1) * (x3 - x1) <= (y3 - y1) * (x2 - x1): hull.pop()
            else: break
        hull.append(j)
    w = [Fr(0)] * (n + 2)
    for a_, b_ in zip(hull[:-1], hull[1:]):
        dA = pts[b_][1] - pts[a_][1]; dB = pts[b_][0] - pts[a_][0]
        k = math.isqrt(math.floor(10**8 * dA / dB))
        while dB * (k + 1)**2 <= 10**8 * dA: k += 1
        while dB * k**2 > 10**8 * dA: k -= 1
        for j in range(a_ + 1, b_ + 1): w[j] = Fr(max(k - 10**4, 0), 10**4)
    t_ = [x / (1 + x) for x in w]
    return rho * sum((t_[j] - t_[j + 1]) * s_[j - 1] - (w[j] - w[j + 1]) * c_[j - 1] for j in range(1, n + 1)), hull
for i in range(5):
    Ji, hl = credit(SJ, [r[i] for r in CJ], 10**22, 10**15)
    rep("D.36 J_%d recomputed = printed %d (1e-18 units, rounded down)" % (i + 1, J[i]), math.floor(Ji * 10**18) == J[i],
        "hull vertices %d" % (len(hl) - 1))
    Hi, hl = credit([r[i] for r in SHt], [r[i] for r in CHt], 10**22, 10**18)
    rep("D.36 H_%d recomputed = printed %d (1e-15 units, rounded down)" % (i + 1, H[i]), math.floor(Hi * 10**15) == H[i],
        "hull vertices %d" % (len(hl) - 1))
# Sensitivity (Heuristic): uniform relative change of all exterior norms C_5j (resp. signals S_j) that removes the row-5 margin
def flip(fun, lo, hi):
    lo, hi = Fr(lo), Fr(hi)
    for _ in range(30):
        mid = (lo + hi) / 2
        if fun(mid) > marg[4]: hi = mid
        else: lo = mid
    return hi
J5x = credit(SJ, [r[4] for r in CJ], 10**22, 10**15)[0]
epsC = flip(lambda x: J5x - credit(SJ, [r[4] * (1 + x) for r in CJ], 10**22, 10**15)[0], Fr(0), Fr(1, 1000))
epsS = flip(lambda x: J5x - credit([v * (1 - x) for v in SJ], [r[4] for r in CJ], 10**22, 10**15)[0], Fr(0), Fr(1, 1000))
info("row-5 flip: uniform relative increase of all 26 inner exterior norms C_5j", "%.3e" % float(epsC))
info("row-5 flip: uniform relative decrease of all 26 inner signals S_j", "%.3e" % float(epsS))
H5x = credit([r[4] for r in SHt], [r[4] for r in CHt], 10**22, 10**18)[0]
epsCH = flip(lambda x: H5x - credit([r[4] for r in SHt], [r[4] * (1 + x) for r in CHt], 10**22, 10**18)[0], Fr(0), Fr(1, 2))
info("row-5 flip: uniform relative increase of all 16 excluded-root prices C^h_5j", "%.3e" % float(epsCH))
# projection charges C_F,i, C_G,i and X_i T_i of Lemma D.32 (p. 315): the channel by which V enters p0
CF = [28022816230219132471, 32364688279389911276, 34220838379480567365, 35093226302751332113, 35885038959795105983]
CG = [10357117702397961581, 10681558382449560190, 10819274751024944790, 10883862280109025525, 10946033765466909352]
XT = [140755313164151445647, 142918345320620491537, 143867896993591309559, 144318259894140794363, 144754505263583615917]
dv45 = V / 16
sl = (2 * Fr(CF[4] - CF[3], 10**24) + 2 * b * Fr(CG[4] - CG[3], 10**24) + 2 * rho * Fr(XT[4] - XT[3], 10**24)) / dv45
info("rows 4->5: -(2 dCF + 2b dCG + 2rho* d(XT))/dv", "%s (compare dp0/dv above)" % e(-sl, 5))
print("ALL PASS" if ok else "SOME CHECK FAILED")
