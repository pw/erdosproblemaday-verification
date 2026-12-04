/* Membership sieve for A = closure of {2,3} under (a,b) -> ab-1, a != b.
   Doubling blocks: A ∩ [L,2L) is determined by pairs a<b in A with ab in [L+1,2L], both < L.
   Usage: a424 N [allow_equal]  (fixed 2026-12-04, see the comment at the block loop)   (allow_equal=1 is the NEGATIVE control: it permits a==b)
   Prints checkpoints: x, |A∩[1,x]|, fraction, fraction in class 0 mod 3 (of x/3), class 2 mod 3. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10); int eq = argc>2 ? atoi(argv[2]) : 0;
  uint8_t *A=calloc(N+2,1); if(!A){fprintf(stderr,"oom\n");return 1;}
  A[2]=1; A[3]=1;
  uint64_t L=4;
  while(L<=N){
    uint64_t H=2*L; if(H>N+1) H=N+1;          /* fill [L,H) */
    for(uint64_t a=2; a*(a+(eq?0:1)) <= H; a++){ /* need some b>=a(+1) with ab<=H */
      if(!A[a]) continue;
      uint64_t blo=(L+1+a-1)/a; uint64_t bmin = eq? a : a+1; if(blo<bmin) blo=bmin;
      uint64_t bhi=H/a;                          /* ab <= H  <=> ab-1 <= H-1 */
      for(uint64_t b=blo;b<=bhi;b++) if(A[b]) A[a*b-1]=1;
    }
    /* fix 2026-12-04: the pair (2,L) with b = L inside this block was read before A[L] was set;
       it is the only in-block b (for a >= 3, b <= H/a < L), so finish it after the loop */
    if(A[L] && !eq && 2*L-1 < H) A[2*L-1]=1;
    if(eq && A[L] && 2*L-1 < H) A[2*L-1]=1;
    L=H; if(H==N+1) break;
  }
  /* checkpoints */
  uint64_t cnt=0,c0=0,c2=0,c1=0;
  uint64_t next=10;
  for(uint64_t n=1;n<=N;n++){
    if(A[n]){cnt++; if(n%3==0)c0++; else if(n%3==2)c2++; else c1++;}
    int chk=0;
    if(n==next){chk=1; next = (next%10==0 && (next/ (next>=10?1:1)) ) ? 0:0;}
    if(chk || n==N || n==27939 || (n%(N/40)==0 && n>=N/40)){
      printf("%llu %llu %.6f c0=%.6f c2=%.6f c1=%llu\n",(unsigned long long)n,(unsigned long long)cnt,(double)cnt/n,(double)c0/(n/3.0),(double)c2/(n/3.0),(unsigned long long)c1);
    }
    if(chk){ /* next power-ish checkpoint: 10,20,50,100,... */
      uint64_t p=1; while(p*10<=n) p*=10; uint64_t d=n/p; next = (d==1)?2*p:(d==2)?5*p:10*p; }
  }
  if(argc>3){ FILE*f=fopen(argv[3],"w"); uint64_t k=0; for(uint64_t n=1;n<=N && k<10000;n++) if(A[n]) fprintf(f,"%llu %llu\n",(unsigned long long)++k,(unsigned long long)n); fclose(f);}
  return 0;
}
