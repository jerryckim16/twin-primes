#!/usr/bin/env python3
"""Route card O (2026-12-05): class groups of the Richaud-Degert fields K_n = Q(sqrt(n^2-1)) and twin primes.

Run:  /usr/bin/python3 -I code/parity/class_group_twins_check.py > code/parity/class_group_twins_check.out
Deterministic (no randomness). Standard library + numpy only. Runtime: see SUMMARY line.
[audit 2026-12-05] (G4) the tautological control "narrow rank = omega(d0) - 1" is demoted to an [Info] line and replaced
by an independent control (narrow rank = omega(n^2-1)); B2 now tests the 2-ranks of twin fields directly; new check A7:
(-1)^omega(d0) = lambda(n-1) lambda(n+1) for even n (card, G1). A5 now starts at n = 2 (S4).

Labels used in the output:
  [Computed]   exact integer computation (class groups) or floating-point computation stated as such
  [Heuristic]  numerical illustration of a heuristic statement (Part C); never evidence for a theorem
  [Control]    negative control: the asserted condition is EXPECTED to fail; PASS means it failed as expected
  [Info]       printed for the record, not counted

Parts
  A  Narrow class groups Cl+ of discriminant Delta = disc Q(sqrt d0), d0 = squarefree part of n^2-1, 3 <= n <= NMAX,
     computed independently of genus theory: reduced indefinite forms, rho-cycles (one cycle = one narrow class),
     Dirichlet duplication + reduction for the squaring map. Checks:
       A1 number of cycles h+ against the analytic class number formula h*log(eps) = -(1/2) sum chi(a) log sin(pi a/Delta)
          (h wide; h+ = 2h iff N(eps) = +1; eps and N(eps) from the continued fraction of sqrt(d0) or (1+sqrt(d0))/2)
       A2 N(eps) = -1  iff  the form (-1, b0, .) is narrowly equivalent to the principal form (two independent routes)
       A3 #Cl+[2] (from the squaring map) = 2^(omega(Delta)-1) (Gauss genus theory) and = number of self-inverse
          cycles (cycle of (a,b,c) equal to cycle of (c,b,a))
       A4 wide 2-rank: rank_2 Cl = omega(Delta)-2 if d0 has a prime factor = 3 mod 4, else omega(Delta)-1
       A5 the card's identity for n even: rank_2 Cl+(K_n) = omega(d0), rank_2 Cl(K_n) = omega(d0) - 1;
          controls: omega(n^2-1) in place of omega(d0) (wide and narrow); [audit] narrow = omega(d0) - 1 is now [Info]
       A7 [audit] (-1)^omega(d0) = lambda(n^2-1) = lambda(n-1) lambda(n+1) for even n
       A6 narrow 4-rank from the squaring map against a Redei-matrix formula (formula used from memory, validated here)
  B  Twins p, p+2 (n = p+1): d0 = p(p+2), Cl = Z/2 exactly when h = 2; list of such p <= NMAX-1 compared with
     Kopp-Lagarias arXiv:2512.11311v3 Table 3 p. 22 (Delta = 60, 140, 572 are the twin entries there).
     Narrow 4-rank of twin fields (Redei) as a function of p mod 8, for p < 10^6.
  C  [Heuristic] parity-blindness of L(1, chi): truncated Euler products log L_P(1, chi_{4(n^2-1)}) for
     n even with n^2-1 squarefree, both n +- 1 free of primes <= Z: omega(n^2-1) = 2 (twins) vs omega = 3 (lambda = -1)
     vs omega = 4. Two-sample KS distances vs the same statistic for an unsieved control family.
"""
import math
import sys
import time

import numpy as np

T0 = time.time()
NPASS = 0
NFAIL = 0


def check(name, cond, info=""):
    global NPASS, NFAIL
    if cond:
        NPASS += 1
        print(f"PASS  {name}  {info}")
    else:
        NFAIL += 1
        print(f"FAIL  {name}  {info}")
    sys.stdout.flush()


