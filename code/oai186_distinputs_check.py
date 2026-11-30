#!/usr/bin/env python3
"""Rung 186: exact checks that the distribution inputs of [8] (OpenAI, "Improved short gaps between primes",
SHA-256 456f05e0...0b930) instantiate their sources correctly.  Report: notes/oai186-distinputs-check.md.

Sources (statements transcribed by hand from the PDFs; see the note for pages):
  [15] Polymath 8a, arXiv:1402.0811v3: Def 2.6 standing ranges, Lemma 2.7 (Heath-Brown reduction),
       Thm 2.8 (i)-(v), Thm 2.4(i) (600w+180d<7, MPZ^(4)).
  [19] Stadlmann, arXiv:2309.00425v3: Prop 1 (3 inequalities, smooth moduli), Cor 2 (80w + 80d/3 < 1),
       proof of Prop 1 (ranges of Lemma 17 and of [15, Thm 2.8(ii),(iv)]), Prop 2 (minorant, 0.5253, 1 - 2e-5),
       Lemma 18 (delta = 1e-10, options (I)-(III)).
  [8]  Props 2.16-2.18, Cor 2.19 (2.15), Prop 2.22 (2.24), (4.15), (1.7), App. A.4 range identities.
Per-row data: the ladders of [14] (1.15), rebuilt by code/oai186_lemma11_check.py:build() (imported by path,
not re-run as a script).  All arithmetic is exact (fractions.Fraction).

Sections
  [A] transcription: [8]'s inequalities = the source inequalities (coefficient tuples compared)
  [B] Cor 2.19 derivation from the SOURCE hypotheses: on each open triangle (2.15), an explicit sigma(w,d)
      (affine) satisfies [15] Lemma 2.7 + Thm 2.8 (r=1,2) or [19] Prop 1 + [15] Thm 2.8(v) (r=3);
      proof by vertices of the closed triangle (affine functions); plus necessity (no sigma outside)
  [C] [19] Cor 2 == [8] (2.15) r=3; [15] Thm 2.4(i) 600w+180d<7 from Thm 2.8(iii),(v) at sigma -> 1/10
  [D] Prop 2.22 vs [19] Lemma 18 / Prop 2: constants, Type II/III conditions, example (253/20000, d<1e-6),
      mass 2e-5 = 1/50000, Lemma 18 at delta = 1e-10 for the record
  [E] every ladder row of [14] (72 rows) and (4.15) against the SOURCE hypotheses directly
  [F] levels (1.7): which order/route each mixed product needs; PM-only and order-2 routes fail
  [G] App. A.4 range identities (overlap and distances), [19] proof-of-Prop-1 ranges
  [N] negative controls (must fail)
usage: python3.13 -I code/oai186_distinputs_check.py > code/oai186_distinputs_check.out
"""
import sys, time, importlib.util, os
from fractions import Fraction as F

T0 = time.time()
NCHECK, FAILS, NNEG = [0], [], [0]


def check(name, cond, detail=""):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(name)
    print(f"  {'PASS' if cond else 'FAIL'} {name}" + (f"   [{detail}]" if detail else ""))


def neg(name, cond_that_must_be_false, detail=""):
    """negative control: the stated condition must be FALSE"""
    NNEG[0] += 1
    check("NEG " + name, not cond_that_must_be_false, detail)


def fl(x):
    return f"{float(x):.10g}"


# ---------------------------------------------------------------------------------------------------------
# Source conditions, transcribed independently.  Each returns list of (label, lhs, rhs) meaning lhs < rhs.
# ---------------------------------------------------------------------------------------------------------
def pm_def26(w, d, s):        # [15] Def 2.6 standing: 0<w<1/4, 0<d<1/4+w, 0<s<1/2
    return [("PM D2.6 w>0", F(0), w), ("PM D2.6 w<1/4", w, F(1, 4)), ("PM D2.6 d>0", F(0), d),
            ("PM D2.6 d<1/4+w", d, F(1, 4) + w), ("PM D2.6 s>0", F(0), s), ("PM D2.6 s<1/2", s, F(1, 2))]


def pm_lem27(w, d, s):        # [15] Lemma 2.7: 0<w<1/4, 0<d<1/4+w, 1/10<s<1/2, s>2w
    return [("PM L2.7 w in (0,1/4)", F(0), w), ("PM L2.7 w<1/4", w, F(1, 4)), ("PM L2.7 d>0", F(0), d),
            ("PM L2.7 d<1/4+w", d, F(1, 4) + w), ("PM L2.7 s>1/10", F(1, 10), s), ("PM L2.7 s<1/2", s, F(1, 2)),
            ("PM L2.7 s>2w", 2 * w, s)]


