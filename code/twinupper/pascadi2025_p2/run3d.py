"""Triple integrals T = int int int (f(s)-1)/(t u v^2), s=(vt(t,u,v)-t-u-v)/v, for
G(c) (7.5), G0 (7.7), G5, G7, G8 (7.8).  Usage:
    python3 run3d.py <m> <variant> <name> [<name> ...]
names: TA TB TC T0 T5 T7 T8 TD ; variant: printed | derived | none
Results are appended as JSON lines to out_3d.jsonl."""
import sys, json, time
import numpy as np
from level import Level
from tri import Tri, bvec

rho, t3, mu, rhop, t2, t1, eps = 0.275, 0.24589, 0.210, 0.12313, 0.211, 0.163, 0.002
E, Tt, Uu = bvec(eps), bvec(0, 1), bvec(0, 0, 1)
# name: (ta, tb, ulo, uhi, vlo, vhi)
DOMAINS = {
    "TA": (eps, rhop, E, Tt, E, Uu),            # T(c) = int_eps^c int_eps^t int_eps^u, pieces
    "TB": (rhop, t1, E, Tt, E, Uu),
    "TC": (t1, mu, E, Tt, E, Uu),
    "T0": (rhop, mu, E, bvec(rhop), E, Uu),     # G0
    "T5": (rhop, mu, bvec(rhop), Tt, E, bvec(rhop)),   # G5
    "T7": (rhop, t1, bvec(rhop), Tt, E, Uu),    # G7
    "T8": (t1, mu, bvec(rhop), bvec(t1), E, Uu),  # G8
    "TD": (t1, mu, bvec(t1), Tt, E, Uu),        # check: TB+TC = T0+T7+T8+TD
}

if __name__ == "__main__":
    m, variant = int(sys.argv[1]), sys.argv[2]
    L = Level(variant)
    for name in sys.argv[3:]:
        t0 = time.time()
        T = Tri(L, *DOMAINS[name], m=m)
        val = T.integrate()
        rec = dict(name=name, variant=variant, value=val, **T.info,
                   n_triple_raw=getattr(T, "n_triple_raw", 0), n_triple_kept=getattr(T, "n_triple_kept", 0))
        print(json.dumps(rec), flush=True)
        with open("out_3d.jsonl", "a") as fh:
            fh.write(json.dumps(rec) + "\n")
