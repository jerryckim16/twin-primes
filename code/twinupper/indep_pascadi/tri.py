"""Triple integrals  T = int_t int_u int_v  (f(s)-1) / (t u v^2) dv du dt,
s = (vt(t,u,v) - t - u - v)/v,  over  ta<t<tb, ulo(t)<u<uhi(t), vlo(t,u)<v<vhi(t,u).

Method (nested Gauss-Legendre with exactly located breakpoints):
 * innermost (v): ALL candidate planes (Level.planes) are intersected with the v-line;
   the integrand's 'state' (attained affine of vt, and which interval of s among
   [2,4),[4,6),[6,8),[8,10),[10,14) ; or s<2 ; or s>=14) is evaluated on every
   sub-interval, equal neighbours are merged.  Inside one state the integrand is
   analytic.  On s<2 (f=0) the v-integral -1/(tuv^2) is done in closed form, on
   s>=14 the integrand is |f-1| < 1e-16 and is dropped, else m-point GL.
 * middle (u): breakpoints = roots of the v-free planes and all pairwise
   intersections (inside the domain) of candidate planes and the v-bounds.
 * outer (t): breakpoints = all triple intersections (inside the domain) of candidate
   planes and the bound planes, and pairwise intersections of v-free planes.
 Intersection points are kept only where the integrand state is not constant in a
 1e-9 neighbourhood (so only genuine vertices of the non-smoothness set survive).
"""
import itertools, time
import numpy as np
from sieve2 import Q
from level import Level

S_LIST = [2.0, 4.0, 6.0, 8.0, 10.0, 14.0]
SZ = 14.0          # f(s)-1 < 1e-16 for s >= 14 (|Q(14)| ~ 1e-17)

def bvec(c0=0.0, ct=0.0, cu=0.0, cv=0.0):
    return np.array([c0, ct, cu, cv], float)