def pm_thm28(part, w, d, s):  # [15] Thm 2.8
    if part == 'i':
        return [("PM 2.8(i) 54w+15d+5s<1", 54 * w + 15 * d + 5 * s, F(1))]
    if part == 'ii':
        return [("PM 2.8(ii) 56w+16d+4s<1", 56 * w + 16 * d + 4 * s, F(1))]
    if part == 'iii':
        return [("PM 2.8(iii) 160w/3+16d+34s/9<1", F(160, 3) * w + 16 * d + F(34, 9) * s, F(1)),
                ("PM 2.8(iii) 64w+18d+2s<1", 64 * w + 18 * d + 2 * s, F(1))]
    if part == 'iv':
        return [("PM 2.8(iv) 68w+14d<1", 68 * w + 14 * d, F(1))]
    if part == 'v':
        return [("PM 2.8(v) s>1/18+28w/9+2d/9", F(1, 18) + F(28, 9) * w + F(2, 9) * d, s),
                ("PM 2.8(v) w<1/12", w, F(1, 12))]


def st_prop1(w, d, s):        # [19] Prop 1: w,d,s>0 and three inequalities
    return [("St P1 w>0", F(0), w), ("St P1 d>0", F(0), d), ("St P1 s>0", F(0), s),
            ("St P1 72w+24d<1", 72 * w + 24 * d, F(1)), ("St P1 48w+16d+4s<1", 48 * w + 16 * d + 4 * s, F(1)),
            ("St P1 64w+20d+2s<1", 64 * w + 20 * d + 2 * s, F(1))]


def route_prime(r, w, d, s):
    """Source hypotheses for E_r(Lambda) via [15] Lemma 2.7 at order r with one common sigma:
       r=1: Thm 2.8(i),(iv),(v); r=2: (ii),(iv),(v) (Type II^(1), III^(1) pass to D^(2) by nesting);
       r=3: [19] Prop 1 adapted ([8] Prop 2.18 = A.4, Claimed) + Thm 2.8(v); and theta=1/2+2w<2/3 (Prop 2.12(iii))."""
    out = pm_lem27(w, d, s) + pm_def26(w, d, s) + pm_thm28('v', w, d, s)
    if r == 1:
        out += pm_thm28('i', w, d, s) + pm_thm28('iv', w, d, s)
    elif r == 2:
        out += pm_thm28('ii', w, d, s) + pm_thm28('iv', w, d, s)
    else:
        out += st_prop1(w, d, s)
    out += [("P2.12(iii) 1/2+2w<2/3", F(1, 2) + 2 * w, F(2, 3))]
    return out


def ok(conds):
    return all(l < r for _, l, r in conds)


def margin(conds):
    return min((r - l, n) for n, l, r in conds)


# [8]'s transcriptions (from the rendered pp. 10-12)
def oai_216(r, w, d, s):
    out = [("w>0", F(0), w), ("w<1/12", w, F(1, 12)), ("d>0", F(0), d), ("d<1/4+w", d, F(1, 4) + w),
           ("s>0", F(0), s), ("s<1/2", s, F(1, 2)), ("68w+14d<1", 68 * w + 14 * d, F(1))]
    out += [("54w+15d+5s<1", 54 * w + 15 * d + 5 * s, F(1))] if r == 1 else [("56w+16d+4s<1", 56 * w + 16 * d + 4 * s, F(1))]
    return out


def oai_217(w, d, s):
    return [("w>0", F(0), w), ("w<1/12", w, F(1, 12)), ("d>0", F(0), d), ("d<1/4+w", d, F(1, 4) + w),
            ("(2.12) lower", F(1, 18) + F(28, 9) * w + F(2, 9) * d, s), ("(2.12) s<1/2", s, F(1, 2))]


def oai_218(w, d, s):
    return [("w>0", F(0), w), ("d>0", F(0), d), ("s>0", F(0), s), ("72w+24d<1", 72 * w + 24 * d, F(1)),
            ("48w+16d+4s<1", 48 * w + 16 * d + 4 * s, F(1)), ("64w+20d+2s<1", 64 * w + 20 * d + 2 * s, F(1))]


def oai_215(r, w, d):
    return {1: 108 * w + 30 * d < 1, 2: 280 * w + 80 * d < 3, 3: 240 * w + 80 * d < 3}[r]


A_ST, B_ST, C_ST = F(40481, 100000), F(59519, 100000), F(33856, 100000)
XI_ST, U_ST = F(19038, 100000), F(23848, 100000)
SIGMA_M = F(1, 2) - A_ST


def oai_222(r, w, d, s_m=SIGMA_M, tau=F(0)):
    out = [("w>0", F(0), w), ("w<1/12", w, F(1, 12)), ("d>0", F(0), d), ("d<1/4+w", d, F(1, 4) + w),
           ("(2.24)a 1/4+7w+2d<c*", F(1, 4) + 7 * w + 2 * d, C_ST - tau),
           ("(2.24)b 1/18+28w/9+2d/9<19/200", F(1, 18) + F(28, 9) * w + F(2, 9) * d, F(19, 200) - tau),
           ("(2.24)c 1/2+2w<b*", F(1, 2) + 2 * w, B_ST - tau)]
    s = s_m + tau
    if r <= 2:
        out += [("68w+14d<1", 68 * w + 14 * d, F(1))]
        out += [("(2.11) r=1", 54 * w + 15 * d + 5 * s, F(1))] if r == 1 else [("(2.11) r=2", 56 * w + 16 * d + 4 * s, F(1))]
    else:
        out += [("(2.14)a", 72 * w + 24 * d, F(1)), ("(2.14)b", 48 * w + 16 * d + 4 * s, F(1)),
                ("(2.14)c", 64 * w + 20 * d + 2 * s, F(1))]
    return out


