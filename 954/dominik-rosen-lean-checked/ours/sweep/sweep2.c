// Rosen's sequence (Erdős #954, FC convention a0=0, a1=1) and E(x) = R(x) - x, exact, by block sweep.
// R(x) = #{(i,j): 0<=i<=j, j>=1, a_i + a_j <= x}.  a_{k+1} = least n with R_k(n) < n.
// Prints, at every power-of-ten checkpoint X: M(X) = max_{x<=X} E(x), its argmax, #terms <= X;
// and per octave [2^m, 2^(m+1)) of a_k the largest gap a_{k+1}-a_k.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64; typedef int64_t i64;
static u64 *a; static size_t na = 0, cap = 0;
static void push(u64 t){ if(na==cap){cap=cap?cap*2:1024; a=realloc(a,cap*sizeof(u64));} a[na++]=t; }
static size_t lower(u64 v){ size_t lo=0,hi=na; while(lo<hi){size_t m=(lo+hi)/2; if(a[m]<v) lo=m+1; else hi=m;} return lo; }
int main(int argc,char**argv){
  u64 XMAX = strtoull(argv[1],0,10); u64 W = argc>2? strtoull(argv[2],0,10) : (1ull<<24);
  uint32_t *c = calloc(W,sizeof(uint32_t));
  push(0); push(1);
  i64 R = 0; // R(x) after processing x
  // x = 0: pairs with sum <= 0 and j>=1: none. x=1: pair (0,1). Start sweep at x=1 with terms {0,1} known.
  i64 M = 0; u64 argM = 0; u64 nextck = 10; u64 octave_gap[80]={0}, octave_at[80]={0};
  for(u64 B=0; B<=XMAX; B+=W){
    memset(c,0,W*sizeof(uint32_t));
    // pairs among terms < B (indices i<=j, j>=1) with sum in [B, B+W); for B=0 seed with terms {0,1} pairs: (0,1)=1,(1,1)=2
    if(B==0){ c[1]++; if(2<W) c[2]++; }
    else {
      size_t nold = lower(B); // terms < B
      size_t j0 = lower(B/2); if(j0<1) j0=1;   // a_i <= a_j and a_i + a_j >= B force a_j >= B/2
      size_t i0 = lower(B - a[j0]);            // a_i >= B - a_j; moves down as j grows
      for(size_t j=j0;j<nold;j++){
        u64 lo = B - a[j], hi = B + W - a[j]; // a_i in [lo,hi)
        while(i0>0 && a[i0-1]>=lo) i0--;
        for(size_t i=i0; i<=j && a[i]<hi; i++) c[a[i]+a[j]-B]++;
      }
    }
    u64 end = B+W; if(end > XMAX+1) end = XMAX+1;
    for(u64 x = (B==0?1:B); x<end; x++){
      R += c[x-B];
      if(x>1 && R < (i64)x){ // x is the next term (1 is already a term)
        u64 prev = a[na-1]; push(x);
        int oc = 63-__builtin_clzll(prev); if(x-prev > octave_gap[oc]){octave_gap[oc]=x-prev; octave_at[oc]=prev;}
        R += 1; // pair (0, new) has sum x
        for(size_t i=1;i<na;i++){ u64 s=a[i]+x; if(s>=B+W) break; c[s-B]++; }
      }
      i64 E = R - (i64)x;
      if(E < 0){ fprintf(stderr,"NEGATIVE E at x=%llu\n",(unsigned long long)x); return 3; }
      if(E > M){ M=E; argM=x; }
      if(x == nextck){ printf("X=%llu M=%lld argmax=%llu terms<=X=%zu M/X^0.25=%.3f\n",(unsigned long long)x,(long long)M,(unsigned long long)argM,lower(x+1),M/pow((double)x,0.25)); fflush(stdout); nextck = (nextck/ (u64)pow(10,floor(log10((double)nextck)+1e-9)) == 1) ? nextck*2 : (nextck/(u64)pow(10,floor(log10((double)nextck)+1e-9))==2 ? nextck/2*5 : nextck*2); }
    }
  }
  printf("first terms:"); for(size_t i=0;i<12&&i<na;i++) printf(" %llu",(unsigned long long)a[i]); printf("\nnterms=%zu last=%llu\n",na,(unsigned long long)a[na-1]);
  for(int o=0;o<80;o++) if(octave_gap[o]) printf("octave 2^%d: max gap %llu after a_k=%llu ratio %.6f logratio %.4f\n",o,(unsigned long long)octave_gap[o],(unsigned long long)octave_at[o],(double)octave_gap[o]/octave_at[o], log((double)octave_gap[o])/log((double)octave_at[o]));
  return 0;
}
