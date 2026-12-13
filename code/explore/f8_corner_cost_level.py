# S104: copy of f8_corner_cost.py with the repair level as argv[1] (default 1/2); output runs/s104/.
"""F8 (Session 102): cost of a valid fallback on the mu-corner of Lichtman's
method (arXiv:2309.08522v1, (7.5), (7.8)).  Heuristic / exploratory (float).

Corner K = {(t, u): u <= t, t + 4u > 1}: for every modulus divisible by
p1 p2 (p1 = x^t >= p2 = x^u) and every N in (x^((1-t-2u)/2), x^u), no
factorisation d = abc meets Lichtman 2023 Prop. 5.2 (card F8, section 2), so
Prop. 6.6 gives nothing there.  Fallback: level 1/2 (Bombieri-Vinogradov,
absolute values, any bounded weights) for those terms.

Affected terms (the only ones whose two largest primes can lie in K):
  TC  (G(mu) = 1/mu - (TA+TB+TC)):  t in [tau1, mu], u in [eps, t], v in [eps, u]
  T5  (G5 = ... - T5):              t in [rho', mu], u in [rho', t], v in [eps, rho']
  M5  (G5 2-d, level vt(t)):        t in [mu, tau2], u in [rho', t]
  2-d eps-terms of G(mu), G5: F((lev - t - u)/eps) with (1/2 - t - u)/eps >= 40,
       so F - 1 = 0 in double precision (sieve2.P(s) = 0 for s >= 30): no change.
The f-terms enter with a minus sign, so lowering the level raises G by
  int_K (f(s_old) - f(s_new)) dv / (t u v^2),  s = (lev - t - u - v)/v.
Delta C = (SI * dG(mu) + dG5) / (5 e^gamma).

Usage: python3 code/explore/f8_corner_cost.py   (about 1 min)
"""
import os, sys, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
LNEW = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
TU = os.path.join(HERE, "..", "twinupper")

EG5 = 5 * math.exp(0.5772156649015329)


def load(sub):
    sys.path[:0] = [os.path.join(TU, sub)]
    for m in ("level", "sieve2"):
        sys.modules.pop(m, None)
    import level, sieve2
    sys.path.pop(0)
    return level, sieve2


def gl(a, b, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (a + b), 0.5 * (b - a) * w


def cost(sub, p, n_t=60, n_u=60, n_v=400):
    level, S = load(sub)
    L = level.Level("derived")
    rho, t3, t2, mu, t1, rhop, eps = (p[k] for k in ("rho", "t3", "t2", "mu", "t1", "rhop", "eps"))
    f = lambda s: 1.0 + S.Q(s)
    F = lambda s: 1.0 + S.P(s)

    def tri(ta, tb, ulo_f, vhi_f):
        """int over t in [ta,tb], u in [max(ulo_f(t),(1-t)/4), t], v in [eps, vhi_f(u)]"""
        tot = 0.0
        tlo = max(ta, 0.2)            # K needs t + 4u > 1 with u <= t, so t > 1/5
        if tb <= tlo:
            return 0.0
        # split t at points where the u-range's lower end switches
        T, WT = gl(tlo, tb, n_t)
        for t, wt in zip(T, WT):
            ulo = max(ulo_f(t), (1 - t) / 4)
            if ulo >= t:
                continue
            U, WU = gl(ulo, t, n_u)
            for u, wu in zip(U, WU):
                vhi = vhi_f(u)
                # log-spaced v nodes (integrand ~ 1/v^2, f - f differs only for moderate s)
                y, wy = gl(math.log(eps), math.log(vhi), n_v)
                v = np.exp(y); wv = wy * v
                X = np.stack([np.full_like(v, t), np.full_like(v, u), v], axis=1)
                lev = L.theta(X)
                lnew = np.minimum(lev, LNEW)
                d = f((lev - t - u - v) / v) - f((lnew - t - u - v) / v)
                tot += wt * wu * np.sum(wv * d / (t * u * v * v))
        return tot

    dTC = tri(t1, mu, lambda t: eps, lambda u: u)
    dT5 = tri(rhop, mu, lambda t: rhop, lambda u: rhop)
    # M5: (1/rho') int_mu^tau2 int_{rho'}^t F((vt(t)-t-u)/rho')/(tu), level vt(t) -> 1/2 on K
    dM5 = 0.0
    T, WT = gl(max(mu, 0.2), t2, n_t) if t2 > max(mu, 0.2) else ([], [])
    for t, wt in zip(T, WT):
        ulo = max(rhop, (1 - t) / 4)
        if ulo >= t:
            continue
        U, WU = gl(ulo, t, n_u)
        lev = float(level.vt1(np.array(t)))
        lnew = min(lev, LNEW)
        dM5 += wt * np.sum(WU * (F((lnew - t - U) / rhop) - F((lev - t - U) / rhop)) / (t * U)) / rhop
    dGmu = dTC
    dG5 = dT5 + dM5
    return dict(dTC=dTC, dT5=dT5, dM5=dM5, dGmu=dGmu, dG5=dG5)


if __name__ == "__main__":
    PR = dict(rho=0.275, t3=0.24589, t2=0.211, mu=0.210, t1=0.163, rhop=0.12313, eps=0.002)
    NEW = dict(rho=0.274, t3=0.2579, t2=0.204, mu=0.203, t1=0.174, rhop=0.12313, eps=0.002)
    R23 = dict(rho=0.270, t3=0.2539, t2=0.203, mu=0.199, t1=0.170, rhop=0.12313, eps=0.002)
    # SI from the certified/float assemblies: SI = (C*5e^g - sumG + H2)/G(mu)
    SI_PR0 = (3.2026705 * EG5 - 27.4828493 + 0.0182982857) / 5.8410658
    SI_NEW = 0.1611121708425458
    SI_PR23 = 0.16  # placeholder, replaced below if the 2023 assembly is found
    out = {}
    for name, sub, p, SI in [("pascadi_printed_theta0", "pascadi2025_p2", PR, SI_PR0),
                             ("retune_s101_theta0", "pascadi2025_p2", NEW, SI_NEW),
                             ("lichtman2023_printed_theta7/32", "indep2023", PR, None),
                             ("retune_2023_theta7/32", "indep2023", R23, None)]:
        c = cost(sub, p)
        c["SI"] = SI
        if SI is not None:
            c["dC"] = (SI * c["dGmu"] + c["dG5"]) / EG5
        else:
            c["dC_per_SI"] = "(SI*dGmu + dG5)/(5e^g) with SI ~ 0.16: %.3e" % ((0.16 * c["dGmu"] + c["dG5"]) / EG5)
        out[name] = c
        print(name, json.dumps(c), flush=True)
    json.dump(out, open(os.path.join(HERE, "..", "..", "runs", "s104", "f8_corner_cost_L%.6f.json" % LNEW), "w"), indent=1)