def route_minorant(r, w, d, tau):
    """Source-side hypotheses of the inputs replacing [19] Lemma 18 (I)-(III) in [8] Prop 2.22, with sigma=sigma_m+tau:
       (II) bilinear N in [x^{a*-tau}, x^{1/2}]: r=1,2 [15] Thm 2.8(i)/(ii),(iv) at sigma; r=3 [19] Prop 1 at sigma;
       (III) [15] Thm 2.8(v) at some sigma3 < 19/200 - tau with lengths [x^{0.19-tau}, x^{0.405+tau}], pair >= x^{0.595-tau};
       (I) [8] Lemma 2.20 (2.17) at sigma_I = 1/2 - (c* - tau)  (source [2, Lem 3] not opened: [Cl]);
       long smooth factors > x^{b*+tau}: (2.18) needs b*+tau > 1/2+2w."""
    s = SIGMA_M + tau
    out = pm_def26(w, d, s)
    if r == 1:
        out += pm_thm28('i', w, d, s) + pm_thm28('iv', w, d, s)
    elif r == 2:
        out += pm_thm28('ii', w, d, s) + pm_thm28('iv', w, d, s)
    else:
        out += st_prop1(w, d, s)
    # Type III with sigma3 := midpoint of (lower, 19/200 - tau); (2.13) for lengths 0.19-tau .. 0.405+tau
    lo = F(1, 18) + F(28, 9) * w + F(2, 9) * d
    s3 = (lo + F(19, 200) - tau) / 2
    out += pm_thm28('v', w, d, s3) + [("TypeIII s3<19/200-tau", s3, F(19, 200) - tau),
                                      ("(2.13) x^{2s3} <= x^{0.19-tau}", 2 * s3, F(19, 100) - tau + F(1, 10**30)),
                                      ("(2.13) 0.405+tau <= 1/2-s3", F(405, 1000) + tau, F(1, 2) - s3 + F(1, 10**30)),
                                      ("(2.13) 1/2+s3 <= 0.595-tau", F(1, 2) + s3, F(595, 1000) - tau + F(1, 10**30))]
    sI = F(1, 2) - (C_ST - tau)
    out += [("L2.20 4s+28w+8d<1 at s=1/2-c*+tau", 4 * sI + 28 * w + 8 * d, F(1)),
            ("(2.18) 1/2+2w < b*+tau", F(1, 2) + 2 * w, B_ST + tau)]
    return out


# ---------------------------------------------------------------------------------------------------------
def secA():
    print("[A] transcription: [8] statements vs source statements (coefficients)")
    # Prop 2.16 / 2.17 / 2.18 vs [15] Thm 2.8 / [19] Prop 1 at random rational points: identical truth values
    import random
    rnd = random.Random(20261130)
    agree = [0, 0, 0, 0]
    for _ in range(4000):
        w, d, s = (F(rnd.randint(1, 4000), 200000) for _ in range(3))
        s = F(rnd.randint(1, 50000), 100000)
        # 2.16 r=1 <-> PM Def2.6 (with w<1/12 added by [8]) & (i) & (iv)
        a = ok(oai_216(1, w, d, s)); b = ok(pm_def26(w, d, s) + pm_thm28('i', w, d, s) + pm_thm28('iv', w, d, s)
                                              + [("w<1/12", w, F(1, 12))])
        agree[0] += (a == b)
        a = ok(oai_216(2, w, d, s)); b = ok(pm_def26(w, d, s) + pm_thm28('ii', w, d, s) + pm_thm28('iv', w, d, s)
                                              + [("w<1/12", w, F(1, 12))])
        agree[1] += (a == b)
        a = ok(oai_217(w, d, s)); b = ok(pm_def26(w, d, s) + pm_thm28('v', w, d, s))
        agree[2] += (a == b)
        a = ok(oai_218(w, d, s)); b = ok(st_prop1(w, d, s))
        agree[3] += (a == b)
    for k, lab in enumerate(["P2.16 r=1 == PM Def2.6 + 2.8(i),(iv) (+w<1/12)",
                             "P2.16 r=2 == PM Def2.6 + 2.8(ii),(iv) (+w<1/12)",
                             "P2.17 == PM Def2.6 + 2.8(v)", "P2.18 (2.14) == St Prop 1"]):
        check(lab + " on 4000 random rational points", agree[k] == 4000, f"{agree[k]}/4000")
    # [8]'s added w<1/12 in Prop 2.16 is a restriction (harmless): show a point where PM holds but [8] does not
    check("68w+14d<1 & w>0 => w<1/68<1/12 (so [8]'s w<1/12 in P2.16 is implied)", F(1, 68) < F(1, 12))
    # 2.15 vs [19] Cor 2
    check("[19] Cor 2 80w+(80/3)d<1 is [8] (2.15) r=3 times 3", 3 * 80 == 240 and 3 * F(80, 3) == 80)


