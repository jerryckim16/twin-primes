#!/usr/bin/env python3
"""Exact checks for notes/parity-attempts/2026-12-01-function-field-model.md (route card D).

Run: /usr/bin/python3 -I code/parity/function_field_check.py > code/parity/function_field_check.out
Standard library only.  Prime fields F_p only (q = p).  Polynomials are lists of
coefficients, lowest degree first.

mu is computed WITHOUT discriminants: squarefree test gcd(f, f') = 1, then the
number of irreducible factors by distinct-degree factorisation (gcd with
x^{p^i} - x).  Discriminants are computed separately from the Sylvester matrix.
So check 1 compares two independent computations.

Checks
 1. Pellet: mu(f) = (-1)^n chi(disc f) for EVERY monic f of degree 1..6 over F_3, F_5
    (and degree 1..4 over F_7).  Negative controls: drop (-1)^n; replace disc by
    Res(f, f') (drop the sign (-1)^{n(n-1)/2}); char 2 (chi trivial).
 2. Twin-type sums C(q,n) = sum_{f in M_n} mu(f) mu(f+1) and the twin-irreducible
    count, against Carmon-Rudnick's bound (1.3) and the conjectural main term
    S_q(1) q^n / n^2 (Sawin-Shusterman (1.5)/(6.10); a theorem only for
    q > 685090 p^2, or q > 10^200 per Gou-Wang-Xu Thm 1.6 [claimed]).
 3. Char-p line structure (SS Lemma 3.2 / CCG Thm 4.8 mechanism): for f = r + s^p,
    f' = r', so mu(r + s^p) depends only on s mod r' (s monic of fixed degree).
    Negative control: r + s^2 over F_3 and F_5, and r + s over F_3 (no Frobenius additivity).
 4. CCG Example 3.2: f(T) = T^12 + (u+1) T^6 + u^4 over F_3; check (3.6)
    mu(f(g)) = chi(g(0))^2 chi(g(1)^2 + 1) for all g of degree 1..3, and the
    Moebius average -1/3 (a parity BIAS, not cancellation).
 5. Integer control: max agreement of lambda(a + s m), s = 1..S, with
    eps * Jacobi(s + c, E) over odd E <= EMAX and all c; same for seeded random
    +-1 sequences.  Illustrative only (no Z-analogue of check 3 is expected).
"""
import random, sys, time

T0 = time.time()
PASS = 0
FAIL = 0


def report(name, ok, detail=""):
    global PASS, FAIL
    if ok:
        PASS += 1
    else:
        FAIL += 1
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))


# ---------------------------------------------------------------- F_p[x]
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def padd(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])


def psub(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])


