#!/usr/bin/env python3
"""Numerical checks for notes/parity-attempts/2026-12-02-shifted-convolutions.md (route card F).

Run: /usr/bin/python3 -I code/parity/shifted_conv_check.py > code/parity/shifted_conv_check.out
Standard library only. Nothing here proves an asymptotic; all output is Computed.

Sections
  A  Ramanujan-sum identity  sum_q c_q(h)/q^2 = sigma_{-1}(h)/zeta(2)  (truncated; exact arithmetic of c_q)
  B  Divisor correlation  sum_{n<=X} d(n)d(n+h)  vs the Duke-Friedlander-Iwaniec main term
     (Harcos, arXiv:math/0305299v1, Thm 1.3, a=b=1):
        int g(x,x+h) dx,  g = sum_q c_q(h)/q^2 (log x - l_q)(log(x+h) - l_q)
     with l_q = -2gamma + 2log q (this sign fits; the text as printed reads l_q = 2gamma + log q^2, which is
     run as a negative control and is off by ~30%).
     Other negative controls: leading term only (Ingham (6/pi^2) sigma_{-1}(h) X log^2 X, as quoted in MRT
     arXiv:1707.01315v3 Remark 1.2), and the h=1 main term used for h=2.
  C  The weight-2 newform of level 11, f = eta(z)^2 eta(11z)^2, normalised lambda_f(n) = a_n/sqrt(n):
     internal checks (Hecke relations, Hasse bound), then correlation sizes:
       sum lambda_f(n)lambda_f(n+h)   (cusp shifted convolution; literature: << X^{1/2+theta+eps})
       sum lambda_f(n)^2              (Rankin-Selberg; positive control, ~ c X)
       sum Lambda(n)lambda_f(n), sum Lambda(n)lambda_f(n+2), sum liouville(n)lambda_f(n+2)
       sum Lambda(n)Lambda(n+2)       (control: ~ 2 C_2 X)
  D  Smooth additive twists: for a modulus c, V(c) = variance over reduced a mod c of
     S_w(a/c) = sum_n w(n) bump(n/X) e(an/c), bump supported on (1,2). The main term of S_w(a/c) does not depend
     on a (for w = d and w = Lambda), so V(c) measures the non-main part. For w = d, Voronoi predicts a dual sum
     of length ~ c^2/X, hence V tiny for c^2 << X; for d_3 (GL(3)) the dual length is ~ c^3/X; for w = Lambda
     and a seeded random +-1 control, V ~ X.
"""
import math, cmath, random, time

T0 = time.time()
EULER_GAMMA = 0.5772156649015329
NPASS = 0
NFAIL = 0


def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))


# ---------------------------------------------------------------- sieves
X = 1_000_000
HMAX = 12
N = X + HMAX + 2
spf = list(range(N + 1))
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == p:
        for m in range(p * p, N + 1, p):
            if spf[m] == m:
                spf[m] = p
mu = [0] * (N + 1)
liou = [0] * (N + 1)
Lam = [0.0] * (N + 1)
mu[1] = 1
liou[1] = 1
for n in range(2, N + 1):
    p = spf[n]
    m = n // p
    liou[n] = -liou[m]
    mu[n] = 0 if m % p == 0 else -mu[m]
    q = n
    while q % p == 0:
        q //= p
    if q == 1:
        Lam[n] = math.log(p)
d = [0] * (N + 1)
for a in range(1, N + 1):
    for m in range(a, N + 1, a):
        d[m] += 1
