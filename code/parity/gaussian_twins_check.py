"""Gaussian twins: alpha and alpha+omega both Gaussian primes, N(alpha) <= x.

Route card notes/parity-attempts/2026-12-01-gaussian-twins-norm-form.md (Session 71).
Standard library only; run as /usr/bin/python3 -I code/parity/gaussian_twins_check.py [x1 x2 ...]

Computed:  exact counts (sieve of Eratosthenes on norms).
Heuristic: Hardy-Littlewood/Bateman-Horn prediction over Z[i]
   pred(omega) = S(omega) * (4/pi)^2 * sum_{alpha} 1/(log N(alpha) log N(alpha+omega)),
   S(omega) = prod_P (1 - nu_P/NP)/(1 - 1/NP)^2, nu_P = #{alpha mod P : P | alpha(alpha+omega)}.
Exact elementary checks (Proved here; folklore):
   (E1) on Re(alpha) = -1, alpha+2 = -conj(alpha), so alpha prime <=> alpha+2 prime; twins there <=> b^2+1 prime.
   (E2) no twin pair (alpha, alpha+2) on the real axis.
   (E3) on Re(alpha) = 0: twins <=> |b| prime = 3 mod 4 and b^2+4 prime.
Negative control: omega = 1 (local obstruction at 1+i; only finitely many pairs). This control is weak: it only
   tests the trivial 2-adic obstruction. Audit (1 Dec 2026) added: omega = 1+i (the Holben-Jordan 1968 "Gaussian
   twin" shift; S(1+i) = S(2) exactly) and the naive ratio count/(pred/S), i.e. the prediction with S := 1, to show
   that the singular series is needed (naive ratio ~ S, not ~ 1).
"""
import math, sys, time

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]: s[p*p::p] = bytearray(len(range(p*p, n + 1, p)))
    return s

def make_isg(P):
    def isg(a, b):  # Gaussian prime test for a+bi
        if a == 0: b = abs(b); return b < len(P) and P[b] and b % 4 == 3
        if b == 0: a = abs(a); return a < len(P) and P[a] and a % 4 == 3
        return P[a*a + b*b]
    return isg