def tri_vertices(a, b, k):  # closure of {w>0, d>0, a w + b d < k}
    return [(F(0), F(0)), (F(k, a), F(0)), (F(0), F(k, b))]


def secB():
    print("[B] Cor 2.19 from SOURCE hypotheses (vertex proof on each open triangle of (2.15))")
    spec = {1: (108, 30, 1), 2: (280, 80, 3), 3: (240, 80, 3)}

    def sigma(r, w, d):
        if r == 1:
            return (F(1, 10) + (1 - 54 * w - 15 * d) / 5) / 2      # midpoint of (1/10, (1-54w-15d)/5)
        if r == 2:
            return (F(1, 10) + (1 - 56 * w - 16 * d) / 4) / 2
        return F(1, 10) + (3 - 240 * w - 80 * d) / 40               # [8]'s explicit choice

    for r in (1, 2, 3):
        a, b, k = spec[r]
        V = tri_vertices(a, b, k)
        conds_at = [route_prime(r, w, d, sigma(r, w, d)) for (w, d) in V]
        # each condition lhs-rhs is affine in (w,d) (sigma affine): <= at all vertices and < at one => < on interior
        names = [n for n, _, _ in conds_at[0]]
        good = True
        bad = []
        for i, n in enumerate(names):
            vals = [c[i][1] - c[i][2] for c in conds_at]       # lhs - rhs
            if not (all(v <= 0 for v in vals) and any(v < 0 for v in vals)):
                good = False; bad.append(n)
        check(f"r={r}: sigma(w,d) affine; all {len(names)} source conditions strict on open triangle (2.15)",
              good, "vertex test" + (": " + ",".join(bad) if bad else ""))
        # [8]'s r=3 sigma lies in (1/10, ...): also show the r=1,2 analogues of Cor 2.19's statement "sigma close to 1/10"
        # necessity: on the boundary edge a w + b d = k (w,d>0), no sigma>1/10 satisfies the binding bilinear condition
        w0 = F(k, 2 * a); d0 = (k - a * w0) / b
        if r == 1:
            smax = (1 - 54 * w0 - 15 * d0) / 5
        elif r == 2:
            smax = (1 - 56 * w0 - 16 * d0) / 4
        else:
            smax = (1 - 48 * w0 - 16 * d0) / 4
        check(f"r={r}: necessity: on the edge of (2.15) the bilinear cap on sigma equals 1/10 (no sigma>1/10)",
              smax == F(1, 10), fl(smax))
        # random interior points: route_prime holds with sigma(r,.)
        import random
        rnd = random.Random(r)
        cnt = 0
        for _ in range(500):
            w = F(rnd.randint(1, 10**6), 10**6) * F(k, a)
            d = F(rnd.randint(1, 10**6), 10**6) * (F(k) - a * w) / b
            if 0 < w and 0 < d and a * w + b * d < k:
                cnt += ok(route_prime(r, w, d, sigma(r, w, d)))
        check(f"r={r}: 500 random interior points satisfy all source conditions", cnt == 500, f"{cnt}")
    # [8]'s r=3 sigma algebra: 48w+16d+4s = 7/10+24w+8d ; 64w+20d+2s = 7/20+52w+16d
    w, d = F(1, 97), F(1, 1001)
    s = F(1, 10) + (3 - 240 * w - 80 * d) / 40
    check("r=3 identity 48w+16d+4s = 7/10+24w+8d", 48 * w + 16 * d + 4 * s == F(7, 10) + 24 * w + 8 * d)
    check("r=3 identity 64w+20d+2s = 7/20+52w+16d", 64 * w + 20 * d + 2 * s == F(7, 20) + 52 * w + 16 * d)


