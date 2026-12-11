// pw.c — independent enumeration of powerful numbers m <= X (m = a^2 b^3, b squarefree, unique form),
// testing m+1 for powerfulness by trial division (primes <= 6301) + square/cube test of the cofactor.
// Reports: count of powerful numbers <= X, every consecutive pair (m, m+1) <= X+1, whether m-1 or m+2 is
// powerful (a triple), and (for odd m <= Y) whether the odd parts of m-1 and m+1 are both powerful
// (the odd case of n(n^2-1) powerful, Erdős #137 k = 3).
// Usage: pw X Y [mutant]   (mutant=2 or 3: a deliberately WRONG test accepting a single factor 2 or 3; controls)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static int NP; static u64 P[1000]; static int MUT = 0;
static u64 isqrt_u(u64 x){ u64 r = (u64)sqrtl((long double)x); while ((u128)r*r > x) r--; while ((u128)(r+1)*(r+1) <= x) r++; return r; }
static u64 icbrt_u(u64 x){ u64 r = (u64)cbrtl((long double)x); while (r && (u128)r*r*r > x) r--; while ((u128)(r+1)*(r+1)*(r+1) <= x) r++; return r; }
static int is_square(u64 x){ u64 r = isqrt_u(x); return (u128)r*r == x; }
static int is_cube(u64 x){ u64 r = icbrt_u(x); return (u128)r*r*r == x; }
// powerful: every prime dividing x divides it at least twice. x >= 1.
static int is_powerful_true(u64 x);
static int is_powerful(u64 x){
  // MUTANT controls (deliberately wrong): MUT=2 accepts a single factor 2, MUT=3 a single factor 3
  if (MUT >= 2 && x % MUT == 0 && (x / MUT) % MUT != 0) return is_powerful_true(x / MUT);
  return is_powerful_true(x);
}
static int is_powerful_true(u64 x){
  if (x == 0) return 0;
  for (int i = 0; i < NP; i++){
    u64 p = P[i];
    if ((u128)p*p*p > x) return x == 1 || is_square(x);   // cofactor has <= 2 prime factors, all > p
    if (x % p == 0){
      int e = 0; while (x % p == 0){ x /= p; e++; }
      if (e == 1) return 0;
    }
  }
  // all primes <= 6301 removed; x < 6301^5 so x has <= 4 prime factors (with multiplicity), all > 6301
  return x == 1 || is_square(x) || is_cube(x);
}
static u64 oddpart(u64 x){ while (x && !(x & 1)) x >>= 1; return x; }
static int squarefree(u64 b){
  for (u64 p = 2; p*p <= b; p++) if (b % (p*p) == 0) return 0; return 1; }
int main(int argc, char **argv){
  u64 X = strtoull(argv[1], 0, 10), Y = strtoull(argv[2], 0, 10); if (argc > 3) MUT = atoi(argv[3]);
  // primes <= 6301
  { int lim = 6302; char *c = calloc(lim, 1); for (int i = 2; i < lim; i++) if (!c[i]){ P[NP++] = i; for (int j = 2*i; j < lim; j += i) c[j] = 1; } }
  if ((u128)6301*6301*6301*6301*6301 <= (u128)X + 2){ fprintf(stderr, "X too large for the 6301 bound\n"); return 1; }
  u64 B = icbrt_u(X);
  // task list: (b, alo, ahi) chunks of at most 4e6 values of a
  size_t cap = 1<<22, nt = 0; u64 (*T)[3] = malloc(cap * sizeof *T);
  for (u64 b = 1; b <= B; b++){
    if (!squarefree(b)) continue;
    u64 b3 = b*b*b, amax = isqrt_u(X / b3);
    for (u64 lo = 1; lo <= amax; lo += 4000000){ if (nt == cap){ cap *= 2; T = realloc(T, cap * sizeof *T); }
      T[nt][0] = b; T[nt][1] = lo; T[nt][2] = (lo + 3999999 < amax) ? lo + 3999999 : amax; nt++; }
  }
  fprintf(stderr, "X=%llu Y=%llu B=%llu tasks=%zu threads=%d mutant=%d\n", X, Y, B, nt, omp_get_max_threads(), MUT);
  u64 count = 0, npairs = 0, ntrip = 0, nodd = 0, codd = 0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:count,npairs,ntrip,nodd,codd)
  for (size_t t = 0; t < nt; t++){
    u64 b = T[t][0], b3 = b*b*b;
    for (u64 a = T[t][1]; a <= T[t][2]; a++){
      u64 m = a*a*b3; count++;
      if (is_powerful(m + 1)){
        npairs++;
        int tr = is_powerful(m + 2) || (m >= 2 && is_powerful(m - 1));
        if (tr) ntrip++;
        #pragma omp critical
        { printf("PAIR %llu %llu triple=%d\n", m, m + 1, tr); fflush(stdout); }
      }
      if ((m & 1) && m >= 3 && m <= Y){
        codd++;
        if (is_powerful(oddpart(m - 1)) && is_powerful(oddpart(m + 1))){
          nodd++;
          #pragma omp critical
          { printf("ODD137 n=%llu\n", m); fflush(stdout); }
        }
      }
    }
  }
  printf("DONE X=%llu powerful_le_X=%llu pairs=%llu triples=%llu odd_powerful_checked_le_Y=%llu odd137_hits=%llu mutant=%d\n", X, count, npairs, ntrip, codd, nodd, MUT);
  return 0;
}