def control(name, cond_expected_false, info=""):
    check("[Control] " + name + " (must fail)", not cond_expected_false, info)


# ---------------------------------------------------------------- arithmetic helpers
def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def sqfree_part(m):
    r = 1
    for p, e in factor(m).items():
        if e % 2:
            r *= p
    return r


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def kron2(D):
    # Kronecker symbol (D/2) for odd D
    return 1 if D % 8 in (1, 7) else -1


def kron(D, m):
    # Kronecker symbol (D/m), m > 0
    r = 1
    while m % 2 == 0:
        if D % 2 == 0:
            return 0
        r *= kron2(D)
        m //= 2
    for p, e in factor(m).items():
        r *= legendre(D, p) ** e
    return r


def prime_discriminants(Delta, primes=None):
    """Factor a fundamental discriminant into prime discriminants; returns list of (prime, D_i).
    primes: optional known set of prime divisors of Delta (avoids trial division)."""
    out = []
    rest = Delta
    for p in sorted(primes if primes is not None else factor(abs(Delta))):
        if p == 2:
            continue
        ps = p if p % 4 == 1 else -p
        out.append((p, ps))
        rest //= ps
    if rest != 1:
        assert rest in (-4, 8, -8), rest
        out.append((2, rest))
    return out


# ---------------------------------------------------------------- indefinite forms
class FormGroup:
    """Narrow class group of a positive non-square discriminant Delta via rho-cycles of reduced forms."""

    def __init__(self, Delta):
        self.D = Delta
        self.s = math.isqrt(Delta)
        assert self.s * self.s != Delta
        self.cyc = {}       # reduced form -> cycle id
        self.cycles = []
        for f in self._reduced_forms():
            if f in self.cyc:
                continue
            cid = len(self.cycles)
            cyc = []
            g = f
            while True:
                self.cyc[g] = cid
                cyc.append(g)
                g = self.rho(g)
                if g == f:
                    break
            self.cycles.append(cyc)
        self.h = len(self.cycles)
        b0 = Delta % 2
        self.one = self.cls((1, b0, (b0 * b0 - Delta) // 4))
        self.minus = self.cls((-1, b0, -(b0 * b0 - Delta) // 4))
        self.sq = [self.cls(self.duplicate(c[0])) for c in self.cycles]

    def _reduced_forms(self):
        D, s = self.D, self.s
        for b in range(1, s + 1):
            if (b - D) % 2:
                continue
            N = (D - b * b) // 4
            lo = s - b + 1   # 2|a| >= lo
            hi = s + b       # 2|a| <= hi
            for A in range(max(1, (lo + 1) // 2), hi // 2 + 1):
                if N % A == 0:
                    C = N // A
                    if math.gcd(math.gcd(A, b), C) == 1:
                        yield (A, b, -C)
                        yield (-A, b, C)

    def is_reduced(self, f):
        a, b, c = f
        return 0 < b <= self.s and self.s - b + 1 <= 2 * abs(a) <= self.s + b

    def rho(self, f):
        a, b, c = f
        D, s = self.D, self.s
        m = 2 * abs(c)
        if abs(c) <= s:
            lo = s - m + 1
        else:
            lo = -abs(c) + 1
        bp = lo + ((-b - lo) % m)
        cp = (bp * bp - D) // (4 * c)
        return (c, bp, cp)

    def cls(self, f):
        g = f
        for _ in range(10000):
            if self.is_reduced(g):
                return self.cyc[g]
            g = self.rho(g)
        raise RuntimeError("reduction did not terminate")

    def transform(self, f, x, y):
        """Properly equivalent form with first coefficient f(x, y), gcd(x, y) = 1."""
        a, b, c = f
        # find r, s with x*s - y*r = 1
        g, u, v = egcd(x, -y)   # u*x + v*(-y) = g = +-1
        assert abs(g) == 1
        s_, r_ = u * g, v * g
        assert x * s_ - y * r_ == 1
        A = a * x * x + b * x * y + c * y * y
        B = 2 * a * x * r_ + b * (x * s_ + y * r_) + 2 * c * y * s_
        C = a * r_ * r_ + b * r_ * s_ + c * s_ * s_
        assert B * B - 4 * A * C == self.D
        return (A, B, C)

    def duplicate(self, f):
        D = self.D
        for x in range(1, 60):
            for y in range(-60, 61):
                if math.gcd(x, y) != 1:
                    continue
                a, b, c = f
                v = a * x * x + b * x * y + c * y * y
                if v != 0 and math.gcd(v, D) == 1:
                    A, B, C = self.transform(f, x, y)
                    # (A,B,C)^2 = (A^2, B + 2Ak, .), k = -C * B^{-1} mod A  (gcd(A, B) = 1)
                    k = (-C * pow(B, -1, abs(A))) % abs(A)
                    B2 = B + 2 * A * k
                    A2 = A * A
                    assert (B2 * B2 - D) % (4 * A2) == 0
                    return (A2, B2, (B2 * B2 - D) // (4 * A2))
        raise RuntimeError("no coprime value found")


def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def pell_unit(d):
    """Fundamental unit A + B sqrt d of Z[sqrt d] (d > 1 non-square) and its norm, via the continued fraction of sqrt d."""
    a0 = math.isqrt(d)
    m, q, a = 0, 1, a0
    p_prev, p = 1, a0
    q_prev, qq = 0, 1
    k = 0
    while True:
        m = a * q - m
        q = (d - m * m) // q
        a = (a0 + m) // q
        k += 1
        if q == 1:
            break
        p_prev, p = p, a * p + p_prev
        q_prev, qq = qq, a * qq + q_prev
    nrm = p * p - d * qq * qq
    assert nrm in (1, -1), (d, nrm)
    return p, qq, nrm


def icbrt_root(A, N):
    """Integer t > 0 with t^3 - 3 N t = 2A, or None."""
    lo, hi = 1, 1
    while hi ** 3 - 3 * N * hi < 2 * A:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 - 3 * N * mid < 2 * A:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo ** 3 - 3 * N * lo == 2 * A else None


def logunit(A, B, d):
    if A < 10 ** 15:
        return math.log(A + B * math.sqrt(d))
    return math.log(2 * A)      # A + B sqrt d = 2A - (A - B sqrt d), |A - B sqrt d| = 1/(A + B sqrt d)


def fundamental_unit_log(d0):
    """log(eps) and N(eps) for the fundamental unit eps > 1 of the maximal order of Q(sqrt d0), d0 squarefree."""
    A, B, N = pell_unit(d0)
    le = logunit(A, B, d0)
    if d0 % 4 == 1:
        t = icbrt_root(A, N)           # is A + B sqrt d0 the cube of (t + y sqrt d0)/2 ?
        if t is not None and (t * t - 4 * N) % d0 == 0:
            y2 = (t * t - 4 * N) // d0
            y = math.isqrt(y2)
            if y * y == y2 and t % 2 == 1 and y % 2 == 1:
                return le / 3, N
    return le, N


def chi_vector(Delta):
    """chi_Delta(a) for a = 0..Delta-1, as numpy int array, via prime discriminants."""
    a = np.arange(Delta, dtype=np.int64)
    v = np.ones(Delta, dtype=np.int64)
    for p, Dp in prime_discriminants(Delta):
        if p == 2:
            odd = (a % 2 == 1)
            r8 = a % 8
            if Dp == -4:
                w = np.where(r8 % 4 == 1, 1, -1)
            elif Dp == 8:
                w = np.where((r8 == 1) | (r8 == 7), 1, -1)
            else:  # -8
                w = np.where((r8 == 1) | (r8 == 3), 1, -1)
            v *= np.where(odd, w, 0)
        else:
            tab = np.zeros(p, dtype=np.int64)
            for r in range(1, p):
                tab[(r * r) % p] = 1
            leg = np.where(tab == 1, 1, -1)
            leg[0] = 0
            v *= leg[a % p]
    return v


def class_number_formula(Delta, logeps):
    chi = chi_vector(Delta)
    a = np.arange(1, Delta, dtype=np.float64)
    S = -0.5 * float(np.sum(chi[1:] * np.log(np.sin(np.pi * a / Delta))))
    return S / logeps


def f2_rank(rows, ncols):
    rows = [r for r in rows]
    rank = 0
    for c in range(ncols):
        piv = None
        for i in range(rank, len(rows)):
            if (rows[i] >> c) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and (rows[i] >> c) & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def redei_narrow_4rank(Delta, primes=None):
    """Narrow 4-rank t - 1 - rank(R), R the Redei matrix: R_ij = [(D_j / p_i) = -1] for i != j,
    diagonal chosen so that every row sums to 0 mod 2. (Formula used from memory; validated against A6.)"""
    pd = prime_discriminants(Delta, primes)
    t = len(pd)
    rows = []
    for i, (pi, Di) in enumerate(pd):
        r = 0
        tot = 0
        for j, (pj, Dj) in enumerate(pd):
            if i == j:
                continue
            k = kron2(Dj) if pi == 2 else legendre(Dj, pi)
            if k == -1:
                r |= 1 << j
                tot ^= 1
        if tot:
            r |= 1 << i
        rows.append(r)
    return t - 1 - f2_rank(rows, t)


def log2int(m):
    k = m.bit_length() - 1
    assert 1 << k == m, m
    return k


# ================================================================ Part A
NMAX = 400
print("=" * 100)
print(f"Part A. Narrow class groups of Q(sqrt d0), d0 = squarefree part of n^2 - 1, 3 <= n <= {NMAX}")
print("=" * 100)
okA1 = okA2 = okA3 = okA3b = okA4 = okA5 = okA6 = True
badA5_omega_full = 0
badA5_narrow_naive = 0
nonsqfree_even = 0
cnt = 0
cnt_even = 0
maxh = 0
fields_seen = {}
twins_h2 = []
twin_rows = []
okA7 = True
badA5_narrow_full = 0
for n in range(2, NMAX + 1):
    m = n * n - 1
    d0 = sqfree_part(m)
    Delta = d0 if d0 % 4 == 1 else 4 * d0
    if d0 in fields_seen:
        fields_seen[d0].append(n)
    else:
        fields_seen[d0] = [n]
    G = FormGroup(Delta)
    hplus = G.h
    maxh = max(maxh, hplus)
    logeps, Neps = fundamental_unit_log(d0)
    hf = class_number_formula(Delta, logeps)
    hw = round(hf)
    exp_hplus = hw * (2 if Neps == 1 else 1)
    if abs(hf - hw) > 1e-6 or exp_hplus != hplus:
        okA1 = False
        print(f"  A1 mismatch n={n} d0={d0} h+={hplus} formula h={hf}")
    # A2
    if (Neps == -1) != (G.minus == G.one):
        okA2 = False
    # A3
    tD = len(factor(Delta))
    two_tors = sum(1 for c in range(hplus) if G.sq[c] == G.one)
    self_inv = 0
    for cid, cyc in enumerate(G.cycles):
        a, b, c = cyc[0]
        if G.cls((c, b, a)) == cid:
            self_inv += 1
    if two_tors != 2 ** (tD - 1):
        okA3 = False
        print(f"  A3 mismatch n={n} Delta={Delta} #Cl+[2]={two_tors} t={tD}")
    if self_inv != two_tors:
        okA3b = False
    # A4 wide 2-rank
    has3 = any(p % 4 == 3 for p in factor(d0))
    if G.minus == G.one:
        wide2 = log2int(two_tors)
    else:
        # Cl = Cl+/<c>; Cl[2] = {x : x^2 in {1, c}} / <c>
        cnt2 = sum(1 for c in range(hplus) if G.sq[c] in (G.one, G.minus))
        wide2 = log2int(cnt2 // 2)
    pred_wide2 = tD - 2 if has3 else tD - 1
    if wide2 != pred_wide2:
        okA4 = False
        print(f"  A4 mismatch n={n} d0={d0} wide2={wide2} pred={pred_wide2}")
    # A5 (n even)
    if n % 2 == 0:
        cnt_even += 1
        om_d0 = len(factor(d0))
        om_m = len(factor(m))
        if m != d0:
            nonsqfree_even += 1
        narrow2 = log2int(two_tors)
        if not (narrow2 == om_d0 and wide2 == om_d0 - 1 and Neps == 1 and Delta == 4 * d0):
            okA5 = False
            print(f"  A5 mismatch n={n} d0={d0} narrow2={narrow2} wide2={wide2} omega(d0)={om_d0} Neps={Neps}")
        if wide2 != om_m - 1:
            badA5_omega_full += 1
        if narrow2 != om_d0 - 1:
            badA5_narrow_naive += 1
        if narrow2 != om_m:
            badA5_narrow_full += 1
        lam = (-1) ** sum(factor(m).values())
        lam2 = (-1) ** (sum(factor(n - 1).values()) if n > 2 else 0) * (-1) ** sum(factor(n + 1).values())
        if not ((-1) ** om_d0 == lam == lam2):
            okA7 = False
        if m == d0 and om_m == 2:   # twins p = n-1, p+2 = n+1
            p = n - 1
            hwide = hplus // 2
            twin_rows.append((p, Delta, hplus, hwide, narrow2, wide2))
            if hwide == 2:
                twins_h2.append(p)
    # A6 narrow 4-rank
    sqset = set(G.sq)
    four = sum(1 for y in sqset if G.sq[y] == G.one)
    r4 = log2int(four)
    if r4 != redei_narrow_4rank(Delta):
        okA6 = False
        print(f"  A6 mismatch n={n} Delta={Delta} r4={r4} redei={redei_narrow_4rank(Delta)}")
    cnt += 1

print(f"  [Info] {cnt} values of n (2 <= n <= {NMAX}), {len(fields_seen)} distinct fields, max narrow class number {maxh}, "
      f"{cnt_even} even n of which {nonsqfree_even} have n^2-1 not squarefree")
check("[Computed] A1 h+ (rho-cycles) = class number formula (h wide, h+ = 2h iff N(eps)=+1), all n", okA1)
check("[Computed] A2 N(eps) = -1 iff (-1,b0,.) ~ principal form, all n", okA2)
check("[Computed] A3 #Cl+[2] from the squaring map = 2^(omega(Delta)-1) (Gauss genus theory), all n", okA3)
check("[Computed] A3b #Cl+[2] = number of self-inverse rho-cycles, all n", okA3b)
check("[Computed] A4 wide 2-rank = omega(Delta)-2 if a prime = 3 mod 4 divides d0 else omega(Delta)-1, all n", okA4)
check("[Computed] A5 n even: Delta = 4 d0, N(eps) = +1, rank_2 Cl+ = omega(d0), rank_2 Cl = omega(d0) - 1", okA5,
      f"({cnt_even} even n)")
control("A5 with omega(n^2-1) in place of omega(d0) holds for all even n", badA5_omega_full == 0,
        f"fails for {badA5_omega_full} even n (the non-squarefree ones matter)")
print(f"  [Info] [audit] narrow rank_2 Cl+ = omega(d0) - 1 fails for {badA5_narrow_naive} even n "
      "(implied by A5; no longer counted as a control)")
control("[audit] A5 narrow rank_2 Cl+ = omega(n^2-1) (full, not squarefree part) holds for all even n",
        badA5_narrow_full == 0, f"fails for {badA5_narrow_full} even n")
check("[Computed] A7 [audit] (-1)^omega(d0) = lambda(n^2-1) = lambda(n-1)lambda(n+1), all even n", okA7)
check("[Computed] A6 narrow 4-rank (squaring map) = Redei-matrix formula, all n", okA6)
# Richaud-Degert unit check: eps = n + sqrt(n^2-1) when n^2-1 squarefree, n even
okRD = True
for n in range(4, NMAX + 1, 2):
    m = n * n - 1
    if sqfree_part(m) == m:
        le, Ne = fundamental_unit_log(m)
        if abs(le - math.log(n + math.sqrt(m))) > 1e-9 or Ne != 1:
            okRD = False
check("[Computed] Richaud-Degert unit: n even, n^2-1 squarefree => eps = n + sqrt(n^2-1), N(eps) = +1", okRD)

print(f"  [Info] Part A time {time.time() - T0:.1f} s")
# ================================================================ Part B
print("=" * 100)
print("Part B. Twin fields d0 = p(p+2): class groups, the Kopp-Lagarias Table 3 cross-check, Redei 4-ranks")
print("=" * 100)
print("  [Info] twin p, Delta = 4p(p+2), h+, h:", " ".join(f"{p}:{D}:{hp}:{hw}" for p, D, hp, hw, _, _ in twin_rows[:14]), "...")
check("[Computed] B1 twins p <= %d with Cl(K) = Z/2 (h = 2): exactly p in {3, 5, 11} (KL Table 3: Delta = 60, 140, 572)"
      % (NMAX - 1), twins_h2 == [3, 5, 11], str(twins_h2))
check("[Computed] B2 [audit] every twin field has narrow 2-rank 2 and wide 2-rank 1 (ranks from the squaring map)",
      all(r2n == 2 and r2w == 1 for _, _, _, _, r2n, r2w in twin_rows), f"{len(twin_rows)} twin pairs")
# Redei 4-rank for twins up to 10^6 as function of p mod 8
LIM = 10 ** 6
sieve = bytearray([1]) * (LIM + 3)
sieve[0] = sieve[1] = 0
for i in range(2, int((LIM + 2) ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
twins = [p for p in range(5, LIM) if sieve[p] and sieve[p + 2]]
by8 = {}
for p in twins:
    r4 = redei_narrow_4rank(4 * p * (p + 2), {2, p, p + 2})
    by8.setdefault(p % 8, set()).add(r4)
print(f"  [Info] {len(twins)} twin pairs 5 <= p < 10^6; narrow 4-rank values by p mod 8: "
      + ", ".join(f"{k}: {sorted(v)}" for k, v in sorted(by8.items())))
check("[Computed] B3 narrow 4-rank of Q(sqrt(p(p+2))) is a function of p mod 8 (Redei, twins p < 10^6)",
      all(len(v) == 1 for v in by8.values()))
# control: for n even with omega(d0) = 3 and squarefree n^2-1 (lambda = -1), the 4-rank is NOT a function of n mod 8
by8c = {}
for n in range(4, 20000, 2):
    m = n * n - 1
    f1, f2 = factor(n - 1), factor(n + 1)
    if all(e == 1 for e in f1.values()) and all(e == 1 for e in f2.values()) and len(f1) + len(f2) == 3:
        by8c.setdefault(n % 8, set()).add(redei_narrow_4rank(4 * m, {2} | set(f1) | set(f2)))
control("B3 for omega(n^2-1) = 3 the narrow 4-rank is a function of n mod 8", all(len(v) == 1 for v in by8c.values()),
        ", ".join(f"{k}: {sorted(v)}" for k, v in sorted(by8c.items())))

print(f"  [Info] elapsed {time.time() - T0:.1f} s")
# ================================================================ Part C
print("=" * 100)
print("Part C. [Heuristic] L(1, chi) along d = n^2 - 1 does not see omega-parity (truncated Euler products)")
print("=" * 100)
X = 4 * 10 ** 6
Z = 30
PE = 3000
# smallest-prime-factor sieve (numpy)
spf = np.arange(X + 3, dtype=np.int32)
for i in range(2, int((X + 2) ** 0.5) + 1):
    if spf[i] == i:
        blk = spf[i * i::i]
        mask = blk == np.arange(i * i, X + 3, i, dtype=np.int32)
        blk[mask] = i
        spf[i * i::i] = blk
ns = np.arange(Z + 2, X + 1, 2, dtype=np.int64)
rough = (spf[ns - 1] > Z) & (spf[ns + 1] > Z)
cand = ns[rough]


def omega_sqfree(k):
    om = 0
    while k > 1:
        p = int(spf[k])
        k //= p
        if k % p == 0:
            return -1
        om += 1
    return om


fam = {2: [], 3: [], 4: []}
for n in cand.tolist():
    o1 = omega_sqfree(n - 1)
    o2 = omega_sqfree(n + 1)
    if o1 < 0 or o2 < 0:
        continue
    o = o1 + o2
    if o in fam:
        fam[o].append(n)
# unsieved control: even n, n^2-1 squarefree, no condition on small primes (take every 8th to keep sizes similar)
ctrl = []
for n in range(Z + 2, X + 1, 16):
    o1 = omega_sqfree(n - 1)
    o2 = omega_sqfree(n + 1)
    if o1 > 0 and o2 > 0:
        ctrl.append(n)
primes_odd = [p for p in range(3, PE) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def logL(nlist):
    narr = np.array(nlist, dtype=np.int64)
    tot = np.zeros(len(narr))
    for l in primes_odd:
        tab = np.full(l, -1, dtype=np.int64)
        for r in range(l):
            tab[(r * r) % l] = 1
        tab[0] = 0
        chi = tab[(narr * narr - 1) % l]     # (4(n^2-1)/l) = ((n^2-1)/l), chi(2) = 0
        tot -= np.log(1.0 - chi / l)
    return tot


def ks(a, b):
    a = np.sort(a)
    b = np.sort(b)
    grid = np.concatenate([a, b])
    Fa = np.searchsorted(a, grid, side="right") / len(a)
    Fb = np.searchsorted(b, grid, side="right") / len(b)
    return float(np.max(np.abs(Fa - Fb)))


L = {k: logL(v) for k, v in fam.items()}
Lc = logL(ctrl)
for k in (2, 3, 4):
    print(f"  [Heuristic] omega(n^2-1) = {k} (lambda = {(-1) ** k:+d}), n <= {X}, n +- 1 free of primes <= {Z}: "
          f"count {len(fam[k])}, mean log L_P {L[k].mean():.4f}, sd {L[k].std():.4f}")
print(f"  [Heuristic] unsieved control (even n, n^2-1 squarefree, every 8th): count {len(ctrl)}, "
      f"mean log L_P {Lc.mean():.4f}, sd {Lc.std():.4f}")
k23 = ks(L[2], L[3])
k24 = ks(L[2], L[4])
k2c = ks(L[2], Lc)
crit = 1.63 * math.sqrt((len(L[2]) + len(L[3])) / (len(L[2]) * len(L[3])))   # KS 1% level
crit4 = 1.63 * math.sqrt((len(L[2]) + len(L[4])) / (len(L[2]) * len(L[4])))
print(f"  [Heuristic] KS(omega=2, omega=3) = {k23:.4f}  KS(omega=2, omega=4) = {k24:.4f}  "
      f"(1% critical values {crit:.4f}, {crit4:.4f});  KS(omega=2, unsieved) = {k2c:.4f}")
check("[Heuristic] C1 log L_P(1,chi) for twins (omega=2) vs omega=3 (opposite lambda): KS below 1% critical value",
      k23 < crit, f"{k23:.4f} < {crit:.4f}")
check("[Heuristic] C2 twins vs omega=4 (same lambda, different omega): KS below 1% critical value",
      k24 < crit4, f"{k24:.4f} < {crit4:.4f}")
control("C3 twins vs unsieved family indistinguishable (KS below the twin/omega=3 critical value)",
        k2c < crit, f"KS = {k2c:.4f}: L(1,chi) sees the local (Type I) sieve condition")
# mean of log L_P: compare twins with omega=3 directly
print(f"  [Info] mean log L_P difference (omega=2) - (omega=3) = {L[2].mean() - L[3].mean():+.4f}; "
      f"(omega=2) - unsieved = {L[2].mean() - Lc.mean():+.4f}")

print()
print("=" * 100)
print(f"SUMMARY: {NPASS} PASS, {NFAIL} FAIL, runtime {time.time() - T0:.1f} s")
