#!/usr/bin/env python3
"""Route card Q (2026-12-05, Session 83): Hawkins' random sieve versus the sieve of Eratosthenes.

Run:  /usr/bin/python3 -I code/parity/hawkins_sieve_check.py > code/parity/hawkins_sieve_check.out
Seeded (numpy default_rng with fixed seeds), so the output is reproducible. Standard library + numpy only.
Runtime: see the TOTAL line.

Parts (tolerances fixed before the first run; see the card)
  H  Hawkins sieve (Wunderlich's sequential form: m enters with conditional probability y_m = prod_{a<m, a in alpha}(1-1/a)).
     H1 twin count Pi_2(N) versus the predictable compensator sum_m q_m, q_m = P(m, m+2 in alpha | F_{m-1})
        = (1-1/m) y^2 - (1-1/m)^2 y^3/(m+1)  (card Q1), |ratio - 1| <= 0.05, N = 10^6, three seeds.
     H2 a.s. asymptotic Pi_2(N) ~ N/log^2 N (Bui-Keating Thm 1): loose, |Pi_2 log^2 N / N - 1| <= 0.35.
     H3 consecutive pairs (m, m+1) versus their compensator (1-1/m) y^2, |ratio - 1| <= 0.05 (Wunderlich Thm 4 analogue).
     H4 the stage-by-stage Hawkins process and Wunderlich's sequential form give the same mean twin count
        at N = 2*10^4 (6 seeds each), |ratio - 1| <= 0.15.
     Control: "Hawkins twins carry the Hardy-Littlewood constant": |Pi_2 / (2 C_2 sum q) - 1| <= 0.05 must fail.
  E  Sieve of Eratosthenes, pairs (n, n+2), n <= x.
     E1 CRT: over a full period P(13) = 30030 the stage events {p does not divide n(n+2)}, p <= 13, are exactly
        independent with probabilities 1 - nu(p)/p (exact integer identity).
        Control: Hawkins-type stage law (1-1/p)^2 within 5% must fail.
     E2 fundamental-lemma range: |S(x,z)/(x V(z)) - 1| <= 0.02 for z in {5, 11, 31}, x = 10^7.
     E3 top stage z = sqrt(x+2): S(x,z)/(x V(z)) agrees within 3% with the Hardy-Littlewood value
        2 C_2 int_2^x dt/log^2 t / (x V(z)) (Heuristic target), for x = 10^5, 10^6, 10^7; it decreases in x and lies
        in (e^{2 gamma}/4, 1) = (0.7931, 1).  Control: 'stage independence up to sqrt x', |ratio - 1| <= 0.02 at
        x = 10^7, must fail.
     E4 stages p > sqrt(x+2) delete nothing in [2, x+2] (exact).
     E5 single primes: pi(x)/(x prod_{p<=sqrt x}(1-1/p)) agrees within 1% with li(x)/(x prod ...), x = 10^7;
        limit e^gamma/2 = 0.8905 (Mertens; info).
     E6 Hawkins compensator transplanted to the true primes, y^E_m = prod_{p<m}(1-1/p):
        pi_2(x)/sum_m (1-1/m)(y^E_m)^2 lies in [3, 6] (limit 2 C_2 e^{2 gamma} = 4.19).
        Control: within 10% of 1 must fail.
  P  Parity test, x = 10^6.  A+ = {n: lambda(n) = +1}, A- = {n: lambda(n) = -1}; sifted counts S_{A+-}(x, z).
     P0 Type I data agree: max_{d<=1000} |sum_{n<=x, d|n} lambda(n)|/(x/d) <= 0.05 (added after the first run).
     P1 small stages blind: |S_{A+}/S_{A-} - 1| <= 0.05 for z = x^{1/8}, x^{1/6}, x^{1/5}.
     P2 top stage z = sqrt x: S_{A+} <= 1 (only n = 1) while S_{A-} = pi(x) - pi(sqrt x).
        Control: |S_{A+}/S_{A-} - 1| <= 0.05 at z = sqrt x must fail.
     P3 twin version: the four sign classes (lambda(n), lambda(n+2)) of z-rough pairs each carry a share in
        [0.20, 0.30] at z = x^{1/8} (numerical test of the Moebius-randomness premise; Heuristic), while at
        z = sqrt(x+2) all mass is in (-,-) and the PM8b weight omega = 1 - lambda(n)lambda(n+2) has sifted sum 0.
Labels: [Control] = negative control, PASS means it failed as required; [Info] = printed, not counted.
"""
import math
import sys
import time

