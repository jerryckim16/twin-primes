#!/usr/bin/env python3
"""Card M twin re-tune, run 2 of 2 (2026-12-08).

Run:  /usr/bin/python3 -I code/parity/chen_twin_retune_run2.py [--fast] > code/parity/chen_twin_retune_run2.out

Part G (Goldbach control, mandatory): recompute the 14 components of WZS arXiv:2612.04863v1 Table 1 (p. 21)
from the prescriptions of Sect. 5 (p. 19-20) with the Goldbach caps (3.6)-(3.8) (alpha_Lich = 1, theta = 7/32),
and the signed sum L of (5.4).  Target: L = 5.20025515 (Claimed).
Part T (twins, only if the control passes): same machinery with Lichtman (6.2)/(6.4) at a = 0, theta = 0.
Every number printed comes from our own code; printed preprint values are used only as comparison targets.
"""
import sys, time, math, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chen_retune_engine import Fn, fn, Fn_exact, fn_exact, Caps, LIM, EG  # noqa: E402
import mpmath as mp  # noqa: E402

T0 = time.time()
FAST = "--fast" in sys.argv
NP = NF = 0


def check(name, ok, info=""):
    global NP, NF
    NP += bool(ok)
    NF += (not ok)
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""), flush=True)


# ------------------------------------------------------------------ quadrature
def cgl(a, b, panels, order):
    x, w = np.polynomial.legendre.leggauss(order)
    e = np.linspace(a, b, panels + 1)
    X = ((e[:-1, None] + e[1:, None]) / 2 + (e[1:, None] - e[:-1, None]) / 2 * x[None, :]).ravel()
    W = ((e[1:, None] - e[:-1, None]) / 2 * w[None, :]).ravel()
    return X, W


def unit(panels, order):
    return cgl(0.0, 1.0, panels, order)


def int1(g, a, b, res):
    """int_a^b g(t) dt"""
    X, W = cgl(a, b, *res)
    return float(np.sum(W * g(X)))


def int_ordered2(g, lo, hi, res, log=True):
    """int over lo <= t2 < t1 < hi of g(t1,t2) dt1 dt2  (log-variable map if log)"""
    u, wu = unit(*res)
    if log:
        L0, L1 = math.log(lo), math.log(hi)
        v1 = L0 + (L1 - L0) * u
        tot = 0.0
        for a, wa in zip(v1, wu):
            v2 = L0 + (a - L0) * u
            t1, t2 = math.exp(a), np.exp(v2)
            jac = (L1 - L0) * (a - L0) * t1 * t2
            tot += wa * np.sum(wu * jac * g(np.full_like(t2, t1), t2))
        return tot
    raise NotImplementedError


def int_ordered3(g, lo, hi, res, chunk=None):
    """int over lo <= t3 < t2 < t1 < hi of g(t1,t2,t3), log-variable map"""
    u, wu = unit(*res)
    L0, L1 = math.log(lo), math.log(hi)
    tot = 0.0
    U2, U3 = np.meshgrid(u, u, indexing="ij")
    W23 = np.outer(wu, wu)
    for a, wa in zip(L0 + (L1 - L0) * u, wu):
        v2 = L0 + (a - L0) * U2
        v3 = L0 + (v2 - L0) * U3
        t1, t2, t3 = math.exp(a), np.exp(v2), np.exp(v3)
        jac = (L1 - L0) * (a - L0) * (v2 - L0) * t1 * t2 * t3
        tot += wa * np.sum(W23 * jac * g(np.full_like(t2, t1), t2, t3))
    return tot


def int_box2(g, a1, b1, a2fun, b2fun, res, ordered_same=False):
    """int_{a1}^{b1} dt1 int_{a2(t1)}^{b2(t1)} g(t1,t2) dt2 (linear map)"""
    u, wu = unit(*res)
    tot = 0.0
    for t1, w1 in zip(a1 + (b1 - a1) * u, (b1 - a1) * wu):
        A, B = a2fun(t1), b2fun(t1)
        if B <= A:
            continue
        t2 = A + (B - A) * u
        tot += w1 * np.sum((B - A) * wu * g(np.full_like(t2, t1), t2))
    return tot


