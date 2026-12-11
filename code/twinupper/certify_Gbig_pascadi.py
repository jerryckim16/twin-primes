"""Session 98: theta = 0 variant of certify_Gbig_2023.py (Pascadi arXiv:2505.00653v2, Cor. 1.4): TH = 0 and the two
coincident lines of (6.2) merged (LINES has 2 entries; loops use len(LINES)); float references = Program 1 at theta = 0.
Generated from certify_Gbig_2023.py by text substitution. Original docstring follows.
Interval enclosure of G(c), c in {rho, tau2, tau3} > mu, of Lichtman arXiv:2309.08522v1 Sec. 7 (theta = 7/32,
alpha = 0, parameters (7.12)), via the exact reduction of code/twinupper/lichtman2023_Gn.py (module docstring):
    G(c) = -log(c/mu)/rho' + I(c),   I(c) = int_mu^c int_eps^rho' (F(s)-1) du dt / (t u^2),  s = (th(t)-t-u)/u.
Session 94 (research run, 9 Dec 2026), feasibility piece for interval G's. Program A (arb); compare with the float
Programs 1 and 2 (parts2023.jsonl, indep2023/).

Reduction (Proved here, elementary): with c(t) = th(t) - t > 0, s = c(t)/u - 1, ds = -c(t) du / u^2, so
    int_eps^rho' (F(s)-1) du/u^2 = (1/c(t)) [Psi(c/eps - 1) - Psi(c/rho' - 1)],   Psi(x) = int_2^x (F - 1).
We split Psi(c/eps-1) = Psi(S) + T(t), S = SMAX - 1, |T(t)| <= (c/eps - 1 - S) * delta, where delta bounds |F - 1|
on [S, oo): by the invariance lemma (notes, Session 94) |F-1|, |f-1| <= delta on [S-1, oo) once they are <= delta on
[S-1, S]; delta is read off the certified enclosures on [S-1, S].
The remaining t-integral of g(t) = (Psi(S) - Psi(A(t))) / (t c(t)), A(t) = c(t)/rho' - 1, is enclosed by the
composite midpoint rule with remainder (b-a)^3/24 g''(xi) on each subinterval (g is C^2 between the kinks of th, which
are split off exactly). g'' = P''Q + 2P'Q' + PQ'' with P = Psi(S) - Psi(A), P' = -(F(A)-1)A', P'' = -F'(A)A'^2,
Q = 1/D, D = t c(t), Q' = -D'/D^2, Q'' = (2D'^2 - D D'')/D^3.
"""
import sys, time
from flint import arb, ctx
from sieve_arb import SieveArb, hull

ctx.prec = 160
TH = arb(0)
rho, t3, t2, mu, t1, rhop, eps = (arb(x) for x in ("0.275", "0.24589", "0.211", "0.210", "0.163", "0.12313", "0.002"))
EG2 = 2 * arb.const_euler().exp()
# th(t) = min of (1+t)/2, (1-(3/2-2TH)t)/(1+TH), 1-3t/2  (alpha = 0; (6.2) with its third term)
LINES = [(arb(1) / 2, arb(1) / 2), (arb(1), -arb(3) / 2)]   # theta = 0: (1-(3/2)t)/1 = 1-3t/2


def kinks(a, b):
    pts = [a, b]
    for i in range(len(LINES)):
        for k in range(i):
            (a1, b1), (a2, b2) = LINES[i], LINES[k]
            x = (a2 - a1) / (b1 - b2)
            if x > a and x < b:
                pts.append(x)
    # sort by midpoint (kinks are well separated)
    return sorted(pts, key=lambda z: float(z.mid()))


def piece(m):
    """the line active at the (exact) point m: index of the min (must be certified strictly smallest)."""
    vals = [p + q * m for p, q in LINES]
    for i, v in enumerate(vals):
        if all(v < w for k, w in enumerate(vals) if k != i):
            return LINES[i]
    raise ValueError("ambiguous piece")


def Psi_any(S, x):
    if x.upper() <= 3:
        return EG2 * (x / 2).log() - (x - 2)
    return S.Psi_ball(x)


def F_any(S, x):
    if x.upper() <= 3:
        return EG2 / x
    return S.eval("F", x)


def dF_any(S, x):
    if x.upper() <= 3:
        return -EG2 / (x * x)
    if x.lower() < 3:
        return hull(-EG2 / (hull(x, arb(3)) ** 2), S.dF_ball(hull(arb(3), x)))
    return S.dF_ball(x)


def I_enclosure(S, c, M):
    SM = arb(S.SMAX - 1)
    PsiS = S.Psi[(S.SMAX - 1) * S.N]
    # delta: sup |F - 1|, |f - 1| on [SMAX-2, SMAX-1] from the certified cell ranges (invariance lemma)
    N = S.N
    lo = (S.SMAX - 2) * N
    delta = arb(0)
    for j in range(lo, lo + N):
        for R in (S.Fr[j], S.fr[j]):
            x = R - 1
            for e in (x.upper(), -x.lower()):     # exact endpoints, compared exactly
                if e > delta:
                    delta = e
    pts = kinks(mu, c)
    total = arb(0)
    tail = arb(0)
    for a, b in zip(pts[:-1], pts[1:]):
        m0 = (a + b) / 2
        p, q = piece(m0)                      # th = p + q t on [a, b]; c(t) = (p) + (q-1) t
        c0, c1 = p, q - 1
        A1 = c1 / rhop
        L = (b - a) / M
        for i in range(M):
            ta = a + i * L
            tb = ta + L
            tm = ta + L / 2
            # value at the midpoint
            cm = c0 + c1 * tm
            Am = cm / rhop - 1
            gm = (PsiS - Psi_any(S, Am)) / (tm * cm)
            # g'' on [ta, tb]
            T = hull(ta, tb)
            cT = c0 + c1 * T
            AT = cT / rhop - 1
            P = PsiS - Psi_any(S, AT)
            P1 = -(F_any(S, AT) - 1) * A1
            P2 = -dF_any(S, AT) * A1 * A1
            D = T * cT
            D1 = c0 + 2 * c1 * T
            D2 = 2 * c1
            Q = 1 / D
            Q1 = -D1 / (D * D)
            Q2 = (2 * D1 * D1 - D * D2) / (D * D * D)
            g2 = P2 * Q + 2 * P1 * Q1 + P * Q2
            total += L * gm + L ** 3 / 24 * g2
            # tail T(t) / (t c): |.| <= (c/eps - 1 - SM) delta / (t c), bounded on [ta, tb]
            BT = cT / eps - 1 - SM
            tb_ = BT * delta / D
            tail += L * arb(0, float(abs(tb_).upper()) * (1 + 1e-9))   # S94 audit slip 4: margin on the float radius
    return total + tail


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    t0 = time.time()
    S = SieveArb(N=N, SMAX=24)
    print(f"# sieve tables N={N}, SMAX=24 in {time.time()-t0:.1f}s; M={M} midpoint cells per smooth piece")
    float_vals = {"rho": -1.7889260868712078, "tau2": -0.03391597868876691, "tau3": -1.1045089139453765}
    for name, c in (("rho", rho), ("tau2", t2), ("tau3", t3)):
        t0 = time.time()
        I = I_enclosure(S, c, M)
        G = -(c / mu).log() / rhop + I
        fv = float_vals[name]
        ok = G.contains(arb(repr(fv)))
        print(f"G({name}) in {G.str(12, radius=True)}  rad {float(G.rad()):.2e}  float(P1) {fv!r} contained: {ok}  ({time.time()-t0:.1f}s)")