import numpy as np

T0 = time.time()
NP = NF = 0
C2 = 0.6601618158468696
GAMMA = 0.5772156649015329


def check(name, cond, info=""):
    global NP, NF
    if cond:
        NP += 1
        print(f"PASS  {name}  {info}")
    else:
        NF += 1
        print(f"FAIL  {name}  {info}")
    sys.stdout.flush()


def control(name, cond_expected_false, info=""):
    check("[Control] " + name + " (must fail)", not cond_expected_false, info)


# ---------------------------------------------------------------- H: Hawkins sieve
def hawkins_sequential(N, seed):
    """Wunderlich's single-space form. Returns membership array a[0..N+2], compensators (twin, consecutive)."""
    rng = np.random.default_rng(seed)
    u = rng.random(N + 3)
    a = np.zeros(N + 3, dtype=bool)
    y = 1.0
    qtw = 0.0
    qcons = 0.0
    sy2 = 0.0
    for m in range(2, N + 3):
        if m <= N:
            w = 1.0 - 1.0 / m
            qtw += w * y * y - w * w * y * y * y / (m + 1)
            qcons += w * y * y
            sy2 += y * y
        if u[m] < y:
            a[m] = True
            y *= 1.0 - 1.0 / m
    return a, qtw, qcons, sy2, y


def hawkins_stages(N, seed):
    """Hawkins' original stage process on {2..N+2}."""
    rng = np.random.default_rng(seed)
    alive = np.ones(N + 3, dtype=bool)
    alive[:2] = False
    P = 1
    while True:
        nxt = np.flatnonzero(alive[P + 1:])
        if nxt.size == 0:
            break
        P = P + 1 + int(nxt[0])
        rest = P + 1 + np.flatnonzero(alive[P + 1:])
        if rest.size == 0:
            break
        kill = rest[rng.random(rest.size) < 1.0 / P]
        alive[kill] = False
    return alive


print("== H: Hawkins random sieve")
N = 10 ** 6
for seed in (1, 2, 3):
    a, qtw, qcons, sy2, yN = hawkins_sequential(N, seed)
    m = np.arange(2, N + 1)
    pi2 = int(np.count_nonzero(a[m] & a[m + 2]))
    cons = int(np.count_nonzero(a[m] & a[m + 1]))
    npr = int(np.count_nonzero(a[2:N + 1]))
    L2 = N / math.log(N) ** 2
    print(f"[Info] seed {seed}: #Hawkins primes <= N = {npr} (N/log N = {N / math.log(N):.0f}), "
          f"y_N log N = {yN * math.log(N):.3f}, Pi_2 = {pi2}, sum q = {qtw:.1f}, sum y^2 = {sy2:.1f}, "
          f"consecutive = {cons}, sum q1 = {qcons:.1f}")
    check(f"H1 seed {seed}: |Pi_2/sum q - 1| <= 0.05", abs(pi2 / qtw - 1) <= 0.05, f"ratio {pi2 / qtw:.4f}")
    check(f"H2 seed {seed}: |Pi_2 log^2 N/N - 1| <= 0.35", abs(pi2 / L2 - 1) <= 0.35, f"ratio {pi2 / L2:.4f}")
    check(f"H3 seed {seed}: |cons/sum q1 - 1| <= 0.05", abs(cons / qcons - 1) <= 0.05, f"ratio {cons / qcons:.4f}")
    control(f"H seed {seed}: Hawkins twins carry 2C_2, |Pi_2/(2C_2 sum q) - 1| <= 0.05",
            abs(pi2 / (2 * C2 * qtw) - 1) <= 0.05, f"ratio {pi2 / (2 * C2 * qtw):.4f}")

