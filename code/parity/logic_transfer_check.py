#!/usr/bin/env python3
"""Route card S (2026-12-06): model-theoretic transfer F_q[T] -> Z. Finite checks only.

Run: /usr/bin/python3 -I code/parity/logic_transfer_check.py > code/parity/logic_transfer_check.out
Tolerances are fixed in the code BEFORE the first run and are not re-tuned.
Nothing here is evidence for the twin prime conjecture (open). The checks only test the
finite, decidable claims of the card (labels S1-S6 refer to the card).

Parts:
  A  units of F_q[T] (q <= 32) are the nonzero constants; units + {0} closed under +;
     tau_l: "l*1 = 0 or l*1 is a unit" for primes l <= 31.  Z side: units = {+-1}, tau_2 false.  (S1)
  B  Z side of the twin-shape sentences Phi_c: for odd c the set {f : f, f+c both +-prime} is
     contained in {+-2, +-2 - c} (S3);  Psi_3 (three non-associate f with f, f+1 irreducible)
     fails in Z and F_2[T], holds in F_q[T] for q >= 3 (S4).
  C  counts of monic degree-n f with f, f+h both irreducible over F_q, compared with
     S_q(h) q^n / n^2 (SS19 (1.4)-(1.5) normalisation; illustrative only at these q) and with
     Bary-Soroker's main term q^n / n^r (n fixed, q large); integer side pi_2(x) vs 2 C_2 Li_2(x).
  D  local rings (S5): no element with v(f) = v(f+2) = 1 in Z/l^4 (l = 2,3,5,7) or F_q[[t]]/t^4.
Negative controls are marked NEG.
"""
import math, time, itertools
import numpy as np

T0 = time.time()
RES = []


def check(ok, msg):
    RES.append(bool(ok))
    print(("PASS  " if ok else "FAIL  ") + msg)


# ---------------------------------------------------------------- finite fields
def small_primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def prime_power(q):
    for p in small_primes(q):
        k, m = 0, q
        while m % p == 0:
            m //= p; k += 1
        if m == 1 and k > 0:
            return p, k
    return None


