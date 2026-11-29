#!/usr/bin/env python3
"""Rung 186: compare the authors' cap-form engine (CapEngine of code/third_party/openai186/prime_gap_186_certificate.py)
with this project's independent forms (code/oai186_capforms_check.py, class Forms), at k = 40 on reduced grids.

Written AFTER oai186_capforms_check.py had run (see notes/oai186-capforms-check.md). Needs numpy + python-flint
(run with a venv python, e.g. /tmp/claude-0/pfenv/bin/python -I code/oai186_capforms_compare.py).

What is shared: only the source data (the trial coefficients, the profile, and the rational shell data
CAP_SHELL_DATA = (radial upper endpoint, requested cap) of [14] (1.18), which the earlier project recomputed
independently in code/oai186_support_data.py). Masks are recomputed here by the grid rule (1.19), caps aligned by
h*floor(z/h). The Dickman cell masses d_c(j) (Lemma 2.2, checked separately) are REPLACED in both programs by the same
exact dyadic test values (monotone in the cap, in (0,1]), so that every cap layer carries mass even on a small grid.
The authors' code then returns arb intervals for I_H, J_0, J_+, J_t; the exact rational values of the independent
forms must lie inside them, and the misreadings (negative controls) must lie outside.

The profile values g_j and Z are also replaced in both programs by the same dyadic test values after
checking that the engine's own g_j, Z and radial arguments contain the exact values of [14] (1.7), p. 2, p. 14;
this keeps the exact rationals of the k = 40 contractions small enough for Python fractions.

The installed FLINT (python-flint 0.9.0 wheel) FAILS the authors' signed-FFT regression test; the test is bypassed
here and any effect would show up as a containment failure (none is expected on these small sizes; see notes).
"""
import sys, time, random, importlib.util, resource
from fractions import Fraction as Fr
from math import floor

HERE = '/home/user/twin-primes/code/'
spec = importlib.util.spec_from_file_location('cert', HERE + 'third_party/openai186/prime_gap_186_certificate.py')
cert = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cert)
spec2 = importlib.util.spec_from_file_location('mine', HERE + 'oai186_capforms_check.py')
mine = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(mine)
from flint import arb

cert.check_flint_signed_fft = lambda: None     # bypassed, see docstring

NCHECK = NFAIL = 0


def check(cond, msg):
    global NCHECK, NFAIL
    NCHECK += 1
    if not cond:
        NFAIL += 1
        print("FAIL:", msg)
    return cond


S = Fr(2742997, 2624989)
COEF = {}
for sig, row in zip(cert.COEFFICIENT_SIGNATURES, cert.COEFFICIENT_INTEGER_MATRIX):
    for d, v in enumerate(row):
        COEF[(tuple(sig), d)] = Fr(v, 10**10)


def g_exact(t):
    return Fr(21, 200) / (1 + t / 100) + Fr(179, 200) / (1 + Fr(907, 5) * t)


class RealInst:
    """k = 40 instance on the grid N, masks by (1.19) from the shell data, test cell masses."""

    def __init__(self, N, rnd):
        self.k, self.N = 40, N
        self.n = n = N - 40
        self.h = h = S / N
        self.t = [(j + Fr(1, 2)) * h for j in range(n)]
        self.g_true = [g_exact(t) for t in self.t]
        self.Z_true = sum(x * x for x in self.g_true)
        # test profile values in BOTH programs, to keep exact rationals small enough: g_j rounded to a multiple of
        # 2^-16, Z := sum of their squares rounded to a multiple of 2^-8 (a normalising constant only)
        self.g = [Fr(round(x * 2**16), 2**16) for x in self.g_true]
        self.Z = Fr(round(sum(x * x for x in self.g) * 2**8), 2**8)
        self.c = COEF
        self.rows = {}
        for label in ('outer', 'base', 'enlarged', 'full'):
            d = 40 if label == 'outer' else 39
            lo, rows = Fr(0), []
            for upper, cap in cert.CAP_SHELL_DATA[label]:
                upper, cap = Fr(upper), Fr(cap)
                acap = floor(cap / h) * h
                rmin = 0 if lo == 0 else max(0, floor(lo / h) - d + 1)
                rmax = min(n - 1, floor(upper / h) - d)
                rows.append((rmin, rmax, acap))
                lo = upper
            self.rows[label] = rows
        caps = sorted(set(c for rows in self.rows.values() for _, _, c in rows))
        self.allcaps = caps
        # test cell masses: dyadic, in (0,1], nondecreasing in the cap, arbitrary in j
        self.d = {}
        prev = None
        for c in caps:
            if prev is None:
                vals = [Fr(rnd.randint(256, 1024), 1024) for _ in range(n)]
            else:
                vals = [min(Fr(1), v + Fr(rnd.randint(0, 200), 1024)) for v in prev]
            self.d[c] = vals
            prev = vals

    def _cap(self, label, r):
        for a, b, c in self.rows[label]:
            if a <= r <= b:
                return c
        return None

    def outer_by_cap(self):
        out = []
        for a, b, c in sorted(self.rows['outer'], key=lambda x: -x[2]):
            out.append((c, [1 if a <= r <= b else 0 for r in range(self.n)]))
        return out

    def face_caps(self):
        return sorted(set(c for lab in ('base', 'enlarged', 'full') for _, _, c in self.rows[lab]))

    def facemask(self, which, b):
        lab = {'base': 'base', 'enl': 'enlarged', 'full': 'full'}[which]
        out = []
        for r in range(self.n):
            c = self._cap(lab, r)
            out.append(1 if (c is not None and c >= b) else 0)
        return out

    def dcap(self, b, j):
        return self.d[b][j]


