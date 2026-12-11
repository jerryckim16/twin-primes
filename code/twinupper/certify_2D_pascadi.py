"""Session 99 (research run, 11 Dec 2026): theta = 0 variant of certify_2D_2023.py for Pascadi arXiv:2505.00653v2,
proof of Cor. 1.4 (p. 32). Generated from certify_2D_2023.py (S96, audited) by text substitution: TH = 0, the two
coincident lines of th merged (LINES has 2 entries: (1+t)/2 and 1-3t/2; loops use len(LINES)), float references =
Program 1 (parts_pascadi2025.jsonl) and Program 2 (pascadi2025_p2/out_2d.json) at theta = 0. The reduction
hypotheses (0 < s <= 3 on J5, G6, J8; c/eps - 1 > 3 for H2Wu) are re-certified by checks() at theta = 0.
Original docstring follows (its 'three lines' are two at theta = 0).
Interval enclosures of the two-dimensional terms J5, G6, J8, H2Wu of Lichtman, arXiv:2309.08522v1 Sec. 7
(theta = 7/32, alpha = 0, parameters (7.12)), as defined in code/twinupper/lichtman2023_Gn.py (module docstring):
  J5   = (1/rho') int_mu^tau2  int_rho'^t    F((c(t)-u)/rho') du dt/(t u)
  G6   = (1/rho') int_tau2^tau3 int_rho'^tau1 F((c(t)-u)/rho') du dt/(t u)
  J8   =          int_mu^tau2  int_rho'^tau1 F((c(t)-u)/u)    du dt/(t u^2)
  H2Wu =          int_mu^rho   int_eps^rho'  H(s) F(s) du dt/(t u^2),  s = (c(t)-u)/u,
with c(t) = th(t) - t, th(t) = min((1+t)/2, (1-(3/2-2TH)t)/(1+TH), 1-3t/2), E = 2 e^gamma.
Session 96 (research run, 10 Dec 2026). Program A2 (main session). Compare: float Programs 1 and 2 (parts2023.jsonl,
indep2023/out_2d.json).

Reduction (Proved here, elementary). On every domain the F-argument s satisfies 0 < s <= 3 (certified below by
interval evaluation of its extreme values, which are attained at u = rho' resp. u = t / u = tau1, since s is
decreasing in u), so F(s) = E/s exactly (linear sieve, F(s) = 2e^gamma/s on (0,3]). Then
  J5, G6: F((c-u)/rho')/(rho' t u) = E/(t u (c-u)),        J8: F(c/u-1)/(t u^2) = E/(t u (c-u)),
and int du/(u(c-u)) = (1/c) log(u/(c-u)), so
  J5 = E int_mu^tau2  (1/(t c)) [log(t/(c-t))    - log(rho'/(c-rho'))] dt,
  G6 = E int_tau2^tau3 (1/(t c)) [log(tau1/(c-tau1)) - log(rho'/(c-rho'))] dt,
  J8 = E int_mu^tau2  (1/(t c)) [log(tau1/(c-tau1)) - log(rho'/(c-rho'))] dt.
H2Wu: with s = c/u - 1, du/u^2 = -ds/c, and H(s) = 0 outside [2,3] (Wu's table, values as in lichtman2023_Gn.py),
  H2Wu = int_mu^rho (1/(t c)) P(A(t)) dt,  A(t) = c/rho' - 1,  P(A) = E sum_k h_k log(b_k / max(a_k, A))_+ ,
valid because the upper s-limit c/eps - 1 exceeds 3 (certified). The t-integrals are done by Arb's rigorous
integrator (acb.integral, Petras algorithm; the integrand is holomorphic near each piece, the analytic flag is passed
to every log so a branch-cut touch makes the result indeterminate), on pieces where th is one line and (for H2Wu)
the H-index of A(t) is constant. Split points that are not exact (kinks, crossings) are replaced by dyadic midpoints;
the sliver error is bounded explicitly (|t~ - t| * sup|integrand| over a ball, both lines).
Endpoint tolerances (S96 audit slip 2): line_on and H_pieces accept a comparison up to 1e-40 / 1e-35 only at
endpoints that are dyadic approximations (within 1e-45) of a kink or crossing; there the competing lines or
the H-boundary differ by at most |slope| * 1e-45 < 1e-40, so the selection is exact on the piece except on the
sliver, which sliver_bound covers. All certification checks raise (no assert), so python -O does not disable them.
"""
import sys, time
from flint import arb, acb, ctx

