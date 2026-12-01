/* Spot checks on a Rosen term list (binary uint64 positive terms, complete through LIMIT).
   R(x) = #{(i<=j), j>=1 : a_i + a_j <= x}, a_0 = 0, counted by two pointers (O(#terms <= x)).
   usage: spot terms.bin LIMIT seed [perturb_index]   (perturb: a[idx] += 1, a negative control) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t *a; static size_t n;
static uint64_t R(uint64_t x){ size_t M=0, lo=0, hi=n; while(lo<hi){size_t mid=(lo+hi+1)/2; if(a[mid]<=x) lo=mid; else hi=mid-1;} M=lo;
  uint64_t r=0; size_t p=M; for(size_t j=1;j<=M;j++){ uint64_t lim=x-a[j]; while(a[p]>lim) p--; r+=(p<j?p:j)+1; } return r; }
static uint64_t rng=88172645463325252ULL; static uint64_t xr(void){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng; }
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"rb"); uint64_t LIM=strtoull(argv[2],0,10); rng+=strtoull(argv[3],0,10);
  fseek(f,0,SEEK_END); n=ftell(f)/8; fseek(f,0,SEEK_SET); a=malloc((n+1)*8); a[0]=0; if(fread(a+1,8,n,f)!=n) return 2;
  if(argc>4 && argv[4][0]=='d'){ size_t k=strtoull(argv[4]+1,0,10); printf("DELETED a[%zu]=%llu\n",k,(unsigned long long)a[k]); for(size_t i=k;i<n;i++) a[i]=a[i+1]; n--; }
  else if(argc>4){ size_t k=strtoull(argv[4],0,10); a[k]+=1; printf("PERTURBED a[%zu] -> %llu\n",k,(unsigned long long)a[k]); }
  int bad=0;
  for(int t=0;t<30;t++){ double u=(double)(xr()%1000000)/1e6; size_t k=(size_t)floor(exp(u*log((double)n))); if(k<1)k=1; if(k>n)k=n;
    uint64_t r1=R(a[k]), r0=R(a[k]-1); int ok=(r1==a[k] && r0==a[k]-1); bad+=!ok;
    printf("term n=%zu a=%llu R(a)-a=%lld R(a-1)-(a-1)=%lld %s\n",k,(unsigned long long)a[k],(long long)(r1-a[k]),(long long)(r0-(a[k]-1)),ok?"ok":"FAIL"); }
  for(int t=0;t<30;t++){ double u=(double)(xr()%1000000)/1e6; uint64_t x=(uint64_t)floor(exp(u*log((double)LIM))); if(x<1)x=1;
    uint64_t r=R(x); int ok=(r>=x); bad+=!ok; printf("x=%llu E=%lld %s\n",(unsigned long long)x,(long long)(r-x),ok?"ok":"FAIL"); }
  for(int i=5;i<argc && 0;i++); 
  uint64_t xs[3]={97529985405572ULL,97529985405576ULL,100000000000000ULL};
  for(int i=0;i<3;i++) if(xs[i]<=LIM){ uint64_t r=R(xs[i]); printf("x=%llu R=%llu E=%lld\n",(unsigned long long)xs[i],(unsigned long long)r,(long long)(r-xs[i])); }
  printf("FAILS=%d\n",bad); return bad?1:0; }
