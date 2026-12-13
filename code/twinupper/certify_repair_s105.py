"""Session 105 (research run, 13 Dec 2026): interval enclosure of the S104 F8 repair cost (notes/twin-upper-f8-repair-s104.md
section 2; float version code/explore/f8_repair2021_s104.py) at the repaired point tau2 = 0.2032, rho' = 0.12513:
    R(tau2) = (2/5) int_{1/5}^{tau2} int_{lo(t)}^{t} [1/(L-t-u) - 1/(th(t)-t-u)] du dt/(t u),
    th(t) = (2-t)/3, lo(t) = max((1-2t)/3, rho'), L = 11/21 - eta (Maynard I's level 11/21 - eps; eta = 1e-9 > 0 here;
    R is decreasing in L, so the enclosure is an upper bound for every level >= 11/21 - 1e-9).
This is the change in C = G/(5 e^gamma) when the F-argument (th(t)-t-u)/rho' of G5's 2-d term is replaced by
(L-t-u)/rho' on the non-well-factorable part {u >= (1-2t)/3}, using F(s) = 2e^gamma/s on (0, 3] (certified below:
both arguments lie in (0, 3] on the region), so F(.)/(rho' t u)/(5e^gamma) = (2/5)/(t u (c - u)).
Exact reduction (Proved here, elementary): int du/(u(c-u)) = (1/c) log(u/(c-u)), so
    R = (2/5) int_{1/5}^{tau2} (1/t) [ (1/c1) log(t (c1-lo)/((c1-t) lo)) - (1/c2) log(t (c2-lo)/((c2-t) lo)) ] dt,
    c1 = L - t, c2 = th(t) - t = (2-4t)/3, lo = (1-2t)/3 (lo > rho' is certified).
The t-integral is done by Arb's rigorous integrator (acb.integral, analytic flag on every log).
Run: python3 certify_repair_s105.py   (< 1 s)."""
from flint import arb, acb, ctx

ctx.prec = 200
t2, rhop = arb("0.2032"), arb("0.12513")
L = arb(11) / 21 - arb("1e-9")
lo_t = arb(1) / 5


def chk(c, what):
    if not c:
        raise SystemExit("check failed: " + what)


def strips(a, b, n=2000):
    h = (b - a) / n
    for i in range(n):
        yield (a + i * h).union(a + (i + 1) * h)


# hypotheses on the region t in [1/5, tau2], u in [(1-2t)/3, t]
for T in strips(lo_t, t2):
    lo = (1 - 2 * T) / 3
    chk(lo > rhop, "lo > rho'")
    # s = (c - u)/rho' is decreasing in u: extremes at u = lo and u = t
    for c in (L - T, (2 - 4 * T) / 3):
        smax, smin = (c - lo) / rhop, (c - T) / rhop
        chk(smin > 0 and smax <= 3, "0 < s <= 3")
chk(L < (2 - t2) / 3, "L below th on the region (cost >= 0)")


def g(t, a):
    c1 = acb(L) - t
    c2 = (2 - 4 * t) / 3
    lo = (1 - 2 * t) / 3
    v1 = (t * (c1 - lo) / ((c1 - t) * lo)).log(analytic=a) / c1
    v2 = (t * (c2 - lo) / ((c2 - t) * lo)).log(analytic=a) / c2
    return (v1 - v2) / t


r = acb.integral(g, acb(lo_t), acb(t2), rel_tol=arb(2) ** -120)
chk(r.imag.contains(0) and r.real.is_finite(), "integral")
R = 2 * r.real / 5
print(f"# RESULT repair: R(0.2032) in {R.str(20, radius=True)}")
fl = 0.0002664907571485351   # S104 float (mpmath quad at L = 11/21), runs/s104/p1_final/result.json
print(f"float (S104, L = 11/21 exactly) {fl!r}; enclosure - float = {float((R - arb(repr(fl))).mid()):.3e} "
      f"(expected tiny and > 0: eta = 1e-9 lowers L)")
