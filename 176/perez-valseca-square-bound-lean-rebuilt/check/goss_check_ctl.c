/* Independent re-evaluation of the integer elimination behind the #176 Lean
   certificates (Goss's bound N(k,2) <= k^2, odd k).  Written from the
   mathematical definitions, not from the Lean executable code:
     M = u*R + w*W - diag(D)   on {0..n-1}, n = k^2
     R(i,j) = #{APs a, a+d, .., a+(k-1)d inside [0,n) with 1<=d<=k containing i and j}
     W(i,j) = [k+1 | i][k+1 | j]  (the AP 0, k+1, .., (k-1)(k+1))
   Reflection blocks (z = n/2): plus(i,j)  = 2M(i,j) if i=z or j=z, else M(i,j)+M(i,2z-j), 0<=i,j<=z
                                minus(i,j) = M(i,j) - M(i,2z-j),                          0<=i,j<z
   Elimination (exact integers): s = floor((2^62-1)/max(1,max diag)), reserve = (m-1)*2^30+1,
     U(i,j) = nearest(s*A(i,j) - sum_{t<i} U(t,i)U(t,j), U(i,i))   (i<j)
     a_j = s*A(j,j) - sum_{t<j} U(t,j)^2 - reserve, need 0 < a_j < 2^62, U(j,j) = isqrt(a_j)
     every U entry in int32, every column sum of squares <= 2^62-1.
   Usage: goss_check k [mode]   mode: 0 normal, 1 = tamper D(center)+=k*k (control),
                                       2 = scale D by (1+1/16) (control), 3 = matrix self-test only */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef __int128 i128;
static int K; static long N, Z;
static int64_t U_, W_; static int64_t *D_;