def int_box3(g, a1, b1, a2fun, b2fun, a3, b3, res):
    """int t1 in [a1,b1], t2 in [a2(t1), b2(t1)], t3 in [a3,b3] (t3 in log variable)"""
    u, wu = unit(*res)
    tot = 0.0
    L3a, L3b = math.log(a3), math.log(b3)
    U2, U3 = np.meshgrid(u, u, indexing="ij")
    W23 = np.outer(wu, wu)
    for t1, w1 in zip(a1 + (b1 - a1) * u, (b1 - a1) * wu):
        A, B = a2fun(t1), b2fun(t1)
        if B <= A:
            continue
        t2 = A + (B - A) * U2
        v3 = L3a + (L3b - L3a) * U3
        t3 = np.exp(v3)
        jac = (B - A) * (L3b - L3a) * t3
        tot += w1 * np.sum(W23 * jac * g(np.full_like(t2, t1), t2, t3))
    return tot


# ------------------------------------------------------------------ the WZS signed sum as a function of design
def components(cp, ends, res1, res2, res3, T0=0.49, h=1 / 500, verbose=True):
    """cp: Caps; ends = (al, be, d0, sg, ta).  Returns dict of components (H-units) following WZS Sect. 5."""
    al, be, d0, sg, ta = ends
    v, w, V = cp.v, cp.w, cp.V
    out = {}

    # ---- unmarked S1 (z = al), S2 (z = be): (5.5)-(5.7)
    def T1(t1):
        return np.maximum(v(t1), w(t1, t1, t1))

    def T2(t1, t2):
        return np.maximum.reduce([T1(t1), v(t2), v(t1 + t2), w(t1, t2, t2)])

    def root(z):
        base = 4 / z * float(fn(T0 / z))
        g1 = 4 * int1(lambda t: (Fn((T0 - t) / t) - Fn((T1(t) - t) / t)) / t ** 2, h, z, res1)

        def i2(t1, t2):
            P2 = t1 + t2
            TT2 = T2(t1, t2)
            on = TT2 > P2 + 2 * t2
            return np.where(on, 4 * (fn((TT2 - P2) / t2) - fn((T1(t1) - P2) / t2)) / (t1 * t2 ** 2), 0.0)
        g2 = int_ordered2(i2, h, z, res2)

        def i3(t1, t2, t3):
            P2 = t1 + t2
            P3 = P2 + t3
            TT2 = T2(t1, t2)
            on = TT2 > P2 + 2 * t2
            TT3 = np.maximum(V(t1, t2, t3), TT2)
            return np.where(on, 4 * (Fn((TT2 - P3) / t3) - Fn((TT3 - P3) / t3)) / (t1 * t2 * t3 ** 2), 0.0)
        g3 = int_ordered3(i3, h, z, res3)
        return base, g1, g2, g3

    for name, z in (("S1", al), ("S2", be)):
        b0, g1, g2, g3 = root(z)
        out[name] = b0 + g1 + g2 + g3
        out[name + "_parts"] = (b0, g1, g2, g3)

    # ---- single marks (5.8): upper (4/al) int F((T(u)-u)/al) du/u
    def Tsingle(u):
        m = np.maximum(v(u), 0.5)
        return np.where(m > 2 * u, m, 0.5)

    def single(a, b):
        return int1(lambda u: 4 / al * Fn((Tsingle(u) - u) / al) / u, a, b, res1)
    out["S3"] = single(al, d0)
    out["S456"] = single(d0, ta)
    out["S7"] = single(d0, sg)
    out["S4"] = single(d0, 0.25)

    # S3 saving
    def sav(t1, t2):
        Tn = np.maximum.reduce([v(t1), v(t2), v(t1 + t2), w(t1, t2, t2)])
        To = v(t1)
        on = To > t1 + 3 * al
        P2 = t1 + t2
        return np.where(on, 4 * (fn((Tn - P2) / t2) - fn((To - P2) / t2)) / (t1 * t2 ** 2), 0.0)
    # 2D: t1 in [al,d0], t2 in [h,al] (t2 in log variable)
    u, wu = unit(*res2)
    tot = 0.0
    for t1, w1 in zip(al + (d0 - al) * u, (d0 - al) * wu):
        v2 = math.log(h) + (math.log(al) - math.log(h)) * u
        t2 = np.exp(v2)
        tot += w1 * np.sum((math.log(al) - math.log(h)) * wu * t2 * sav(np.full_like(t2, t1), t2))
    out["sav3"] = tot

    # ---- pair terms (5.9)-(5.10)
    def Tpair(t1, t2):
        a_ = np.full_like(t1, al)
        T = np.maximum.reduce([v(t1), v(t2), v(t1 + t2), w(t1, t2, a_), w(t1, a_, t2), 0.5 + 0 * t1])
        return np.where(t1 <= d0, T, np.maximum(v(t1), 0.5))

    def pair_int(t1, t2):
        return 4 / al * fn((Tpair(t1, t2) - t1 - t2) / al) / (t1 * t2)
    ident = lambda t: t
    out["S8"] = int_box2(pair_int, al, be, lambda t: al, ident, res2)
    out["S9"] = int_box2(pair_int, be, d0, lambda t: al, lambda t: be, res2)
    out["S10"] = int_box2(pair_int, d0, sg, lambda t: al, lambda t: be, res2)
    out["SBB"] = int_box2(pair_int, be, d0, lambda t: be, ident, res2)

    def pgain(t1, t2, t3):
        T = Tpair(t1, t2)
        on = T > t1 + t2 + 2 * al
        P3 = t1 + t2 + t3
        Vn = np.maximum(V(t1, t2, t3), T)
        return np.where(on, 4 * (Fn((T - P3) / t3) - Fn((Vn - P3) / t3)) / (t1 * t2 * t3 ** 2), 0.0)
    out["g8"] = int_box3(pgain, al, be, lambda t: al, ident, h, al, res3)
    out["g9"] = int_box3(pgain, be, d0, lambda t: al, lambda t: be, h, al, res3)

    L7 = (6 * out["S1"] + out["S2"] - 4 * (out["S3"] - out["sav3"]) - 2 * out["S456"] - out["S7"]
          + 2 * (out["S8"] + out["g8"]) + 2 * (out["S9"] + out["g9"]) + out["S10"] + out["SBB"])
    out["L"] = L7 / 7
    return out