Ns = 20000
tw_seq, tw_st = [], []
for seed in range(10, 16):
    a, *_ = hawkins_sequential(Ns, seed)
    m = np.arange(2, Ns + 1)
    tw_seq.append(int(np.count_nonzero(a[m] & a[m + 2])))
    b = hawkins_stages(Ns, 100 + seed)
    tw_st.append(int(np.count_nonzero(b[m] & b[m + 2])))
r = np.mean(tw_st) / np.mean(tw_seq)
print(f"[Info] N = {Ns}: twin counts, stage process {tw_st}, sequential form {tw_seq}")
check("H4 stage process vs sequential form, mean twin counts within 15%", abs(r - 1) <= 0.15, f"ratio {r:.4f}")
print(f"[Info] part H done at {time.time() - T0:.1f}s")

# ---------------------------------------------------------------- E: Eratosthenes
print("== E: sieve of Eratosthenes, pairs (n, n+2)")
X = 10 ** 7
M = X + 3
lpf = np.zeros(M, dtype=np.int64)
for p in range(2, int(math.isqrt(M)) + 1):
    if lpf[p] == 0:
        sl = lpf[p * p::p]
        sl[sl == 0] = p
        lpf[p * p::p] = sl
idx = np.arange(M)
lpf[lpf == 0] = idx[lpf == 0]
lpf[0] = 0
INF = 1 << 40
lpf_eff = lpf.copy()
lpf_eff[1] = INF  # 1 has no prime factor
isprime = (lpf == idx) & (idx >= 2)
primes = np.flatnonzero(isprime)
print(f"[Info] lpf sieve to {M} done at {time.time() - T0:.1f}s")


def V2(z):
    ps = primes[primes <= z]
    v = 1.0
    for p in ps:
        v *= (1 - 1 / p) if p == 2 else (1 - 2 / p)
    return v


def V1(z):
    ps = primes[primes <= z]
    return float(np.prod(1 - 1 / ps.astype(float)))


def S_pairs(x, z):
    n = np.arange(1, x + 1)
    return int(np.count_nonzero(np.minimum(lpf_eff[n], lpf_eff[n + 2]) > z))


def li2(x):  # int_2^x dt/log^2 t
    t = np.exp(np.linspace(math.log(2), math.log(x), 200001))
    f = t / np.log(t) ** 2  # dt = t d(log t)
    h = (math.log(x) - math.log(2)) / 200000
    return float(h * (f.sum() - 0.5 * (f[0] + f[-1])))


def li(x):
    t = np.exp(np.linspace(math.log(2), math.log(x), 200001))
    f = t / np.log(t)
    h = (math.log(x) - math.log(2)) / 200000
    return float(h * (f.sum() - 0.5 * (f[0] + f[-1]))) + 1.045163780117


# E1 CRT exactness
P13 = 2 * 3 * 5 * 7 * 11 * 13
n = np.arange(1, P13 + 1)
cnt = int(np.count_nonzero([(np.gcd(n * (n + 2), P13) == 1)]))
exact = 1 * 1 * 3 * 5 * 9 * 11
check("E1 CRT: #{n mod 30030: (n(n+2),30030)=1} = prod (p - nu(p)) = 1485", cnt == exact, f"count {cnt}")
haw = P13 * np.prod([(1 - 1 / p) ** 2 for p in (2, 3, 5, 7, 11, 13)])
control("E1 Hawkins stage law (1-1/p)^2 per stage within 5%", abs(cnt / haw - 1) <= 0.05,
        f"count/Hawkins = {cnt / haw:.4f} (= prod (1-nu(p)/p)/(1-1/p)^2)")
for p in (3, 5, 7):  # stage-wise joint law at one prime
    nn = np.arange(p)
    both_div = int(np.count_nonzero((nn % p == 0) & ((nn + 2) % p == 0)))
    check(f"E1 p = {p}: P(p|n and p|n+2) = 0 (Hawkins: 1/p^2)", both_div == 0)