def secC():
    print("[C] [19] Cor 2 and [15] Thm 2.4(i) re-derived")
    # Cor 2: max(1/18+28w/9+2d/9, 1/10) < min(1/4-12w-4d, 1/2-32w-10d) and 72w+24d<1  <=>  80w+80d/3<1 (w,d>0)
    import random
    rnd = random.Random(7)
    agree = 0; N = 3000
    for _ in range(N):
        w = F(rnd.randint(1, 20000), 10**6); d = F(rnd.randint(1, 60000), 10**6)
        lhs = max(F(1, 18) + F(28, 9) * w + F(2, 9) * d, F(1, 10)) < min(F(1, 4) - 12 * w - 4 * d, F(1, 2) - 32 * w - 10 * d) \
            and 72 * w + 24 * d < 1
        agree += (lhs == (80 * w + F(80, 3) * d < 1))
    check("[19] Cor 2 'rearranges to 80w+80d/3<1': equivalence on 3000 random points", agree == N, f"{agree}/{N}")
    # PM Thm 2.4(i): Type I^(4) (iii) at sigma -> 1/10: 160w/3+16d+34/90 < 1  <=>  600w+180d<7
    w, d = F(1, 123), F(1, 777)
    check("PM: 160w/3+16d+(34/9)(1/10) < 1  <=>  600w+180d < 7 (exact scaling 45/4)",
          (F(160, 3) * w + 16 * d + F(34, 90) - 1) * F(45, 4) == 600 * w + 180 * d - 7)


def secD():
    print("[D] Prop 2.22 vs [19] Prop 2 / Lemma 18")
    check("b* = 1 - a*", B_ST == 1 - A_ST); check("xi* = 1 - 2a*", XI_ST == 1 - 2 * A_ST)
    check("u* = 1 - 4 xi*", U_ST == 1 - 4 * XI_ST)
    check("[19] L19: zeta = 1 - c* - a* = 0.25663", 1 - C_ST - A_ST == F(25663, 100000))
    check("[19] Prop 2 mass loss 2*10^-5 == [8] kappa bound 1/50000", 2 * F(1, 10**5) == F(1, 50000))
    w = F(253, 20000)
    check("0.5253 = 1/2 + 2*0.01265 ([19] p.34) = 1/2 + 2*(253/20000) ([8] P2.22)", F(1, 2) + 2 * w == F(5253, 10000))
    check("sigma_m = 1/2 - a* = 0.09519 < 1/10 (Prop 2.22 cannot use [15] Lemma 2.7; Harman sieve instead)",
          SIGMA_M == F(9519, 100000) and SIGMA_M < F(1, 10))
    # (2.14) at sigma_m  <=>  [19] L18(II): a* > 1/4+12w+4d and a* > 32w+10d (plus 72w+24d<1)
    for (w_, d_) in [(w, F(1, 10**7)), (F(1, 90), F(1, 1000)), (F(12, 1000), F(3, 10**4))]:
        e1 = (48 * w_ + 16 * d_ + 4 * SIGMA_M < 1) == (A_ST > F(1, 4) + 12 * w_ + 4 * d_)
        e2 = (64 * w_ + 20 * d_ + 2 * SIGMA_M < 1) == (A_ST > 32 * w_ + 10 * d_)
        check(f"(2.14) at sigma_m <=> [19] L18(II) form a*>1/4+12w+4d, a*>32w+10d at w={fl(w_)}", e1 and e2)
    # identity form
    w_, d_ = F(1, 91), F(1, 999)
    check("identity: (1 - 48w - 16d - 4 sigma_m)/4 = a* - (1/4+12w+4d)",
          (1 - 48 * w_ - 16 * d_ - 4 * SIGMA_M) / 4 == A_ST - (F(1, 4) + 12 * w_ + 4 * d_))
    check("identity: (1 - 64w - 20d - 2 sigma_m)/2 = a* - (32w+10d)",
          (1 - 64 * w_ - 20 * d_ - 2 * SIGMA_M) / 2 == A_ST - (32 * w_ + 10 * d_))
    # [19] L18 (II), (III) at w=0.01265 without delta, as printed
    check("[19] L18(II): 0.40481 > max(1/4+12w, 32w) at w=0.01265", A_ST > max(F(1, 4) + 12 * w, 32 * w),
          f"margins {fl(A_ST - F(1, 4) - 12 * w)}, {fl(A_ST - 32 * w)}")
    t3 = F(1, 18) + F(28, 9) * w
    check("[19] L18(III): 0.595 > 1/2+1/18+28w/9", F(595, 1000) > F(1, 2) + t3)
    check("[19] L18(III): 0.405 < 1/2-1/18-28w/9", F(405, 1000) < F(1, 2) - t3)
    check("[19] L18(III): 0.19 > 2(1/18+28w/9)", F(19, 100) > 2 * t3, f"margin {fl(F(19,100)-2*t3)}")
    check("the three [19] L18(III) inequalities are each equivalent to 1/18+28w/9 < 19/200 = [8] (2.24)b at d=0",
          (F(595, 1000) - F(1, 2)) == F(19, 200) and (F(1, 2) - F(405, 1000)) == F(19, 200) and F(19, 100) / 2 == F(19, 200))
    # [19] L18(I): c* > 199/600 + 119 eta/240 with eta = 0.0138825
    eta = F(138825, 10**7)
    check("[19] L18(I): 0.33856 > 199/600 + 119*eta/240 (eta=0.0138825; [2, Lem 5] not opened)",
          C_ST > F(199, 600) + F(119, 240) * eta, f"margin {fl(C_ST - F(199,600) - F(119,240)*eta)}")
    check("[8] (2.24)a replacement 1/4+7w+2d<c* at w=0.01265 holds iff d < 5e-6",
          F(1, 4) + 7 * w == C_ST - F(1, 10**5))
    # [19] L18 uses delta = 1e-10 and Prop 1 at sigma = 1/2 - a* + delta (range [a*-delta, 1/2])
    dS = F(1, 10**10)
    check("[19] L18(II) via Prop 1 at (w, delta, sigma)=(0.01265, 1e-10, 1/2-a*+1e-10): all 3 inequalities",
          ok(st_prop1(w, dS, SIGMA_M + dS)), f"least margin {fl(margin(st_prop1(w, dS, SIGMA_M + dS))[0])}")
    # [8]'s example: order three at w = 253/20000, 0<d<1e-6
    for d_ in (F(1, 10**7), F(999999, 10**12)):
        check(f"P2.22 example r=3 at w=253/20000, d={fl(d_)}: all [8] (2.24),(2.14) hypotheses (tau=0)",
              ok(oai_222(3, w, d_)), f"least {margin(oai_222(3, w, d_))}")
    check("P2.22 example: sup of admissible d is exactly 1e-6 from (2.14)c 64w+20d+2sigma_m<1",
          64 * w + 20 * F(1, 10**6) + 2 * SIGMA_M == 1)
    check("P2.22 example: the same point with tau chosen after d (tau=1e-10, d=1e-7) still satisfies all",
          ok(oai_222(3, w, F(1, 10**7), tau=F(1, 10**10))))
    check("P2.22 example: source-side route (St P1 at sigma_m+tau, PM 2.8(v), (2.13), L2.20, (2.18))",
          ok(route_minorant(3, w, F(1, 10**7), F(1, 10**10))),
          f"least {margin(route_minorant(3, w, F(1, 10**7), F(1, 10**10)))}")
    # Stadlmann region transcription: b1/b2 constants identical (rendered [19] p.9 vs [8] p.11-12)
    check("b1/b2 region constants: [19] Prop 2 (0.19038,0.40481,0.59519,0.23848) == [8] (xi*,a*,b*,u*)",
          (XI_ST, A_ST, B_ST, U_ST) == (F(19038, 10**5), F(40481, 10**5), F(59519, 10**5), F(23848, 10**5)))
    check("[8] P2.21 support facts: 6 xi* > 1, 2a* < 1, 5 xi* <= 1", 6 * XI_ST > 1 and 2 * A_ST < 1 and 5 * XI_ST <= 1)


