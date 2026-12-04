"""Exploration (Session 79, 4 Dec 2026): linear complexity profiles over F_2 (Berlekamp-Massey)
of parity sequences attached to twin primes.  Coding theory / stream-cipher pseudorandomness.

Question: does the bit sequence b_k = (1 - lambda(p_k + 2))/2 along consecutive primes p_k
(or lambda(n)lambda(n+2) along n) have an F_2-linear-recurrence structure, visible as a
linear complexity profile L_N deviating from the random behaviour L_N ~ N/2?
For a random bit sequence, L_N - N/2 is O(1) in distribution (Rueppel); a hidden linear
recurrence of order L shows as saturation L_N = L for N >= 2L.
Positive control: Legendre symbol mod q (period q) -> L_N saturates at <= q.
Negative control: i.i.d. random bits (seeded).
Run: /usr/bin/python3 -I code/explore/linear_complexity_lambda.py [N]
"""
import sys, random, time

def liouville_upto(M):
    # lambda(n) via smallest-prime-factor sieve
    spf = list(range(M + 1))
    i = 2
    while i * i <= M:
        if spf[i] == i:
            for j in range(i * i, M + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    lam = [0] * (M + 1)
    lam[1] = 1
    for n in range(2, M + 1):
        lam[n] = -lam[n // spf[n]]
    isprime = [False, False] + [spf[n] == n for n in range(2, M + 1)]
    return lam, isprime

def berlekamp_massey_profile(bits):
    """Return list L_N (N = 1..len(bits)) of linear complexities over F_2.
    Bit-set implementation: C, B are ints (bit i = coefficient of x^i)."""
    n = len(bits)
    # S_rev: we need sum_{i=0}^{L} c_i s_{N-i}; keep integer W with bit i = s_{N-i}
    C, B = 1, 1
    L, m = 0, 1
    W = 0
    prof = []
    for N in range(n):
        W = ((W << 1) | bits[N])  # bit i of W is s_{N-i}
        d = bin(C & W).count("1") & 1
        if d == 0:
            m += 1
        elif 2 * L <= N:
            T = C
            C ^= B << m
            L, B, m = N + 1 - L, T, 1
        else:
            C ^= B << m
            m += 1
        prof.append(L)
    return prof

def summarize(name, prof):
    N = len(prof)
    dev = [prof[k] - (k + 1) / 2 for k in range(N)]
    mx = max(abs(x) for x in dev)
    jumps = [prof[k] - prof[k - 1] for k in range(1, N) if prof[k] != prof[k - 1]]
    big = max(jumps) if jumps else 0
    print(f"{name:42s} N={N} L_N={prof[-1]} L_N-N/2={prof[-1]-N/2:+.1f} max|L_k-k/2|={mx:.1f} "
          f"#jumps={len(jumps)} max jump={big}")
    return mx

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    t0 = time.time()
    M = 40 * N + 100
    lam, isp = liouville_upto(M)
    primes = [p for p in range(3, M - 2) if isp[p]][:N]
    assert len(primes) == N
    res = {}
    seqs = {
        "lambda(p_k+2) along primes p_k": [(1 - lam[p + 2]) // 2 for p in primes],
        "lambda(n) n=1..N": [(1 - lam[n]) // 2 for n in range(1, N + 1)],
        "lambda(n)lambda(n+2) n=1..N": [(1 - lam[n] * lam[n + 2]) // 2 for n in range(1, N + 1)],
        "twin indicator 1[p_k+2 prime]": [1 if isp[p + 2] else 0 for p in primes],
    }
    rnd = random.Random(20261204)
    seqs["NEG control: iid random bits"] = [rnd.getrandbits(1) for _ in range(N)]
    q = 1009
    leg = [0] * q
    for x in range(1, q):
        leg[x * x % q] = 1
    seqs[f"POS control: QR indicator mod {q}"] = [leg[n % q] for n in range(1, N + 1)]
    for name, b in seqs.items():
        res[name] = summarize(name, berlekamp_massey_profile(b))
    # verdicts
    rnd_dev = res["NEG control: iid random bits"]
    ok_pos = res[f"POS control: QR indicator mod {q}"] > 100
    print("positive control detected (max dev > 100):", "PASS" if ok_pos else "FAIL")
    for name in list(seqs)[:3]:
        print(f"{name}: max dev {res[name]:.1f} vs random {rnd_dev:.1f} ->",
              "random-like" if res[name] < 20 else "STRUCTURE?")
    print(f"note: twin indicator is biased (density ~{sum(seqs['twin indicator 1[p_k+2 prime]'])/N:.3f}); "
          "biased iid bits also have L_N ~ N/2")
    print(f"runtime {time.time()-t0:.1f} s")

if __name__ == "__main__":
    main()