def pmul(a, b, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return trim([c % p for c in r])


def pdivmod(a, b, p):
    a = a[:]
    inv = pow(b[-1], p - 2, p)
    db = len(b) - 1
    q = [0] * max(0, len(a) - db)
    while len(a) - 1 >= db and a:
        c = a[-1] * inv % p
        k = len(a) - 1 - db
        q[k] = c
        for j in range(len(b)):
            a[k + j] = (a[k + j] - c * b[j]) % p
        trim(a)
    return trim(q), a


def pmod(a, b, p):
    return pdivmod(a, b, p)[1]


def pmonic(a, p):
    inv = pow(a[-1], p - 2, p)
    return [c * inv % p for c in a]


def pgcd(a, b, p):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, pmod(a, b, p)
    return pmonic(a, p) if a else a


def pderiv(a, p):
    return trim([(i * a[i]) % p for i in range(1, len(a))])


def ppowmod(a, e, m, p):
    r, a = [1], pmod(a, m, p)
    while e:
        if e & 1:
            r = pmod(pmul(r, a, p), m, p)
        a = pmod(pmul(a, a, p), m, p)
        e >>= 1
    return r


def mu_ddf(f, p):
    """(mu(f), number of irreducible factors or None); f nonzero, deg >= 1; independent of discriminants."""
    f = pmonic(trim(f[:]), p)
    df = pderiv(f, p)
    if not df:
        return 0, None           # f = g^p (deg >= 1): not squarefree
    if len(pgcd(f, df, p)) > 1:
        return 0, None
    g, h, i, cnt = f, [0, 1], 0, 0
    while len(g) - 1 >= 2 * (i + 1):
        i += 1
        h = ppowmod(h, p, g, p)
        d = pgcd(g, psub(h, [0, 1], p), p)
        if len(d) > 1:
            cnt += (len(d) - 1) // i
            g = pdivmod(g, d, p)[0]
            h = pmod(h, g, p)
    if len(g) > 1:
        cnt += 1
    return (-1) ** cnt, cnt


def det_mod(M, p):
    M = [row[:] for row in M]
    n, d = len(M), 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d = d * M[c][c] % p
        inv = pow(M[c][c], p - 2, p)
        for r in range(c + 1, n):
            if M[r][c] % p:
                t = M[r][c] * inv % p
                for k in range(c, n):
                    M[r][k] = (M[r][k] - t * M[c][k]) % p
    return d % p


def res_formal(f, g, m, p):
    """Res_{deg f, m}(f, g) by the Sylvester matrix, g of formal degree m (leading zeros allowed)."""
    n = len(f) - 1
    if n + m == 0:
        return 1
    gg = g + [0] * (m + 1 - len(g))
    N = n + m
    rows = []
    for i in range(m):
        row = [0] * N
        for j, c in enumerate(reversed(f)):
            row[i + j] = c
        rows.append(row)
    for i in range(n):
        row = [0] * N
        for j, c in enumerate(reversed(gg)):
            row[i + j] = c
        rows.append(row)
    return det_mod(rows, p)


def disc_monic(f, p):
    n = len(f) - 1
    if n <= 1:
        return 1
    return ((-1) ** (n * (n - 1) // 2)) * res_formal(f, pderiv(f, p), n - 1, p) % p


def chi(a, p):
    a %= p
    if a == 0:
        return 0
    if p == 2:
        return 1
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def monics(n, p):
    """All monic polynomials of degree n, as lists (constant term varies fastest)."""
    for idx in range(p ** n):
        c, x = [], idx
        for _ in range(n):
            c.append(x % p)
            x //= p
        yield c + [1]


# ---------------------------------------------------------------- check 1: Pellet
print("== Check 1: Pellet's formula mu(f) = (-1)^n chi(disc f), all monic f (mu by DDF, disc by Sylvester)")
for p, nmax in ((3, 6), (5, 6), (7, 4)):
    tot = sqf = bad = bad_nosign = bad_res = 0
    for n in range(1, nmax + 1):
        for f in monics(n, p):
            m, _ = mu_ddf(f, p)
            D = disc_monic(f, p)
            R = res_formal(f, pderiv(f, p), n - 1, p) if n > 1 else 1
            tot += 1
            sqf += (m != 0)
            bad += (m != (-1) ** n * chi(D, p))
            bad_nosign += (m != chi(D, p))
            bad_res += (m != (-1) ** n * chi(R, p))
    report(f"Pellet over F_{p}, deg 1..{nmax}", bad == 0, f"{tot} monic f ({sqf} squarefree), {bad} failures")
    report(f"  negative control (drop (-1)^n) detected over F_{p}", bad_nosign > 0, f"{bad_nosign} failures")
    if chi(p - 1, p) == -1:
        report(f"  negative control (Res(f,f') in place of disc) detected over F_{p} (chi(-1) = -1)", bad_res > 0,
               f"{bad_res} failures")
    else:
        report(f"  control Res(f,f') in place of disc is harmless over F_{p} (chi(-1) = +1)", bad_res == 0,
               f"{bad_res} failures")
# char 2: chi trivial on F_2^*, so the 'formula' would force mu = (-1)^n on squarefree f
p, bad, sq = 2, 0, 0
for n in range(1, 9):
    for f in monics(n, p):
        m, _ = mu_ddf(f, p)
        if m != 0:
            sq += 1
            bad += (m != (-1) ** n)
report("  negative control: Pellet with the quadratic character of F_2 fails in char 2", bad > 0,
       f"{bad} of {sq} squarefree monic f of degree 1..8 violate it")

# ---------------------------------------------------------------- check 2: twin-type sums
print("\n== Check 2: C(q,n) = sum_{f in M_n} mu(f) mu(f+1), twin irreducibles, against CR (1.3) and S_q(1) q^n/n^2")


def n_irred(q, k):
    # number of monic irreducibles of degree k over F_q (Moebius inversion)
    def mob(d):
        r, x, i = 1, d, 2
        while i * i <= x:
            if x % i == 0:
                x //= i
                if x % i == 0:
                    return 0
                r = -r
            i += 1
        return -r if x > 1 else r
    return sum(mob(d) * q ** (k // d) for d in range(1, k + 1) if k % d == 0) // k


def S_q1(q, K=60):
    s = 1.0
    for k in range(1, K + 1):
        s *= (1.0 - 1.0 / (q ** k - 1) ** 2) ** n_irred(q, k)
    return s


for p, nmax in ((3, 9), (5, 6), (7, 5)):
    Sq = S_q1(p)
    print(f"  q = {p}: S_q(1) = {Sq:.6f}")
    for n in range(2, nmax + 1):
        mus, irr = [], []
        for f in monics(n, p):
            m, c = mu_ddf(f, p)
            mus.append(m)
            irr.append(c == 1)
        # f + 1 changes only the constant term: index idx -> idx - (idx % p) + ((idx % p) + 1) % p
        C = tw = 0
        for idx in range(p ** n):
            j = idx - (idx % p) + ((idx % p) + 1) % p
            C += mus[idx] * mus[j]
            tw += irr[idx] and irr[j]
        crb = 4 * n * p ** (n - 0.5) + 6 * n * n * p ** (n - 1)   # CR (1.3), r = 2: 2rn q^{n-1/2} + 3rn^2 q^{n-1}
        pred = Sq * p ** n / n ** 2
        print(f"    n={n}: q^n={p**n:6d}  C={C:6d}  C/q^n={C / p**n:+.4f}  CR-bound/q^n={crb / p**n:8.1f}"
              f"  twins={tw:5d}  twins/(S_q(1)q^n/n^2)={tw / pred:.3f}")
print("  (CR's bound exceeds q^n at every listed (q,n): it says nothing here; no read theorem covers q <= 7.)")

# ---------------------------------------------------------------- check 3: char-p lines
print("\n== Check 3: mu(r + s^p) depends only on s mod r' (s monic of fixed degree m); controls r + s^2, r + s")


def frob_line_test(p, r, m, power):
    """Group s monic of degree m by s mod r'; count classes where mu(r + s^power) is non-constant."""
    rp = pmonic(pderiv(r, p), p)
    classes = {}
    for s in monics(m, p):
        f = padd(r, spow(s, power, p), p)
        if not f:
            continue
        key = tuple(pmod(s, rp, p)) if len(rp) > 1 else ()
        classes.setdefault(key, set()).add(mu_ddf(f, p)[0])
    noncon = sum(1 for v in classes.values() if len(v) > 1)
    vals = [next(iter(v)) for v in classes.values() if len(v) == 1]
    return len(classes), noncon, vals


def spow(s, e, p):
    r = [1]
    for _ in range(e):
        r = pmul(r, s, p)
    return r


rng = random.Random(20261201)
cases = []
for p, specs in ((3, ((2, 3), (2, 5), (4, 4), (4, 5), (5, 5), (5, 6))), (5, ((2, 3), (3, 3), (4, 4)))):
    for (dr, m) in specs:
        seen = set()
        while len(seen) < 2:
            r = [rng.randrange(p) for _ in range(dr)] + [rng.randrange(1, p)]
            # need r' nonconstant with deg r' < m (so classes mod r' have several members) and deg r < p m
            if len(pderiv(r, p)) > 1 and len(pderiv(r, p)) - 1 < m and dr < p * m and tuple(r) not in seen:
                seen.add(tuple(r))
                cases.append((p, r, m))
tot_cls = tot_bad = 0
for (p, r, m) in cases:
    ncls, noncon, vals = frob_line_test(p, r, m, p)
    tot_cls += ncls
    tot_bad += noncon
    print(f"    p={p} r={r} (deg r'={len(pderiv(r, p)) - 1}) m={m}: {p**m} s, {ncls} classes mod r', "
          f"{noncon} non-constant; sum of class values over a full residue system = {sum(vals)}")
report("char-p line structure (all classes constant)", tot_bad == 0,
       f"{len(cases)} lines, {tot_cls} classes, {tot_bad} non-constant")
ctl_bad = ctl_cls = 0
for (p, r, m) in cases:
    if (p == 3 and m >= 4) or (p == 5 and m == 3):
        for power in (2, 1):
            if power == 1 and p == 5:
                continue
            ncls, noncon, _ = frob_line_test(p, r, m, power)
            ctl_bad += noncon
            ctl_cls += ncls
report("  negative control: r + s^2 (F_3, F_5) and r + s (F_3) are NOT functions of s mod r'", ctl_bad > 0,
       f"{ctl_bad} of {ctl_cls} classes non-constant")

# ---------------------------------------------------------------- check 4: CCG Example 3.2
print("\n== Check 4: CCG Example 3.2 over F_3: f(T) = T^12 + (u+1)T^6 + u^4, mu(f(g)) = chi(g(0))^2 chi(g(1)^2+1)")
p = 3
fcoef = {12: [1], 6: [1, 1], 0: [0, 0, 0, 0, 1]}   # coefficient polynomials in u
for n in (1, 2, 3):
    bad = 0
    tally = {1: 0, -1: 0, 0: 0}
    for lead in (1, 2):
        for g in monics(n, p):
            g = [c * lead % p for c in g]
            val = []
            for k, a in fcoef.items():
                val = padd(val, pmul(a, spow(g, k, p), p), p)
            m, _ = mu_ddf(val, p)
            g0, g1 = g[0], sum(g) % p
            pred = chi(g0, p) ** 2 * chi(g1 * g1 + 1, p)
            bad += (m != pred)
            tally[m] += 1
    nz = tally[1] + tally[-1]
    report(f"CCG (3.6) for all deg g = {n} (deg f(g) = {12 * n})", bad == 0,
           f"{2 * p**n} g, {bad} failures; mu=+1: {tally[1]}, -1: {tally[-1]}, 0: {tally[0]};"
           f" mean nonzero mu = {(tally[1] - tally[-1]) / nz:+.4f}")
print("  (for n >= 2 the mean nonzero value is exactly -1/3 = -0.3333, as CCG state; the separable control below)")
# control: separable f0(T) = T^2 + u (not in F_3[u][T^3]); mu(g^2 + u) should have no fixed bias pattern
for n in (3, 4, 5):
    s = z = 0
    for lead in (1, 2):
        for g in monics(n, p):
            g = [c * lead % p for c in g]
            m, _ = mu_ddf(padd(spow(g, 2, p), [0, 1], p), p)
            s += m
            z += (m != 0)
    print(f"    control T^2 + u, deg g = {n}: mean nonzero mu = {s / z:+.4f} over {z} squarefree values")

# ---------------------------------------------------------------- check 5: integer control
print("\n== Check 5 (illustrative): lambda on integer lines vs quadratic characters of small conductor")
S, EMAX = 32, 1499


def lam(n):
    c, x, d = 0, n, 2
    while d * d <= x:
        while x % d == 0:
            x //= d
            c += 1
        d += 1
    if x > 1:
        c += 1
    return -1 if c % 2 else 1


def jacobi(a, n):
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def to_masks(seq):
    P = M = 0
    for i, v in enumerate(seq):
        if v == 1:
            P |= 1 << i
        elif v == -1:
            M |= 1 << i
    return P, M


seqs = []
for (a, mm) in ((1, 1), (2, 3), (1_000_003, 7), (999_999, 2)):
    seqs.append((f"lambda({a} + {mm}s)", [lam(a + mm * s) for s in range(1, S + 1)]))
r2 = random.Random(7)
for k in range(3):
    seqs.append((f"random signs #{k}", [r2.choice((-1, 1)) for _ in range(S)]))
masks = [(name, to_masks(sq)) for name, sq in seqs]
best = {name: 0 for name, _ in seqs}
full = (1 << S) - 1
for E in range(3, EMAX + 1, 2):
    J = [jacobi(x, E) for x in range(E)]
    ext = [J[(x) % E] for x in range(E + S + 1)]
    JP, JM = to_masks(ext)
    for c in range(1, E + 1):           # window s + c for s = 1..S  ->  positions c+1..c+S
        wp = (JP >> (c + 1)) & full
        wm = (JM >> (c + 1)) & full
        for name, (P, M) in masks:
            agree_pos = (P & wp).bit_count() + (M & wm).bit_count()
            agree_neg = (P & wm).bit_count() + (M & wp).bit_count()
            v = max(agree_pos, agree_neg)
            if v > best[name]:
                best[name] = v
for name, _ in seqs:
    print(f"    {name:28s}: best agreement {best[name]}/{S} with eps*Jacobi((s+c)/E), odd E <= {EMAX}, all c")
rnd_best = max(best[n] for n, _ in seqs if n.startswith("random"))
print(f"  (shifted lines lambda(a+ms), a > 1: max {max(best[n] for n, _ in seqs[1:4])}/{S}; random-sign controls max"
      f" {rnd_best}/{S}: same range, no character structure visible.)")
# the initial segment lambda(1+s) = lambda(n), n = 2..33, is matched exactly: find all witnesses
wit = []
sq0 = seqs[0][1]
for E in range(3, EMAX + 1, 2):
    for c in range(1, E + 1):
        for eps in (1, -1):
            if all(eps * jacobi(s + c, E) == sq0[s - 1] for s in range(1, S + 1)):
                wit.append((E, c, eps))
print(f"    exact witnesses (E, c, eps) for lambda(1+s), s=1..{S}: {wit}")
L163 = [n for n in range(1, 200) if lam(n) != jacobi(n, 163)]
report("lambda(n) = (n/163) for all 1 <= n <= 40 (all primes <= 37 are non-residues mod 163), first failure n = 41",
       L163[0] == 41, f"first n with lambda(n) != (n/163): {L163[0]}; (41/163) = {jacobi(41, 163)}, lambda(41) = -1")
print("  (Exact match on an initial segment comes from complete multiplicativity of the Jacobi symbol plus"
      " chi_{-163}(p) = -1 for p <= 37: the 'pretentious / Siegel-zero' picture, not a line structure.)")

print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL; {time.time() - T0:.1f} s")
