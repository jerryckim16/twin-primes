"""S105 audit: independent float spot checks (own F/f tables, mpmath/scipy) at the S104 repaired point."""
import numpy as np, mpmath as mp
from numpy.polynomial import chebyshev as C
from scipy.integrate import quad, dblquad
mp.mp.dps = 30
rho, rhop, t1, t2, t3, eps = 0.27095, 0.12513, 0.16488, 0.2032, 0.24139, 0.002
E = 2 * np.exp(np.euler_gamma)
DEG, KMAX = 40, 60
x = np.cos(np.pi * (np.arange(DEG + 1) + .5) / (DEG + 1))  # [-1,1]
Fc, fc = {}, {}   # Chebyshev coeffs on [k,k+1] in variable y=2(s-k)-1
def fit(k, fn): return C.chebfit(x, fn(k + (x + 1) / 2), DEG)
def ev(d, s):
    k = int(np.floor(s)); return C.chebval(2 * (s - k) - 1, d[k])
def integ(d, a, b):  # int_a^b of table d, a<b, integer-aligned pieces
    tot = 0.0; k = int(np.floor(a))
    while k < b:
        lo, hi = max(a, k), min(b, k + 1)
        if hi > lo:
            ci = C.chebint(d[k]) * 0.5
            tot += C.chebval(2 * (hi - k) - 1, ci) - C.chebval(2 * (lo - k) - 1, ci)
        k += 1
    return tot
for k in (1, 2): Fc[k] = fit(k, lambda s: E / s)
fc[1] = fit(1, lambda s: 0 * s)
for k in (2, 3): fc[k] = fit(k, lambda s: E * np.log(s - 1) / s)
# cumulative integrals via node-wise evaluation
for k in range(3, KMAX):
    # F on [k,k+1]: sF = E + int_2^{s-1} f   (needs f up to k)
    Fc[k] = fit(k, lambda S: np.array([(E + integ(fc, 2, s - 1)) / s for s in S]))
    if k + 1 >= 4 and k + 1 not in fc:
        # f on [k+1,k+2]: s f = int_1^{s-1} F (needs F up to k+1)
        pass
    if k >= 4:
        fc[k] = fit(k, lambda S: np.array([integ(Fc, 1, s - 1) / s for s in S]))
    if k == 3:
        pass
# fc[4..] built in loop needs F up to k-1 ok; F[k] needs f up to k-1 ok
def F(s): return E / s if s <= 3 else (1.0 if s >= KMAX - 1 else ev(Fc, s))
print("F(3.5)", F(3.5), "F(5)", F(5.0), "F(10)-1", F(10.0) - 1)
def Psi(X):
    if X <= 3: return E * np.log(X / 2) - (X - 2)
    Xc = min(X, KMAX - 1)
    return E * np.log(1.5) - 1 + integ(Fc, 3, Xc) - (Xc - 3)
def Gbig(c):
    g = lambda t: (Psi(((2 - t) / 3 - t) / eps - 1) - Psi(((2 - t) / 3 - t) / rhop - 1)) / (t * ((2 - t) / 3 - t))
    I = quad(g, 0.2, c, epsabs=1e-14, epsrel=1e-13, limit=200)[0]
    return -np.log(5 * c) / rhop + I
for nm, c in (("rho", rho), ("tau2", t2), ("tau3", t3)):
    print(f"Gbig({nm}) = {Gbig(c):.13f}")
# direct 2-d version of Gbig(tau2) (no reduction)
th = lambda t: (2 - t) / 3
def Gbig_direct(c):
    def inner(t):
        cc = th(t) - t
        brk = sorted({b for b in (cc / 4, cc / 3, cc / 5, cc / 10) if eps < b < rhop})
        return quad(lambda u: (F(cc / u - 1) - 1) / (t * u * u), eps, rhop, points=brk, epsabs=1e-13, epsrel=1e-12, limit=400)[0]
    return -np.log(5 * c) / rhop + quad(inner, 0.2, c, epsabs=1e-12, epsrel=1e-12, limit=100)[0]
print(f"Gbig(tau2) direct 2-d = {Gbig_direct(t2):.13f}")
# H2Wu
H47 = [(2.0, 2.1, 0.0287118), (2.1, 2.2, 0.0280509), (2.2, 2.3, 0.0264697), (2.3, 2.4, 0.0241936),
       (2.4, 2.5, 0.0214619), (2.5, 2.6, 0.0183875), (2.6, 2.7, 0.0149960), (2.7, 2.8, 0.0117724),
       (2.8, 2.9, 0.0094724), (2.9, 3.0, 0.0090024)]
Em = 2 * mp.e ** mp.euler
S = sum(mp.mpf(h) * mp.log(mp.mpf(b) / mp.mpf(a)) for a, b, h in H47)
r = mp.mpf("0.27095"); q = mp.mpf(1) / 4
H2 = Em * S * mp.mpf(3) / 2 * (mp.log(r / (1 - 2 * r)) - mp.log(q / (1 - 2 * q)))
print("H2Wu closed form", mp.nstr(H2, 18), " A(1/4) =", (2 - 4 * .25) / 3 / rhop - 1, " c(rho)/eps-1 =", (2 - 4 * rho) / 3 / eps - 1)
# H2Wu direct dblquad over t in [1/4,rho], u in [eps,rho'] with H step
def Hs(s):
    for a, b, h in H47:
        if a <= s <= b: return h
    return 0.0
def h2inner(t):
    cc = th(t) - t
    pts = [cc / (1 + a) for a, _, _ in H47] + [cc / 4]
    pts = sorted(p for p in pts if eps < p < rhop)
    return quad(lambda u: E / (cc / u - 1) * Hs(cc / u - 1) / (t * u * u), eps, rhop, points=pts, epsabs=1e-15, epsrel=1e-13, limit=400)[0]
print("H2Wu direct", quad(h2inner, 0.25, rho, epsabs=1e-15, epsrel=1e-13)[0])
# J5, G6, J8 direct (F = E/s, s <= 3 asserted pointwise)
def Fchk(s):
    assert 0 < s <= 3, s
    return E / s
J5 = dblquad(lambda u, t: Fchk((th(t) - t - u) / rhop) / (rhop * t * u), 0.2, t2, lambda t: rhop, lambda t: t, epsabs=1e-15, epsrel=1e-13)[0]
G6 = dblquad(lambda u, t: Fchk((th(t) - t - u) / rhop) / (rhop * t * u), t2, t3, lambda t: rhop, lambda t: t1, epsabs=1e-15, epsrel=1e-13)[0]
J8 = dblquad(lambda u, t: Fchk((th(t) - t - u) / u) / (t * u * u), 0.2, t2, lambda t: rhop, lambda t: t1, epsabs=1e-15, epsrel=1e-13)[0]
print(f"J5 {J5:.15f}  G6 {G6:.15f}  J8 {J8:.15f}")
# repair, direct dblquad, L = 11/21 and 11/21 - 1e-9
for L in (11 / 21, 11 / 21 - 1e-9):
    Rr = dblquad(lambda u, t: 0.4 * (1 / (L - t - u) - 1 / (th(t) - t - u)) / (t * u), 0.2, t2,
                 lambda t: max((1 - 2 * t) / 3, rhop), lambda t: t, epsabs=1e-17, epsrel=1e-12)[0]
    print(f"repair L={L!r}: {Rr:.15e}")
# monotonicity: 2/5 * (1/(L-t-u) - ...) decreasing in L wherever L > t+u: min over region of L-t-u
print("min L-t-u on repair region:", 11 / 21 - 2 * t2, " min th-t-u:", th(t2) - 2 * t2)
