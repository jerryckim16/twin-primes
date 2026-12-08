"""Independent Monte Carlo check of R(c) = int_{eps<v<u<t<c} (1 - f((theta(t,u,v)-t-u-v)/v)) dv du dt/(t u v^2).
Sampling: log t, log u uniform (with t>u by sorting), v from density prop. to 1/v^2 on (eps, u). Uses f from sieve_functions
(the slow Chebyshev evaluator, not the Hermite table)."""
import sys, numpy as np
from sieve_functions import f
eps = 0.002
def th1(t): return np.where(t <= 0.2, (1 + t) / 2, (2 - t) / 3)
def theta3(t, u, v):
    return np.maximum.reduce([(3 - v) / 5, th1(t), th1(u), th1(t + u + v), th1(t + u), th1(t + v), th1(u + v)])
def R_mc(c, N, rng):
    L = np.log(c / eps)
    a = rng.uniform(0, L, (N, 2)); a.sort(axis=1)
    t = eps * np.exp(a[:, 1]); u = eps * np.exp(a[:, 0])
    # weight for (t,u): dt du/(t u) over ordered region = L^2/2 * uniform on ordered simplex
    w_tu = L * L / 2
    # v with density (1/v^2)/Z on (eps,u), Z = 1/eps - 1/u
    Z = 1 / eps - 1 / u
    U = rng.uniform(0, 1, N)
    v = 1 / (1 / eps - U * Z)
    g = 1 - f((theta3(t, u, v) - t - u - v) / v)
    vals = w_tu * Z * g
    return vals.mean(), vals.std() / np.sqrt(N)
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
c = float(sys.argv[1]); N = 2_000_000; ms = []
for k in range(10):
    ms.append(R_mc(c, N, rng))
m = np.mean([x for x, _ in ms]); s = np.sqrt(np.sum([e * e for _, e in ms])) / len(ms)
print(c, m, "+-", s)