/* number of starts a (a = i mod d) of APs of difference d, length K, with i and j (i<=j) both on it */
static int64_t pair_count(long i, long j, long d) {
  long g = j - i;
  if (g % d) return 0;
  if (g / d > K - 1) return 0;
  long span = (long)(K - 1) * d;
  long lo = j - span; if (lo < 0) lo = 0;          /* a >= j-(K-1)d and a >= 0 */
  long hi = N - 1 - span; if (hi > i) hi = i;      /* a <= i and a+(K-1)d <= N-1 */
  if (hi < lo) return 0;
  /* a = i - t*d, t>=0 : count t with lo <= i - t d <= hi */
  long tmax = (i - lo) / d;
  long tmin = (i - hi + d - 1) / d;  /* i-hi >= 0 */
  return tmax >= tmin ? tmax - tmin + 1 : 0;
}
static int **DIV; static int *NDIV;   /* for each gap g: the d<=K with d|g and g/d<=K-1 */
static void build_div(void) {
  DIV = malloc(N * sizeof(int*)); NDIV = calloc(N, sizeof(int));
  for (long g = 0; g < N; g++) {
    DIV[g] = malloc((K + 1) * sizeof(int));
    for (long d = 1; d <= K; d++) if (g % d == 0 && g / d <= K - 1) DIV[g][NDIV[g]++] = (int)d;
  }
}
static int64_t Mfull(long i, long j) {
  if (i > j) { long t = i; i = j; j = t; }
  int64_t r = 0;
  long g = j - i;
  for (int q = 0; q < NDIV[g]; q++) r += pair_count(i, j, DIV[g][q]);
  int64_t v = U_ * r;
  if (i % (K + 1) == 0 && j % (K + 1) == 0) v += W_;
  if (i == j) v -= D_[i];
  return v;
}
static i128 nearest(i128 x, int64_t d) {
  i128 q = x / d, m = x % d;
  return q + (2 * m > d ? 1 : 0) - (2 * m < -(i128)d ? 1 : 0);
}
static int64_t isqrt128(i128 a) {   /* floor sqrt, a < 2^62 */
  int64_t r = (int64_t)__builtin_sqrtl((long double)a);
  while ((i128)r * r > a) r--;
  while ((i128)(r + 1) * (r + 1) <= a) r++;
  return r;
}
/* returns 0 if accepted; otherwise code of first failure */
static int run_block(int64_t *A, long m, const char *name, double *minratio) {
  const int64_t LIM = 4611686018427387903LL; /* 2^62-1 */
  int64_t mx = 1;
  for (long i = 0; i < m; i++) if (A[i*m+i] > mx) mx = A[i*m+i];
  for (long i = 0; i < m; i++) for (long j = 0; j < i; j++)
    if (A[i*m+j] != A[j*m+i]) { fprintf(stderr, "%s: not symmetric at %ld %ld\n", name, i, j); return 9; }
  int64_t s = LIM / mx;
  i128 reserve = (i128)(m - 1) * ((i128)1 << 30) + 1;
  int32_t **col = malloc(m * sizeof(int32_t*));
  int64_t *colsq = calloc(m, sizeof(int64_t));
  double worst = 1e300;
  for (long j = 0; j < m; j++) {
    col[j] = malloc((j + 1) * sizeof(int32_t));
    int32_t *cj = col[j];
    int64_t sq = 0;
    for (long i = 0; i < j; i++) {
      const int32_t *ci = col[i];
      int64_t acc = 0;           /* exact: Cauchy-Schwarz with both budgets <= 2^62-1 */
      for (long t = 0; t < i; t++) acc += (int64_t)ci[t] * (int64_t)cj[t];
      i128 x = (i128)s * A[i*m+j] - acc;
      i128 u = nearest(x, ci[i]);
      if (u < INT32_MIN || u > INT32_MAX) { fprintf(stderr, "%s: entry overflow col %ld row %ld\n", name, j, i); return 2; }
      cj[i] = (int32_t)u;
      i128 nsq = (i128)sq + (i128)u * u;
      if (nsq > LIM) { fprintf(stderr, "%s: column budget col %ld\n", name, j); return 3; }
      sq = (int64_t)nsq;
    }
    i128 a = (i128)s * A[j*m+j] - sq - reserve;
    if (!(a > 0 && a < ((i128)1 << 62))) { fprintf(stderr, "%s: pivot fails at %ld (a=%.6g)\n", name, j, (double)a); return 1; }
    int64_t p = isqrt128(a);
    if (p > INT32_MAX) { fprintf(stderr, "%s: pivot overflow %ld\n", name, j); return 4; }
    cj[j] = (int32_t)p;
    i128 nsq = (i128)sq + (i128)p * p;
    if (nsq > LIM) { fprintf(stderr, "%s: final column budget col %ld\n", name, j); return 3; }
    colsq[j] = (int64_t)nsq;
    double ratio = (double)a / ((double)s * (double)A[j*m+j]);
    if (ratio < worst) worst = ratio;
  }
  for (long j = 0; j < m; j++) free(col[j]);
  free(col); free(colsq);
  *minratio = worst;
  printf("  %s: m=%ld s=%lld accepted, min pivot share %.3e\n", name, m, (long long)s, worst);
  return 0;
}
int main(int argc, char **argv) {
  K = atoi(argv[1]); int mode = argc > 2 ? atoi(argv[2]) : 0;
  if (K < 3 || K % 2 == 0) { fprintf(stderr, "odd k>=3\n"); return 2; }
  N = (long)K * K; Z = N / 2;
  long b, e, c, term;
  if (K == 3) { b = 5; e = 0; c = 3; term = 2; }
  else if (K == 5) { b = 10; e = 0; c = 3; term = 2; }
  else if (K == 7) { b = 18; e = 1; c = 13; term = 4; }
  else if (K == 9) { b = 10; e = 1; c = 7; term = 4; }
  else if (K < 185) { b = K - 1; e = 0; c = K; term = K - 3; }
  else { b = K - 2; e = 0; c = (3L*K - 1) / 2; term = (3L*K - 13) / 2; }
  int64_t *raw = malloc(N * sizeof(int64_t));
  int64_t rsum = 0;
  for (long i = 0; i < N; i++) {
    long v = i + 1 + e, w2 = N - i + e;
    long m = b < v ? b : v; if (w2 < m) m = w2;
    raw[i] = m + ((i % ((K + 1) / 2)) == 0 ? c : 0);
    rsum += raw[i];
  }
  int64_t total = 0; for (long d = 1; d <= K; d++) total += N - (long)(K - 1) * d;
  int64_t mult = K < 11 ? rsum : 1, dscale = K < 11 ? 2 * total + term : 1;
  U_ = 2 * mult; W_ = term * mult;
  D_ = malloc(N * sizeof(int64_t));
  int64_t Dsum = 0;
  for (long i = 0; i < N; i++) { D_[i] = dscale * raw[i]; Dsum += D_[i]; }
  i128 massL = (i128)U_ * total + W_;
  printf("k=%d n=%ld u=%lld w=%lld totalSteps=%lld mass u*T+w=%lld  sumD=%lld  (slack %lld)\n",
         K, N, (long long)U_, (long long)W_, (long long)total, (long long)massL, (long long)Dsum, (long long)(Dsum - (int64_t)massL));
  if ((i128)Dsum < massL) { printf("MASS CONDITION FAILS\n"); return 1; }
  if (mode == 1) D_[Z] += N;
  if (mode == 2) for (long i = 0; i < N; i++) D_[i] += D_[i] / 16;
  if (mode == 4) { long p = atol(argv[3]), q = atol(argv[4]);   /* M' = q(uR + wW) - p D : PD iff p/q < t* */
    U_ *= q; W_ *= q; for (long i = 0; i < N; i++) D_[i] *= p;
    printf("mode 4: D scaled by %ld/%ld relative to the rest\n", p, q); }
  if (mode == 3) {  /* self-test: compare pair_count against brute enumeration of all APs */
    long bad = 0;
    int64_t *R = calloc(N * N, sizeof(int64_t));
    for (long d = 1; d <= K; d++) for (long a = 0; a + (K - 1) * d < N; a++)
      for (long r1 = 0; r1 < K; r1++) for (long r2 = 0; r2 < K; r2++) R[(a + r1*d) * N + a + r2*d]++;
    for (long i = 0; i < N; i++) for (long j = 0; j < N; j++) {
      int64_t r = 0; long lo = i < j ? i : j, hi = i < j ? j : i;
      for (long d = 1; d <= K; d++) r += pair_count(lo, hi, d);
      if (r != R[i*N+j]) bad++;
    }
    printf("self-test k=%d: %ld mismatches of %ld\n", K, bad, N*N);
    return bad ? 1 : 0;
  }
  build_div();
  long mp = Z + 1, mm = Z;
  int64_t *P = malloc(mp * mp * sizeof(int64_t));
  for (long i = 0; i < mp; i++) for (long j = 0; j < mp; j++)
    P[i*mp+j] = (i == Z || j == Z) ? 2 * Mfull(i, j) : Mfull(i, j) + Mfull(i, 2*Z - j);
  double r1, r2;
  int rc = run_block(P, mp, "plus", &r1);
  free(P);
  if (rc) { printf("k=%d REJECTED (plus block, code %d)\n", K, rc); return 1; }
  int64_t *Mi = malloc(mm * mm * sizeof(int64_t));
  for (long i = 0; i < mm; i++) for (long j = 0; j < mm; j++) Mi[i*mm+j] = Mfull(i, j) - Mfull(i, 2*Z - j);
  rc = run_block(Mi, mm, "minus", &r2);
  free(Mi);
  if (rc) { printf("k=%d REJECTED (minus block, code %d)\n", K, rc); return 1; }
  printf("k=%d ACCEPTED (both blocks)\n", K);
  return 0;
}
