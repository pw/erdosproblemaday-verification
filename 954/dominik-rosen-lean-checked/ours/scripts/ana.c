/* analysis of a Rosen term list (binary uint64 positive terms, increasing).
   usage: ana terms.bin LIMIT
   (1) largest gap per octave of the left endpoint (left > 1); (2) close-pair counts
   T(X)=#{p<q in {0}∪A, q<=X, (q-p)^2<=X}; (3) R(X) by two-pointer. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); uint64_t LIM=strtoull(argv[2],0,10);
  fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET); size_t n=sz/8;
  uint64_t*a=malloc((n+1)*8); a[0]=0; if(fread(a+1,8,n,f)!=n)return 2; fclose(f);
  size_t N=n; while(N>0 && a[N]>LIM) N--;   /* terms a[1..N] <= LIM */
  printf("terms<=LIM: %zu last=%llu\n",N,(unsigned long long)a[N]);
  /* (1) octave gaps: gap (a[k],a[k+1]) counted only if a[k+1] is in the file (complete gap) */
  uint64_t bg[70]={0}, bl[70]={0};
  for(size_t k=2;k<n;k++){ uint64_t p=a[k],q=a[k+1]; int o=63-__builtin_clzll(p); if(q-p>bg[o]){bg[o]=q-p;bl[o]=p;} }
  printf("octave left gap gap/left log(gap)/log(left)\n");
  for(int o=1;o<70;o++) if(bg[o]) printf("%2d %llu %llu %.5f %.4f\n",o,(unsigned long long)bl[o],(unsigned long long)bg[o],
     (double)bg[o]/bl[o], log((double)bg[o])/log((double)bl[o]));
  /* (2),(3) at checkpoints */
  double cps[64]; int nc=0; for(double X=1e4; X<=(double)LIM*1.0000001; X*=sqrt(10.0)) cps[nc++]=floor(X+0.5);
  printf("X T(X) T/sqrtX logT/logX R(X) E(X)\n");
  for(int c=0;c<nc;c++){ uint64_t X=(uint64_t)cps[c]; size_t M=0; while(M<n && a[M+1]<=X) M++;
    if(M==n){ printf("X=%llu beyond data\n",(unsigned long long)X); continue; }
    uint64_t W=(uint64_t)floor(sqrt((double)X)); while((W+1)*(W+1)<=X) W++; while(W*W>X) W--;
    /* T: pairs i<j<=M with a[j]-a[i] <= W */
    uint64_t T=0; size_t i=0; for(size_t j=1;j<=M;j++){ while(a[j]-a[i]>W) i++; T+= j-i; }
    /* R: sum over j>=1, a[j]<=X, of #{i<=j: a[i] <= X-a[j]} */
    u128 R=0; size_t p=M; for(size_t j=1;j<=M;j++){ uint64_t lim=X-a[j]; while(a[p]>lim) p--; size_t cnt=(p<j?p:j)+1; R+=cnt; }
    printf("%llu %llu %.3f %.4f %llu %lld\n",(unsigned long long)X,(unsigned long long)T,(double)T/sqrt((double)X),
      log((double)T)/log((double)X),(unsigned long long)R,(long long)((int64_t)(R-(u128)X))); fflush(stdout); }
  return 0; }