class GF:
    """F_q, q = p^k; elements 0..q-1 = base-p digit vectors of polys over F_p mod an irreducible."""
    def __init__(self, q):
        self.q = q; self.p, self.k = prime_power(q)
        p, k = self.p, self.k
        digs = lambda a: [(a // p ** i) % p for i in range(k)]
        enc = lambda v: sum(c * p ** i for i, c in enumerate(v))
        if k == 1:
            mod = None
        else:  # find monic irreducible of degree k over F_p: no root-free test needed, use brute factor check
            for tail in itertools.product(range(p), repeat=k):
                m = list(tail) + [1]
                if self._irred_p(m, p):
                    mod = m; break
        self.add = np.zeros((q, q), dtype=np.int64); self.mul = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            da = digs(a)
            for b in range(q):
                db = digs(b)
                self.add[a, b] = enc([(x + y) % p for x, y in zip(da, db)])
                if k == 1:
                    self.mul[a, b] = (a * b) % p
                else:
                    prod = [0] * (2 * k - 1)
                    for i, x in enumerate(da):
                        for j, y in enumerate(db):
                            prod[i + j] = (prod[i + j] + x * y) % p
                    for d in range(2 * k - 2, k - 1, -1):
                        c = prod[d]
                        if c:
                            for i in range(k + 1):
                                prod[d - k + i] = (prod[d - k + i] - c * mod[i]) % p
                    self.mul[a, b] = enc(prod[:k])
        self.add = self.add.tolist(); self.mul = self.mul.tolist()
        self.one = 1
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]

    @staticmethod
    def _irred_p(m, p):
        k = len(m) - 1
        # irreducible over F_p iff no monic factor of degree 1..k//2
        for d in range(1, k // 2 + 1):
            for tail in itertools.product(range(p), repeat=d):
                g = list(tail) + [1]
                r = list(m)
                for i in range(k - d, -1, -1):
                    c = r[i + d]
                    if c:
                        for j in range(d + 1):
                            r[i + j] = (r[i + j] - c * g[j]) % p
                if not any(r[:d]):
                    return False
        return True

    def elt(self, n):  # n*1 in F_q
        e = 0
        for _ in range(n % self.p):
            e = self.add[e][1]
        return e


def pmul(F, f, g):
    out = [0] * (len(f) + len(g) - 1)
    A, M = F.add, F.mul
    for i, x in enumerate(f):
        if x:
            Mx = M[x]
            for j, y in enumerate(g):
                if y:
                    out[i + j] = A[out[i + j]][Mx[y]]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def monic(F, n):
    for tail in itertools.product(range(F.q), repeat=n):
        yield tuple(tail) + (1,)


_irr_cache = {}


def irreducibles(F, n):
    key = (F.q, n)
    if key in _irr_cache:
        return _irr_cache[key]
    red = set()
    for d in range(1, n // 2 + 1):
        A = list(monic(F, d)); B = list(monic(F, n - d))
        for g in A:
            for h in B:
                red.add(tuple(pmul(F, list(g), list(h))))
    irr = set(f for f in monic(F, n) if f not in red)
    _irr_cache[key] = irr
    return irr


def shift(F, f, c):
    g = list(f); g[0] = F.add[g[0]][c]; return tuple(g)


def N_irr(q, d):
    def mu(m):
        r, x, pp = 1, m, 2
        while pp * pp <= x:
            if x % pp == 0:
                x //= pp
                if x % pp == 0:
                    return 0
                r = -r
            pp += 1
        return -r if x > 1 else r
    return sum(mu(e) * q ** (d // e) for e in range(1, d + 1) if d % e == 0) // d


def S_unit(q, D=80):
    """S_q(h) for a unit (nonzero constant) shift h: prod_P (1 - (|P|-1)^-2), SS19 (6.10)."""
    lg = 0.0
    for d in range(1, D + 1):
        x = 1.0 - 1.0 / (q ** d - 1) ** 2
        if x <= 0:
            return 0.0
        lg += N_irr(q, d) * math.log(x)
    return math.exp(lg)


# ---------------------------------------------------------------- Part A
print("== Part A: units and the sentences tau_l (S1)")
PQ = [q for q in range(2, 33) if prime_power(q)]
FIELDS = {q: GF(q) for q in PQ}
okA = True
for q in PQ:
    F = FIELDS[q]
    # field axioms sanity: every nonzero element invertible in F_q
    inv_ok = all(any(F.mul[a][b] == 1 for b in range(q)) for a in range(1, q))
    # units of F_q[T] among polys of degree <= Dg: brute force f*g = 1 with deg f, deg g <= Dg
    Dg = 2 if q <= 5 else 1
    polys = [list(t) for d in range(Dg + 1) for t in itertools.product(range(q), repeat=d + 1) if t[-1] != 0]
    one = [1]
    units = set()
    if Dg == 1:  # deg f + deg g = deg(fg) in a domain; still brute-force to test the code
        for f in polys:
            for g in polys:
                if pmul(F, f, g) == one:
                    units.add(tuple(f)); break
    else:
        for f in polys:
            for g in polys:
                if pmul(F, f, g) == one:
                    units.add(tuple(f)); break
    consts = set((c,) for c in range(1, q))
    closed = all((F.add[a][b] == 0) or ((F.add[a][b],) in units) for a in range(1, q) for b in range(1, q))
    taus = all(F.elt(l) == 0 or (F.elt(l),) in units for l in small_primes(31))
    good = inv_ok and units == consts and closed and taus
    okA &= good
    if not good:
        print(f"   q={q}: inv {inv_ok} units==consts {units == consts} closed {closed} tau {taus}")
check(okA, f"A1 for all {len(PQ)} prime powers q <= 32: units(F_q[T]) among deg <= 1 (deg <= 2 for q <= 5) "
           "= nonzero constants; units+{0} closed under +; tau_l true for all primes l <= 31")
Zunits = [x for x in range(-1000, 1001) if any(x * y == 1 for y in range(-1000, 1001))]
check(sorted(Zunits) == [-1, 1], "A2 Z: units in [-1000,1000] are exactly {-1, +1}")
tau2_Z = (2 == 0) or any(2 * y == 1 for y in range(-10 ** 4, 10 ** 4))
check(not tau2_Z, "A3 Z: tau_2 ('2 = 0 or 2 is a unit') is false (2*y = 1 has no solution, 2 != 0)")
# NEG control: the closure test, applied to Z, must detect failure (1 + 1 = 2 is not a unit)
closed_Z = all((a + b == 0) or (a + b in (-1, 1)) for a in (-1, 1) for b in (-1, 1))
check(not closed_Z, "A4 NEG: the 'units+{0} closed under +' test applied to Z detects failure (1+1 = 2)")
# universal sentence true in Z, false in some F_q[T]: forall x,y (x^2+y^2 = 0 -> x = 0)
F5 = FIELDS[5]
bad5 = [(x, y) for x in range(1, 5) for y in range(5) if F5.add[F5.mul[x][x]][F5.mul[y][y]] == 0]
F7 = FIELDS[7]
bad7 = [(x, y) for x in range(1, 7) for y in range(7) if F7.add[F7.mul[x][x]][F7.mul[y][y]] == 0]
check(len(bad5) > 0 and len(bad7) == 0,
      f"A5 the universal sentence 'x^2+y^2=0 -> x=0' (true in Z) fails in F_5[T] (e.g. {bad5[0]}) and holds on constants of F_7: "
      "Pi_1 transfer is one-way (S2)")

# A6 (added after the first run, disclosed in the card; no tolerance touched):
# sigma_closed fails in every Z_S, S a finite set of primes: u = P^k (P = prod S) is an S-unit and
# u + 1 > 1 is coprime to every prime of S, hence not an S-unit.
def outside(n, S):
    for p in S:
        while n % p == 0:
            n //= p
    return n > 1
okA6 = True
for S in ([], [2], [2, 3], [2, 3, 5], [2, 3, 5, 7, 11, 13]):
    P = math.prod(S) if S else 1
    for k in range(1, 9):
        u = P ** k
        okA6 &= outside(u + 1, S)
check(okA6, "A6 Z_S (S = {}, {2}, {2,3}, {2,3,5}, primes <= 13): u = (prod S)^k, k <= 8, u + 1 is never an S-unit (sigma_closed false)")

# ---------------------------------------------------------------- Part B
print("== Part B: twin-shape sentences on the Z side and in F_2[T] (S3, S4)")
XB = 10 ** 6
sv = np.ones(XB + 10, dtype=bool); sv[:2] = False
for i in range(2, int((XB + 10) ** 0.5) + 1):
    if sv[i]:
        sv[i * i::i] = False
isP = lambda n: n != 0 and abs(n) < XB + 10 and bool(sv[abs(n)])
okB = True
for c in (1, 3, 5, 7, 9):
    S = [f for f in range(-XB, XB) if isP(f) and isP(f + c)]
    allowed = {2, -2, 2 - c, -2 - c}
    if not set(S) <= allowed:
        okB = False
    print(f"   c={c}: {{f : |f| < 1e6, f and f+c both +-prime}} = {S}")
check(okB, "B1 Z: for odd c in {1,3,5,7,9}, every f with f, f+c both irreducible lies in {+-2, +-2-c} (S3), |f| < 1e6")
S2 = [f for f in range(0, XB) if isP(f) and isP(f + 2)]
check(len(S2) > 8000, f"B2 NEG: the same test with even c = 2 is NOT finite-looking: {len(S2)} f in [0,1e6) (twins; no claim beyond 1e6)")
classes_Z = sorted(f for f in range(-XB, XB) if isP(f) and isP(f + 1))
check(classes_Z == [-3, 2], f"B3 Z: f with f, f+1 both +-prime, |f| < 1e6: {classes_Z}; 2 and -3 are non-associate, "
                            "so Psi_3 fails (proof in S4 covers all f)")
F2 = FIELDS[2]
f2_pairs = []
for n in range(1, 15):
    I = irreducibles(F2, n)
    f2_pairs += [f for f in I if shift(F2, f, 1) in I]
check(sorted(f2_pairs) == [(0, 1), (1, 1)], f"B4 F_2[T]: monic f of degree 1..14 with f, f+1 irreducible: {sorted(f2_pairs)} "
                                             "(= T, T+1 only; Psi_3 and Phi_1 fail in F_2[T], like Z)")
okPsi = True
for q in PQ:
    if q < 3:
        continue
    F = FIELDS[q]
    I1 = irreducibles(F, 1)
    w = [f for f in I1 if shift(F, f, 1) in I1]
    okPsi &= (len(w) == q)
check(okPsi, "B5 for every prime power 3 <= q <= 32, all q monic degree-1 f have f, f+1 irreducible (Psi_3 true, S4)")

# ---------------------------------------------------------------- Part C
print("== Part C: twin irreducible counts over F_q vs predictions (illustrative; no theorem covers these q)")
print("   q  n   h  count   S_q(h) q^n/n^2   ratio   q^n/n^2 ratio")
okC = True
cases = [(3, 6), (3, 8), (3, 9), (4, 5), (4, 6), (5, 5), (5, 6), (7, 4), (7, 5), (9, 4), (11, 3), (11, 4), (13, 3), (16, 3), (2, 12), (2, 14)]
for (q, n) in cases:
    F = FIELDS[q]
    I = irreducibles(F, n)
    for hname, h in (("1", 1), ("2", F.elt(2))):
        if h == 0:
            continue
        cnt = sum(1 for f in I if shift(F, f, h) in I)
        pred = S_unit(q) * q ** n / n ** 2
        r = cnt / pred if pred > 0 else float("nan")
        r0 = cnt / (q ** n / n ** 2)
        print(f"  {q:2d} {n:2d}  {hname}  {cnt:6d}  {pred:12.1f}   {r:6.3f}   {r0:6.3f}")
        if q >= 3 and q ** n >= 2000:
            okC &= (0.5 <= r <= 2.0)
        if q == 2:
            okC &= (cnt == 0)
check(okC, "C1 q >= 3, q^n >= 2000: 0.5 <= count / (S_q(1) q^n/n^2) <= 2 (tolerance fixed in advance; illustrative); q = 2: count 0")
# Bary-Soroker regime: n fixed, q grows (q odd)
okBS = True
for q in (17, 19, 23, 25, 27, 29, 31):
    F = FIELDS[q]
    for n in (2, 3):
        I = irreducibles(F, n)
        cnt = sum(1 for f in I if shift(F, f, 1) in I)
        r = cnt / (q ** n / n ** 2)
        print(f"   BS regime q={q} n={n}: count {cnt}, ratio to q^n/n^2 = {r:.4f}")
        okBS &= abs(r - 1) <= 4 / math.sqrt(q)
check(okBS, "C2 Bary-Soroker regime (n = 2, 3; odd q in 17..31): |count/(q^n/n^2) - 1| <= 4/sqrt(q)")
# triples (0,2,4): F_q[T] vs Z
trip = {}
for (q, n) in ((3, 5), (5, 4), (7, 3), (7, 4)):
    F = FIELDS[q]; I = irreducibles(F, n)
    s2, s4 = F.elt(2), F.elt(4)
    trip[(q, n)] = sum(1 for f in I if shift(F, f, s2) in I and shift(F, f, s4) in I)
print(f"   triples f, f+2, f+4 irreducible (monic deg n): {trip}")
check(all(v > 0 for v in trip.values()), "C3 F_q[T] (q = 3, 5, 7): monic f with f, f+2, f+4 all irreducible exist (no mod-3 obstruction)")
trZ = [f for f in range(1, XB) if isP(f) and isP(f + 2) and isP(f + 4)]
check(trZ == [3], f"C4 NEG: Z positive triples (p, p+2, p+4) below 1e6: {trZ} (mod-3 obstruction)")
# integer twins vs Hardy-Littlewood
X = 10 ** 7
sv2 = np.ones(X + 3, dtype=bool); sv2[:2] = False
for i in range(2, int((X + 3) ** 0.5) + 1):
    if sv2[i]:
        sv2[i * i::i] = False
pi2 = int(np.sum(sv2[:X - 1] & sv2[2:X + 1]))
C2 = 1.0
for p in small_primes(10 ** 6)[1:]:
    C2 *= 1 - 1 / (p - 1) ** 2
ts = np.linspace(2.0, X, 2_000_001); li2 = float(np.trapz(1 / np.log(ts) ** 2, ts)) if hasattr(np, "trapz") else float(np.trapezoid(1 / np.log(ts) ** 2, ts))
hl = 2 * C2 * li2
print(f"   Z: pi_2(1e7) = {pi2}, 2 C_2 Li_2 = {hl:.1f}, ratio {pi2 / hl:.4f}; C_2 = {C2:.6f}")
check(abs(pi2 / hl - 1) <= 0.05, "C5 Z: pi_2(1e7) / (2 C_2 int dt/log^2 t) within 5% (illustration of the integer analogue only)")
pi1 = int(np.sum(sv2[:X] & sv2[1:X + 1]))
check(pi1 == 1, f"C6 NEG: Z shift 1, #{{n <= 1e7 : n, n+1 prime}} = {pi1} (S(1) = 0); F_q[T] analogue for q >= 3 is large (C1)")

# ---------------------------------------------------------------- Part D
print("== Part D: local rings (S5)")
def v(x, l, K):
    x %= l ** K
    if x == 0:
        return K
    e = 0
    while x % l == 0:
        x //= l; e += 1
    return e
okD = all(not any(v(x, l, 4) == 1 and v(x + 2, l, 4) == 1 for x in range(l ** 4)) for l in (2, 3, 5, 7))
check(okD, "D1 Z/l^4 (l = 2,3,5,7): no x with v(x) = v(x+2) = 1 (Phi_2-witnesses do not exist in Z_l)")
okD2 = True
for q in (3, 5, 9):
    F = FIELDS[q]; two = F.elt(2)
    for f in itertools.product(range(q), repeat=4):  # f mod t^4
        vf = next((i for i in range(4) if f[i]), 4)
        g = (F.add[f[0]][two],) + f[1:]
        vg = next((i for i in range(4) if g[i]), 4)
        if vf == 1 and vg == 1:
            okD2 = False
check(okD2, "D2 F_q[[t]]/t^4 (q = 3, 5, 9): no f with v(f) = v(f+2) = 1")
# NEG control for D: a ring where shift 2 is NOT a unit locally and witnesses do exist: valuation-1 pairs at shift l in Z/l^4
negD = any(v(x, 3, 4) == 1 and v(x + 3, 3, 4) == 1 for x in range(81))
check(negD, "D3 NEG: with shift 3 in Z/3^4 (shift of valuation 1) the test does find v(x) = v(x+3) = 1")

dt = time.time() - T0
print(f"\nSUMMARY: {sum(RES)} PASS, {len(RES) - sum(RES)} FAIL; run time {dt:.1f} s")
