"""Interval-certified enclosures of the m = 1 ('delta') terms of Lichtman's Gamma_16..Gamma_19 (Gamma_20, Gamma_21:
exact emptiness check)
(arXiv:2109.02851v2, Lemma 6.2, (6.17)-(6.20); see notes/twin-upper-lichtman-pilot.md section 3).

delta_n = int dt du dv / (t u v w), w = 1 - t - u - v, over (t,u,v,w) in D_n (ordered as in the paper).
The v-integral is done in closed form,  int_lo^hi dv / (v (S - v)) = [log(v/(S-v))]_lo^hi / S,  S = 1 - t - u,
  lo = max(v_low, u, S - w_high),  hi = min(v_high, S - w_low, S/2 if v, w share a range),
and the remaining (t,u) integral over the triangle/box (u >= t when t,u share a range) is enclosed by
adaptive subdivision into boxes with ball (arb) arithmetic: each box contributes area x [lower, upper] of the
integrand over the box (boxes cutting the diagonal u = t use the indicator enclosure [0, 1]).
The result is a rigorous enclosure of delta_n for the parameter values printed in the paper (rho = 0.27195,
tau_1 = 0.16288, tau_2 = 0.20867, tau_3 = 0.24589, read as exact decimals).

Independent of lichtman_delta.py (float quad) except for the region description, which the S91 audit checked.
Run: python3 lichtman_delta_arb.py   [tol] [maxboxes]   (needs python-flint; defaults 2e-8, 3e6: about 2 min, ~3 GB)."""
import heapq
import sys
from flint import arb, ctx

ctx.prec = 80
MAXB = int(sys.argv[2]) if len(sys.argv) > 2 else 3000000
R = lambda s: arb(s)  # decimal strings -> balls containing the exact decimal
rho, t1, t2, t3 = R("0.27195"), R("0.16288"), R("0.20867"), R("0.24589")
ONE, ZERO = arb(1), arb(0)

# (t-range, u-range, v-range, w-range, u>=t needed, v<=w needed)
D = {16: ((t2, t3), (t2, t3), (t2, t3), (t2, t3), True, True),
     17: ((t2, t3), (t2, t3), (t2, t3), (t3, rho), True, False),
     18: ((t2, t3), (t2, t3), (t3, rho), (t3, rho), True, True),
     19: ((t1, t2), (t3, rho), (t3, rho), (t3, rho), False, True)}
# D_17: t<u<v all in [t2,t3) -- the ordering u <= v is imposed through lo = max(.., u, ..).
# D_19: u <= v through lo; v <= w through S/2.


def iv(a, b):
    """ball containing [lower(a), upper(b)]"""
    return arb(a.lower()).union(arb(b.upper()))


def _mx(xs):
    m = xs[0]
    for x in xs[1:]:
        if x > m:
            m = x
        elif not (x <= m):  # arb.lower()/upper() return exact (radius-0) balls, so endpoints are comparable
                            # (python-flint 0.9.0 behaviour, checked by the S92 audit)
            raise ValueError("incomparable")
    return m


def _mn(xs):
    m = xs[0]
    for x in xs[1:]:
        if x < m:
            m = x
        elif not (x >= m):
            raise ValueError("incomparable")
    return m


def imax2(xs):
    return arb(_mx([x.lower() for x in xs])).union(arb(_mx([x.upper() for x in xs])))


def imin2(xs):
    return arb(_mn([x.lower() for x in xs])).union(arb(_mn([x.upper() for x in xs])))


def pos(x):
    assert x.is_finite(), "non-finite ball: a box would be dropped silently (audit S92, issue 1)"
    lo = x.lower() if x.lower() > 0 else ZERO
    hi = x.upper() if x.upper() > 0 else ZERO
    return arb(lo).union(arb(hi))


