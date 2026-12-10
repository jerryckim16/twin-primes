"""Float64 pilot recomputation of the G-integrals of Lichtman, arXiv:2309.08522v1, Sec. 7.1-7.2 ((7.2)-(7.9), (7.12)),
twin-prime case alpha = 0, Kim-Sarnak theta = 7/32. Program 1 (main session, Session 93). NOT a certificate.

Level functions as printed in (6.2), (6.4) (we keep the third term 1-(alpha*theta+3t)/2 of (6.2) and the term
(5-alpha*theta-3t3)/8 of w, both of which the notebook PrimeAPTwinTheta.nb omits; NB=True switches to the notebook's
form; the Session 93 checks (pilot notes section 9) show they agree on the integration domains).

Exact reductions (F = f = 1 where the argument is >= 17, i.e. |F-1|,|1-f| < 1e-14; checked by indep2023/check_args.py):
  G(c)  = 1/c + R(c)                                    c <= mu,     R(c): eps<v<u<t<c
  G(c)  = -log(c/mu)/rho' + int_mu^c int_eps^rho' (F(s)-1) du dt/(t u^2),  s=(th(t)-t-u)/u   c > mu
  G0    = -A/rho' + R0,  A = log(mu/rho'),               R0: rho'<t<mu, eps<v<u<rho'
  G5    = A^2/(2 rho') + J5 + R5,  J5 = (1/rho') int_mu^tau2 int_rho'^t F((th(t)-t-u)/rho') du dt/(tu),
                                                         R5: rho'<u<t<mu, eps<v<rho'
  G6    = (1/rho') int_tau2^tau3 int_rho'^tau1 F((th(t)-t-u)/rho') du dt/(tu)
  G7    = A7/rho' - 1/rho' + 1/tau1 + R7,  A7 = log(tau1/rho'),  R7: rho'<u<t<tau1, eps<v<u
  G8    = a(1/rho' - 1/tau1) + J8 + R8,  a = log(mu/tau1),  J8 = int_mu^tau2 int_rho'^tau1 F((th(t)-t-u)/u) du dt/(tu^2),
                                                         R8: tau1<t<mu, rho'<u<tau1, eps<v<u
  H2Wu  = int_mu^rho int_eps^rho' H(s) F(s) du dt/(t u^2)
R(...) = triple integral of (1 - f((th(t,u,v)-t-u-v)/v)) dv du dt/(t u v^2).
"""
import sys, json, time, math, os
import numpy as np
from scipy.integrate import quad
from sieve_functions import F, f, f_fast, EG2

# Session 97: env overrides for Pascadi arXiv:2505.00653v2 (proof of Cor. 1.4): LICHTMAN_TH=0 LICHTMAN_W=derived
# (theta = 0, and the second w-term corrected from w(t1,t3,t2) to w(t2,t1,t3)). Defaults reproduce Session 93.
TH = float(os.environ.get("LICHTMAN_TH", 7 / 32))
WVAR = os.environ.get("LICHTMAN_W", "printed")
assert WVAR in ("printed", "derived")
rho, t3, t2, mu, t1, rhop, eps = 0.275, 0.24589, 0.211, 0.210, 0.163, 0.12313, 0.002
if os.environ.get("LICHTMAN_PARAMS"):  # Session 97 exploration: "rho t3 t2 mu t1 rhop" (eps stays 0.002)
    rho, t3, t2, mu, t1, rhop = map(float, os.environ["LICHTMAN_PARAMS"].split())
NB = False
GL_X, GL_W = np.polynomial.legendre.leggauss(24)
TOL = dict(epsabs=1e-10, epsrel=1e-10, limit=200)
INF = np.inf

# th(s) = min of linear functions of s: (1+s)/2, (1-(3/2-2TH)s)/(1+TH), 1-3s/2 (alpha=0)
def th_lin():
    L = [(0.5, 0.5), (1 / (1 + TH), -(1.5 - 2 * TH) / (1 + TH))]
    if not NB:
        L.append((1.0, -1.5))
    return L


def th1(s):
    return min(a + b * s for a, b in th_lin())


def wlin():  # w's linear-in-x min pieces for the "third" variable x: ((5-4TH)-(3-4TH)x)/(8-6TH), (5-3x)/8
    L = [((5 - 4 * TH) / (8 - 6 * TH), -(3 - 4 * TH) / (8 - 6 * TH))]
    if not NB:
        L.append((5 / 8, -3 / 8))
    return L