TABLE1 = dict(S1=12.475796, S2=6.951911, S3=9.699736, S456=3.259341 + 0.272400 + 2.296754, S7=2.207973,
              S8=1.744428, S9=1.382621, S10=0.712449, SBB=0.228061, sav3=0.004271, g8=0.017663, g9=0.005986)
DIR = dict(S1="lo", S2="lo", S3="up", S456="up", S7="up", S8="lo", S9="lo", S10="lo", SBB="lo", sav3="lo",
           g8="lo", g9="lo")
L_WZS = 5.20025515


# ------------------------------------------------------------------ emulation of WZS's directed certificates (Sect. 7)
QF_STEPS = [(1, 3, 1.0), (3, 13 / 4, 23 / 36), (13 / 4, 7 / 2, 3 / 10), (7 / 2, 15 / 4, 2 / 11), (15 / 4, 4, 1 / 15)]


def stepint(R1, R2, u, steps):
    """int_{R1}^{R2} q(R/u)/R^2 dR for a step function q (WZS p. 23 derivative gains)"""
    out = 0.0 * R1
    for a, b, q in steps:
        lo = np.maximum(R1, a * u)
        hi = np.minimum(R2, b * u)
        out = out + np.where(hi > lo, q * (1 / lo - 1 / hi), 0.0)
    return out


