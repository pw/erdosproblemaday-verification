// Forward-marking generator of A (2,3; ab-1, a!=b), different route from the bundle's doubling-block sieve.
// Also counts the obstruction n = 0 mod 3, all prime factors of n+1 are 1 mod 3, and checks none is in A.
// usage: a424fwd N allow_equal(0/1)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
  long N = atol(argv[1]); int eq = argc > 2 ? atoi(argv[2]) : 0;
  unsigned char *in = calloc(N + 2, 1); uint32_t *lst = malloc(sizeof(uint32_t) * 200000); long nl = 0;
  in[2] = in[3] = 1;
  long cnt = 0, next = 1000000, first = 0;
  for (long n = 2; n <= N; n++) {
    if (in[n]) {
      cnt++;
      if (first < 12) { printf("%ld ", n); if (++first == 12) printf("\n"); }
      // pair n with every smaller member b (and with itself if eq): mark n*b-1
      for (long k = 0; k < nl && n * (long)lst[k] - 1 <= N; k++) in[n * (long)lst[k] - 1] = 1;
      if (eq && n * n - 1 <= N) in[n * n - 1] = 1;
      if (n * 2 - 1 <= N && nl < 200000 && (long)n * n <= 4 * N) lst[nl++] = n;   // only b <= ~sqrt(N) ever needed... keep generous
      else if (nl < 200000 && n <= N / 2) lst[nl++] = n;
    }
    if (n == next) { printf("x=%ld count=%ld ratio=%.6f\n", n, cnt, (double)cnt / n); next *= 10; }
  }
  // obstruction: smallest-prime-factor style sieve on n+1 for n <= N (so up to N+1)
  long M = N + 1; unsigned char *good = malloc(M + 1);  // good[m]=1 iff all prime factors of m are 1 mod 3
  uint32_t *rem = malloc(sizeof(uint32_t) * (M + 1));
  for (long m = 0; m <= M; m++) { rem[m] = m; good[m] = 1; }
  for (long p = 2; p <= M; p++) if (rem[p] == p) {      // p prime (untouched)
    for (long m = p; m <= M; m += p) { if (p % 3 != 1) good[m] = 0; while (rem[m] % p == 0) rem[m] /= p; }
  }
  long ob = 0, mult3 = 0, obInA = 0;
  for (long n = 3; n <= N; n += 3) { mult3++; if (good[n + 1]) { ob++; if (in[n]) obInA++; } }
  printf("N=%ld eq=%d |A|=%ld ratio=%.6f; multiples of 3: %ld, obstructed: %ld (%.4f%%), obstructed but in A: %ld\n",
         N, eq, cnt, (double)cnt / N, mult3, ob, 100.0 * ob / mult3, obInA);
  // members congruent to 1 mod 3
  long one = 0; for (long n = 1; n <= N; n++) if (in[n] && n % 3 == 1) one++;
  printf("members = 1 mod 3: %ld\n", one);
  return 0;
}
