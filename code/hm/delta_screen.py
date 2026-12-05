#!/usr/bin/env python3
"""delta screen for H_2 (option (A), notes/proposals/2026-12-02-restart-options.md; note notes/hm-delta-screen.md).

For each available distribution input, the smallest k for which PM8b Theorem 6.7 (implemented unchanged in
code/hm/pm8b_mk_lower.py, imported by path) certifies the criterion for DHL[k, 3] (m = 2).

Two kinds of input:
  * REGION inputs, MPZ[varpi, delta] for all (varpi, delta) with a*varpi + b*delta < c (PM8b Thm 3.10):
    as in pm8b_mk_lower.py, varpi = m/Mlow - 1/4 and delta = T (1/4 + varpi), T = beta/log k; the criterion
    is that this point lies in the region (for a union: in one of the regions).
  * POINT inputs (varpi0, delta0, kappa): the input is stated only at one level and one smoothness.
    Criterion (heuristic transfer, notes/hm-programme.md l. 143):
        M_k^{[T]} > m / ((1/4 + varpi0)(1 - kappa)),   with cap T <= T0 = delta0 / (1/4 + varpi0),
    i.e. beta <= T0 log k (M^{[T]} increases with T, so a smaller cap is a valid lower bound).
    kappa = 0 is PM8b Thm 3.10 itself.  Elementary floor: for F supported in [0,T]^k, Cauchy-Schwarz gives
    (int F dt_1)^2 <= T int F^2 dt_1, so M_k^{[T]} <= k T and the criterion needs k > threshold / T0.

All bounds are arb balls (rigorous given Thm 6.7); the optimisation over (theta, beta) and the bisection on k
(monotonicity in k assumed) are heuristic, as in pm8b_mk_lower.py.

Usage: /usr/bin/python3 -I code/hm/delta_screen.py [out.json]     (1 core, about a minute)
"""
import sys, os, json, time
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pm8b_mk_lower as P
from flint import arb, fmpq, ctx

M = 2  # H_2: DHL[k, 3]

# ---- inputs (sources: see notes/hm-delta-screen.md) --------------------------
REGIONS = {  # name: list of (a, b, c) meaning a*varpi + b*delta < c  (union over the list)
    'pm8a (PM8b Thm 2.5)':            [(600, 180, 7)],
    'stadlmann23 Cor 2':              [(80, Fr(80, 3), 1)],
    'oai186 Cor 2.19 r=1':            [(108, 30, 1)],
    'oai186 Cor 2.19 r=2':            [(280, 80, 3)],
    'oai186 Cor 2.19 r=3':            [(240, 80, 3)],
    'union pm8a + stadlmann23/oai186': [(600, 180, 7), (240, 80, 3), (280, 80, 3), (108, 30, 1)],
}
POINTS = {  # name: (varpi0, delta0, kappa)
    'sharifi TypeII (theta=0.5284, delta=1/108, kappa=139/200000)':
        (Fr(5284000, 10**7) / 2 - Fr(1, 4), Fr(1, 108), Fr(139, 200000)),
    'oai186 Prop 2.22 / [19] L18 minorant (varpi=253/20000, delta<1e-6, kappa=1/50000)':
        (Fr(253, 20000), Fr(1, 10**6), Fr(1, 50000)),
}

def A(x): return arb(fmpq(x.numerator, x.denominator)) if isinstance(x, Fr) else arb(x)

# ---- criteria -------------------------------------------------------------------
def region_margin(r, regs):
    Ml = arb(r['Mlow'].lower())
    w = arb(M) / Ml - arb(1) / 4
    d = r['T'] * (arb(M) / Ml)
    best = -1e9
    for a, b, c in regs:
        lhs = A(a) * w + A(b) * d
        best = max(best, (float(A(c).lower()) - float(lhs.upper())) / float(a))   # scaled to a varpi-margin
    return best, w, d

def point_threshold(w0, kap):
    return arb(M) / ((arb(1) / 4 + A(w0)) * (1 - A(kap)))

def point_margin(r, thr):
    return P.lo(r['Mlow']) - float(thr.upper())

# ---- optimisation (heuristic) and certification ---------------------------------
def optimise(k, crit, x0, beta_cap=None):
    old = ctx.prec; ctx.prec = 80
    def f(x):
        th, be = x
        if beta_cap is not None: be = min(be, beta_cap)
        if th <= 0 or be <= 0: return 1e9
        r = P.bound(k, fmpq(round(th * 10**8), 10**8), fmpq(round(be * 10**8), 10**8))
        return 1e9 if not r['ok'] else -crit(r)
    x, v = P.nelder_mead(f, x0, [0.01, 0.01])
    ctx.prec = old
    if beta_cap is not None: x = [x[0], min(x[1], beta_cap)]
    return x