def S_const(omega, plim):
    """Singular series over Z[i] for shift omega = (u, v) (u + v i), primes up to plim."""
    u, v = omega; P = sieve(plim); n2 = u*u + v*v
    # P = (1+i): residues mod (1+i) are 0, 1; omega divisible by (1+i) iff u+v even.
    S = 2.0 if (u + v) % 2 == 0 else 0.0  # nu=1: (1-1/2)/(1/4)=2; nu=2: 0
    for p in range(3, plim + 1):
        if not P[p]: continue
        if p % 4 == 1:
            # two prime ideals of norm p; P | omega iff omega = 0 in Z[i]/P = F_p, i -> r with r^2 = -1
            g = 2
            while pow(g, (p - 1) // 2, p) == 1: g += 1  # quadratic non-residue
            r = pow(g, (p - 1) // 4, p)                 # r^2 = -1 mod p
            assert (r * r + 1) % p == 0
            for rr in (r, p - r):
                nu = 1 if (u + v*rr) % p == 0 else 2
                S *= (1 - nu/p) / (1 - 1/p) ** 2
        else:
            q2 = p * p
            nu = 1 if (u % p == 0 and v % p == 0) else 2
            S *= (1 - nu/q2) / (1 - 1/q2) ** 2
    return S

def count(x, omegas, P, isg):
    R = int(math.isqrt(x))
    res = {w: [0, 0.0] for w in omegas}
    for a in range(-R, R + 1):
        bmax = math.isqrt(x - a*a)
        for b in range(-bmax, bmax + 1):
            if not isg(a, b): continue
            for w in omegas:
                c, d = a + w[0], b + w[1]
                if isg(c, d): res[w][0] += 1
    # prediction sums over all lattice points (both norms > 2)
    lg = [0.0] + [1.0 / math.log(t) if t > 2 else 0.0 for t in range(1, len(P))]
    for w in omegas:
        s = 0.0; u, v = w
        for a in range(-R, R + 1):
            bmax = math.isqrt(x - a*a); c = a + u
            for b in range(-bmax, bmax + 1):
                s += lg[a*a + b*b] * lg[c*c + (b + v) ** 2]
        res[w][1] = s
    return res

def main():
    xs = [int(float(t)) for t in sys.argv[1:]] or [10**5, 10**6, 3 * 10**6]
    t0 = time.time()
    omegas = [(2, 0), (0, 2), (6, 0), (2, 4), (1, 1), (1, 0)]
    plim = 10**6
    S = {w: S_const(w, plim) for w in omegas}
    print("Singular series (primes <= %d):" % plim)
    for w in omegas: print("  omega=%s  S=%.6f" % (w, S[w]))
    print("  exact ratios: S(6)/S(2) should be 8/7=%.6f, S(2+4i)/S(2) should be 4/3=%.6f" % (8/7, 4/3))
    print("  computed:     %.6f, %.6f" % (S[(6, 0)] / S[(2, 0)], S[(2, 4)] / S[(2, 0)]))
    print("  S(1+i)/S(2) should be 1: %.6f" % (S[(1, 1)] / S[(2, 0)]))
    for x in xs:
        R = math.isqrt(x)
        P = sieve(x + 12 * R + 64)  # covers N(alpha+omega) <= x + 2|omega|sqrt(x) + |omega|^2, |omega|^2 <= 36
        isg = make_isg(P)
        res = count(x, omegas, P, isg)
        print("\nx = %d" % x)
        for w in omegas:
            c, s = res[w]; pred = S[w] * (4 / math.pi) ** 2 * s
            naive = (4 / math.pi) ** 2 * s
            print("  omega=%-7s count=%9d  pred=%11.1f  ratio=%s  naive(S=1) ratio=%.4f"
                  % (w, c, pred, ("%.4f" % (c / pred)) if pred else "n/a (S=0)", c / naive))
        c2 = res[(2, 0)][0]
        print("  ratio count(6)/count(2) = %.4f (pred 8/7=1.1429); count(2+4i)/count(2) = %.4f (pred 4/3=1.3333)"
              % (res[(6, 0)][0] / c2, res[(2, 4)][0] / c2))
        print("  count(2i) == count(2): %s (rotation by i); count(1+i)/count(2) = %.4f (pred 1)"
              % (res[(0, 2)][0] == c2, res[(1, 1)][0] / c2))
        # exact checks
        e1_line = sum(1 for b in range(-R, R + 1) if 1 + b*b <= x and isg(-1, b) and isg(1, b))
        e1_land = sum(1 for b in range(-R, R + 1) if 1 + b*b <= x and P[1 + b*b])
        e1_iff = all(isg(-1, b) == isg(1, b) for b in range(-R, R + 1))
        e2 = sum(1 for a in range(-R, R + 1) if isg(a, 0) and isg(a + 2, 0))
        e3 = sum(1 for b in range(-R, R + 1) if isg(0, b) and isg(2, b))
        e3b = sum(1 for b in range(-R, R + 1) if P[abs(b)] and abs(b) % 4 == 3 and P[b*b + 4])
        print("  (E1) Re=-1: alpha prime <=> alpha+2 prime for all |b|<=R: %s; twins on line=%d, #{|b|<=R: b^2+1 prime}=%d"
              % (e1_iff, e1_line, e1_land))
        print("  (E2) real-axis twin pairs: %d" % e2)
        print("  (E3) Re=0 twins=%d, #{|b| prime =3 mod 4, b^2+4 prime}=%d" % (e3, e3b))
        print("  share of lines Re in {-1,0}: %.5f of all twins" % ((e1_line + e3) / c2))
    print("\nelapsed %.1f s" % (time.time() - t0))

if __name__ == "__main__":
    main()
