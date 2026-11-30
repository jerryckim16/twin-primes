#!/usr/bin/env python3
"""Exploration (Session 67): digital sign functions along twin primes.
t = Thue-Morse (-1)^{s_2(n)}, r = Rudin-Shapiro (-1)^{#11 blocks}. Compare mean of t(p)t(p+2), r(p)r(p+2)
over twin primes p <= N with the 2-adic local prediction (uniform odd residues mod 2^k) and with all odd n.
usage: python3 -I digital_twins.py N"""
import sys, numpy as np
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**8
s = np.ones(N + 3, dtype=bool); s[:2] = False
for i in range(2, int((N + 2) ** 0.5) + 1):
    if s[i]: s[i*i::i] = False
tw = np.nonzero(s[:N + 1] & s[2:N + 3])[0].astype(np.int64)
tw = tw[tw > 3]
def popc(a):
    c = np.zeros_like(a)
    while a.any(): c += a & 1; a = a >> 1
    return c
def tm(a): return 1 - 2 * (popc(a) & 1)
def rs(a): return 1 - 2 * (popc(a & (a >> 1)) & 1)
def stats(a):
    return float(np.mean(tm(a) * tm(a + 2))), float(np.mean(rs(a) * rs(a + 2)))
K = 20  # local prediction: average over all odd residues mod 2^K (exact for carry chains shorter than K)
odd = np.arange(1, 2 ** K, 2, dtype=np.int64)
pr = np.nonzero(s[5:N + 1])[0].astype(np.int64) + 5
print(f"N={N}  twins={len(tw)}")
print("twins      TM, RS :", stats(tw))
print("all primes TM, RS :", stats(pr))
print("odd mod 2^20 (local prediction) TM, RS:", stats(odd))
# negative control: a non-local sign (Liouville-like parity of Omega is non-local); here use t(p)t(3p) which is not
# carry-local in the same way: expect no reason for agreement with the odd-residue average
print("control t(p)t(3p) twins vs odd:", float(np.mean(tm(tw) * tm(3 * tw))), float(np.mean(tm(odd) * tm(3 * odd))))