def box_enclosure(n, ta, tb, ua, ub):
    """enclosure of the integral of g over [ta,tb] x [ua,ub] (an arb ball)"""
    (tl, th), (ul, uh), (vl, vh), (wl, wh), ut, vw = D[n]
    if ut and ub <= ta:  # box entirely in u <= t: contributes 0
        return ZERO
    t = iv(ta, tb)
    u = iv(ua, ub)
    S = ONE - t - u
    lo = imax2([vl, u, S - wh])
    his = [vh, S - wl] + ([S / 2] if vw else [])
    hi = imin2(his)
    # if hi < lo surely, the v-range is empty: integrand 0
    if hi.upper() <= lo.lower():
        g = ZERO
    else:
        L = lambda v: (v / (S - v)).log()
        # clamp hi to >= lo pointwise: integrand = (L(hi) - L(lo))_+ / (S t u); L increasing in v
        g = pos(L(hi) - L(lo)) / (S * t * u)
    if ut:
        if ua >= tb:
            ind = ONE
        else:  # box cut by the diagonal
            ind = ZERO.union(ONE)
        g = g * ind
    return g * (tb - ta) * (ub - ua)


def delta_enclosure(n, tol=1e-9, maxboxes=MAXB):
    (tl, th), (ul, uh) = D[n][0], D[n][1]
    # start from the exact decimal endpoints (as exact balls via mid of the decimal string balls' bounds: we use
    # outward endpoints so the boxes cover the region)
    T0, T1, U0, U1 = tl.lower(), th.upper(), ul.lower(), uh.upper()
    heap = []
    tot = ZERO
    first = box_enclosure(n, T0, T1, U0, U1)
    assert first.is_finite()
    heapq.heappush(heap, (-float(first.rad()), 0, (T0, T1, U0, U1), first))
    cnt = 1
    total_rad = float(first.rad())
    while heap and total_rad > tol and cnt < maxboxes:
        r, _, (a, b, c, d), e = heapq.heappop(heap)
        total_rad += r
        ma, mc = (a + b) / 2, (c + d) / 2
        for bx in ((a, ma, c, mc), (ma, b, c, mc), (a, ma, mc, d), (ma, b, mc, d)):
            ee = box_enclosure(n, *bx)
            cnt += 1
            total_rad += float(ee.rad())
            heapq.heappush(heap, (-float(ee.rad()), cnt, bx, ee))
    for _, _, _, e in heap:
        tot += e
    # The boxes cover [lower(tl), upper(th)] x [lower(ul), upper(uh)], which contains the exact decimal region; the
    # integrand is >= 0, so tot.upper() is a valid upper bound. For the lower bound subtract the integral over the
    # thin strips between the outward and the inward endpoints: at most sup(g) x strip area.
    gsup = (first / ((T1 - T0) * (U1 - U0))).upper()
    strip = (2 * tl.rad() + 2 * th.rad()) * (U1 - U0) + (2 * ul.rad() + 2 * uh.rad()) * (T1 - T0)
    lower = tot.lower() - (gsup * strip).upper()
    return arb(lower).union(arb(tot.upper())), cnt


if __name__ == "__main__":
    tol = float(sys.argv[1]) if len(sys.argv) > 1 else 2e-8
    printed = {16: "1.314e-4", 17: "3.15e-4", 18: "2.69e-4", 19: "1.64e-4"}
    total = ZERO
    ENC = {}
    for n in (16, 17, 18, 19):
        e, cnt = delta_enclosure(n, tol)
        ENC[n] = e
        total += e
        print(f"delta_{n} in [{float(e.lower()):.9e}, {float(e.upper()):.9e}]  boxes={cnt}  printed I_{n}={printed[n]}")
        sys.stdout.flush()
    print(f"sum delta_16..19 in [{float(total.lower()):.9e}, {float(total.upper()):.9e}]")
    # Gamma_20, Gamma_21: empty because the minimal exponent sum exceeds 1 (exact decimal check)
    m20, m21 = t2 + 4 * t3, 6 * t3
    print("Gamma_20 min sum tau2+4tau3 =", m20, "> 1:", m20 > 1, "; Gamma_21 min sum 6tau3 =", m21, "> 1:", m21 > 1)
    print("Gamma_16 max sum 4tau3 =", 4 * t3, "< 1:", 4 * t3 < 1)
    print("delta_18 lower bound > printed I_18 = 2.69e-4:", ENC[18].lower() > arb("2.69e-4"))
    print("sum delta_16..19 upper bound < printed sum I_16..19 = 8.794e-4:", total.upper() < arb("8.794e-4"))