def theta3(t, u, v):
    def w(a, b, c):  # w(t1,t2,t3)
        m = min(min(p + q * c for p, q in wlin()), 1 - 2 * b)
        return m if m >= (1 + a) / 2 else 0.0
    psi = lambda x, y: x if x >= y else 0.0
    w2 = w(t, v, u) if WVAR == "printed" else w(u, t, v)
    return max(th1(t), th1(u), th1(t + u), th1(t + u + v), w(t, u, v), w2,
               psi(th1(t + v), t + 2 * u + v), psi(th1(u + v), 2 * t + u + v))


# ---- segment machinery: a term is a list of (alpha, beta, lo, hi): value alpha+beta*v valid for v in [lo,hi]
def min_segments(lins, lo, hi):
    """segments of v -> min_i (a_i + b_i v) on [lo,hi]."""
    pts = {lo, hi}
    for i in range(len(lins)):
        for j in range(i):
            (a1, b1), (a2, b2) = lins[i], lins[j]
            if b1 != b2:
                x = (a2 - a1) / (b1 - b2)
                if lo < x < hi:
                    pts.add(x)
    pts = sorted(pts)
    out = []
    for a, b in zip(pts[:-1], pts[1:]):
        m = 0.5 * (a + b)
        al, be = min(lins, key=lambda p: p[0] + p[1] * m)
        out.append((al, be, a, b))
    return out


def psi_segments(segs, ha, hb):
    """restrict segments to where alpha+beta v >= ha + hb v."""
    out = []
    for al, be, a, b in segs:
        d0, d1 = al - ha, be - hb  # need d0 + d1 v >= 0
        lo, hi = a, b
        if d1 == 0:
            if d0 >= 0:
                out.append((al, be, lo, hi))
            continue
        x = -d0 / d1
        if d1 > 0:
            lo = max(lo, x)
        else:
            hi = min(hi, x)
        if hi > lo:
            out.append((al, be, lo, hi))
    return out


def comp_th(s0, lo, hi):  # v -> th(s0 + v)
    return min_segments([(a + b * s0, b) for a, b in th_lin()], lo, hi)


def theta_segments(t, u, lo, hi):
    S = []
    for c in (th1(t), th1(u), th1(t + u)):
        S.append((c, 0.0, lo, hi))
    S += comp_th(t + u, lo, hi)
    S += psi_segments(comp_th(t, lo, hi), t + 2 * u, 1.0)        # psi(th(t+v), t+2u+v)
    S += psi_segments(comp_th(u, lo, hi), 2 * t + u, 1.0)        # psi(th(u+v), 2t+u+v)
    # w(t,u,v) = psi(min(lin(v), 1-2u), (1+t)/2)
    S += psi_segments(min_segments(wlin() + [(1 - 2 * u, 0.0)], lo, hi), (1 + t) / 2, 0.0)
    if WVAR == "printed":  # w(t,v,u) = psi(min(lin(u), 1-2v), (1+t)/2)
        S += psi_segments(min_segments([(min(p + q * u for p, q in wlin()), 0.0), (1.0, -2.0)], lo, hi), (1 + t) / 2, 0.0)
    else:  # w(u,t,v) = psi(min(lin(v), 1-2t), (1+u)/2)
        S += psi_segments(min_segments(wlin() + [(1 - 2 * t, 0.0)], lo, hi), (1 + u) / 2, 0.0)
    return S


def theta3v(t, u, v):
    return np.array([theta3(t, u, x) for x in np.atleast_1d(v)])


def inner_v(lo, hi, t, u):
    """int_lo^hi (1 - f((theta(t,u,v)-t-u-v)/v)) dv / v^2, piecewise Gauss-Legendre."""
    if hi <= lo:
        return 0.0
    S = theta_segments(t, u, lo, hi)
    pts = {lo, hi}
    for al, be, a, b in S:
        pts.add(a); pts.add(b)
    for i in range(len(S)):
        for j in range(i):
            a1, b1, l1, h1 = S[i]
            a2, b2, l2, h2 = S[j]
            if b1 != b2:
                x = (a2 - a1) / (b1 - b2)
                if max(l1, l2, lo) < x < min(h1, h2, hi):
                    pts.add(x)
    cuts = sorted(p for p in pts if lo <= p <= hi)
    allp = set(cuts)
    tot = 0.0
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b - a < 1e-15:
            continue
        m = 0.5 * (a + b)
        act = [(al, be) for al, be, l, h in S if l <= m <= h]
        al, be = max(act, key=lambda p: p[0] + p[1] * m)
        sub = [a, b]
        for k in (2, 3, 4, 5, 6, 8, 16):
            den = k + 1 - be
            x = (al - t - u) / den
            if a < x < b:
                sub.append(x)
        sub = sorted(sub)
        for c, d in zip(sub[:-1], sub[1:]):
            x = 0.5 * (d - c) * GL_X + 0.5 * (c + d)
            th = al + be * x
            g = (1 - f_fast((th - t - u - x) / x)) / (x * x)
            tot += 0.5 * (d - c) * float(np.dot(GL_W, g))
    return tot