class Tri:
    def __init__(self, level, ta, tb, ulo, uhi, vlo, vhi, m=8, seed=0, nsamp=3000, verbose=False):
        self.L, self.ta, self.tb = level, ta, tb
        self.ulo, self.uhi, self.vlo, self.vhi = ulo, uhi, vlo, vhi   # affine 4-vectors
        self.m = m
        self.gx, self.gw = np.polynomial.legendre.leggauss(m)
        P = level.planes(S_LIST)
        self.Pv = P[np.abs(P[:, 3]) > 1e-14]                          # planes involving v
        rest = P[np.abs(P[:, 3]) <= 1e-14]
        self.Pu = rest[np.abs(rest[:, 2]) > 1e-14]                     # v-free, involve u
        self.Pt = rest[np.abs(rest[:, 2]) <= 1e-14]                    # t only
        self.rng = np.random.default_rng(seed)
        self.verbose = verbose

    # ---------------- states and integrand
    def states(self, X):
        th, aid = self.L.value(X)
        s = (th - X[:, 0] - X[:, 1] - X[:, 2]) / X[:, 2]
        k = np.searchsorted(np.array([4.0, 6.0, 8.0, 10.0]), s, side="right")
        st = aid * 8 + k
        st = np.where(s < 2.0, -1, st)
        st = np.where(s >= SZ, -2, st)
        return st

    def integrand(self, X):
        th = self.L.theta(X)
        t, u, v = X[:, 0], X[:, 1], X[:, 2]
        return Q((th - t - u - v) / v) / (t * u * v * v)

    @staticmethod
    def ev(c, t, u):
        return c[0] + c[1] * t + c[2] * u

    # ---------------- innermost: v
    def inner(self, t, u):
        t = np.asarray(t, float); u = np.asarray(u, float)
        B = len(t)
        a = self.ev(self.vlo, t, u); b = self.ev(self.vhi, t, u)
        ok = b > a
        Pv = self.Pv
        R = -(Pv[None, :, 0] + t[:, None] * Pv[None, :, 1] + u[:, None] * Pv[None, :, 2]) / Pv[None, :, 3]
        inr = (R > a[:, None]) & (R < b[:, None])
        R = np.where(inr, R, b[:, None])
        order = np.argsort(R, axis=1)
        K = int(inr.sum(axis=1).max()) if B else 0
        Rs = np.take_along_axis(R, order[:, :K], axis=1)
        ids = order[:, :K]
        E = np.concatenate([a[:, None], Rs, b[:, None]], axis=1)
        st = self._st_mid(t, u, E)
        real = st[:, :-1] != st[:, 1:]                 # (B, K)
        Rr = np.sort(np.where(real, Rs, b[:, None]), axis=1)
        K2 = int(real.sum(axis=1).max()) if B else 0
        E = np.concatenate([a[:, None], Rr[:, :K2], b[:, None]], axis=1)
        st = self._st_mid(t, u, E)
        lo, hi = E[:, :-1], E[:, 1:]
        tu = (t * u)[:, None]
        val = np.zeros(B)
        mL = (st == -1) & (hi > lo)
        val += np.where(mL, -(1.0 / np.where(mL, lo, 1.0) - 1.0 / np.where(mL, hi, 1.0)) / tu, 0.0).sum(axis=1)
        mG = (st >= 0) & (hi > lo)
        if mG.any():
            I, J = np.nonzero(mG)
            l, h = lo[I, J], hi[I, J]
            V = 0.5 * (l + h)[:, None] + 0.5 * (h - l)[:, None] * self.gx[None, :]
            W = 0.5 * (h - l)[:, None] * self.gw[None, :]
            X = np.empty((V.size, 3))
            X[:, 0] = np.repeat(t[I], self.m); X[:, 1] = np.repeat(u[I], self.m); X[:, 2] = V.ravel()
            g = (self.integrand(X).reshape(V.shape) * W).sum(axis=1)
            np.add.at(val, I, g)
        return np.where(ok, val, 0.0)

    def _st_mid(self, t, u, E):
        M = 0.5 * (E[:, :-1] + E[:, 1:])
        B, n = M.shape
        X = np.empty((B * n, 3))
        X[:, 0] = np.repeat(t, n); X[:, 1] = np.repeat(u, n); X[:, 2] = M.ravel()
        return self.states(X).reshape(B, n)

    # ---------------- breakpoints (all candidate planes; intersection points are kept
    # only if the integrand state is not constant in a tiny neighbourhood, i.e. if some
    # plane through the point is genuinely a state boundary there)
    DEL = 1e-9

    def _local_nonconst(self, pts, dims):
        """pts (N,3); perturb the coordinates listed in dims by +-DEL (all sign
        combinations); True where the states differ."""
        corners = list(itertools.product(*[(-1.0, 1.0)] * len(dims)))
        S = []
        for cn in corners:
            Y = pts.copy()
            for d, sg in zip(dims, cn):
                Y[:, d] += sg * self.DEL
            S.append(self.states(Y))
        S = np.array(S)
        return np.any(S != S[0][None, :], axis=0)

    def _cells_active(self, pts, M, nb, fixed_t=None):
        """pts (N,d) intersection points of d planes with normal rows M (N,d,d) in the
        coordinates of pts.  The d planes split a neighbourhood into 2^d cells; plane
        i is 'active' at the point if two cells differing only across plane i have
        different integrand states.  Returns (N,d) bool.  nb[i]=True marks bound
        planes (always counted active)."""
        N, d = pts.shape
        sig = np.array(list(itertools.product(*[(-1.0, 1.0)] * d)))       # (2^d, d)
        off = np.linalg.solve(M, np.broadcast_to((self.DEL * sig.T)[None], (N, d, len(sig))))  # (N,d,2^d)
        Q = pts[:, :, None] + off
        Y = np.transpose(Q, (0, 2, 1)).reshape(-1, d)
        if fixed_t is not None:
            Y = np.c_[np.full(len(Y), fixed_t), Y]
        S = self.states(Y).reshape(N, len(sig))
        act = np.zeros((N, d), bool)
        for i in range(d):
            a = sig[:, i] < 0
            ia = np.nonzero(a)[0]
            ib = [np.nonzero((sig[:, i] > 0) & np.all(np.delete(sig, i, 1) == np.delete(sig[k], i), axis=1))[0][0] for k in ia]
            act[:, i] = np.any(S[:, ia] != S[:, ib], axis=1)
        return act | nb

    def _bounds(self):
        e = np.eye(4)
        return [e[2] - self.ulo, e[2] - self.uhi, e[3] - self.vlo, e[3] - self.vhi]

    def prepare(self):
        bd = self._bounds()
        self.Gu = np.vstack([self.Pv, bd[2], bd[3]])           # lines in (u,v) at fixed t
        n = len(self.Gu)
        self.pi, self.pj = np.triu_indices(n, 1)
        det = self.Gu[self.pi, 2] * self.Gu[self.pj, 3] - self.Gu[self.pi, 3] * self.Gu[self.pj, 2]
        good = np.abs(det) > 1e-13
        self.pi, self.pj, self.pdet = self.pi[good], self.pj[good], det[good]

    def u_breaks(self, t):
        lo = self.ulo[0] + self.ulo[1] * t; hi = self.uhi[0] + self.uhi[1] * t
        br = [lo, hi]
        for c in self.Pu:
            us = -(c[0] + c[1] * t) / c[2]
            if lo < us < hi: br.append(us)
        G = self.Gu; i, j, det = self.pi, self.pj, self.pdet
        rhs = -(G[:, 0] + G[:, 1] * t)
        us = (rhs[i] * G[j, 3] - G[i, 3] * rhs[j]) / det
        vs = (G[i, 2] * rhs[j] - rhs[i] * G[j, 2]) / det
        va = self.ev(self.vlo, t, us); vb = self.ev(self.vhi, t, us)
        tol = 1e-12
        sel = (us > lo) & (us < hi) & (vs >= va - tol) & (vs <= vb + tol) & (vs > 0)
        us, vs, ii, jj = us[sel], vs[sel], i[sel], j[sel]
        if len(us):
            M = np.stack([G[ii][:, 2:4], G[jj][:, 2:4]], axis=1)
            nbd = len(G) - 2
            nb = np.c_[ii >= nbd, jj >= nbd]
            act = self._cells_active(np.c_[us, vs], M, nb, fixed_t=t)
            us = us[act.all(axis=1)]
        br = np.unique(np.concatenate([np.array(br), us]))
        keep = np.concatenate([[True], np.diff(br) > 1e-14])
        return br[keep]

    def t_breaks(self):
        bd = self._bounds()
        G = np.vstack([self.Pv, self.Pu, np.array(bd)])
        br = [self.ta, self.tb]
        for c in self.Pt:
            ts = -c[0] / c[1]
            if self.ta < ts < self.tb: br.append(ts)
        tol = 1e-11
        def indom(t, u, v=None):
            lo = self.ulo[0] + self.ulo[1] * t; hi = self.uhi[0] + self.uhi[1] * t
            ok = (t > self.ta) & (t < self.tb) & (u >= lo - tol) & (u <= hi + tol)
            if v is not None:
                ok &= (v >= self.ev(self.vlo, t, u) - tol) & (v <= self.ev(self.vhi, t, u) + tol) & (v > 0)
            return ok
        n = len(G)
        found = []
        for i in range(n):                       # triples i<j<k, chunked by i
            jj, kk = np.triu_indices(n - i - 1, 1)
            jj = jj + i + 1; kk = kk + i + 1
            if not len(jj): continue
            M = np.empty((len(jj), 3, 3)); r = np.empty((len(jj), 3))
            M[:, 0, :] = G[i, 1:]; M[:, 1, :] = G[jj, 1:]; M[:, 2, :] = G[kk, 1:]
            r[:, 0] = -G[i, 0]; r[:, 1] = -G[jj, 0]; r[:, 2] = -G[kk, 0]
            det = np.linalg.det(M)
            good = np.abs(det) > 1e-12
            if not good.any(): continue
            sol = np.linalg.solve(M[good], r[good][:, :, None])[:, :, 0]
            ok = indom(sol[:, 0], sol[:, 1], sol[:, 2])
            if ok.any():
                idx = np.c_[np.full(len(jj), i), jj, kk][good][ok]
                found.append((sol[ok], idx))
        if found:
            pts = np.vstack([a for a, b in found]); idx = np.vstack([b for a, b in found])
            nbd = len(G) - 4
            act = self._cells_active(pts, G[idx][:, :, 1:], idx >= nbd)
            keep = act.all(axis=1)
            br += list(pts[keep, 0])
            self.n_triple_raw, self.n_triple_kept = len(pts), int(keep.sum())
        H = np.vstack([self.Pu, np.array(bd[:2])])
        for c, d in itertools.combinations(H, 2):
            Mm = np.array([[c[1], c[2]], [d[1], d[2]]])
            if abs(np.linalg.det(Mm)) < 1e-12: continue
            ts, us = np.linalg.solve(Mm, [-c[0], -d[0]])
            if indom(np.array([ts]), np.array([us]))[0]: br.append(ts)
        br = np.unique(np.array(br))
        keep = np.concatenate([[True], np.diff(br) > 1e-13])
        return br[keep]

    # ---------------- full integral
    def integrate(self):
        t0 = time.time()
        self.prepare()
        tb = self.t_breaks()
        t1 = time.time()
        total = 0.0; nodes = 0
        for a, b in zip(tb[:-1], tb[1:]):
            for x, w in zip(self.gx, self.gw):
                t = 0.5 * (a + b) + 0.5 * (b - a) * x
                ub = self.u_breaks(t)
                ua, ubb = ub[:-1], ub[1:]
                U = (0.5 * (ua + ubb)[:, None] + 0.5 * (ubb - ua)[:, None] * self.gx[None, :]).ravel()
                WU = (0.5 * (ubb - ua)[:, None] * self.gw[None, :]).ravel()
                g = self.inner(np.full(len(U), t), U)
                nodes += len(U)
                total += 0.5 * (b - a) * w * float(WU @ g)
        self.info = dict(m=self.m, n_tbreaks=len(tb), inner_calls=nodes,
                         t_break_secs=round(t1 - t0, 1), secs=round(time.time() - t0, 1))
        if self.verbose: print("    ", self.info, flush=True)
        return total