# E2 fundamental-lemma range
for z in (5, 11, 31):
    S = S_pairs(X, z)
    rr = S / (X * V2(z))
    check(f"E2 z = {z}: |S(x,z)/(x V(z)) - 1| <= 0.02, x = 10^7", abs(rr - 1) <= 0.02, f"ratio {rr:.5f}")
for z in (100, 316):
    S = S_pairs(X, z)
    print(f"[Info] z = {z}: S(x,z)/(x V(z)) = {S / (X * V2(z)):.5f}")

# E3 top stage
rats = []
for x in (10 ** 5, 10 ** 6, 10 ** 7):
    z = math.isqrt(x + 2)
    S = S_pairs(x, z)
    V = V2(z)
    rr = S / (x * V)
    hl = 2 * C2 * li2(x) / (x * V)
    rats.append(rr)
    check(f"E3 x = {x}: S(x,sqrt(x+2))/(xV) within 3% of HL value", abs(rr / hl - 1) <= 0.03,
          f"S = {S}, ratio {rr:.4f}, HL value {hl:.4f}")
check("E3 ratio decreasing in x and inside (e^{2g}/4, 1)",
      rats[0] > rats[1] > rats[2] and all(math.exp(2 * GAMMA) / 4 < q < 1 for q in rats),
      f"ratios {[round(float(q), 4) for q in rats]}, e^(2 gamma)/4 = {math.exp(2 * GAMMA) / 4:.4f}")
control("E3 stage independence up to sqrt x, |S/(xV) - 1| <= 0.02 at x = 10^7", abs(rats[2] - 1) <= 0.02,
        f"ratio {rats[2]:.4f}")

# E4 stages beyond sqrt(x+2)
z = math.isqrt(X + 2)
comp_late = int(np.count_nonzero((lpf[2:X + 3] > z) & (~isprime[2:X + 3])))
check("E4 no composite m <= x+2 has least prime factor > sqrt(x+2) (late stages delete nothing)", comp_late == 0,
      f"count {comp_late}")

# E5 single primes
z = math.isqrt(X)
pix = int(np.count_nonzero(isprime[:X + 1]))
r1 = pix / (X * V1(z))
r1li = li(X) / (X * V1(z))
check("E5 pi(x)/(x prod_{p<=sqrt x}(1-1/p)) within 1% of li(x)/(x prod)", abs(r1 / r1li - 1) <= 0.01,
      f"pi = {pix}, ratio {r1:.4f}, li value {r1li:.4f}, limit e^gamma/2 = {math.exp(GAMMA) / 2:.4f}")

# E6 Hawkins compensator transplanted to the true primes
x = X
mm = np.arange(2, x + 1)
# yE[j] corresponds to m = j + 2: product over primes a <= m - 1 = j + 1
yE = np.cumprod(np.where(isprime[1:x], 1 - 1 / np.arange(1, x).astype(float), 1.0))
qE = (1 - 1 / mm) * yE ** 2
pi2 = int(np.count_nonzero(isprime[2:x + 1] & isprime[4:x + 3]))
r6 = pi2 / qE.sum()
check("E6 pi_2(x)/sum (1-1/m)(y^E_m)^2 in [3, 6]", 3 <= r6 <= 6,
      f"pi_2(10^7) = {pi2}, ratio {r6:.3f}, limit 2C_2 e^(2 gamma) = {2 * C2 * math.exp(2 * GAMMA):.3f}")
control("E6 Hawkins compensator predicts true twins within 10%", abs(r6 - 1) <= 0.10, f"ratio {r6:.3f}")
print(f"[Info] part E done at {time.time() - T0:.1f}s")

# ---------------------------------------------------------------- P: parity test
print("== P: parity test (Liouville), x = 10^6")
x = 10 ** 6
Mx = x + 3
Om = np.zeros(Mx, dtype=np.int8)
for p in primes[primes < Mx]:
    pk = int(p)
    while pk < Mx:
        Om[pk::pk] += 1
        pk *= int(p)