def emulate(cp, ends, res2=(90, 8), res3=(36, 6), T0=0.49, h=1 / 500):
    """Partial emulation of the certificate programs: grid Riemann sums (root.py M=4000 for g1; components.py
    M=32000 for single and pair terms) and the step lower bounds for Q_F, Q_f in the derivative gains.
    Grid losses in g2, g3 (root.py) and in the three-dimensional gain boxes are NOT emulated."""
    al, be, d0, sg, ta = ends
    v, w, V = cp.v, cp.w, cp.V
    e = {}
    T1 = lambda t: np.maximum(v(t), w(t, t, t))
    for nm, z in (("g1_S1", al), ("g1_S2", be)):
        M = 4000
        l = np.arange(round(h * M), math.floor(z * M + 1e-9)) / M
        r = l + 1 / M
        T1m = np.minimum(T1(l), T1(r))
        e[nm] = float(np.sum(np.maximum(Fn((T0 - l) / l) - Fn((T1m - l) / l), 0) * (1 / l - 1 / r) * 4))

    def Ts(u):
        m = np.maximum(v(u), 0.5)
        return np.where(m > 2 * u, m, 0.5)

    def up1(a, b, M=32000):
        l = np.arange(math.floor(a * M), math.ceil(b * M)) / M
        r = l + 1 / M
        return float(np.sum(4 / al * Fn(np.minimum((Ts(l) - l) / al, (Ts(r) - r) / al)) / l) / M)
    e["S3"], e["S4"], e["S7"] = up1(al, d0), up1(d0, 0.25), up1(d0, sg)

    def Tpair(t1, t2):
        a_ = np.full_like(t1, al)
        T = np.maximum.reduce([v(t1), v(t2), v(t1 + t2), w(t1, t2, a_), w(t1, a_, t2), 0.5 + 0 * t1])
        return np.where(t1 <= d0, T, np.maximum(v(t1), 0.5))

    def low2(a1, b1, a2, b2, tri, M=32000):
        i2 = np.arange(math.ceil(a2 * M - 1e-9), math.floor(b2 * M + 1e-9))
        tot = 0.0
        for i in range(math.ceil(a1 * M - 1e-9), math.floor(b1 * M + 1e-9)):
            j = i2[i2 < i] if tri else i2
            l1, r1 = i / M, (i + 1) / M
            l2, r2 = j / M, (j + 1) / M
            L1, R1 = np.full_like(l2, l1), np.full_like(l2, r1)
            Tm = np.minimum.reduce([Tpair(L1, l2), Tpair(L1, r2), Tpair(R1, l2), Tpair(R1, r2)])
            tot += np.sum(4 / al * fn((Tm - r1 - r2) / al) * math.log(r1 / l1) * np.log(r2 / l2))
        return float(tot)
    e["S8"] = low2(al, be, al, be, True)
    e["S9"] = low2(be, d0, al, be, False)
    e["S10"] = low2(d0, sg, al, be, False)
    e["SBB"] = low2(be, d0, be, d0, True)

    def pg(t1, t2, t3):
        T = Tpair(t1, t2)
        on = T > t1 + t2 + 2 * al
        P3 = t1 + t2 + t3
        Vn = np.maximum(V(t1, t2, t3), T)
        return np.where(on, 4 / (t1 * t2 * t3) * stepint(T - P3, Vn - P3, t3, QF_STEPS), 0.0)
    e["g8"] = int_box3(pg, al, be, lambda t: al, lambda t: t, h, al, res3)
    e["g9"] = int_box3(pg, be, d0, lambda t: al, lambda t: be, h, al, res3)
    Qf = lambda s: s * Fn_exact(s - 1) - s * fn_exact(s)
    QfB = [(2 + k / 4, 2 + (k + 1) / 4, float(Qf(2 + (k + 1) / 4))) for k in range(0, 240)]

    def sav(t1, t2):
        Tn = np.maximum.reduce([v(t1), v(t2), v(t1 + t2), w(t1, t2, t2)])
        To = v(t1)
        P2 = t1 + t2
        return np.where(To > t1 + 3 * al, 4 / (t1 * t2) * stepint(To - P2, Tn - P2, t2, QfB), 0.0)
    u, wu = unit(*res2)
    tot = 0.0
    for t1, w1 in zip(al + (d0 - al) * u, (d0 - al) * wu):
        t2 = np.exp(math.log(h) + (math.log(al) - math.log(h)) * u)
        tot += w1 * np.sum((math.log(al) - math.log(h)) * wu * t2 * sav(np.full_like(t2, t1), t2))
    e["sav3"] = tot
    return e