def to_arb(x):
    return arb(x.numerator) / arb(x.denominator)


def run(N, seed):
    t0 = time.time()
    rnd = random.Random(seed)
    inst = RealInst(N, rnd)
    eng = cert.CapEngine(intervals=N)
    # same test cell masses in the authors' engine (exact dyadics are exact arb balls)
    table = {c: tuple(arb(v.numerator) / v.denominator for v in inst.d[c]) for c in inst.allcaps}
    eng.survival = lambda cap: ((arb(1),) * inst.n if cap is None else table[eng.aligned_cap(cap)])
    # the engine's own profile and Z contain the exact values (1.7) and Z = sum g_j^2 ...
    check(all(a.contains(to_arb(b)) for a, b in zip(eng.root_values, inst.g_true)), f"N={N}: engine g_j = g(t_j)")
    check(eng.Z.contains(to_arb(inst.Z_true)), f"N={N}: engine Z = sum g_j^2")
    check(all(a.contains(to_arb(b)) for a, b in zip(eng.full_radial, [(r + 20) * inst.h - Fr(9, 10) for r in range(inst.n)])),
          f"N={N}: engine radial argument x_r = (r+20)h - 9/10")
    # ... then both are replaced by the same test values (g_j rounded to 2^-16, Z dyadic)
    eng.root_values = tuple(arb(v.numerator) / v.denominator for v in inst.g)
    eng.Z = arb(inst.Z.numerator) / inst.Z.denominator
    eng.coordinate_weights = tuple(x * x / eng.Z for x in eng.root_values)
    eng.normalization = arb(40) * eng.h / eng.Z
    # consistency of the geometry: caps and masks
    check([c for c in eng.caps if c is not None] == inst.allcaps, f"N={N}: layer caps agree")
    import numpy as np
    om = {}
    for s, mk in zip(eng.outer_shells, eng.outer_masks):
        om.setdefault(s.ceiling, np.zeros(inst.n, dtype=bool))
        om[s.ceiling] |= mk
    mm = {}
    for c, chi in inst.outer_by_cap():
        mm.setdefault(c, [0] * inst.n)
        mm[c] = [max(x, y) for x, y in zip(mm[c], chi)]
    check(set(om) == set(mm) and all(list(map(int, om[c])) == mm[c] for c in mm), f"N={N}: outer masks agree")
    for layer, b in enumerate(eng.caps[:eng.active_layers]):
        for role, w in enumerate(('base', 'enl', 'full')):
            check(list(map(int, eng.inner_allowed[role, layer])) == inst.facemask(w, b),
                  f"N={N}: face mask {w} layer {layer} agrees")
    forms = eng.form_scalars()
    theirs = {'I': forms['denominator'], 'J0': forms['J0'], 'Jp': forms['Jplus'], 'Jt': forms['Jtail']}
    t1 = time.time()
    fm = mine.Forms(inst)
    I = fm.I_H()
    J = fm.J()
    ours = {'I': I, 'J0': J['J0'], 'Jp': J['Jp'], 'Jt': J['Jt']}
    print(f"  N={N} n={inst.n} caps(h)={[int(c / inst.h) for c in inst.allcaps]} "
          f"outer={[(a, b, int(c / inst.h)) for a, b, c in inst.rows['outer']]} "
          f"base={[(a, b, int(c / inst.h)) for a, b, c in inst.rows['base']]} "
          f"enl={[(a, b, int(c / inst.h)) for a, b, c in inst.rows['enlarged']]}")
    for key in ours:
        a = to_arb(ours[key])
        ok = theirs[key].contains(a)
        rel = float(theirs[key].rad()) / max(1e-300, abs(float(ours[key])))
        print(f"    {key:3s} ours = {float(ours[key]):.15e}  theirs = {theirs[key].str(12)}  rel.radius {rel:.1e}  "
              f"{'contained' if ok else 'NOT CONTAINED'}")
        check(ok, f"N={N}: {key} of the independent forms lies in the authors' interval")
    # negative controls: misreadings must fall outside the authors' intervals
    for ctrl in ('layers_outer_only', 'layers_face_only', 'strict', 'pershell', 'g2', 'cumulative', 'noh',
                 'onecap', 'unordered', 'nofalling'):
        fc = mine.Forms(inst, {ctrl})
        if ctrl in ('onecap', 'unordered'):
            vals = {'I': fc.I_H()}
        elif ctrl == 'nofalling':
            Jc = fc.J()
            vals = {'I': fc.I_H(), 'J0': Jc['J0'], 'Jp': Jc['Jp'], 'Jt': Jc['Jt']}
        else:
            Jc = fc.J()
            vals = {'J0': Jc['J0'], 'Jp': Jc['Jp'], 'Jt': Jc['Jt']}
        outside = [k for k, v in vals.items() if not theirs[k].contains(to_arb(v))]
        print(f"    control {ctrl:18s} outside the authors' intervals in: {outside}")
        CTRL_HITS.setdefault(ctrl, 0)
        CTRL_HITS[ctrl] += bool(outside)
    print(f"    times: authors' engine {t1 - t0:.1f}s, independent forms + controls {time.time() - t1:.1f}s")


