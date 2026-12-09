"""Audit: re-run a (cheap) R strip with range_hull replaced by a correctly aligned block lookup and with certify()
additionally requiring Z[0] = eps, Z[-1] = u; compare with the unpatched program.
usage: python3 audit_rerun_fixed.py WHICH N BUDGET K k"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import certify_R_2023 as C
import sieve_arb
from fractions import Fraction as Fr
from sieve_arb import hull


def range_hull_fixed(self, which, j0, j1):
    R = self.fr if which == "f" else self.df
    Bk = self.fr_blk if which == "f" else self.df_blk
    B, N = self.B, self.N
    out = None
    j = j0
    while j <= j1:
        if (j - N) % B == 0 and j + B - 1 <= j1 and (j // B) in Bk:
            x = Bk[j // B]; j += B          # block built at b0 = j (b0 - N divisible by B), key b0 // B
        else:
            x = R[j]; j += 1
        out = x if out is None else hull(out, x)
    return out


orig = C.certify


def certify_strict(Z, ACT, V):
    if Z[0] != C.A(C.eps) or Z[-1] != C.U_:
        raise C.Fail(C.asub(C.U_, Z[-1]))
    return orig(Z, ACT, V)


which, N, budget, K, k = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
if len(sys.argv) > 6 and sys.argv[6] == "fixed":
    sieve_arb.SieveArb.range_hull = range_hull_fixed
    C.certify = certify_strict
S = C.SieveArb(N=N, SMAX=24)
PF = C.PhiFun(S)
V0 = {"R0": [(C.rhop, C.eps), (C.mu, C.eps), (C.mu, C.rhop), (C.rhop, C.rhop)],
      "Rmu": [(C.eps, C.eps), (C.mu, C.eps), (C.mu, C.mu)]}[which]
if K > 1:
    ts = [p[0] for p in V0]; ta, tb = min(ts), max(ts)
    a_, b_ = ta + (tb - ta) * Fr(k, K), ta + (tb - ta) * Fr(k + 1, K)
    if k > 0: V0 = C.cut(V0, C.A(-a_, 1, 0))[1]
    if k < K - 1: V0 = C.cut(V0, C.A(-b_, 1, 0))[0]
tot, st, tiny = C.integrate(V0, PF, Fr(budget))
print(sys.argv[1:], "mid", tot.mid().str(15), "rad", float(tot.rad()), st)
