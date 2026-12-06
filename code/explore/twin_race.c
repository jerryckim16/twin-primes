/* Twin-prime races in residue classes (exploration, Session 84, 6 Dec 2026).
   Segmented sieve of Eratosthenes over odd numbers up to N; for each twin pair (p, p+2) with p >= 5
   records, for moduli Q[] and every residue class a mod q, the count and the weighted sum log p * log(p+2),
   at log-spaced checkpoints. Output: one line per checkpoint and modulus.
   Usage: twin_race N NCHECK > out.tsv     (exact integer counts; weighted sums in long double) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static const int Q[] = {4, 5, 7, 8, 11, 12, 13};
#define NQ 7
int main(int argc, char **argv) {
  uint64_t N = strtoull(argv[1], 0, 10); int NC = atoi(argv[2]);
  uint64_t *chk = malloc(sizeof(uint64_t) * NC);
  for (int i = 0; i < NC; i++) chk[i] = (uint64_t) llround(exp(log(1e4) + (log((double)N) - log(1e4)) * (i + 1) / NC));
  chk[NC-1] = N;
  uint64_t S = (uint64_t) sqrt((double)N) + 2;
  char *small = calloc(S + 1, 1); uint32_t *pr = malloc(sizeof(uint32_t) * (S/2 + 10)); int np = 0;
  for (uint64_t i = 2; i <= S; i++) if (!small[i]) { pr[np++] = (uint32_t)i; for (uint64_t j = i*i; j <= S; j += i) small[j] = 1; }
  uint64_t cnt[NQ][13]; long double ws[NQ][13]; memset(cnt, 0, sizeof cnt);
  for (int a = 0; a < NQ; a++) for (int b = 0; b < 13; b++) ws[a][b] = 0;
  const uint64_t SEG = 1 << 24;   /* odd numbers per segment */
  char *seg = malloc(SEG);
  uint64_t lastprime = 0; int ci = 0;
  for (uint64_t lo = 1; lo <= N + 2; lo += 2 * SEG) {         /* segment covers odd n in [lo, lo + 2 SEG) */
    memset(seg, 1, SEG);
    uint64_t hi = lo + 2 * SEG;
    for (int k = 1; k < np; k++) {                             /* skip p = 2 */
      uint64_t p = pr[k]; if (p * p >= hi) break;
      uint64_t st = p * p; if (st < lo) { st = ((lo + p - 1) / p) * p; if (!(st & 1)) st += p; }
      for (uint64_t m = st; m < hi; m += 2 * p) seg[(m - lo) >> 1] = 0;
    }
    if (lo == 1) seg[0] = 0;                                   /* 1 is not prime */
    for (uint64_t i = 0; i < SEG; i++) if (seg[i]) {
      uint64_t p = lo + 2 * i;
      if (lastprime && p == lastprime + 2 && lastprime >= 5 && lastprime <= N) {
        uint64_t t = lastprime;
        while (ci < NC && t > chk[ci]) {                       /* flush checkpoints passed */
          for (int a = 0; a < NQ; a++) { printf("%llu\t%d", (unsigned long long)chk[ci], Q[a]);
            for (int b = 0; b < Q[a]; b++) printf("\t%llu:%.6Le", (unsigned long long)cnt[a][b], ws[a][b]); printf("\n"); }
          ci++;
        }
        long double w = logl((long double)t) * logl((long double)(t + 2));
        for (int a = 0; a < NQ; a++) { int r = t % Q[a]; cnt[a][r]++; ws[a][r] += w; }
      }
      lastprime = p;
      if (p > N + 2) break;
    }
  }
  while (ci < NC) { for (int a = 0; a < NQ; a++) { printf("%llu\t%d", (unsigned long long)chk[ci], Q[a]);
      for (int b = 0; b < Q[a]; b++) printf("\t%llu:%.6Le", (unsigned long long)cnt[a][b], ws[a][b]); printf("\n"); } ci++; }
  return 0;
}