def load_ladder():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "oai186_lemma11_check.py")
    spec = importlib.util.spec_from_file_location("l11", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.build()


def top_in(L, w):
    return any(R['w'] == w for R in L)


def secE():
    print("[E] every ladder row of [14] (1.15) and (4.15) against SOURCE hypotheses directly")
    P = load_ladder()
    rows = P['rows']
    check("ladder sizes 29 (old) + 43 (new)", len(rows['o']) == 29 and len(rows['n']) == 43,
          f"{len(rows['o'])}+{len(rows['n'])}")
    s0, tau = P['sigma0'], P['tau']
    worst = {}
    nok = 0; ntot = 0
    for R in rows['o']:
        w, d, r = R['w'], R['d'], R['r']
        s = s0 if r <= 2 else F(1, 10) + (3 - 240 * w - 80 * d) / 40
        c = route_prime(r, w, d, s)
        ntot += 1; nok += ok(c) and oai_215(r, w, d)
        m = margin(c)
        if r not in worst or m < worst[r]:
            worst[r] = m
    check("old rows (P_x): [15] L2.7 + Thm 2.8 (r=1,2) / [19] P1 + 2.8(v) (r=3) + theta<2/3, and (2.15)",
          nok == ntot, f"{nok}/{ntot}; least margins by r: " +
          "; ".join(f"r={k}: {fl(v[0])} ({v[1]})" for k, v in sorted(worst.items())))
    worst = {}; nok = 0; ntot = 0
    for R in rows['n']:
        w, d, r = R['w'], R['d'], R['r']
        c = route_minorant(r, w, d, tau)
        ntot += 1; nok += ok(c) and ok(oai_222(r, w, d, tau=tau))
        m = margin(c)
        if r not in worst or m < worst[r]:
            worst[r] = m
    check("new rows (rho): source-side inputs of P2.22 at sigma_m+tau, plus [8] (2.24)/(2.11)/(2.14) lowered by tau",
          nok == ntot, f"{nok}/{ntot}; least margins: " +
          "; ".join(f"r={k}: {fl(v[0])} ({v[1]})" for k, v in sorted(worst.items())))
    # top rows
    wo = max(R['w'] for R in rows['o']); wn = max(R['w'] for R in rows['n'])
    check("old ladder top omega = 12499/10^6 < 1/80 (order 3 needs [19]-adaptation)", wo == F(12499, 10**6) and wo < F(1, 80))
    check("new ladder top omega = 253/20000 = [19]'s 0.01265", wn == F(253, 20000))
    # which old rows exceed PM-only routes
    over = [R for R in rows['o'] if R['r'] == 3]
    beyond = [R for R in over if R['w'] > F(3, 280)]
    check("old r=3 rows with w > 3/280 (beyond the [15] Thm 2.8(ii) order-2 route): counted; top row among them",
          top_in(beyond, wo), f"{len(beyond)} of {len(over)} rows; min w over r=3 rows {fl(min(R['w'] for R in over))}")
    pm4 = [R for R in over if 600 * R['w'] + 180 * R['d'] < 7]
    check("no old r=3 row is covered by [15] alone (Thm 2.4(i), MPZ^(4): 600w+180d<7)",
          len(pm4) == 0, f"{len(pm4)} of {len(over)} rows satisfy 600w+180d<7")
    # (4.15) common inner-square source, order 2
    ws, ds = F(31, 10000), F(21319, 800000)
    sig = F(100001, 10**6)
    check("(4.15) prime at (w_s,d_s,sigma=100001/10^6), r=2: [15] L2.7 + 2.8(ii),(iv),(v) + theta<2/3",
          ok(route_prime(2, ws, ds, sig)), f"least {margin(route_prime(2, ws, ds, sig))}")
    check("(4.15) minorant at (w_s,d_s), r=2, sigma_m+tau: source-side route", ok(route_minorant(2, ws, ds, tau)),
          f"least {margin(route_minorant(2, ws, ds, tau))}")
    return P


def secF():
    print("[F] levels (1.7) and the routes they need")
    A, B0, B1 = F(2742997, 10**7), F(2499106033, 10**10), F(251, 1000)
    check("A*B0 = 0.5242103033", A + B0 == F(5242103033, 10**10))
    check("A*B1 = 0.5252997", A + B1 == F(5252997, 10**7))
    check("B0^2 = 0.4998212066 < 1/2 (BV)", 2 * B0 == F(4998212066, 10**10) and 2 * B0 < F(1, 2))
    check("outer square 0.5485994 > 0.5253 (beyond every estimate used)", 2 * A == F(5485994, 10**7) and 2 * A > F(5253, 10**4))
    check("A*B0 needs w > 0.01210515165 > 3/280 (order-2 prime cap): order 3, i.e. Prop 2.18/A.4",
          (A + B0 - F(1, 2)) / 2 > F(3, 280))
    check("A*B0 > 1/2 + 2*(7/600) (PM-only MPZ^(4) cap): [15] alone does not reach A*B0", A + B0 > F(1, 2) + F(7, 300))
    check("A*B0 < 1/2 + 2*(1/80) (order-3 prime cap from 240w<3)", A + B0 < F(1, 2) + F(1, 40))
    check("A*B1 > 1/2 + 1/40 (prime estimates cannot reach A*B1)", A + B1 > F(1, 2) + F(1, 40))
    check("A*B1 < 0.5253 (minorant level), margin 3e-7", A + B1 < F(5253, 10**4), fl(F(5253, 10**4) - A - B1))
    check("2*B1 = 0.502 < 1/2 + 2w_s = 0.5062 (inner squares, order 2)", 2 * B1 < F(1, 2) + 2 * F(31, 10000))
    # [audit S68] robustness of the order-2 cap against [15] Rem 3.2 (Lemma 2.7 extended to 1/14 < sigma, which would
    # need Type IV/V estimates that [15] does not prove): Type III (v) still forces sigma > 1/18 + 28w/9 (+2d/9), and
    # with (ii) 56w + 4 sigma < 1 this caps w < 1/88 < 0.0121052 at d -> 0, so order 2 cannot reach A*B0 even then.
    wAB0 = (A + B0 - F(1, 2)) / 2
    cap2 = (1 - F(4, 18)) / (56 + F(112, 9))
    check("[audit] order-2 cap with Type III forcing sigma > 1/18+28w/9 (no sigma>1/10 barrier) is 1/88 < w(A*B0)",
          cap2 == F(1, 88) and cap2 < wAB0, f"1/88 = {fl(cap2)} vs {fl(wAB0)}")
    cap4 = (1 - F(34, 162)) / (F(160, 3) + F(34, 9) * F(28, 9))
    check("[audit] same relaxation for [15] 2.8(iii) Type I^(4) gives w < 8/659 = 0.012140 > w(A*B0) (order 4 only; "
          "Type IV/V not in [15]; D^(3) moduli are not 4-tuply dense)", cap4 == F(8, 659) and cap4 > wAB0, fl(cap4))


def secG():
    print("[G] App. A.4 range identities and [19] proof-of-Prop-1 ranges")
    import random
    rnd = random.Random(11)
    good = 0
    for _ in range(200):
        w = F(rnd.randint(1, 10**5), 10**7); d = F(rnd.randint(1, 10**5), 10**7); s = F(rnd.randint(1, 10**5), 10**6)
        e = []
        e.append((F(1, 2) - 4 * w - 2 * d) - (F(1, 4) + 14 * w + 4 * d) == (1 - 72 * w - 24 * d) / 4)
        e.append((F(1, 2) - s) - (F(1, 4) + 12 * w + 4 * d) == (1 - 48 * w - 16 * d - 4 * s) / 4)
        e.append((F(1, 2) - s) - (32 * w + 10 * d) == (1 - 64 * w - 20 * d - 2 * s) / 2)
        # PM 2.8(ii) TypeI^(2) at sigma'=1/2-gamma  <=> gamma > 1/4+14w+4d
        g = F(rnd.randint(1, 5 * 10**5), 10**6)
        e.append((56 * w + 16 * d + 4 * (F(1, 2) - g) < 1) == (g > F(1, 4) + 14 * w + 4 * d))
        good += all(e)
    check("A.4: overlap (1-72w-24d)/4, distances (1-48w-16d-4s)/4, (1-64w-20d-2s)/2; [15] 2.8(ii) start 1/4+14w+4d",
          good == 200, f"{good}/200 random points")


def secN():
    print("[N] negative controls (each condition must be FALSE)")
    P = load_ladder()
    top = max(P['rows']['o'], key=lambda R: R['w'])
    neg("old top row under [15] Thm 2.4(i) MPZ^(4) 600w+180d<7", 600 * top['w'] + 180 * top['d'] < 7,
        fl(600 * top['w'] + 180 * top['d']))
    neg("old top row via [15] Thm 2.8(iii) Type I^(4) at any sigma>1/10 (sigma=1/10)",
        ok(pm_thm28('iii', top['w'], top['d'], F(1, 10))))
    neg("old top row via order 2 ([15] 2.8(ii)) with sigma just above 1/10",
        ok(route_prime(2, top['w'], top['d'], F(1, 10) + F(1, 10**9))))
    for r, (a, b, k) in {1: (108, 30, 1), 2: (280, 80, 3), 3: (240, 80, 3)}.items():
        w = F(k, 2 * a); d = (k - a * w) / b + F(1, 10**9)     # just outside (2.15)
        found = False
        for j in range(1, 200):
            s = F(1, 10) + F(j, 10**4)
            if ok(route_prime(r, w, d, s)):
                found = True
        neg(f"r={r}: point just outside (2.15) admits a sigma in a grid above 1/10", found)
    w = F(253, 20000)
    neg("P2.22 example at d = 1e-6 (boundary)", ok(oai_222(3, w, F(1, 10**6))))
    check("P2.22: omega cap at d->0 from (2.14)c is a*/32 = 0.0126503125 > 253/20000 (example sits 3.125e-7 below)",
          A_ST / 32 > w and A_ST / 32 - w == F(3125, 10**10))
    neg("P2.22 at w = a*/32 (cap), d=1e-12", ok(oai_222(3, A_ST / 32, F(1, 10**12))))
    neg("P2.22 Type III at w = 0.0127 ([19] 4.1.1: just beyond 1/79 the Type III range is lost)",
        ok(route_minorant(3, F(127, 10**4), F(1, 10**9), F(1, 10**10))))
    neg("minorant at sigma_m via [15] Lemma 2.7 (needs sigma>1/10)", ok(pm_lem27(w, F(1, 10**7), SIGMA_M)))
    neg("A*B1 reachable by an order-3 prime estimate (needs w <= 0.01264985 < 1/80)",
        F(2742997, 10**7) + F(251, 1000) < F(1, 2) + 2 * F(1, 80))
    neg("[19] L19(6) region as printed (a4<a3 and a4>=a3) is nonempty (grid search)",
        any((a4 < a3 and a4 >= a3) for a3 in range(19038, 40481, 997) for a4 in range(19038, 40481, 991)))
    neg("mutated [8] (2.15) r=3 '240w+80d<4' still implied by sources (vertex test)",
        all(ok(route_prime(3, wv, dv, F(1, 10) + (4 - 240 * wv - 80 * dv) / 40))
            for (wv, dv) in [(F(4, 240) - F(1, 10**6), F(1, 10**9))]))
    neg("mutated Prop 2.16 transcription 54w+15d+4s (instead of 5s) agrees with PM 2.8(i) at (0.009,0.001,0.1)",
        (54 * F(9, 1000) + 15 * F(1, 1000) + 4 * F(1, 10) < 1) == ok(pm_thm28('i', F(9, 1000), F(1, 1000), F(1, 10))))


if __name__ == '__main__':
    secA(); secB(); secC(); secD(); secE(); secF(); secG(); secN()
    print(f"\n{NCHECK[0]} checks, {len(FAILS)} failures, {NNEG[0]} negative controls"
          + (": " + ", ".join(FAILS) if FAILS else ""))
    print(f"runtime {time.time() - T0:.2f} s")
    sys.exit(1 if FAILS else 0)