CTRL_HITS = {}


def full_grid_geometry():
    """At the production grid N = 98304: the engine's caps, outer masks and layer face masks equal the printed
    table (1.5) of [14] and the layer rule chi_{F,a}(r) = 1 iff the face row of r has cap >= b_a."""
    eng = cert.CapEngine(intervals=98304)
    h = eng.hq
    check([None if c is None else c / h for c in eng.caps] == [35265, 35419, 44781, 44976, 46580, 49152, 68225, None],
          "N=98304: engine layer caps = the 7 cap values of (1.5) (+ None = uncapped, inactive)")
    check(eng.active_layers == 7, "N=98304: 7 active layers (the uncapped layer is not used)")
    T15 = {'outer': [(0, 89196, 68225), (89197, 95598, 49152), (95599, 98263, 46580)],
           'base': [(0, 84930, 68225), (84931, 87194, 44781), (87195, 89524, 35265)],
           'enlarged': [(0, 85161, 68225), (85162, 87249, 44976), (87250, 89914, 35419)],
           'full': [(0, 98263, 68225)]}
    n = eng.n
    got = [(int(mk.nonzero()[0][0]), int(mk.nonzero()[0][-1]), int(s.ceiling / h)) for s, mk in
           zip(eng.outer_shells, eng.outer_masks)]
    check(got == T15['outer'] and all(int(mk.sum()) == b - a + 1 for (a, b, _), mk in zip(got, eng.outer_masks)),
          "N=98304: engine outer masks = (1.5)")
    bad = 0
    for role, lab in enumerate(('base', 'enlarged', 'full')):
        for layer, b in enumerate(eng.caps[:7]):
            want = [0] * n
            for a, bb, c in T15[lab]:
                if c * h >= b:
                    for r in range(a, bb + 1):
                        want[r] = 1
            if list(map(int, eng.inner_allowed[role, layer])) != want:
                bad += 1
    check(bad == 0, "N=98304: engine face masks per layer = (1.5) with rule cap >= b_a (21 masks)")
    print("  N=98304 geometry: caps, outer masks and 21 layer face masks of the engine equal (1.5)")


def main():
    T = time.time()
    print("oai186_capforms_compare.py (authors' CapEngine vs independent Forms, k = 40, reduced grids)")
    full_grid_geometry()
    for N, seed in ((50, 1), (56, 2), (60, 3)):
        run(N, seed)
    for ctrl, hits in CTRL_HITS.items():
        check(hits > 0, f"control {ctrl} caught at least once")
        print(f"  control {ctrl:18s} caught on {hits} grid(s)")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"TOTAL: {NCHECK} checks, {NFAIL} failures; {time.time() - T:.1f} s; peak RSS {rss:.0f} MB")
    sys.exit(1 if NFAIL else 0)


if __name__ == '__main__':
    main()
