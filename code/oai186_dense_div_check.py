#!/usr/bin/env python3
"""Rung 186: exact finite checks for the dense-divisibility chain of
OpenAI, "Improved short gaps between primes" (30 Aug 2026), SHA-256 456f05e0...0b930 ([8]):
Def 2.1 (p. 4), Lemma 2.2 (p. 4), Prop 2.3 (pp. 4-5), Prop 2.4 (p. 5, incl. the order-two insertion step
"stated in [17, Prop. 1]"), Lemma 4.1, Prop 4.2, (4.10), Lemma 4.3 (pp. 24-25), (4.16) (p. 26),
and Sarajian-Weingartner [17] = arXiv:2504.02699v2 (SHA-256 fe3b5a83...a63a7e): §1.1 examples, Lemma 1,
Prop 1, Theorem 2 (lower inclusion, via Lemma 2 of §2).
Report: notes/oai186-dense-div-check.md.   Run: python3.13 -I code/oai186_dense_div_check.py

All arithmetic is exact (int / fractions.Fraction).  Real powers R^x with rational x are compared by raising
to the denominator.  These are FINITE checks: exhaustive or seeded-random over small integers; they test the
implications as stated and the inequalities used inside the proofs, they do not replace the proofs.

[A] Def 2.1 machinery: [8]'s D^(r)(Y) (= S-W starred class D*_{r,Y}); a literal U-sweep version; S-W's
    unstarred D_{r,Y}; S-W §1.1 examples at y = 2 (lists to 32, 8424, 65520); D* = D for r <= 2; nesting in r;
    monotonicity in Y; smooth => all classes; Tenenbaum (S-W Lemma 1); the p. 4 elementary properties.
[B] Lemma 2.2, first assertion (= S-W Thm 2 lower inclusion B_{theta_l} c D*): exhaustive on squarefree Q.
[C] Lemma 2.2, second assertion (adjoin p <= Y; order one: p <= YN); adjoining W = prod_{p<=w0} p, w0 < Y.
[D] Order-two insertion step (Prop 2.4 proof): exhaustive, with the three-range construction executed;
    S-W Prop 1 (stated there without proof) checked finitely.
[E] Prop 2.3 (random exact instances, four (f,g) families; per-prime inequality; divisor claim).
[F] Prop 2.4 (i), (ii) (random exact instances; the proof's insertion inequalities traced).
[G] Lemma 4.1 (i),(ii), Prop 4.2 with (4.10), Lemma 4.3, in exponent form with R = 2 (Y = 2, 4) and the
    degenerate case Y = 1.
[H] Exact constants: (4.10) properties, (4.16), rho*T1, Lemma 4.3 guard equivalence.
Negative controls are labelled NEG and must FAIL the property they test (they count as passes when they fail).
"""
from fractions import Fraction as Fr
from math import prod, gcd
import random
import time

T0 = time.time()
CHECKS = []


def check(name, ok, info=""):
    CHECKS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({info})" if info else ""), flush=True)


def neg(name, prop_holds, info=""):
    """Negative control: passes iff the tested property FAILS."""
    check("NEG " + name, not prop_holds, info)


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


PR = primes_upto(400)
_FAC = {}


def factor(n):
    if n in _FAC:
        return _FAC[n]
    m, f = n, {}
    for p in PR:
        if p * p > m:
            break
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
    if m > 1:
        f[m] = f.get(m, 0) + 1
    _FAC[n] = f
    return f


_DIV = {}


def divisors(n):
    if n in _DIV:
        return _DIV[n]
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    ds.sort()
    _DIV[n] = ds
    return ds


def pfs(n):  # sorted prime factors with multiplicity
    out = []
    for p, e in sorted(factor(n).items()):
        out += [p] * e
    return out


def Pplus(n):
    return max(factor(n)) if n > 1 else 1


def is_sqfree(n):
    return all(e == 1 for e in factor(n).values())


def ydense(G, m, Y):
    """sorted divisor list G covers [1, Ym] by the windows [v, Yv]  <=>  1, m in G and ratios <= Y."""
    return bool(G) and G[0] == 1 and G[-1] == m and all(G[i + 1] <= Y * G[i] for i in range(len(G) - 1))