ctx.prec = 200
TH = arb(0)
rho, t3, t2, mu, t1, rhop, eps = (arb(x) for x in ("0.275", "0.24589", "0.211", "0.210", "0.163", "0.12313", "0.002"))
E = 2 * arb.const_euler().exp()
LINES = [(arb(1) / 2, arb(1) / 2), (arb(1), -arb(3) / 2)]   # theta = 0: (1-(3/2)t)/1 = 1-3t/2 merged
H47 = [("2.0", "2.1", "0.0287118"), ("2.1", "2.2", "0.0280509"), ("2.2", "2.3", "0.0264697"), ("2.3", "2.4", "0.0241936"),
       ("2.4", "2.5", "0.0214619"), ("2.5", "2.6", "0.0183875"), ("2.6", "2.7", "0.0149960"), ("2.7", "2.8", "0.0117724"),
       ("2.8", "2.9", "0.0094724"), ("2.9", "3.0", "0.0090024")]
H47 = [(arb(a), arb(b), arb(h)) for a, b, h in H47]
SLIVER = []   # (location, bound) log


def th_ball(t):
    """th on a real ball t (min of the lines in LINES, interval-wise; two lines at theta = 0)."""
    vals = [p + q * t for p, q in LINES]
    lo = min(v.lower() for v in vals)
    hi = min(v.upper() for v in vals)
    return arb(lo).union(arb(hi))


def dyadic(x):
    """an exact (dyadic) point inside the ball x."""
    return arb(x.mid())


def kinks_in(a, b):
    out = []
    for i in range(len(LINES)):
        for k in range(i):
            (a1, b1), (a2, b2) = LINES[i], LINES[k]
            x = (a2 - a1) / (b1 - b2)
            if x > a and x < b:
                out.append(x)
    return out


def line_on(a, b):
    """the line that is the min on [a, b], certified by exact checks at both endpoints (lines are affine) with a
    tolerance of 1e-40 at endpoints that are (dyadic approximations of) kinks."""
    tol = arb("1e-40")
    for i, (p, q) in enumerate(LINES):
        ok = True
        for x in (a, b):
            v = p + q * x
            for k, (p2, q2) in enumerate(LINES):
                if k != i and not (v <= p2 + q2 * x + tol):
                    ok = False
        if ok:
            return p, q
    raise ValueError("no certified min line on piece")


def integrate(g, pts):
    """sum of rigorous integrals of g(p, q, extra)(x, analytic) over consecutive pieces; pts: list of
    (point, extra) where 'extra' is the H-index for the piece starting there (None otherwise)."""
    tot = arb(0)
    for (a, ea), (b, _) in zip(pts[:-1], pts[1:]):
        p, q = line_on(a, b)
        fn = g(p, q, ea)
        r = acb.integral(fn, acb(a), acb(b), rel_tol=arb(2) ** -120)
        if not r.imag.contains(0) or not r.real.is_finite():
            raise ValueError("integral failed")
        tot += r.real
    return tot


def split_points(lo, hi, crossings=()):
    """exact split points: lo, hi exact; kinks and crossings replaced by dyadic points (sliver bound recorded)."""
    raw = kinks_in(lo, hi) + [c for c in crossings if c > lo and c < hi]
    pts = [lo, hi] + [dyadic(x) for x in raw]
    for x in raw:
        if float(x.rad()) > 1e-45:
            raise ValueError("split point too wide")
        SLIVER.append(x)
    return sorted(pts, key=lambda z: float(z.mid()))


def logA(z, a):
    return z.log(analytic=a)


def g_J5(p, q, _):
    c0, c1 = acb(p), acb(q - 1)
    def f(t, a):
        c = c0 + c1 * t
        return E * (logA(t / (c - t), a) - logA(acb(rhop) / (c - rhop), a)) / (t * c)
    return f


def g_G6J8(p, q, _):
    c0, c1 = acb(p), acb(q - 1)
    def f(t, a):
        c = c0 + c1 * t
        return E * (logA(acb(t1) / (c - t1), a) - logA(acb(rhop) / (c - rhop), a)) / (t * c)
    return f


def g_H(p, q, k):
    """piece where A(t) lies in [a_k, b_k] (k = index into H47), or A <= 2 (k = -1: P = full sum, constant)."""
    c0, c1 = acb(p), acb(q - 1)
    full_above = sum((h * (b / a).log() for (a, b, h) in H47[k + 1:]), arb(0))
    def f(t, an):
        c = c0 + c1 * t
        if k < 0:
            P = E * full_above
        else:
            a_, b_, h_ = H47[k]
            A = c / rhop - 1
            P = E * (h_ * logA(acb(b_) / A, an) + full_above)
        return P / (t * c)
    return f