lam = np.where(Om % 2 == 0, 1, -1).astype(np.int8)
n = np.arange(1, x + 1)
lpn = lpf_eff[n]
print(f"[Info] Liouville to {Mx} at {time.time() - T0:.1f}s; sum_{{n<=x}} lambda(n) = {int(lam[1:x + 1].sum())}")
# P0 (added after the first run, tolerance fixed before the second run): the Type I data of A+ and A- agree.
# |A+-_d| = (1/2)(floor(x/d) +- lambda(d) L(x/d)), L(y) = sum_{m<=y} lambda(m); so the difference is L(x/d).
Lc = np.cumsum(lam[1:x + 1].astype(np.int64))
dev = max(abs(int(Lc[x // d - 1])) / (x / d) for d in range(1, 1001))
check("P0 Type I data: max_{d<=1000} |sum_{n<=x, d|n} lambda(n)|/(x/d) <= 0.05", dev <= 0.05, f"max {dev:.4f}")
print("[Info] single-prime sifted counts: z, S_{A+}(x,z), S_{A-}(x,z), ratio")
for k, z in (("1/8", x ** (1 / 8)), ("1/6", x ** (1 / 6)), ("1/5", x ** (1 / 5)), ("1/4", x ** 0.25),
             ("1/3", x ** (1 / 3)), ("0.4", x ** 0.4), ("0.45", x ** 0.45), ("1/2", x ** 0.5)):
    rough = lpn > z
    sp = int(np.count_nonzero(rough & (lam[n] == 1)))
    sm = int(np.count_nonzero(rough & (lam[n] == -1)))
    print(f"[Info]   z = x^{k} = {z:.1f}: S+ = {sp}, S- = {sm}, S+/S- = {sp / sm:.4f}")
    if k in ("1/8", "1/6", "1/5"):
        check(f"P1 z = x^{k}: |S_{{A+}}/S_{{A-}} - 1| <= 0.05 (small stages parity-blind)", abs(sp / sm - 1) <= 0.05,
              f"ratio {sp / sm:.4f}")
    if k == "1/2":
        pis = int(np.count_nonzero(isprime[:x + 1])) - int(np.count_nonzero(isprime[:math.isqrt(x) + 1]))
        check("P2 z = sqrt x: S_{A+} <= 1 and S_{A-} = pi(x) - pi(sqrt x)", sp <= 1 and sm == pis,
              f"S+ = {sp}, S- = {sm}, pi(x)-pi(sqrt x) = {pis}")
        control("P2 top stage parity-blind, |S+/S- - 1| <= 0.05", abs(sp / sm - 1) <= 0.05, f"ratio {sp / sm:.6f}")

pr = np.minimum(lpf_eff[n], lpf_eff[n + 2])
for k, z in (("1/8", x ** (1 / 8)), ("1/2", math.isqrt(x + 2))):
    rough = pr > z
    tot = int(np.count_nonzero(rough))
    shares = {}
    for e1 in (1, -1):
        for e2 in (1, -1):
            shares[(e1, e2)] = int(np.count_nonzero(rough & (lam[n] == e1) & (lam[n + 2] == e2)))
    omega = int(np.sum((1 - lam[n].astype(int) * lam[n + 2].astype(int))[rough]))
    txt = ", ".join(f"({'+' if a > 0 else '-'},{'+' if b > 0 else '-'}): {c}" for (a, b), c in shares.items())
    print(f"[Info] twin classes at z = x^{k} ({z:.1f}): total {tot}; {txt}; sum omega = {omega}")
    if k == "1/8":
        fr = [c / tot for c in shares.values()]
        check("P3 z = x^{1/8}: each sign class share in [0.20, 0.30]", all(0.20 <= f <= 0.30 for f in fr),
              f"shares {[round(f, 4) for f in fr]}")
    else:
        check("P3 z = sqrt(x+2): all mass in (-,-) and sum omega = 0",
              shares[(-1, -1)] == tot and omega == 0, f"(-,-) = {shares[(-1, -1)]} of {tot}")

print(f"\nTOTAL: {NP} PASS, {NF} FAIL, {time.time() - T0:.1f}s")