if __name__ == "__main__":
    print("=== E. engine checks ===")
    s = 3.7
    check("E f(3.7) = log(s-1)/s (normalized closed form on [2,4])", abs(float(fn(s)) - math.log(s - 1) / s) < 1e-8,
          f"{float(fn(s)):.10f}")
    check("E F(3.5) closed form 1/s (1 + int_2^{s-1} log(t-1)/t dt)",
          abs(float(Fn(3.5)) - float((1 + mp.quad(lambda t: mp.log(t - 1) / t, [2, 2.5])) / 3.5)) < 1e-8)
    check("E interpolation vs spectral at 50 random points < 3e-8",
          max(abs(float(Fn(x)) - float(Fn_exact(x))) + abs(float(fn(x)) - float(fn_exact(x)))
              for x in np.random.default_rng(1).uniform(1.01, 30, 50)) < 3e-8)
    check("E F(40), f(40) within 1e-15 of e^-g/2",
          abs(float(Fn_exact(40)) - LIM) < 1e-15 and abs(float(fn_exact(40)) - LIM) < 1e-15)
    check("E Q_f(3) = 3F(2) - 3f(3) = 3/2 - log 2",
          abs(float(3 * Fn_exact(2) - 3 * fn_exact(3)) - (1.5 - math.log(2))) < 1e-20)
    gb = Caps(7 / 32, 1)
    t = np.array([0.1, 0.2, 0.3])
    check("E Goldbach v = WZS (3.6) min((1+t)/2,(32-34t)/39,57/64-3t/2)",
          np.allclose(gb.v(t), np.minimum.reduce([(1 + t) / 2, (32 - 34 * t) / 39, 57 / 64 - 1.5 * t]), atol=1e-15))
    x, y, z = np.array([0.15]), np.array([0.1]), np.array([0.05])
    wz = np.minimum.reduce([(66 - 34 * z) / 107, 153 / 256 - 3 * z / 8, 1 - 2 * y])
    check("E Goldbach w = WZS (3.7)", np.allclose(gb.w(x, y, z), np.where(wz >= (1 + x) / 2, wz, 0)))
    check("E Goldbach mu = 25/128", abs(gb.mu - 25 / 128) < 1e-15)

    print("\n=== G1. Goldbach control: WZS Table 1 recomputed as exact integrals (Sect. 5 prescriptions) ===")
    ends = (9 / 100, 31 / 200, 25 / 128, 29 / 125, 29 / 100)
    resA = ((200, 8), (60, 8), (24, 6)) if not FAST else ((100, 8), (30, 8), (12, 6))
    resB = ((400, 8), (90, 8), (36, 6)) if not FAST else ((150, 8), (45, 8), (18, 6))
    tG = time.time()
    cA = components(gb, ends, *resA)
    cB = components(gb, ends, *resB)
    print(f"  two quadrature resolutions done [{time.time()-tG:.0f}s]", flush=True)
    for k in TABLE1:
        print(f"  {k:5s} ours A {cA[k]:.6f}  B {cB[k]:.6f}  |A-B| {abs(cA[k]-cB[k]):.1e}   Table1 {TABLE1[k]:.6f} "
              f"({DIR[k]})  ours-Table {cB[k]-TABLE1[k]:+.6f}")
    print("  S1 parts (base, g1, g2, g3):", ", ".join(f"{p:.6f}" for p in cB["S1_parts"]))
    print("  S2 parts (base, g1, g2, g3):", ", ".join(f"{p:.6f}" for p in cB["S2_parts"]))
    check("G1 quadrature: all components stable between resolutions A and B (< 2e-4)",
          all(abs(cA[k] - cB[k]) < 2e-4 for k in TABLE1))
    side = all((cB[k] >= TABLE1[k]) if DIR[k] == "lo" else (cB[k] <= TABLE1[k]) for k in TABLE1)
    check("G1 every exact component lies on the certified side of its Table 1 endpoint (12/12)", side)
    Lx = cB["L"]
    print(f"  L (exact integrals) A {cA['L']:.8f}  B {Lx:.8f}   WZS {L_WZS}   diff {Lx-L_WZS:+.3e} "
          f"(rel {(Lx-L_WZS)/L_WZS:+.2e})")
    check("G1 CONTROL: exact-integral L reproduces 5.20025515 to ~4 digits (|diff| < 5e-4)", abs(Lx - L_WZS) < 5e-4,
          f"{Lx:.6f}")
    # contribution of each component to the L gap
    co = dict(S1=6, S2=1, S3=-4, S456=-2, S7=-1, S8=2, S9=2, S10=1, SBB=1, sav3=4, g8=2, g9=2)
    print("  gap decomposition, coef*(ours-Table)/7:",
          ", ".join(f"{k} {co[k]*(cB[k]-TABLE1[k])/7:+.5f}" for k in co))

    print("\n=== G2. Partial emulation of the certificate programs (WZS Sect. 7) ===")
    tE = time.time()
    em = emulate(gb, ends)
    print(f"  [{time.time()-tE:.0f}s]")
    pairs = [("g1_S1", cB["S1_parts"][1], None), ("g1_S2", cB["S2_parts"][1], None)] + \
            [(k, cB[k], TABLE1.get(k, 3.259341 if k == "S4" else None)) for k in ("S3", "S4", "S7", "S8", "S9", "S10", "SBB",
                                                                         "g8", "g9", "sav3")]
    for k, ex, tb in pairs:
        print(f"  {k:6s} emulated {em[k]:.6f}" + (f"  exact {ex:.6f}" if ex is not None else "") +
              (f"  Table1 {tb:.6f}" if tb is not None else ""))
    check("G2 single marks S3, S7 grid-upper emulation within 3e-5 of Table 1",
          abs(em["S3"] - 9.699736) < 3e-5 and abs(em["S7"] - 2.207973) < 3e-5 and abs(em["S4"] - 3.259341) < 3e-5)
    check("G2 pair terms S8, S9, S10, SBB grid-lower emulation within 5e-4 of Table 1",
          all(abs(em[k] - TABLE1[k]) < 5e-4 for k in ("S8", "S9", "S10", "SBB")))
    check("G2 step-Q gains: Table <= emulated <= exact for g8, g9, sav3",
          all(TABLE1[k] <= em[k] <= cB[k] for k in ("g8", "g9", "sav3")))
    Le = 7 * Lx
    Le += 6 * (em["g1_S1"] - cB["S1_parts"][1]) + (em["g1_S2"] - cB["S2_parts"][1])
    Le += -4 * (em["S3"] - cB["S3"]) - (em["S7"] - cB["S7"]) - 2 * (em["S4"] - cB["S4"])
    for k in ("S8", "S9"):
        Le += 2 * (em[k] - cB[k])
    for k in ("S10", "SBB"):
        Le += em[k] - cB[k]
    Le += 2 * (em["g8"] - cB["g8"]) + 2 * (em["g9"] - cB["g9"]) + 4 * (em["sav3"] - cB["sav3"])
    Le /= 7
    print(f"  L with the emulated pieces substituted (S4-S6, S1/S2 bases, g2, g3 kept exact): {Le:.6f}; "
          f"WZS {L_WZS}; diff {Le-L_WZS:+.2e}")
    check("G2 CONTROL (emulated): L within 5e-4 of 5.20025515", abs(Le - L_WZS) < 5e-4, f"{Le:.6f}")
    check("G2 emulated L lies between WZS L and exact L", L_WZS <= Le <= Lx)

    print("\n=== N. negative controls ===")
    cN = components(gb, ends, *resA)
    cN_noBB = (7 * cN["L"] - cN["SBB"]) / 7
    check("N dropping SBB changes L by SBB/7 ~ 0.0326 (> 0.03)", cN["L"] - cN_noBB > 0.03)
    tw = Caps(0.0, 0)
    cT = components(tw, ends, *resA)
    print(f"  same WZS endpoints, twin caps (a=0, theta=0): L = {cT['L']:.6f}  (NOT a twin result; endpoints not re-tuned)")
    check("N twin caps at the Goldbach endpoints give a different L (> +0.05)", cT["L"] > Lx + 0.05)
    hK, hJ = 6.78273257, 0.473563690
    print(f"  Heuristic only (control failed; not asserted): (L_tw_exact - K_Gb*J_Gb)/2 = {(cT['L']-hK*hJ)/2:.4f} Pi; "
          f"with the Goldbach certificate loss {Lx-L_WZS:.4f} subtracted: {(cT['L']-(Lx-L_WZS)-hK*hJ)/2:.4f} Pi")
    print(f"\nSUMMARY: {NP} PASS, {NF} FAIL, runtime {time.time()-T0:.0f}s")
    print("Classification by the pre-stated rule: the control is the G1/G2 'CONTROL' lines.")
