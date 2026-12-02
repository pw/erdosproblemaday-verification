/* Check the stated obstruction: n ≡ 0 mod 3 and n+1 with no prime factor ≡ 2 mod 3  =>  n ∉ A.
   Also count such n (deficit lower bound) up to N. Recomputes A by the same doubling sieve. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10);
  uint8_t *A=calloc(N+2,1), *has2=calloc(N+3,1), *comp=calloc(N+3,1);
  A[2]=A[3]=1; uint64_t L=4;
  while(L<=N){ uint64_t H=2*L; if(H>N+1)H=N+1;
    for(uint64_t a=2;a*(a+1)<=H;a++){ if(!A[a])continue; uint64_t blo=(L+1+a-1)/a; if(blo<a+1)blo=a+1; uint64_t bhi=H/a;
      for(uint64_t b=blo;b<=bhi;b++) if(A[b]) A[a*b-1]=1; }
    L=H; if(H==N+1)break; }
  for(uint64_t p=2;p<=N+1;p++){ if(comp[p])continue; for(uint64_t m=p*p;m<=N+1;m+=p) comp[m]=1;
    if(p%3==2) for(uint64_t m=p;m<=N+1;m+=p) has2[m]=1; }
  uint64_t cnt=0,viol=0,cls0=0,cls0in=0;
  for(uint64_t n=3;n<=N;n+=3){ cls0++; if(A[n])cls0in++; if(!has2[n+1]){cnt++; if(A[n])viol++;} }
  printf("N=%llu class0=%llu inA=%llu obstructed=%llu (%.5f of class) violations=%llu\n",(unsigned long long)N,(unsigned long long)cls0,(unsigned long long)cls0in,(unsigned long long)cnt,(double)cnt/cls0,(unsigned long long)viol);
  /* negative control: n ≡ 2 mod 3 with n+1 = 3*(prime ≡1 mod 3 stuff) is NOT obstructed; count how many such n are in A (should be > 0) */
  uint64_t c2=0,c2in=0; for(uint64_t n=2;n<=N;n+=3){ if(!has2[n+1]){c2++; if(A[n])c2in++;} }
  printf("control class2 with n+1 free of 2-mod-3 primes: %llu, of which in A: %llu\n",(unsigned long long)c2,(unsigned long long)c2in);
  return 0; }