def R_triple(tlo, thi, ulo, uhi_fn, vhi_fn):
    def ft(t):
        return quad(lambda u: inner_v(eps, vhi_fn(t, u), t, u) / u, ulo, uhi_fn(t), **TOL)[0] / t
    return quad(ft, tlo, thi, **TOL)[0]


def Fs(s):
    return F(np.array([s]))[0]


def q2(fn, tlo, thi, ulo, uhi_fn, upts=None):
    def ft(t):
        a, b = ulo, uhi_fn(t)
        pts = [a, b] + ([p for p in upts(t) if a < p < b] if upts else [])
        pts = sorted(pts)
        return sum(quad(lambda u: fn(t, u), c, d, **TOL)[0] for c, d in zip(pts[:-1], pts[1:]))
    return quad(ft, tlo, thi, **TOL)[0]


def kinks_u(t, den_shift):
    """u where (th(t)-t-u)/u = k (k=2..16): u = (th(t)-t)/(k+1)."""
    return [(th1(t) - t) / (k + 1) for k in (2, 3, 4, 5, 6, 8, 16)]


def G_big(c):  # c > mu
    I = q2(lambda t, u: (Fs((th1(t) - t - u) / u) - 1) / (t * u * u), mu, c, eps, lambda t: rhop, lambda t: kinks_u(t, 0))
    return -math.log(c / mu) / rhop + I


H47 = [(2.0, 2.1, 0.0287118), (2.1, 2.2, 0.0280509), (2.2, 2.3, 0.0264697), (2.3, 2.4, 0.0241936),
       (2.4, 2.5, 0.0214619), (2.5, 2.6, 0.0183875), (2.6, 2.7, 0.0149960), (2.7, 2.8, 0.0117724),
       (2.8, 2.9, 0.0094724), (2.9, 3.0, 0.0090024)]


def H(s):
    for a, b, h in H47:
        if (a <= s <= b) if a == 2.0 else (a < s <= b):
            return h
    return 0.0


def H2Wu():
    pts = lambda t: [(th1(t) - t) / (1 + 2.0 + 0.1 * j) for j in range(11)]
    return q2(lambda t, u: H((th1(t) - t - u) / u) * Fs((th1(t) - t - u) / u) / (t * u * u), mu, rho, eps,
              lambda t: rhop, pts)


def J5():
    return q2(lambda t, u: Fs((th1(t) - t - u) / rhop) / (t * u), mu, t2, rhop, lambda t: t) / rhop


def G6():
    return q2(lambda t, u: Fs((th1(t) - t - u) / rhop) / (t * u), t2, t3, rhop, lambda t: t1) / rhop


def J8():
    return q2(lambda t, u: Fs((th1(t) - t - u) / u) / (t * u * u), mu, t2, rhop, lambda t: t1, lambda t: kinks_u(t, 0))


JOBS = {
    "R(mu)": lambda: R_triple(eps, mu, eps, lambda t: t, lambda t, u: u),
    "R(rho')": lambda: R_triple(eps, rhop, eps, lambda t: t, lambda t, u: u),
    "R(tau1)": lambda: R_triple(eps, t1, eps, lambda t: t, lambda t, u: u),
    "R0": lambda: R_triple(rhop, mu, eps, lambda t: rhop, lambda t, u: u),
    "R5": lambda: R_triple(rhop, mu, rhop, lambda t: t, lambda t, u: rhop),
    "R7": lambda: R_triple(rhop, t1, rhop, lambda t: t, lambda t, u: u),
    "R8": lambda: R_triple(t1, mu, rhop, lambda t: t1, lambda t, u: u),
    "Gbig(rho)": lambda: G_big(rho), "Gbig(tau2)": lambda: G_big(t2), "Gbig(tau3)": lambda: G_big(t3),
    "H2Wu": H2Wu, "J5": J5, "G6": G6, "J8": J8,
}

if __name__ == "__main__":
    out = sys.argv[1] if sys.argv[1].endswith(".jsonl") else "parts2023.jsonl"
    for name in [a for a in sys.argv[1:] if not a.endswith(".jsonl")]:
        T = time.time(); v = JOBS[name]()
        print(name, repr(v), round(time.time() - T, 1), flush=True)
        with open(out, "a") as fh:
            fh.write(json.dumps({"name": name, "value": v, "NB": NB, "TH": TH, "W": WVAR, "params": [rho, t3, t2, mu, t1, rhop]}) + "\n")
