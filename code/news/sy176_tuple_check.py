#!/usr/bin/env python3
"""Check the admissible 38-tuple printed in Song-Yue arXiv:2612.03693v1, Theorem 4.1 (PDF p. 36-37).

Run: /usr/bin/python3 -I code/news/sy176_tuple_check.py   (standard library; < 1 s)
Checks: 38 distinct shifts, diameter 176, admissible (misses a class mod every prime p <= 38), and the omitted residues
the paper lists for p = 2..37 (1, 1, 2, 5, 4, 2, 12, 15, 22, 13, 3, 3).  This checks ONLY the tuple, not the sieve
argument (Claimed).  Negative control: replacing 176 by the odd 177 hits both classes mod 2, so it must not be admissible.
"""
H = [0, 6, 8, 14, 18, 20, 24, 30, 36, 38, 44, 50, 56, 60, 66, 74, 78, 84, 86, 90, 98, 104, 108, 116, 120, 126, 128,
     134, 140, 144, 146, 150, 156, 164, 168, 170, 174, 176]
primes = [p for p in range(2, 40) if all(p % q for q in range(2, p))]
stated = [1, 1, 2, 5, 4, 2, 12, 15, 22, 13, 3, 3]
ok = len(H) == 38 == len(set(H)) and max(H) - min(H) == 176
print("38 distinct, diameter 176:", ok)
omitted = {}
for p in primes:
    miss = sorted(set(range(p)) - {h % p for h in H})
    omitted[p] = miss
    print(f"p={p}: omitted {miss}")
adm = all(omitted[p] for p in primes)
match = all(stated[i] in omitted[p] for i, p in enumerate(primes))
print("admissible:", adm, "; paper's omitted residues are omitted:", match)
bad = H[:-1] + [H[-1] + 1]  # 177 is odd: then mod 2 both classes are hit
print("control (replace 176 by 177) admissible:", all(sorted(set(range(p)) - {h % p for h in bad}) for p in primes))
print("RESULT:", "PASS" if ok and adm and match else "FAIL")
