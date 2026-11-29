#!/usr/bin/env python3
"""Rung 186: independent check of the cap forms (2.12) and (2.15) of [14] (short_gaps_numerics.pdf, p. 15).

Written from the PDF text only (notes/oai186-capforms-check.md); the authors' script and the earlier project
programs (oai186_IH.py, oai186_J.py, oai186_check2.py) were NOT opened before this program had run.

What it checks (exact rational arithmetic, Python fractions; nothing transcendental is needed):

 Part A  Real data of [14] (1.1)-(1.5), (1.13), (1.27)-(1.29):
         grid, ambient cap zeta >= the largest grid cap, outer rows partition 0..n-1, face rows, nestedness of the
         face masks in every cap layer (so chi_{1,a}-chi_{0,a}, chi_{f,a}-chi_{1,a} >= 0), the layer table
         b_a, l(a), the sign facts a_h+b_h > 0 > b_h behind the directed choice in the proof of Lemma 2.5.

 Part B  Toy-model identity tests. The true integrals (1.9)-(1.10)
             I_H = int |F|^2 dnu^k,   J_0 = sum_i int_{H_0} |E_i F|^2 dnu^{k-1},  J_+ (H_1\\H_0),  J_t (H_f\\H_1),
         all divided by (hZ)^k, depend on a coordinate configuration X only through (cell index of |X|, largest
         fragment of X). So any finite positive measure on pairs (j, m) is a faithful model of nu (pushforward),
         and the forms use nu only through A_j(c) = nu(|X| in C_j, max X <= c). For random such measures, random
         profile values g_j, random coefficients c_{sigma,d} on all 11 signatures and degrees 0..6, k in
         {2,3,4,5}, random nested cap masks (ties, boundary values m = cap, m above all caps, caps not monotone
         in r), the program computes the true integrals by brute force over configuration tuples and the forms
         (2.12), (2.13)-(2.15) from their printed definitions (with 40 -> k, 39 -> k-1, r+20 -> r+k/2), and
         demands EXACT equality.

 Part C  Negative controls: ten plausible misreadings of (2.12)/(2.15); each must give a mismatch on at least
         one toy instance (a control that never fails is reported as a FAILURE of the test design).
         Added 2026-11-29 (Session 65, audit gap G3): six further misreadings that [14] p. 14-15 itself flags
         (value subsets in (2.13), merged equal labels in (2.10), strict face masks, x_r shifted by one, unordered
         pairs in (2.14), chi_s(r) for chi_s(r+a)). Each is run through all four identity checks (I_H, J_0, J_+,
         J_t == brute force) on every instance; the number of failed checks is reported, and each must fail >= 1.

usage: /usr/bin/python3 -I code/oai186_capforms_check.py [--seed s (default: seeds 1..5)] [--quick]
"""
import sys, time, random, itertools, resource
from fractions import Fraction as Fr
from math import floor

T0CLOCK = time.time()
NCHECK = 0
NFAIL = 0


def check(cond, msg):
    global NCHECK, NFAIL
    NCHECK += 1
    if not cond:
        NFAIL += 1
        print("FAIL:", msg)
    return cond