def certify(k, crit, x, T0=None):
    th = fmpq(round(x[0] * 10**6), 10**6)
    be = fmpq(int(x[1] * 10**6), 10**6)          # round beta down
    if T0 is not None:
        while not bool(arb(be) / arb(k).log() <= A(T0)):   # rigorous: T = beta/log k <= T0
            be -= fmpq(1, 10**6)
    r = P.bound(k, th, be)
    if not r['ok']: return (False, th, be, None, r)
    mg = crit(r)
    return (mg > 0, th, be, mg, r)

def kmin(crit, lo_k, hi_k, x0, T0=None):
    cache = {}
    def good(k):
        if k not in cache:
            cap = None if T0 is None else float((A(T0) * arb(k).log()).lower())
            x = optimise(k, crit, x0, cap)
            cache[k] = certify(k, crit, x, T0)
        return cache[k][0]
    while not good(hi_k):
        lo_k, hi_k = hi_k, 2 * hi_k
    while good(lo_k):
        lo_k, hi_k = lo_k - 2000, lo_k
    while hi_k - lo_k > 1:
        mid = (lo_k + hi_k) // 2
        if good(mid): hi_k = mid
        else: lo_k = mid
    return hi_k, cache[hi_k], cache[lo_k], len(cache)

def s(x): return x.str(12, radius=False)

def main():
    ctx.prec = 256
    out = {'m': M, 'regions': {}, 'points': {}}
    t00 = time.time()
    # exact containment of the [8] Cor 2.19 regions (affine, so compare the two intercepts)
    def inter(a, b, c): return (Fr(c) / a, Fr(c) / b)
    r3 = inter(240, 80, 3)
    out['containment'] = {name: all(x <= y for x, y in zip(inter(*REGIONS[name][0]), r3))
                          for name in ('oai186 Cor 2.19 r=1', 'oai186 Cor 2.19 r=2', 'stadlmann23 Cor 2')}
    out['stadlmann_equals_oai186_r3'] = (inter(80, Fr(80, 3), 1) == r3)
    print('containment in r=3 region:', out['containment'], 'Cor2 == r3:', out['stadlmann_equals_oai186_r3'], flush=True)
    for name, regs in REGIONS.items():
        t0 = time.time()
        crit = lambda r, regs=regs: region_margin(r, regs)[0]
        k, (_, th, be, mg, r), prev, n = kmin(crit, 34000, 35500, [0.995, 0.852])
        _, w, d = region_margin(r, regs)
        out['regions'][name] = dict(constraints=[[str(a), str(b), str(c)] for a, b, c in regs], k_min=k,
            theta=str(th), beta=str(be), Mlow=s(r['Mlow']), varpi=s(w), delta=s(d), T=s(r['T']),
            margin=mg, k_minus_1_margin=prev[3], evaluations=n, seconds=round(time.time() - t0, 1))
        print(name, out['regions'][name], flush=True)
    for name, (w0, d0, kap) in POINTS.items():
        t0 = time.time()
        T0 = d0 / (Fr(1, 4) + w0)
        thr = point_threshold(w0, kap)
        floor = float((thr / A(T0)).upper())
        info = dict(varpi0=str(w0), delta0=str(d0), kappa=str(kap), T0=float(T0), threshold=s(thr),
                    k_floor_from_M_le_kT=floor)
        if floor < 10**6:
            crit = lambda r, thr=thr: point_margin(r, thr)
            k, (_, th, be, mg, r), prev, n = kmin(crit, 34000, 40000, [0.99, 0.4], T0=T0)
            info.update(k_min=k, theta=str(th), beta=str(be), T_used=s(r['T']), Mlow=s(r['Mlow']), margin=mg,
                        k_minus_1_margin=prev[3], evaluations=n)
            # break-even cap: smallest T0 (bisection, 12 steps) with the criterion holding at k = 34000 and 33999
            for kk in (33999,):
                lo_T, hi_T = Fr(35, 1000), Fr(10, 100)
                for _ in range(12):
                    mid = (lo_T + hi_T) / 2
                    cap = float((A(mid) * arb(kk).log()).lower())
                    ok = certify(kk, crit, optimise(kk, crit, [0.99, cap], cap), mid)[0]
                    if ok: hi_T = mid
                    else: lo_T = mid
                info['breakeven_T_for_k_33999'] = [float(lo_T), float(hi_T)]
                info['breakeven_delta_for_k_33999'] = [float(lo_T * (Fr(1, 4) + w0)), float(hi_T * (Fr(1, 4) + w0))]
        else:
            info['k_min'] = None
            info['note'] = 'k_min > k_floor (M_k^[T] <= kT); Thm 6.7 not run'
        info['seconds'] = round(time.time() - t0, 1)
        out['points'][name] = info
        print(name, info, flush=True)
    out['seconds'] = round(time.time() - t00, 1)
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'delta_screen.json')
    with open(path, 'w') as fh: json.dump(out, fh, indent=1)
    print('total seconds', out['seconds'])

if __name__ == '__main__':
    main()
