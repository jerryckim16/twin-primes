"""Independent computation of I_9..I_21 of Lichtman arXiv:2109.02851v2 (6.1).
Run:  python3 indep_In.py [m]     (m = Gauss-Legendre points per piece)"""
import sys, time
import numpy as np
from sievefun import omega
from engine import Nested

rho, rhop, t1, t2, t3, eps = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589, 0.002

def aff(d, const=0.0, **kw):
    v = np.zeros(d + 1); v[0] = const
    for k, c in kw.items():
        v[1 + int(k[1:])] = c
    return v

def K(d, c):   # constant
    return aff(d, c)
def X(d, j):   # variable x_j
    return aff(d, 0.0, **{f"x{j}": 1.0})

# domains: list of (lo, hi) per variable, variables ordered t<u<v(<w) as in paper
def dom3(spec):
    d = 3
    return [(K(d, a) if not isinstance(a, str) else X(d, int(a)),
             K(d, b) if not isinstance(b, str) else X(d, int(b))) for a, b in spec]

D3 = {
    9:  [(t1, t3), ('0', t3), ('1', t3)],
    10: [(t1, t2), ('0', t2), (t2, rho)],
    11: [(t1, t2), (t2, t3), ('1', t3)],
    12: [(rhop, t1), ('0', t1), (t3, rho)],
    13: [(rhop, t1), (t1, t2), (t2, rho)],
    14: [(rhop, t1), (t2, rho), ('1', rho)],
    15: [(t1, t2), (t2, t3), (t3, rho)],
}

def I3(n, m):
    d = 3
    b = dom3(D3[n])
    lo = [x[0] for x in b]; hi = [x[1] for x in b]
    # omega((1-t-u-v)/u) : kinks where 1-t-u-v = k u
    planes = [np.array([1.0, -1.0, -1.0 - k, -1.0]) for k in range(1, 10)]
    support = [np.array([1.0, -1.0, -2.0, -1.0])]          # argument >= 1
    def g(P):
        t, u, v = P[:, 0], P[:, 1], P[:, 2]
        return omega((1 - t - u - v) / u) / (t * u * u * v)
    N = Nested(d, lo, hi, planes, g, extra_ineqs=support, m=m)
    return N.integrate(), N.counts

D4 = {
    16: [(t2, t3), ('0', t3), ('1', t3), ('2', t3)],
    17: [(t2, t3), ('0', t3), ('1', t3), (t3, rho)],
    18: [(t2, t3), ('0', t3), (t3, rho), ('2', rho)],
    19: [(t1, t2), (t3, rho), ('1', rho), ('2', rho)],
}

def max_arg_4d(n, N=40):
    """max over the closure of D_n of (1-t-u-v-w)/v  (linear-fractional; max at a vertex,
    but we also brute-force sample)"""
    spec = D4[n]
    rng = np.random.default_rng(1)
    best = -1e9
    # sample uniformly in the ordered box by rejection
    lo = min(s[0] for s in spec if not isinstance(s[0], str)); hi = max(s[1] for s in spec if not isinstance(s[1], str))
    P = rng.uniform(lo, hi, size=(2_000_000, 4))
    ok = np.ones(len(P), bool)
    for j, (a, b) in enumerate(spec):
        A = P[:, int(a)] if isinstance(a, str) else a
        B = P[:, int(b)] if isinstance(b, str) else b
        ok &= (P[:, j] > A) & (P[:, j] < B)
    P = P[ok]
    arg = (1 - P.sum(1)) / P[:, 2]
    # exact sup: minimise t+u+v+w and v at the lower vertex
    return arg.max(), len(P)

def lower_vertex(n):
    spec = D4[n]; x = []
    for a, b in spec:
        x.append(x[int(a)] if isinstance(a, str) else a)
    x = np.array(x)
    return x, (1 - x.sum()) / x[2]

if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    tot = 0
    for n in range(9, 16):
        t0 = time.time()
        val, cnt = I3(n, m)
        tot += val
        print(f"I_{n} = {val:.12f}   (planes per level {cnt}, {time.time()-t0:.1f}s)", flush=True)
    print(f"sum I_9..I_15 = {tot:.12f}")
    for n in range(16, 20):
        mx, npts = max_arg_4d(n)
        x, a = lower_vertex(n)
        print(f"I_{n}: sup of omega argument (1-t-u-v-w)/v over D_{n}: vertex value {a:.5f} (at {x}), sampled max {mx:.5f}  => omega=0, I_{n}=0")
    print("I_20: min t+u+v+w+x =", t2 + 4 * t3, "> 1  => I_20 = 0")
    print("I_21: min sum =", 6 * t3, "> 1  => I_21 = 0")