# ======================================================================================================
# Part A: real data
# ======================================================================================================
def part_A():
    print("== Part A: real data of [14] ==")
    S = Fr(2742997, 2624989)
    N = 98304
    n = N - 40
    h = S / N
    rho = Fr(262499, 10**6)
    zeta = Fr(19037, 100000) / rho
    check(n == 98264, "n")
    check(floor(zeta / h) == 68225, "floor(zeta/h) = 68225 (largest grid cap <= ambient cap zeta)")
    print("  zeta/h =", float(zeta / h), " floor =", floor(zeta / h))
    outer = [(0, 89196, 68225), (89197, 95598, 49152), (95599, 98263, 46580)]
    base = [(0, 84930, 68225), (84931, 87194, 44781), (87195, 89524, 35265)]
    enl = [(0, 85161, 68225), (85162, 87249, 44976), (87250, 89914, 35419)]
    full = [(0, 98263, 68225)]

    def covers(rows, lo, hi):
        rows = sorted(rows)
        ok = rows[0][0] == lo and rows[-1][1] == hi
        for (a, b, _), (c, d, _) in zip(rows, rows[1:]):
            ok = ok and c == b + 1
        return ok

    check(covers(outer, 0, n - 1), "outer rows partition 0..n-1")
    check(covers(base, 0, 89524), "base rows contiguous 0..89524")
    check(covers(enl, 0, 89914), "enlarged rows contiguous 0..89914")
    check(covers(full, 0, n - 1), "full row 0..n-1")
    caps_outer = [c for _, _, c in outer]
    check(caps_outer == sorted(caps_outer, reverse=True) and len(set(caps_outer)) == 3,
          "outer caps strictly decreasing c_1 > c_2 > c_3 (labelling s = row order)")
    allcaps = sorted(set(c for rows in (outer, base, enl, full) for _, _, c in rows))
    print("  layer values b_a (all distinct caps, outer and face):", allcaps)

    def capat(rows, r):
        for a, b, c in rows:
            if a <= r <= b:
                return c
        return None

    # breakpoints of the face mask functions and of the outer row function
    pts = sorted(set([0, n - 1] + [x for rows in (outer, base, enl, full) for a, b, _ in rows for x in (a, b, b + 1)]))
    pts = [p for p in pts if 0 <= p < n]
    bad = 0
    print("  layer table: a, b_a, l(a), rows of r with chi_0/chi_1/chi_f = 1")
    for ai, b in enumerate(allcaps, 1):
        l = sum(1 for c in caps_outer if c >= b)
        check(l >= 1, "l(a) >= 1 for every layer (max face cap = c_1)")

        def chi(rows, r):
            c = capat(rows, r)
            return 1 if (c is not None and c >= b) else 0

        # masks are piecewise constant between breakpoints; test every breakpoint and its neighbours
        for p in pts:
            for r in (p - 1, p, p + 1):
                if 0 <= r < n:
                    c0, c1, cf = chi(base, r), chi(enl, r), chi(full, r)
                    if not (c0 <= c1 <= cf):
                        bad += 1

        def rng(rows):
            rr = [(a, bb) for a, bb, c in rows if c >= b]
            return rr

        print("   ", ai, b, l, rng(base), rng(enl), rng(full))
    check(bad == 0, "nestedness chi_0,a <= chi_1,a <= chi_f,a for all layers and all r")
    # exhaustive nestedness over all r (cheap)
    bad2 = 0
    for b in allcaps:
        for r in range(n):
            cb, ce, cf = capat(base, r), capat(enl, r), capat(full, r)
            x0 = 1 if (cb is not None and cb >= b) else 0
            x1 = 1 if (ce is not None and ce >= b) else 0
            xf = 1 if (cf is not None and cf >= b) else 0
            if not (x0 <= x1 <= xf):
                bad2 += 1
    check(bad2 == 0, "nestedness exhaustive over 7 layers x 98264 r")
    # pointwise set inclusion H_0 subset H_1 subset H_f (same as nestedness for every cap threshold)
    for r in range(n):
        cb, ce, cf = capat(base, r), capat(enl, r), capat(full, r)
        if cb is not None and not (ce is not None and ce >= cb):
            bad2 += 1
        if ce is not None and not (cf >= ce):
            bad2 += 1
    check(bad2 == 0, "H_0 subset H_1 subset H_f pointwise in r (cap-wise)")
    # hybrid constants (1.27)-(1.29)
    kd = Fr(1, 50000); m0 = Fr(49999, 50000); Kex = Fr(17, 50); lam = Fr(1, 125)
    ah = m0 * m0 - m0 * lam
    bh = (1 - m0 / lam) * kd * Kex
    check(ah == Fr(2479900401, 2500000000), "a_h value")
    check(bh == Fr(-843183, 10**9), "b_h value")
    check(ah + bh > 0 and bh < 0, "a_h + b_h > 0 > b_h, so lower J_lambda uses J_0^-, J_+^-, J_t^+")
    print("  a_h+b_h =", ah + bh, " b_h =", bh)
    return allcaps


# ======================================================================================================
# Shared algebra (written from [14] (1.6), (2.10)-(2.15))
# ======================================================================================================
SIGS = [(), (2,), (3,), (4,), (5,), (6,), (2, 2), (2, 3), (2, 4), (3, 3), (2, 2, 2)]


