"""Audit: can structure_at drop the top v-interval (b_-a_ <= 1e-13 skip) and certify() still accept a Z with
Z[-1] != u?  Construct centroids on lines {event z(t,u) = u} (z not identically u), small polygons around them,
and run the production certify()."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import certify_R_2023 as C
from fractions import Fraction as Fr

found = 0
for (lab, z) in C.EVENTS:
    d = C.asub(z, C.U_)                  # z - u, affine in (t,u)
    if d == (0, 0, 0) or (d[1] == 0 and d[2] == 0):
        continue
    for t0 in [Fr(k, 1000) for k in range(5, 210, 5)]:
        # solve d(t0,u) = 0 for u
        if d[2] == 0:
            continue
        u0 = -(d[0] + d[1] * t0) / d[2]
        if not (C.eps < u0 < t0 and t0 <= C.mu):     # R(mu) region eps < u < t < mu
            continue
        for side in (Fr(1), Fr(-1)):
            for hsz in (Fr(1, 10**6), Fr(1, 10**9)):
                # triangle whose centroid lies exactly on the line, extending to both sides
                ct, cu = t0, u0
                V = [(ct - hsz, cu - side * hsz), (ct + hsz, cu - side * hsz), (ct, cu + 2 * side * hsz)]
                area, (gt, gu), _, _ = C.poly_moments(V)
                Z, ACT = C.structure_at(gt, gu)
                try:
                    C.certify(Z, ACT, V)
                except C.Fail:
                    continue
                except RuntimeError:
                    continue
                if Z[-1] != C.U_:
                    vals = [float(C.aval(C.asub(C.U_, Z[-1]), t, u)) for t, u in V]
                    found += 1
                    if found <= 5:
                        print("CERTIFIED with Z[-1] != u: event", lab, "t0", float(t0), "u0", float(u0),
                              "size", float(hsz), "u - Z[-1] at vertices", vals)
print("certified structures with Z[-1] != u:", found)