class DD:
    """[8] Def 2.1: m in D^(r)(Y) iff for all j+k=r-1 and all 1<=U<=Ym: m=uv, U/Y<=v<=U, u in D^(j), v in D^(k).
    starred=False gives S-W's D_{r,Y}: {d | m : d in D_{r-1,Y}} is Y-dense containing 1 and m."""

    def __init__(self, Y, starred=True):
        self.Y, self.st, self.memo = Fr(Y), starred, {}

    def __call__(self, m, r):
        if r <= 0:
            return True
        key = (m, r)
        if key in self.memo:
            return self.memo[key]
        ds = divisors(m)
        if self.st:
            ok = True
            for j in range(r):
                k = r - 1 - j
                G = [v for v in ds if self(v, k) and self(m // v, j)]
                if not ydense(G, m, self.Y):
                    ok = False
                    break
        else:
            G = [d for d in ds if self(d, r - 1)]
            ok = ydense(G, m, self.Y)
        self.memo[key] = ok
        return ok


def literal_member(m, r, Y, memo):
    """Literal Def 2.1 with an explicit sweep over U (all window endpoints and points just beside them)."""
    if r <= 0:
        return True
    if (m, r) in memo:
        return memo[(m, r)]
    Y = Fr(Y)
    ds = divisors(m)
    eps = Fr(1, 10 ** 9)
    Us = {Fr(1), Y * m}
    for v in ds:
        for U in (Fr(v), Y * v, Y * v * (1 + eps), v * (1 - eps)):
            if 1 <= U <= Y * m:
                Us.add(U)
    ok = True
    for j in range(r):
        k = r - 1 - j
        good = [v for v in ds if literal_member(v, k, Y, memo) and literal_member(m // v, j, Y, memo)]
        for U in Us:
            if not any(U / Y <= v <= U for v in good):
                ok = False
                break
        if not ok:
            break
    memo[(m, r)] = ok
    return ok


def in_B(m, theta):
    """S-W B_theta: p_{j+1} <= theta(p_1...p_j) for all j."""
    ps, acc = pfs(m), 1
    for p in ps:
        if not p <= theta(acc):
            return False
        acc *= p
    return True


def lower_cond(Q, r, Y):
    """[8] Lemma 2.2 hypothesis: p^r <= Y Q_{<p} for p | Q, p > Y (Q squarefree)."""
    acc = 1
    for p in pfs(Q):
        if p > Y and not p ** r <= Y * acc:
            return False
        acc *= p
    return True


def lt_part(n, p):  # n_{<p}
    return prod(q for q in pfs(n) if q < p)


def ge_part(n, p):  # n_{>=p}
    return prod(q for q in pfs(n) if q >= p)


def sqfree_upto(n):
    return [m for m in range(1, n + 1) if is_sqfree(m)]


# ----------------------------------------------------------------------------------------------------------
print("=== [A] Def 2.1 (p. 4) and S-W [17] §1.1 ===")
want = {1: [1, 2, 4, 6, 8, 12, 16, 18, 20, 24, 28, 30, 32], 2: [1, 2, 4, 8, 12, 16, 24, 32],
        3: [1, 2, 4, 8, 16, 24, 32], 4: [1, 2, 4, 8, 16, 32], 5: [1, 2, 4, 8, 16, 32]}
S2, U2 = DD(2, True), DD(2, False)
ok = all([m for m in range(1, 33) if S2(m, i)] == want[i] and [m for m in range(1, 33) if U2(m, i)] == want[i]
         for i in want)
check("A S-W §1.1 lists up to 32 at y = 2 for D_{i,2} and D*_{i,2}, i = 1..5", ok)
check("A S-W §1.1: 8424 in D_{3,2} \\ D*_{3,2} and 65520 in D_{4,2} \\ D*_{4,2}",
      U2(8424, 3) and not S2(8424, 3) and U2(65520, 4) and not S2(65520, 4))
neg("A [8] Def 2.1 (starred) coincides with S-W unstarred class at order 3 (8424)", S2(8424, 3) == U2(8424, 3))

bad = 0
cnt = 0
for Y in (Fr(2), Fr(5, 2), Fr(3), Fr(7)):
    D = DD(Y)
    memo = {}
    for m in range(1, 1201):
        for r in (1, 2, 3):
            cnt += 1
            if D(m, r) != literal_member(m, r, Y, memo):
                bad += 1
check("A chain criterion == literal U-sweep of Def 2.1 (m <= 1200, r <= 3, Y in {2,5/2,3,7})", bad == 0,
      f"{cnt} cases")

bad = 0
for Y in (2, 3):
    S, U = DD(Y), DD(Y, False)
    for m in range(1, 3001):
        for r in (1, 2):
            bad += S(m, r) != U(m, r)
check("A S-W: D*_{r,y} = D_{r,y} for r <= 2 (m <= 3000, y = 2, 3)", bad == 0)

bad_nest = bad_mono = bad_smooth = 0
Ys = [Fr(2), Fr(5, 2), Fr(3), Fr(4), Fr(6)]
Dm = {Y: DD(Y) for Y in Ys}
for m in range(1, 2001):
    for Y in Ys:
        for r in (1, 2, 3):
            if Dm[Y](m, r + 1) and not Dm[Y](m, r):
                bad_nest += 1
        if Pplus(m) <= Y and not all(Dm[Y](m, r) for r in (1, 2, 3, 4)):
            bad_smooth += 1
    for i in range(len(Ys) - 1):
        for r in (1, 2, 3):
            if Dm[Ys[i]](m, r) and not Dm[Ys[i + 1]](m, r):
                bad_mono += 1
check("A nesting D^(r+1)(Y) c D^(r)(Y) (m <= 2000, r <= 3, five Y)", bad_nest == 0)
check("A monotone in Y: D^(r)(Y) c D^(r)(Y') for Y <= Y' (m <= 2000, r <= 3)", bad_mono == 0)
check("A every Y-smooth m is in D^(r)(Y), r <= 4", bad_smooth == 0)

bad = 0
for Y in Ys:
    for m in range(1, 5001):
        bad += Dm[Y](m, 1) != in_B(m, lambda n, Y=Y: Y * n)
check("A Tenenbaum (S-W Lemma 1): D^(1)(Y) = B_theta, theta(n) = Yn (m <= 5000, five Y)", bad == 0)

# p. 4 elementary properties ([15, Lem 2.10], not opened): finite check only
bad1 = bad2 = bad3 = 0
neg_hit = None
DDcache = {}


def DDY(Y):
    Y = Fr(Y)
    if Y not in DDcache:
        DDcache[Y] = DD(Y)
    return DDcache[Y]


Y = Fr(2)
for m in range(1, 241):
    for r in (1, 2, 3):
        if not DDY(Y)(m, r):
            continue
        for d in divisors(m):
            if not DDY(Y * m / d)(d, r):
                bad1 += 1
            if neg_hit is None and not DDY(Y)(d, r):
                neg_hit = (m, d, r)
        for n in range(m, 481, m):
            if not DDY(Y * n / m)(n, r):
                bad2 += 1
S1 = [m for m in range(1, 401) if DDY(2)(m, 1)]
for a in S1:
    for b in S1:
        if a <= b and not DDY(2)(a * b // gcd(a, b), 1):
            bad3 += 1
check("A p.4: d | m in D^(r)(Y) => d in D^(r)(Ym/d)  (Y = 2, m <= 240, r <= 3)", bad1 == 0)
check("A p.4: m in D^(r)(Y), m | n => n in D^(r)(Yn/m)  (Y = 2, m <= 240, n <= 480)", bad2 == 0)
check("A p.4: lcm of two singly 2-dense integers <= 400 is singly 2-dense", bad3 == 0)
neg("A p.4: divisors keep the same Y (d | m in D^(r)(2) => d in D^(r)(2))", neg_hit is None, f"e.g. {neg_hit}")

# ----------------------------------------------------------------------------------------------------------
print("=== [B] Lemma 2.2 first assertion = S-W Thm 2 lower inclusion ===")
SQ = sqfree_upto(30000)
tested = bad = 0
for Y in (Fr(2), Fr(3), Fr(5), Fr(10)):
    D = DDY(Y)
    for Q in SQ:
        for r in (1, 2, 3, 4):
            if lower_cond(Q, r, Y):
                tested += 1
                if not D(Q, r):
                    bad += 1
check("B p^r <= Y Q_{<p} (p | Q, p > Y) => Q in D^(r)(Y): squarefree Q <= 30000, r <= 4, Y in {2,3,5,10}",
      bad == 0, f"{tested} hypothesis-satisfying cases")
# S-W Thm 2 upper inclusion (not used by [8]; consistency of the implementation)
bad = 0
for Y in (Fr(2), Fr(3)):
    for Q in SQ[:6000]:
        for r in (1, 2, 3):
            if DDY(Y)(Q, r):
                # p <= Y n^{1/r}  <=>  p^r <= Y^r n
                acc = 1
                for p in pfs(Q):
                    if not p ** r <= Y ** r * acc:
                        bad += 1
                        break
                    acc *= p
check("B S-W Thm 2 upper inclusion D*_r c B_{theta_u}, theta_u = Y n^{1/r} (Q <= ~10^4, r <= 3, Y = 2, 3)", bad == 0)
# controls
ce_weak = None
for Y in (Fr(2), Fr(3)):
    for Q in SQ:
        for r in (2, 3):
            acc, okw = 1, True
            for p in pfs(Q):
                if p > Y and not p ** (r - 1) <= Y * acc:
                    okw = False
                    break
                acc *= p
            if okw and not DDY(Y)(Q, r):
                ce_weak = (Q, r, Y)
                break
        if ce_weak:
            break
    if ce_weak:
        break
neg("B exponent r-1 suffices (p^{r-1} <= Y Q_{<p} => Q in D^(r)(Y))", ce_weak is None,
    f"counterexample Q, r, Y = {ce_weak[0]}, {ce_weak[1]}, {ce_weak[2]}" if ce_weak else "")
conv = next(((Q, Y) for Y in (Fr(2), Fr(3), Fr(5)) for Q in SQ if DDY(Y)(Q, 3) and not lower_cond(Q, 3, Y)), None)
neg("B converse of the lower inclusion (D^(3)(Y) => p^3 <= Y Q_{<p})", conv is None, f"e.g. Q, Y = {conv}")

# ----------------------------------------------------------------------------------------------------------
print("=== [C] Lemma 2.2 second assertion (adjoining p <= Y; order one p <= YN; adjoining W) ===")
tested = bad = 0
for Y in (Fr(2), Fr(3), Fr(7), Fr(23, 2)):
    D = DDY(Y)
    small = [p for p in PR if p <= Y]
    for N in range(1, 4001):
        for r in (1, 2, 3):
            if not D(N, r):
                continue
            for p in small:
                if N % p:
                    tested += 1
                    bad += not D(N * p, r)
check("C N in D^(r)(Y), p <= Y, p !| N => Np in D^(r)(Y)  (N <= 4000, r <= 3, Y in {2,3,7,23/2})", bad == 0,
      f"{tested} cases")
tested = bad = 0
for Y in (Fr(2), Fr(3), Fr(5)):
    D = DDY(Y)
    for N in range(1, 3001):
        if D(N, 1):
            for p in PR[:40]:
                if N % p and p <= Y * N:
                    tested += 1
                    bad += not D(N * p, 1)
check("C order one: N in D^(1)(Y), p !| N, p <= YN => Np in D^(1)(Y)", bad == 0, f"{tested} cases")
tested = bad = 0
for Y, w0 in ((Fr(7), 3), (Fr(11), 5), (Fr(23), 5), (Fr(23), 7)):
    D = DDY(Y)
    W = prod(p for p in PR if p <= w0)            # W = prod_{p <= w0} p with w0 < Y, as in [8] (w0 << R^xi)
    for Q in SQ[:12000]:
        if gcd(Q, W) == 1 and D(Q, 3):
            tested += 1
            bad += not D(W * Q, 3)
check("C W = prod_{p <= w0} p (w0 < Y) adjoined: Q in D^(3)(Y), (Q, W) = 1 => WQ in D^(3)(Y)",
      bad == 0, f"{tested} cases, (Y, w0) in (7,3), (11,5), (23,5), (23,7)")
# remark: if W contained every prime <= Y, a Q coprime to W in D^(1)(Y) would be 1 (least prime p1 > Y = Y Q_{<p1})
ok = all(not DDY(Y)(Q, 1) for Y in (Fr(3), Fr(7)) for Q in SQ[1:6000]
         if gcd(Q, prod(p for p in PR if p <= Y)) == 1)
check("C (degenerate case) Q > 1 coprime to prod_{p <= Y} p is never in D^(1)(Y)", ok)
ce = None
for Y in (Fr(2), Fr(3)):
    for N in range(2, 3001):
        if DDY(Y)(N, 2):
            for p in PR:
                if p > Y and N % p and p <= Y * N and not DDY(Y)(N * p, 2):
                    ce = (N, p, Y)
                    break
        if ce:
            break
    if ce:
        break
neg("C order two: any p !| N with Y < p <= YN can be adjoined", ce is None, f"counterexample N, p, Y = {ce}")
ce1 = next(((N, p) for N in range(1, 500) if DDY(2)(N, 1) for p in PR if N % p and p > 2 * N), None)
neg("C order one: p > YN can be adjoined", ce1 is None or DDY(2)(ce1[0] * ce1[1], 1), f"N, p = {ce1}")

# ----------------------------------------------------------------------------------------------------------
print("=== [D] order-two insertion step (Prop 2.4 proof; S-W Prop 1) ===")


def find_v(N, U, Y, need1):
    """a divisor v | N in [U/Y, U] with v in D^(1)(Y) (exists when N in D^(2)(Y), 1 <= U <= YN)."""
    D = DDY(Y)
    for v in divisors(N):
        if U / Y <= v <= U and (not need1 or D(v, 1)):
            return v
    return None


tested = bad = badc = 0
for Y in (Fr(2), Fr(3), Fr(5)):
    D = DDY(Y)
    for N in range(1, 2001):
        if not D(N, 2):
            continue
        PN = Pplus(N)
        sing = [d for d in divisors(N) if D(d, 1)]
        for p in PR:
            if p <= PN:
                continue
            if not any(p <= Y * min(d, N // d) for d in sing):
                if p > Y * N:
                    break
                continue
            d = next(d for d in sing if p <= Y * min(d, N // d))
            tested += 1
            M = N * p
            if not D(M, 2):
                bad += 1
            # execute the three-range construction of the proof at all critical U
            Us = {Fr(1), Y * M}
            for v in divisors(M):
                for U in (Fr(v), Y * v, Y * v * (1 + Fr(1, 10 ** 9))):
                    if 1 <= U <= Y * M:
                        Us.add(U)
            for U in Us:
                if U <= Y * N:
                    v = find_v(N, U, Y, True)
                elif U >= p * p:
                    v0 = find_v(N, U / p, Y, True)
                    v = None if v0 is None or not Y * v0 >= p else v0 * p
                else:  # YN < U < p^2
                    v = p * d
                if v is None or not (M % v == 0 and U / Y <= v <= U and D(v, 1)):
                    badc += 1
                # other orientation: complement of the construction at target Y M / U
                U2 = Y * M / U
                if U2 <= Y * N:
                    w = find_v(N, U2, Y, True)
                elif U2 >= p * p:
                    w0 = find_v(N, U2 / p, Y, True)
                    w = None if w0 is None else w0 * p
                else:
                    w = p * d
                if w is None or not (U / Y <= M // w <= U and D(w, 1)):
                    badc += 1
            if tested > 6000:
                break
check("D N in D^(2), d | N singly dense, p > P+(N), p <= Y min(d, N/d) => Np in D^(2)  (N <= 2000, Y = 2,3,5)",
      bad == 0, f"{tested} cases")
check("D the proof's three-range construction (U <= YN; U >= p^2; YN < U < p^2 via pd) and its complement "
      "produce valid factors at every critical U", badc == 0)
# S-W Prop 1 (stated without proof in [17]); only the insertion direction is used by [8]
bad = 0
for Y in (Fr(2), Fr(3)):
    D = DDY(Y)

    def th(n, D=D, Y=Y):
        return Y * max(min(n // d, d) for d in divisors(n) if D(d, 1))
    for m in range(1, 2501):
        bad += D(m, 2) != in_B(m, th)
check("D S-W Prop 1: D_{2,y} = B_theta, theta(n) = y max_{d | n, d in D_1} min(n/d, d)  (m <= 2500, y = 2, 3)",
      bad == 0)
ce = None
for N in range(2, 2001):
    D = DDY(2)
    if not D(N, 2):
        continue
    sing = [d for d in divisors(N) if D(d, 1)]
    for p in PR:
        if p > Pplus(N) and any(p <= 2 * max(d, N // d) for d in sing) and not D(N * p, 2):
            ce = (N, p)
            break
    if ce:
        break
neg("D insertion with Y max(d, N/d) in place of Y min(d, N/d)", ce is None, f"counterexample N, p = {ce}")

# ----------------------------------------------------------------------------------------------------------
print("=== [E] Prop 2.3 ===")
rng = random.Random(20261130)
FAM = {
    "f=t,g=t^2": (lambda t: Fr(t), lambda t: Fr(t) ** 2),
    "f=t^2,g=t": (lambda t: Fr(t) ** 2, lambda t: Fr(t)),
    "f=min(t^2,200)": (lambda t: min(Fr(t) ** 2, Fr(200)), lambda t: Fr(t) ** 3 / min(Fr(t) ** 2, Fr(200))),
    "f=max(t,t^2/13)": (lambda t: max(Fr(t), Fr(t) ** 2 / 13), lambda t: Fr(t) ** 3 / max(Fr(t), Fr(t) ** 2 / 13)),
}
# sanity of the families: nondecreasing, fg = t^3, values >= 1
okfam = all(f(t) * g(t) == Fr(t) ** 3 and f(t) >= 1 and g(t) >= 1 and f(t + 1) >= f(t) and g(t + 1) >= g(t)
            for f, g in FAM.values() for t in range(1, 500))
check("E (f, g) families: nondecreasing, values >= 1, f g = t^3 on 1..500", okfam)


def rand_sqfree(pool, kmax):
    return prod(rng.sample(pool, rng.randint(0, kmax)))


def caps23(D, E, Y, f, g, cross=True):
    A = [f(p) * ge_part(D, p) for p in pfs(D) if p > Y] + ([f(p) for p in pfs(E) if p > Y] if cross else [])
    B = [g(p) * ge_part(E, p) for p in pfs(E) if p > Y] + ([g(p) for p in pfs(D) if p > Y] if cross else [])
    return max(A, default=Fr(1)), max(B, default=Fr(1))


nonvac = bad = badp = badd = 0
ce_nocross = None
pool = PR[:12]
for it in range(9000):
    Y = rng.choice([Fr(2), Fr(3), Fr(5)])
    name, (f, g) = rng.choice(list(FAM.items()))
    D, E = rand_sqfree(pool, 4), rand_sqfree(pool, 4)
    Q = D * E // gcd(D, E)
    A, B = caps23(D, E, Y, f, g)
    X = A * B / Y                                   # smallest X with AB <= XY
    if Q > X:
        nonvac += 1
        if not DDY(Y)(Q, 3):
            bad += 1
        Qp = 1
        for p in pfs(Q):
            if p > Y and not p ** 3 < Y * Qp:
                badp += 1
            Qp *= p
        d = rng.choice(divisors(D))
        e = rng.choice(divisors(E))
        A2, B2 = caps23(d, e, Y, f, g)
        badd += not (A2 <= A and B2 <= B)
    if ce_nocross is None:
        A0, B0 = caps23(D, E, Y, f, g, cross=False)
        if Q > A0 * B0 / Y and not DDY(Y)(Q, 3):
            ce_nocross = (D, E, Y, name)
check("E (2.1), AB <= XY, Q > X => [D,E] in D^(3)(Y)", bad == 0, f"{nonvac} non-vacuous of 9000")
check("E per-prime inequality p^3 < Y Q_{<p} for p | Q, p > Y (the proof's display)", badp == 0)
check("E divisor claim: (2.1) holds for d | D, e | E with the same A, B", badd == 0)
neg("E (2.1) without the cross caps g(p) <= B (p | D), f(p) <= A (p | E) still gives D^(3)", ce_nocross is None,
    f"counterexample D, E, Y, family = {ce_nocross}")

# ----------------------------------------------------------------------------------------------------------
print("=== [F] Prop 2.4 ===")


def X24(D, E, D0, E0, Y, part, drop=None):
    """smallest X satisfying the hypotheses of Prop 2.4 (i) or (ii) (optionally dropping one)."""
    req = [p * ge_part(D, p) * E0 / Y for p in pfs(D) if p > Y]                      # (2.2)
    if part == 1:
        if drop != "E0^2<=XY":
            req.append(E0 * E0 / Y)
    else:
        req += [p * ge_part(E, p) * D0 / Y for p in pfs(E) if p > Y]
        if drop != "D0^2<=XYE0":
            req.append(D0 * D0 / (Y * E0))
        if drop != "E0^2<=XYD0":
            req.append(E0 * E0 / (Y * D0))
    return max(req, default=Fr(0))


def trace_ii(D, E, D0, E0, X, Y):
    """the insertion inequalities of the proof of (ii): p < Y d and p <= Y N/d at each p > Y."""
    Q = D * E // gcd(D, E)
    for p in pfs(Q):
        if p <= Y:
            continue
        own, other = (D, E) if D % p == 0 else (E, D)
        N, d = lt_part(Q, p), lt_part(own, p)
        if not (p < Y * d and p <= Y * Fr(N, d)):
            return False
    return True


res = {1: [0, 0], 2: [0, 0, 0]}
ce = {"E0^2<=XY": None, "D0^2<=XYE0": None}
for it in range(12000):
    Y = rng.choice([Fr(2), Fr(3), Fr(5)])
    D, E = rand_sqfree(pool, 4), rand_sqfree(pool, 4)
    D0 = D * rng.choice([Fr(1), Fr(1), Fr(3, 2), Fr(5)])
    E0 = E * rng.choice([Fr(1), Fr(1), Fr(3, 2), Fr(5)])
    Q = D * E // gcd(D, E)
    for part, r in ((1, 1), (2, 2)):
        X = X24(D, E, D0, E0, Y, part)
        if X > 0 and Q > X:
            res[part][0] += 1
            res[part][1] += not DDY(Y)(Q, r)
            if part == 2:
                res[2][2] += not trace_ii(D, E, D0, E0, X, Y)
    for drop, part, r in (("E0^2<=XY", 1, 1), ("D0^2<=XYE0", 2, 2)):
        if ce[drop] is None:
            X = X24(D, E, D0, E0, Y, part, drop)
            if X > 0 and Q > X and not DDY(Y)(Q, r):
                ce[drop] = (D, E, D0, E0, Y)
check("F Prop 2.4(i): (2.2), E0^2 <= XY, Q > X => Q in D^(1)(Y)", res[1][1] == 0, f"{res[1][0]} non-vacuous")
check("F Prop 2.4(ii): hypotheses, Q > X => Q in D^(2)(Y)", res[2][1] == 0, f"{res[2][0]} non-vacuous")
check("F Prop 2.4(ii) proof: p < Y d and p <= Y N/d at every inserted p > Y", res[2][2] == 0)
neg("F (i) without E0^2 <= XY", ce["E0^2<=XY"] is None, f"counterexample D,E,D0,E0,Y = {ce['E0^2<=XY']}")
neg("F (ii) without D0^2 <= XY E0", ce["D0^2<=XYE0"] is None, f"counterexample D,E,D0,E0,Y = {ce['D0^2<=XYE0']}")

# ----------------------------------------------------------------------------------------------------------
print("=== [G] Lemma 4.1, Prop 4.2 with (4.10), Lemma 4.3 (R = 2) ===")
R = 2


def le_pow(M, x):
    """M <= R^x exactly (M > 0 rational, x rational)."""
    M, x = Fr(M), Fr(x)
    n, d = x.numerator, x.denominator
    lhs = M ** d
    return lhs <= Fr(R) ** n


def s_le(D, x):
    return le_pow(D, x)


def H2_le(D, xi, c):
    """H_{2,xi}(D) <= c  <=>  p D_{>=p} <= R^c for every p | D with p > R^xi  (empty max 0 <= c)."""
    W = [p for p in pfs(D) if not le_pow(p, xi)]
    if not W:
        return c >= 0
    return all(le_pow(p * ge_part(D, p), c) for p in W)


def wit(D, xi):
    return [p for p in pfs(D) if not le_pow(p, xi)]


def f_le(p, Dge, L, A):  # R^{phi_D(u_p)} * Dge <= R^A, phi_D = min(3u/2, L)
    return le_pow(Fr(p) ** 3 * Dge * Dge, 2 * A) or le_pow(Dge, A - L)


def g_le(p, Ege, L, C):  # R^{phi_E(u_p)} * Ege <= R^C, phi_E = 3u - phi_D = max(3u/2, 3u - L)
    return le_pow(Fr(p) ** 3 * Ege * Ege, 2 * C) and le_pow(Fr(p) ** 3 * Ege, C + L)


def O_phi(D, a, A, C, L, xi, opp=True):
    if s_le(D, a):
        return True
    W = wit(D, xi)
    if not W:
        return A >= 0 and C >= 0
    H = all(f_le(p, ge_part(D, p), L, A) for p in W)
    return H and (not opp or g_le(max(W), 1, L, C))


def I_phi(E, b, A, C, L, xi, opp=True):
    if s_le(E, b):
        return True
    W = wit(E, xi)
    if not W:
        return A >= 0 and C >= 0
    H = all(g_le(p, ge_part(E, p), L, C) for p in W)
    return H and (not opp or f_le(max(W), 1, L, A))


def up_q(M):
    """least k/4 with M <= R^(k/4)."""
    k = 0
    while not le_pow(M, Fr(k, 4)):
        k += 1
    return Fr(k, 4)


def down_q(M):
    """largest k/4 with R^(k/4) < M  (M >= 2)."""
    return up_q(M) - Fr(1, 4)


def rq(lo, hi, den=4):
    return Fr(rng.randint(int(lo * den), int(hi * den)), den)


def gen_pair(kmax=6):
    D = rand_sqfree(PR[:15], kmax)
    E = rand_sqfree(PR[:15], kmax)
    if rng.random() < 0.3:
        ps = pfs(D)
        sh = prod(rng.sample(ps, rng.randint(0, len(ps))))
        E = E * sh // gcd(E, sh)
    return D, E


st = {"41i": [0, 0], "41ii": [0, 0], "42": [0, 0], "43": [0, 0]}
ce_g = {"guard": None, "budget": None, "opp": None}
for it in range(16000):
    xi = rng.choice([Fr(1), Fr(2), Fr(3)])
    Y = Fr(R) ** int(xi)
    D, E = gen_pair()
    Q = D * E // gcd(D, E)
    if Q < 2:
        continue
    S, T = up_q(D) + rq(0, 3), up_q(E) + rq(0, 3)
    B = down_q(Q) - rq(0, 2)                      # so that Q > R^B
    a, b = B - T, B - S
    predD = s_le(D, a) or H2_le(D, xi, a + xi)
    predE = s_le(E, b) or H2_le(E, xi, b + xi)
    if B + xi >= 2 * T and predD:
        st["41i"][0] += 1
        st["41i"][1] += not DDY(Y)(Q, 1)
    if B + xi >= max(2 * S - T, 2 * T - S) and predD and predE:
        st["41ii"][0] += 1
        st["41ii"][1] += not DDY(Y)(Q, 2)
    if B + xi < max(2 * S - T, 2 * T - S) and predD and predE and ce_g["guard"] is None and not DDY(Y)(Q, 2):
        ce_g["guard"] = (D, E, S, T, B, xi)
    # Lemma 4.3: both roots of radius <= T, c = B - T
    T3 = max(up_q(D), up_q(E)) + rq(0, 2)
    c = B - T3
    if c + xi >= 0 and (s_le(D, c) or H2_le(D, xi, c + xi)) and (s_le(E, c) or H2_le(E, xi, c + xi)):
        st["43"][0] += 1
        st["43"][1] += not DDY(Y)(Q, 2)
    # Prop 4.2 with (4.10): A + C <= B + xi, L = 23 C / 40
    tot = B + xi - rng.choice([0, 0, Fr(1, 4)])
    C = rq(0, max(tot, 0))
    A = tot - C
    L = Fr(23, 40) * C
    if O_phi(D, a, A, C, L, xi) and I_phi(E, b, A, C, L, xi):
        st["42"][0] += 1
        st["42"][1] += not DDY(Y)(Q, 3)
    if ce_g["budget"] is None:
        A3 = A + rq(1, 20)
        if O_phi(D, a, A3, C, L, xi) and I_phi(E, b, A3, C, L, xi) and not DDY(Y)(Q, 3):
            ce_g["budget"] = (D, E, B, xi, A3, C)
    if ce_g["opp"] is None:
        if O_phi(D, a, A, C, L, xi, opp=False) and I_phi(E, b, A, C, L, xi, opp=False) and not DDY(Y)(Q, 3):
            ce_g["opp"] = (D, E, B, xi, A, C)
check("G Lemma 4.1(i): B+xi >= 2T, D-predicate, Q > R^B => D^(1)(R^xi)", st["41i"][1] == 0,
      f"{st['41i'][0]} non-vacuous")
check("G Lemma 4.1(ii): guard, both predicates, Q > R^B => D^(2)(R^xi)", st["41ii"][1] == 0,
      f"{st['41ii'][0]} non-vacuous")
check("G Lemma 4.3: c + xi >= 0, D, E in S(B,T,xi), Q > R^B => D^(2)(R^xi)", st["43"][1] == 0,
      f"{st['43'][0]} non-vacuous")
check("G Prop 4.2 with (4.10): D in O_phi, E in I_phi, A + C <= B + xi, Q > R^B => D^(3)(R^xi)",
      st["42"][1] == 0, f"{st['42'][0]} non-vacuous")
neg("G Lemma 4.1(ii) without its guard B + xi >= max(2S-T, 2T-S)", ce_g["guard"] is None,
    f"D,E,S,T,B,xi = {ce_g['guard']}")
neg("G Prop 4.2 with A + C > B + xi", ce_g["budget"] is None, f"D,E,B,xi,A,C = {ce_g['budget']}")
neg("G Prop 4.2 without the opposite-root conditions phi_E(M(D)) <= C, phi_D(M(E)) <= A", ce_g["opp"] is None,
    f"D,E,B,xi,A,C = {ce_g['opp']}")

# degenerate Y = 1 (xi = 0): the hypotheses with Q > R^B force Q = 1 (Lemma 4.1 / Prop 4.2, last paragraphs)
deg = bad = tried = 0
for it in range(3000):
    xi = rng.choice([Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4)])     # 1 <= Y = 2^xi < 2
    D, E = gen_pair(4)
    if rng.random() < 0.15:
        D, E = 1, 1
    Q = D * E // gcd(D, E)
    S, T = up_q(D) + rq(0, 2), up_q(E) + rq(0, 2)
    B = (down_q(Q) if Q > 1 else Fr(-1, 4)) - rq(0, 2)
    a, b = B - T, B - S
    tried += Q > 1
    predD = s_le(D, a) or H2_le(D, xi, a + xi)
    predE = s_le(E, b) or H2_le(E, xi, b + xi)
    if B + xi >= 2 * T and predD:
        deg += 1
        bad += Q != 1
    if B + xi >= max(2 * S - T, 2 * T - S) and predD and predE:
        deg += 1
        bad += Q != 1
    C = rq(0, max(B, 0))
    A = B - C
    if O_phi(D, a, A, C, Fr(23, 40) * C, xi) and I_phi(E, b, A, C, Fr(23, 40) * C, xi):
        deg += 1
        bad += Q != 1
check("G 1 <= Y < 2 (xi in {0,1/4,1/2,3/4}): Lemma 4.1 / Prop 4.2 hypotheses with Q > R^B force Q = 1", bad == 0 and deg > 0,
      f"{deg} hypothesis-satisfying cases, all Q = 1; {tried} draws with Q > 1 all excluded")

# ----------------------------------------------------------------------------------------------------------
print("=== [H] exact constants ===")
ok = True
for Cc in (Fr(1, 10), Fr(1, 3), Fr(2)):
    L = Fr(23, 40) * Cc
    us = [Fr(i, 64) for i in range(0, 400)]
    phD = [min(Fr(3, 2) * u, L) for u in us]
    phE = [3 * u - v for u, v in zip(us, phD)]
    ok &= phD[0] == 0 and phE[0] == 0 and all(x >= 0 for x in phD + phE)
    ok &= all(phD[i + 1] >= phD[i] and phE[i + 1] >= phE[i] for i in range(len(us) - 1))
check("H (4.10): phi_D, phi_E >= 0, nondecreasing, phi(0) = 0, sum 3u (grid of 400 points, three C)", ok)
rho_s, rho = Fr(2624989, 10 ** 7), Fr(262499, 10 ** 6)
T1 = Fr(2510000, 2624989)
om_s, de_s = Fr(31, 10000), Fr(21319, 800000)
BBV = 1 / (2 * rho)
c_s, xi_s = BBV - T1, de_s / rho
check("H rho* T1 = 251/1000", rho_s * T1 == Fr(251, 1000))
check("H (4.16): 1/2 + 2 omega_s - 2 rho T1 = 55122259/13124945000 > 0",
      Fr(1, 2) + 2 * om_s - 2 * rho * T1 == Fr(55122259, 13124945000))
check("H (4.16): c_s + xi_s > 0 (Lemma 4.3 guard)", c_s + xi_s > 0, f"c_s + xi_s = {float(c_s + xi_s):.6f}")
check("H Lemma 4.3 = Lemma 4.1(ii) with S = T: max(2S-T, 2T-S) = T and a = b = c",
      all(max(2 * t - t, 2 * t - t) == t for t in (T1, Fr(1), Fr(7, 3))))
check("H R^{B_BV} = x^{rho*/(2 rho)} < x^{1/2}", rho_s / (2 * rho) < Fr(1, 2))
neg("H (4.16) value with T1 replaced by T0 = 2499106033/2624989000",
    Fr(1, 2) + 2 * om_s - 2 * rho * Fr(2499106033, 2624989000) == Fr(55122259, 13124945000))

npos = sum(1 for n, _ in CHECKS if not n.startswith("NEG"))
nneg = sum(1 for n, _ in CHECKS if n.startswith("NEG"))
nfail = sum(1 for _, o in CHECKS if not o)
print(f"\n{len(CHECKS)} checks, {nfail} failures, of which {nneg} negative controls (failing as required); "
      f"runtime {time.time() - T0:.1f} s")