def setparts(lst):
    """all set partitions of the labelled list lst (labels = positions), as lists of blocks (lists of values)."""
    if not lst:
        yield []
        return
    first, rest = lst[0], lst[1:]
    for p in setparts(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def falling(d, r):
    out = 1
    for i in range(r):
        out *= (d - i)
    return out


def pmul(a, b, n):
    out = [Fr(0)] * n
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j in range(n - i):
            y = b[j]
            if y:
                out[i + j] += x * y
    return out


def ppow(a, e, n):
    out = [Fr(1)] + [Fr(0)] * (n - 1)
    for _ in range(e):
        out = pmul(out, a, n)
    return out


class Forms:
    """Evaluates (2.12) and (2.15) on a (toy) instance, with switches for the negative controls."""

    def __init__(self, inst, ctrl=None):
        self.I = inst
        self.ctrl = ctrl or set()
        self.mcache = {}
        self.powcache = {}

    def P(self, K, e):
        I = self.I
        return [K[j] * I.t[j] ** e for j in range(I.n)]

    def M(self, d, eta, b):
        key = (d, eta, b)
        if key in self.mcache:
            return self.mcache[key]
        I = self.I
        n = I.n
        K = [I.g[j] ** 2 * I.dcap(b, j) / I.Z for j in range(n)]
        P0 = self.P(K, 0)
        tot = [Fr(0)] * n
        parts = list(setparts(list(eta)))
        if 'mergedlabels' in self.ctrl:      # G3: equal entries merged, each distinct multiset partition once
            seen, uniq = set(), []
            for pi in parts:
                key2 = tuple(sorted(tuple(sorted(B)) for B in pi))
                if key2 not in seen:
                    seen.add(key2)
                    uniq.append(pi)
            parts = uniq
        for pi in parts:
            if 'nofalling' in self.ctrl:
                coef = d ** len(pi)
            else:
                coef = falling(d, len(pi))
            if coef == 0:
                continue
            pk = (b, d - len(pi))
            if pk not in self.powcache:
                self.powcache[pk] = ppow(P0, d - len(pi), n)
            poly = self.powcache[pk]
            for B in pi:
                poly = pmul(poly, self.P(K, sum(B)), n)
            for r in range(n):
                tot[r] += coef * poly[r]
        self.mcache[key] = tot
        return tot

    def x(self, r):
        I = self.I
        if 'xshift' in self.ctrl:            # G3: off-by-one index, x_{r+1} used for x_r
            return (r + 1 + Fr(I.k, 2)) * I.h - Fr(9, 10)
        return (r + Fr(I.k, 2)) * I.h - Fr(9, 10)

    def p(self, sig, r):
        I = self.I
        return sum(I.c[(sig, d)] * self.x(r) ** d for d in range(7))

    def I_H(self):
        I = self.I
        n, k = I.n, I.k
        tot = Fr(0)
        etas = {}
        for s1 in SIGS:
            for s2 in SIGS:
                eta = tuple(sorted(s1 + s2))
                if 'unordered' in self.ctrl and SIGS.index(s2) < SIGS.index(s1):
                    continue
                etas.setdefault(eta, []).append((s1, s2))
        for s, (cap, chi) in enumerate(I.outer_by_cap()):
            if 'onecap' in self.ctrl:
                cap = I.outer_by_cap()[0][0]
            for eta, pairs in etas.items():
                Mv = self.M(k, eta, cap)
                for r in range(n):
                    if chi[r]:
                        Q = sum(self.p(a, r) * self.p(b, r) for a, b in pairs)
                        tot += Q * Mv[r]
        return tot

    def v_rows(self):
        """v_{s,tau}(r) of (2.13), s = 0..L-1 in decreasing cap order."""
        I = self.I
        n = I.n
        rows = []
        for cap, chi in I.outer_by_cap():
            vs = {tau: [Fr(0)] * n for tau in SIGS}
            for sig in SIGS:
                L = len(sig)
                subsets = list(itertools.chain.from_iterable(itertools.combinations(range(L), q) for q in range(L + 1)))
                if 'valuesubsets' in self.ctrl:  # G3: distinct value sub-multisets instead of labelled subsets
                    seen, uniq = set(), []
                    for Aset in subsets:
                        vk = tuple(sorted(sig[i] for i in Aset))
                        if vk not in seen:
                            seen.add(vk)
                            uniq.append(Aset)
                    subsets = uniq
                for Aset in subsets:
                    eA = sum(sig[i] for i in Aset)
                    tau = tuple(sig[i] for i in range(L) if i not in Aset)
                    for d in range(7):
                        cc = I.c[(sig, d)]
                        if cc == 0:
                            continue
                        for r in range(n):
                            acc = Fr(0)
                            for a in range(n - r):
                                if (chi[r] if 'chi_r' in self.ctrl else chi[r + a]):
                                    ga = I.g[a] ** 2 / I.Z if 'g2' in self.ctrl else I.g[a]
                                    acc += self.x(r + a) ** d * ga * I.dcap(cap, a) * I.t[a] ** eA
                            vs[tau][r] += cc * acc
            rows.append((cap, vs))
        return rows

    def S(self, v, Mrows, A):
        I = self.I
        tot = Fr(0)
        for r in range(I.n):
            if A[r] == 0:
                continue
            for t1 in SIGS:
                for t2 in SIGS:
                    if 'unordered14' in self.ctrl and SIGS.index(t2) < SIGS.index(t1):
                        continue                 # G3: unordered pairs (tau, ups) in (2.14)
                    tot += A[r] * v[t1][r] * v[t2][r] * Mrows(tuple(sorted(t1 + t2)))[r]
        return tot

    def J(self):
        I = self.I
        n, k = I.n, I.k
        rows = self.v_rows()
        caps_outer = [cap for cap, _ in rows]
        if 'layers_outer_only' in self.ctrl:
            bl = sorted(set(caps_outer))
        elif 'layers_face_only' in self.ctrl:
            bl = sorted(set(I.face_caps()))
        else:
            bl = sorted(set(caps_outer) | set(I.face_caps()))
        out = {'J0': Fr(0), 'Jp': Fr(0), 'Jt': Fr(0)}
        prev = None
        for b in bl:
            if 'strict' in self.ctrl:
                l = sum(1 for c in caps_outer if c > b)
            else:
                l = sum(1 for c in caps_outer if c >= b)
            if l > 0:
                if 'cumulative' in self.ctrl:
                    Mrows = (lambda eta, b=b: self.M(k - 1, eta, b))
                else:
                    Mrows = (lambda eta, b=b, pb=prev: [x - (self.M(k - 1, eta, pb)[r] if pb is not None else 0)
                                                         for r, x in enumerate(self.M(k - 1, eta, b))])
                sf = 'strictface' in self.ctrl  # G3: face mask cap > b_a instead of cap >= b_a
                ch0 = I.facemask('base', b, sf)
                ch1 = I.facemask('enl', b, sf)
                chf = I.facemask('full', b, sf)
                masks = {'J0': ch0, 'Jp': [y - x for x, y in zip(ch0, ch1)], 'Jt': [y - x for x, y in zip(ch1, chf)]}
                if 'pershell' in self.ctrl:
                    for key, A in masks.items():
                        for s in range(l):
                            out[key] += self.S(rows[s][1], Mrows, A)
                else:
                    v = {tau: [sum(rows[s][1][tau][r] for s in range(l)) for r in range(n)] for tau in SIGS}
                    for key, A in masks.items():
                        out[key] += self.S(v, Mrows, A)
            prev = b
        fac = Fr(k) / I.Z if 'noh' in self.ctrl else Fr(k) * I.h / I.Z
        return {key: fac * val for key, val in out.items()}


# ======================================================================================================
# Toy instances and brute force
# ======================================================================================================
class Inst:
    def __init__(self, rnd, k, n, nm, variant):
        self.k, self.n = k, n
        self.h = Fr(rnd.randint(1, 5), rnd.randint(2, 7))
        self.t = [(j + Fr(1, 2)) * self.h for j in range(n)]
        self.g = [Fr(rnd.randint(1, 9), rnd.randint(1, 4)) for _ in range(n)]
        self.Z = sum(x * x for x in self.g)
        # coefficients: all 77 slots, sparse-ish random small integers (scaled)
        self.c = {}
        for sig in SIGS:
            for d in range(7):
                self.c[(sig, d)] = Fr(rnd.randint(-4, 4), rnd.choice([1, 2, 3])) if rnd.random() < 0.6 else Fr(0)
        # cap values (integers), outer rows: 3 contiguous rows of 0..n-1
        capvals = sorted(rnd.sample(range(2, 30), 6))
        cut1 = rnd.randint(1, n - 2)
        cut2 = rnd.randint(cut1 + 1, n - 1)
        oc = sorted(rnd.sample(capvals, 3), reverse=True)
        if variant == 'increasing':          # caps not monotone in r (labelling by decreasing cap still works)
            oc = oc[::-1]
        if variant == 'tie':
            oc = [oc[0], oc[1], oc[1]]
        self.outer = [(0, cut1 - 1, oc[0]), (cut1, cut2 - 1, oc[1]), (cut2, n - 1, oc[2])]
        cmax = max(oc)
        # face masks: base subset enlarged subset full, full = cap cmax on 0..n-2 (like (N-2)h)
        Rf = n - 1 if variant == 'fullall' else n - 2
        R1 = rnd.randint(1, Rf)
        R0 = rnd.randint(0, R1)
        e1 = rnd.randint(0, R1)
        e0 = rnd.randint(0, R0)
        fcap = sorted(rnd.sample(range(2, 30), 4))
        b_hi, b_lo = rnd.choice(capvals + fcap), rnd.choice(capvals + fcap)
        b_hi, b_lo = max(b_hi, b_lo), min(b_hi, b_lo)
        b_hi, b_lo = min(b_hi, cmax), min(b_lo, cmax)
        # enlarged caps dominate base caps row-wise
        self.base = [(0, e0, cmax), (e0 + 1, R0, b_lo)] if e0 < R0 else [(0, R0, cmax)]
        self.enl_rows = []
        for r in range(R1 + 1):
            cb = self._cap(self.base, r)
            ce = cmax if r <= e1 else max(b_hi, cb if cb is not None else 0)
            if cb is not None:
                ce = max(ce, cb)
            self.enl_rows.append(ce)
        self.full_R = Rf
        self.cmax = cmax
        # configurations: (cell j, largest fragment m, weight); m values include all caps exactly, values between,
        # below the smallest and above the largest cap
        allc = sorted(set(oc) | set(fcap) | {b_hi, b_lo})
        mvals = sorted(set([1, 31] + allc + [x + 1 for x in allc]))
        self.configs = []
        for j in range(n):
            for m in rnd.sample(mvals, min(nm, len(mvals))):
                self.configs.append((j, m, Fr(rnd.randint(1, 6), rnd.randint(1, 5))))

    @staticmethod
    def _cap(rows, r):
        for a, b, c in rows:
            if a <= r <= b:
                return c
        return None

    def outer_cap(self, r):
        return self._cap(self.outer, r)

    def base_cap(self, r):
        return self._cap(self.base, r)

    def enl_cap(self, r):
        return self.enl_rows[r] if r < len(self.enl_rows) else None

    def full_cap(self, r):
        return self.cmax if r <= self.full_R else None

    def face_caps(self):
        s = set(c for _, _, c in self.base) | set(self.enl_rows) | {self.cmax}
        return sorted(s)

    def outer_by_cap(self):
        """[(c_s, chi_s)] with c_1 >= c_2 >= c_3 (rows relabelled by decreasing cap)."""
        rows = sorted(self.outer, key=lambda x: -x[2])
        out = []
        for a, b, c in rows:
            out.append((c, [1 if a <= r <= b else 0 for r in range(self.n)]))
        return out

    def facemask(self, which, b, strict=False):
        f = {'base': self.base_cap, 'enl': self.enl_cap, 'full': self.full_cap}[which]
        out = []
        for r in range(self.n):
            c = f(r)
            if strict:
                out.append(1 if (c is not None and c > b) else 0)
            else:
                out.append(1 if (c is not None and c >= b) else 0)
        return out

    def dcap(self, b, j):
        """d_b(j) = A_j(b)/h, A_j(b) = nu(|X| in C_j, max X <= b)."""
        if b is None:
            return Fr(0)
        return sum((w for (jj, m, w) in self.configs if jj == j and m <= b), Fr(0)) / self.h


def brute(inst):
    """True integrals (1.9)-(1.10), normalised by (hZ)^k, by enumeration of configuration tuples."""
    k, n, h = inst.k, inst.n, inst.h
    Fpoly = {}

    def fpoly(js):
        key = tuple(sorted(js))
        if key not in Fpoly:
            t = [inst.t[j] for j in key]
            s = sum(t)
            x = s - Fr(9, 10)
            pw = {e: sum(ti ** e for ti in t) for e in range(2, 7)}
            val = Fr(0)
            for sig in SIGS:
                Ps = Fr(1)
                for e in sig:
                    Ps *= pw[e]
                for d in range(7):
                    cc = inst.c[(sig, d)]
                    if cc:
                        val += cc * x ** d * Ps
            gp = Fr(1)
            for j in key:
                gp *= inst.g[j]
            Fpoly[key] = gp * val
        return Fpoly[key]

    def F(cfgs):
        js = [c[0] for c in cfgs]
        r = sum(js)
        if r >= n:
            return Fr(0)
        cap = inst.outer_cap(r)
        if max(c[1] for c in cfgs) > cap:
            return Fr(0)
        return fpoly(js)

    C = inst.configs
    norm = (h * inst.Z) ** k
    Itot = Fr(0)
    for tup in itertools.product(C, repeat=k):
        if sum(c[0] for c in tup) >= n:
            continue
        w = Fr(1)
        for c in tup:
            w *= c[2]
        f = F(tup)
        if f:
            Itot += w * f * f
    J = {'J0': Fr(0), 'Jp': Fr(0), 'Jt': Fr(0)}
    for i in range(k):                                   # explicit sum over the erased position i
        for Y in itertools.product(C, repeat=k - 1):
            rY = sum(c[0] for c in Y)
            if rY >= n:
                continue
            mY = max(c[1] for c in Y)

            def inface(capf):
                c = capf(rY)
                return c is not None and mY <= c

            in0, in1, inf = inface(inst.base_cap), inface(inst.enl_cap), inface(inst.full_cap)
            if not (in0 or in1 or inf):
                continue
            V = Fr(0)
            for X in C:
                if rY + X[0] >= n:
                    continue
                tup = Y[:i] + (X,) + Y[i:]
                V += X[2] * F(tup)
            if V == 0:
                continue
            w = Fr(1)
            for c in Y:
                w *= c[2]
            q = w * V * V
            if in0:
                J['J0'] += q
            if in1 and not in0:
                J['Jp'] += q
            if inf and not in1:
                J['Jt'] += q
    return Itot / norm, {key: v / norm for key, v in J.items()}


CONTROLS = {
    'onecap': "I_H with the single cap c_1 on every outer row",
    'unordered': "Q_eta over unordered pairs (off-diagonal products once)",
    'nofalling': "d^|pi| instead of the falling factorial (d)_|pi|",
    'layers_outer_only': "layers b_a over the outer caps only",
    'layers_face_only': "layers b_a over the face caps only",
    'strict': "l(a) = #{s : c_s > b_a} (strict)",
    'pershell': "sum of per-shell squares instead of the signed prefix sum v^(l)",
    'g2': "erased coordinate weighted g_a^2/Z instead of g_a",
    'cumulative': "cumulative M^{b_a} instead of layer differences Delta M^a",
    'noh': "prefactor 40/Z instead of 40h/Z",
}

# G3 (audit of 29 Nov; added Session 65): misreadings flagged by [14] itself. Each is run through all four identity
# checks on every instance, and the number of failed checks is reported.
CONTROLS_G3 = {
    'valuesubsets': "(2.13) A over distinct value sub-multisets of sigma, not labelled subsets",
    'mergedlabels': "(2.10) equal entries of sigma merged: each distinct multiset partition counted once",
    'strictface': "face masks chi_{F,a} = [face cap > b_a] (strict) instead of >= b_a",
    'xshift': "x_r shifted by one index: x_{r+1} = (r+1+k/2)h - 9/10 used for x_r",
    'unordered14': "(2.14) unordered pairs (tau, ups), off-diagonal products once",
    'chi_r': "(2.13) chi_s(r) instead of chi_s(r+a)",
}


def part_BC(seed, quick):
    print("== Part B: toy-model identity tests (exact) ==")
    rnd = random.Random(seed)
    specs = [(2, 6, 4, 'plain'), (3, 6, 3, 'plain'), (3, 7, 3, 'increasing'), (3, 6, 3, 'tie'),
             (4, 5, 3, 'plain'), (4, 5, 3, 'fullall'), (3, 7, 4, 'plain'), (2, 8, 5, 'increasing'),
             (5, 4, 2, 'plain'), (4, 6, 2, 'tie')]
    if quick:
        specs = specs[:4]
    fired = {c: 0 for c in CONTROLS}
    g3fail = {c: 0 for c in CONTROLS_G3}
    g3inst = {c: 0 for c in CONTROLS_G3}
    for idx, (k, n, nm, variant) in enumerate(specs):
        t1 = time.time()
        inst = Inst(rnd, k, n, nm, variant)
        Ib, Jb = brute(inst)
        fm = Forms(inst)
        If = fm.I_H()
        Jf = fm.J()
        ok = check(Ib == If, f"inst {idx}: (2.12) == true I_H")
        for key in ('J0', 'Jp', 'Jt'):
            ok = check(Jb[key] == Jf[key], f"inst {idx}: (2.15) {key} == true {key}") and ok
        # refinement invariance: extra breakpoints do not change (2.15)
        extra = Forms(inst)
        old = inst.face_caps
        inst.face_caps = lambda old=old: sorted(set(old()) | {7, 13, 19, 24})
        Je = extra.J()
        inst.face_caps = old
        check(all(Je[key] == Jf[key] for key in Je), f"inst {idx}: extra layer breakpoints leave (2.15) unchanged")
        # positivity of layer measures and of each S term
        print(f"  inst {idx}: k={k} n={n} configs={len(inst.configs)} variant={variant} outer={inst.outer} "
              f"base={inst.base} enl={inst.enl_rows} full<= {inst.full_R} | I={float(If):.6e} "
              f"J0={float(Jf['J0']):.6e} J+={float(Jf['Jp']):.6e} Jt={float(Jf['Jt']):.6e} "
              f"{'EXACT MATCH' if ok else 'MISMATCH'} ({time.time()-t1:.1f}s)")
        check(If >= 0 and all(v >= 0 for v in Jf.values()), f"inst {idx}: forms nonnegative")
        # negative controls
        for ctrl in CONTROLS:
            fc = Forms(inst, {ctrl})
            if ctrl in ('onecap', 'unordered', 'nofalling'):
                diff = fc.I_H() != Ib
                if ctrl == 'nofalling':
                    Jc = fc.J()
                    diff = diff or any(Jc[key] != Jb[key] for key in Jc)
            else:
                Jc = fc.J()
                diff = any(Jc[key] != Jb[key] for key in Jc)
            if diff:
                fired[ctrl] += 1
        # G3 controls: the same four identity checks as above, under the mutated reading
        for ctrl in CONTROLS_G3:
            fc = Forms(inst, {ctrl})
            Ic, Jc = fc.I_H(), fc.J()
            nf = (Ic != Ib) + sum(Jc[key] != Jb[key] for key in ('J0', 'Jp', 'Jt'))
            g3fail[ctrl] += nf
            g3inst[ctrl] += (nf > 0)
    print("== Part C: negative controls (number of instances on which each misreading is caught) ==")
    for ctrl, desc in CONTROLS.items():
        print(f"  {ctrl:18s} caught on {fired[ctrl]}/{len(specs)} instances : {desc}")
        check(fired[ctrl] > 0, f"negative control {ctrl} must be caught at least once")
    print("== Part C (G3): source-flagged misreadings (identity checks failed, of 4 per instance) ==")
    for ctrl, desc in CONTROLS_G3.items():
        print(f"  {ctrl:18s} fails {g3fail[ctrl]}/{4*len(specs)} checks, caught on {g3inst[ctrl]}/{len(specs)} "
              f"instances : {desc}")
        check(g3fail[ctrl] > 0, f"G3 negative control {ctrl} must fail at least one identity check")


def main():
    seeds = [1, 2, 3, 4, 5]
    quick = '--quick' in sys.argv
    if '--seed' in sys.argv:
        seeds = [int(sys.argv[sys.argv.index('--seed') + 1])]
    print("oai186_capforms_check.py  seeds =", seeds, " quick =", quick)
    part_A()
    for seed in seeds:
        print("-- seed", seed)
        part_BC(seed, quick)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"TOTAL: {NCHECK} checks, {NFAIL} failures; {time.time()-T0CLOCK:.1f} s; peak RSS {rss:.0f} MB")
    sys.exit(1 if NFAIL else 0)


if __name__ == '__main__':
    main()