d3 = [0] * (N + 1)
for a_ in range(1, N + 1):
    da = 0
    for m in range(a_, N + 1, a_):
        d3[m] += d[m // a_]
print("sieves done  %.1fs" % (time.time() - T0))


def ramanujan(q, h):
    s = 0
    g = math.gcd(q, h)
    for e in range(1, g + 1):
        if g % e == 0:
            s += e * mu[q // e]
    return s


def sigma_m1(h):
    return sum(1.0 / e for e in range(1, h + 1) if h % e == 0)


ZETA2 = math.pi ** 2 / 6

# ---------------------------------------------------------------- A
print("\n== A  Ramanujan expansion of the leading constant ==")
QA = 20000
for h in (1, 2, 3, 6, 12):
    s = sum(ramanujan(q, h) / q ** 2 for q in range(1, QA + 1))
    target = sigma_m1(h) / ZETA2
    check("A sum_{q<=%d} c_q(%d)/q^2 = sigma_-1(h)/zeta(2)" % (QA, h), abs(s - target) < 2 * sigma_m1(h) * h / QA,
          "sum=%.7f target=%.7f" % (s, target))

# ---------------------------------------------------------------- B
print("\n== B  binary additive divisor problem: computed vs DFI main term ==")
QB = 3000


def dfi_main(Xv, h, sign=-1):
    # sign=-1: l_q = -2gamma + 2log q  (fits the data; = density (log x + 2gamma - 2log q)/q of d(n)e(an/q));
    # sign=+1: l_q = +2gamma + 2log q  as printed in Harcos math/0305299v1 p. 12 (read literally) -> control.
    # int_0^X sum_q c_q(h)/q^2 (log x - l_q)^2 dx, using int_0^X (log x - l)^2 dx = X((L-l)^2 - 2(L-l) + 2);
    # replacing log(x+h) by log x changes the integral by O(h log X) (negligible here).
    L = math.log(Xv)
    tot = 0.0
    for q in range(1, QB + 1):
        c = ramanujan(q, h)
        if c == 0:
            continue
        l = sign * 2 * EULER_GAMMA + 2 * math.log(q)
        tot += c / q ** 2 * Xv * ((L - l) ** 2 - 2 * (L - l) + 2)
    return tot


def ingham_leading(Xv, h):
    return sigma_m1(h) / ZETA2 * Xv * math.log(Xv) ** 2


mains = {}
for h in (1, 2, 3, 6, 12):
    for Xv in (10 ** 5, X):
        S = sum(d[n] * d[n + h] for n in range(1, Xv + 1))
        M = dfi_main(Xv, h)
        mains[(h, Xv)] = M
        I = ingham_leading(Xv, h)
        err = S - M
        check("B DFI main term, h=%d X=%d: |S-M| <= 3 X^{2/3}" % (h, Xv), abs(err) <= 3 * Xv ** (2 / 3),
              "S=%d M=%.1f (S-M)/X^{2/3}=%.3f (S-M)/S=%.2e" % (S, M, err / Xv ** (2 / 3), err / S))
        check("B control (leading term only) is far off: |S-I| > 50 X^{2/3}, h=%d X=%d" % (h, Xv),
              abs(S - I) > 50 * Xv ** (2 / 3), "(S-Ingham_leading)/S=%.3f" % ((S - I) / S))
        Mp = dfi_main(Xv, h, sign=+1)
        check("B control (constant +2gamma as printed) is far off: |S-M+| > 50 X^{2/3}, h=%d X=%d" % (h, Xv),
              abs(S - Mp) > 50 * Xv ** (2 / 3), "(S-M+)/S=%.3f" % ((S - Mp) / S))
S2 = sum(d[n] * d[n + 2] for n in range(1, X + 1))
check("B control (h=1 main term used for h=2) fails", abs(S2 - mains[(1, X)]) > 100 * X ** (2 / 3),
      "(S_2 - M_1)/S_2=%.3f" % ((S2 - mains[(1, X)]) / S2))
print("B time %.1fs" % (time.time() - T0))

# ---------------------------------------------------------------- C
print("\n== C  newform 11a = eta(z)^2 eta(11z)^2 ==")
NC = 60_000
# pentagonal-number series P(q) = prod (1-q^n) = sum_k (-1)^k q^{k(3k-1)/2}, k in Z
pent = []
k = 0
while True:
    added = False
    for kk in ((k, -k) if k else (0,)):
        e = kk * (3 * kk - 1) // 2
        if e <= NC:
            pent.append((e, -1 if kk % 2 else 1))
            added = True
    if not added and k > 0:
        break
    k += 1


def mul_sparse(dense, sparse, step):
    out = [0] * (NC + 1)
    for e, s in sparse:
        sh = e * step
        if sh > NC:
            continue
        if s == 1:
            for i in range(NC + 1 - sh):
                out[i + sh] += dense[i]
        else:
            for i in range(NC + 1 - sh):
                out[i + sh] -= dense[i]
    return out


ser = [0] * (NC + 1)
ser[0] = 1
ser = mul_sparse(ser, pent, 1)
ser = mul_sparse(ser, pent, 1)
ser = mul_sparse(ser, pent, 11)
ser = mul_sparse(ser, pent, 11)
a = [0] + ser[:NC]  # f = q * prod(...): a_n = coefficient of q^{n-1}
print("a_1..a_12 =", a[1:13])
check("C a_1=1, a_2=-2, a_3=-1, a_5=1, a_7=-2 (11a)", a[1:4] == [1, -2, -1] and a[5] == 1 and a[7] == -2)
ok = True
for m in range(2, 300):
    for n in range(2, 300):
        if math.gcd(m, n) == 1 and m * n <= NC and a[m * n] != a[m] * a[n]:
            ok = False
check("C multiplicativity a_mn = a_m a_n, (m,n)=1, m,n<300", ok)
ok = True
for p in range(2, 400):
    if spf[p] == p and p != 11 and p * p <= NC:
        if a[p * p] != a[p] ** 2 - p:
            ok = False
check("C Hecke relation a_{p^2} = a_p^2 - p (p != 11, p < 400)", ok)
ok = all(abs(a[p]) <= 2 * math.sqrt(p) for p in range(2, NC + 1) if spf[p] == p)
check("C Hasse bound |a_p| <= 2 sqrt p, p <= %d" % NC, ok)
lam = [0.0] + [a[n] / math.sqrt(n) for n in range(1, NC + 1)]
XC = NC - 3
def corr(f, g, h, Xv=XC):
    return sum(f[n] * g[n + h] for n in range(1, Xv + 1))
rs = corr(lam, lam, 0)
check("C Rankin-Selberg control sum lambda_f(n)^2 ~ cX (c in [0.3,3])", 0.3 < rs / XC < 3, "sum/X=%.4f" % (rs / XC))
for h in (1, 2):
    s = corr(lam, lam, h)
    check("C cusp shifted convolution sum lambda_f(n)lambda_f(n+%d) small: |s| < 5 X^{0.6}" % h, abs(s) < 5 * XC ** 0.6,
          "s=%.1f s/X^{1/2}=%.2f s/X=%.2e" % (s, s / XC ** 0.5, s / XC))
s = corr(Lam, lam, 0)
check("C sum Lambda(n)lambda_f(n)/X small (<0.02)", abs(s) / XC < 0.02, "s/X=%.2e s/X^{1/2}=%.2f" % (s / XC, s / XC ** 0.5))
s = corr(Lam, lam, 2)
check("C sum Lambda(n)lambda_f(n+2)/X small (<0.02)", abs(s) / XC < 0.02, "s/X=%.2e s/X^{1/2}=%.2f" % (s / XC, s / XC ** 0.5))
s = corr(liou, lam, 2)
check("C sum liouville(n)lambda_f(n+2)/X small (<0.02)", abs(s) / XC < 0.02, "s/X=%.2e s/X^{1/2}=%.2f" % (s / XC, s / XC ** 0.5))
s = corr(Lam, Lam, 2)
C2 = 1.0
for p in range(3, 10 ** 5):
    if spf[p] == p:
        C2 *= 1 - 1 / (p - 1) ** 2
check("C control sum Lambda(n)Lambda(n+2)/X ~ 2C_2 (within 5%)", abs(s / XC / (2 * C2) - 1) < 0.05,
      "s/X=%.4f 2C_2=%.4f" % (s / XC, 2 * C2))
for nm, f in (("mu", mu), ("liouville", liou)):
    s = corr(f, f, 2)
    check("C control sum %s(n)%s(n+2)/X small (<0.02)" % (nm, nm), abs(s) / XC < 0.02, "s/X=%.2e" % (s / XC))
# GL(2) shifted convolution of Eisenstein type: r_2(n)/4 = (1*chi_4)(n)
r2 = [0] * (NC + 3)
for e in range(1, NC + 3):
    chi = 0 if e % 2 == 0 else (1 if e % 4 == 1 else -1)
    if chi:
        for m in range(e, NC + 3, e):
            r2[m] += chi
s = corr(Lam, r2, 2)
check("C Eisenstein-type sum Lambda(n) r_2(n+2)/4 /X is of order 1 (parity-blind main term; >0.3)", s / XC > 0.3,
      "s/X=%.4f" % (s / XC))
print("C time %.1fs" % (time.time() - T0))

# ---------------------------------------------------------------- D
print("\n== D  smooth additive twists: variance over reduced a of S_w(a/c), w = bump on (X,2X) ==")
random.seed(20261202)
rnd = [0] + [random.choice((-1, 1)) for _ in range(N)]


def bump(t):
    return math.exp(-1.0 / ((t - 1.0) * (2.0 - t))) if 1.0 < t < 2.0 else 0.0


def twist_var(w, c, Xv):
    R = [0.0] * c
    for n in range(Xv + 1, 2 * Xv):
        R[n % c] += w[n] * bump(n / Xv)
    vals = []
    for aa in range(1, c):
        if math.gcd(aa, c) == 1:
            vals.append(sum(R[r] * cmath.exp(2j * math.pi * aa * r / c) for r in range(c)))
    mean = sum(vals) / len(vals)
    return sum(abs(v - mean) ** 2 for v in vals) / len(vals), abs(mean)


XD1, XD2 = 100_000, 500_000
exps = {"d": [], "Lambda": [], "rnd": []}
small_d = []
ratio_dL = []
ratio_d3L = []
for c in (7, 30, 101, 210, 331):
    line = "c=%4d (c^2/X=%.3f)" % (c, c * c / XD2)
    for nm, w in (("d", d), ("Lambda", Lam), ("rnd", rnd), ("d3", d3)):
        v1, _ = twist_var(w, c, XD1)
        v2, m2 = twist_var(w, c, XD2)
        e = math.log(max(v2, 1e-300) / max(v1, 1e-300)) / math.log(XD2 / XD1)
        if nm == "d":
            small_d.append((c, v2 / XD2))
            vd2 = v2
        elif nm in exps:
            exps[nm].append(e)
        if nm == "Lambda":
            ratio_dL.append((c, vd2 / v2))
            vL2 = v2
        if nm == "d3":
            ratio_d3L.append((c, v2 / vL2))
        line += " | %s: V/X=%.3e |mean|/X=%.3e" % (nm, v2 / XD2, m2 / XD2)
    print(line)
check("D d_3 (GL(3) Eisenstein; Voronoi dual length ~ c^3/X): V_d3/V_Lambda < 1e-3 for c^3 <= X/100",
      all(r < 1e-3 for c, r in ratio_d3L if c ** 3 <= XD2 / 100), str(["%d:%.1e" % cr for cr in ratio_d3L]))
check("D degree ladder: for every c >= 30, V_d3/V_Lambda > 100 * V_d/V_Lambda (d_3 loses rigidity at smaller c)",
      all(r3 > 100 * r2 for (c, r3), (_, r2) in zip(ratio_d3L, ratio_dL) if c >= 30))
mL = sum(exps["Lambda"]) / len(exps["Lambda"])
mr = sum(exps["rnd"]) / len(exps["rnd"])
check("D V_d/V_Lambda < 1e-3 for every c with c^2 <= X/10 (Voronoi: dual sum of length c^2/X essentially empty)",
      all(r < 1e-3 for c, r in ratio_dL if c * c <= XD2 / 10), str(["%d:%.1e" % cr for cr in ratio_dL]))
check("D V_d/V_Lambda increases with c (leakage as c^2/X grows)",
      all(ratio_dL[i][1] < ratio_dL[i + 1][1] for i in range(len(ratio_dL) - 1)))
check("D Lambda: mean growth exponent of V in X (1e5 -> 5e5) in [0.8,1.2]", 0.8 <= mL <= 1.2, "%.3f" % mL)
check("D control: random +-1 exponent in [0.8,1.2]", 0.8 <= mr <= 1.2, "%.3f" % mr)
print("D time %.1fs" % (time.time() - T0))

print("\nTOTAL: %d PASS, %d FAIL, %.1fs" % (NPASS, NFAIL, time.time() - T0))