def sliver_bound(gfun):
    """sup |integrand| near each recorded split point (both adjacent lines, a ball of radius 1e-30) times the
    distance |t~ - t| <= rad(t) (+ the dyadic offset, at most rad), times 2."""
    tot = arb(0)
    for x in SLIVER:
        ball = arb(x.mid(), 1e-30)
        m = 0.0
        for (p, q) in LINES:
            for kk in range(-1, len(H47)):
                v = gfun(p, q, kk)(acb(ball), False)
                if not v.is_finite():
                    raise ValueError("sliver bound not finite")
                m = max(m, float(abs(v).upper()))
        tot += 4 * arb(x.rad()) * arb(m * 1.01)
    return tot


def checks():
    """certify the reduction hypotheses on each domain by interval evaluation (s is monotone in u and t enters
    through c(t); we evaluate on t-strips of width 1/2000 to keep the hulls tight)."""
    def strips(lo, hi, n=2000):
        L = (hi - lo) / n
        for i in range(n):
            yield (lo + i * L).union(lo + (i + 1) * L)
    ok = True
    for name, lo, hi in (("J5", mu, t2), ("G6", t2, t3), ("J8", mu, t2)):
        for T in strips(lo, hi):
            c = th_ball(T) - T
            if name == "J5":
                smax, smin = (c - rhop) / rhop, (c - T) / rhop
            elif name == "G6":
                smax, smin = (c - rhop) / rhop, (c - t1) / rhop
            else:
                smax, smin = c / rhop - 1, c / t1 - 1
            if not (smax <= 3 and smin > 0):
                ok = False
    for T in strips(mu, rho):
        c = th_ball(T) - T
        if not (c / eps - 1 > 3 and c / rhop - 1 > 0):
            ok = False
    return ok


def H_crossings(lo, hi):
    """t where A(t) = a_k (k = 0..len), on each line piece; A decreasing in t (c' < 0 on every line)."""
    out = []
    for p, q in LINES:
        for a_ in [a for a, _, _ in H47] + [H47[-1][1]]:
            x = (p - rhop * (1 + a_)) / (1 - q)
            if x > lo and x < hi:
                # keep only if this line is the min at x (approximately; certified later by line_on)
                if abs(float((p + q * x - th_ball(x)).mid())) < 1e-30:
                    out.append(x)
    return out


def H_pieces(lo, hi):
    cr = H_crossings(lo, hi)
    pts = split_points(lo, hi, cr)
    res = []
    for a, b in zip(pts[:-1], pts[1:]):
        m = (a + b) / 2
        A = th_ball(m) - m
        A = A / rhop - 1
        k = -1
        for i, (a_, b_, _) in enumerate(H47):
            if A > a_ and A < b_:
                k = i
        if k == -1 and not (A < 2):
            raise ValueError("H index undetermined")
        # certify the index on the whole piece (A affine on the piece: check both endpoints with tolerance)
        for x in (a, b):
            Ax = (th_ball(x) - x) / rhop - 1
            tol = arb("1e-35")
            if k == -1:
                ok = Ax <= 2 + tol
            else:
                ok = Ax >= H47[k][0] - tol and Ax <= H47[k][1] + tol
            if not ok:
                raise ValueError("H index not certified on piece")
        res.append((a, k))
    res.append((pts[-1], None))
    return res


if __name__ == "__main__":
    t0 = time.time()
    if not checks():   # S96 audit slip 1: enforced, not just printed
        raise SystemExit("reduction hypotheses NOT certified")
    print(f"# prec {ctx.prec}; reduction hypotheses certified: True  ({time.time()-t0:.1f}s)")
    fl = {"J5": 0.039625638910835995, "G6": 0.6286878782189228, "J8": 0.018830159292402768, "H2Wu": 0.018298285697825583}
    fl2 = {"J5": 0.03962563891083601, "G6": 0.6286878782189228, "J8": 0.018830159292402768, "H2Wu": 0.018298285685397417}
    res = {}
    for name, g, lo, hi in (("J5", g_J5, mu, t2), ("G6", g_G6J8, t2, t3), ("J8", g_G6J8, mu, t2)):
        SLIVER.clear()
        pts = [(x, None) for x in split_points(lo, hi)]
        v = integrate(g, pts) + arb(0, float(sliver_bound(g).upper()))
        res[name] = v
    SLIVER.clear()
    pts = H_pieces(mu, rho)
    v = integrate(g_H, pts) + arb(0, float(sliver_bound(g_H).upper()))
    res["H2Wu"] = v
    for name, v in res.items():
        d1 = abs(v - arb(repr(fl[name]))).upper(); d2 = abs(v - arb(repr(fl2[name]))).upper()
        print(f"{name:5s} in {v.str(18, radius=True)}  |P1 - encl| <= {float(d1):.1e}  |P2 - encl| <= {float(d2):.1e}")
    print(f"# H2Wu pieces: {[(round(float(a.mid()), 6), k) for a, k in pts]}")
    print(f"# time {time.time()-t0:.1f}s")
