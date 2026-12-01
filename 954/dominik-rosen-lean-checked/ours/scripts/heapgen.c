/* Rosen's sequence by a k-way heap merge of pair sums (no histogram array).
   Route differs from table.cpp / wave7w (which bucket future pair sums in an array r[x]).
   Walk: E(x) = R(x) - x; x becomes a term when E would go negative.
   usage: heapgen XMAX termsfile.bin  (prints checkpoints at 10^k and 2^k) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct { uint64_t s; uint32_t i, j; } H;
static H *h; static size_t hn = 0, hcap = 0;
static void push(H e){ if(hn==hcap){hcap=hcap?2*hcap:1024;h=realloc(h,hcap*sizeof(H));}
  size_t k=hn++; while(k){size_t p=(k-1)/2; if(h[p].s<=e.s)break; h[k]=h[p]; k=p;} h[k]=e; }
static H pop(void){ H top=h[0], e=h[--hn]; size_t k=0;
  for(;;){ size_t c=2*k+1; if(c>=hn)break; if(c+1<hn && h[c+1].s<h[c].s)c++; if(h[c].s>=e.s)break; h[k]=h[c]; k=c; }
  if(hn) h[k]=e; return top; }
int main(int argc,char**argv){
  uint64_t X=strtoull(argv[1],0,10); FILE*tf=fopen(argv[2],"wb");
  uint64_t *a=malloc(sizeof(uint64_t)*4000000); size_t na=1; a[0]=0;
  int64_t E=0, M=0; uint64_t fmax=0,lmax=0, mg=0, mgat=0;
  uint64_t next10=10, next2=2; uint64_t totalpairs=0;
  for(uint64_t x=1;x<=X;x++){
    int64_t r=0;
    while(hn && h[0].s==x){ H e=pop(); r++; if(e.i<e.j){ H f={a[e.i+1]+a[e.j], e.i+1, e.j}; push(f);} }
    totalpairs+=r;
    E+=r-1;
    if(E<0){ /* x is a term: pair (0,x) restores E to 0 */
      if(na>1 && x-a[na-1]>mg){mg=x-a[na-1]; mgat=a[na-1];}
      a[na]=x; E+=1; totalpairs+=1;
      H f={a[1]+x,1,(uint32_t)na}; push(f); na++;
      fwrite(&x,8,1,tf);
    }
    if(E>M){M=E;fmax=x;} if(E==M) lmax=x;
    if(x==next10||x==next2){
      printf("X=%llu A=%zu last=%llu D=%lld M=%lld first=%llu last=%llu R=%llu maxgap=%llu after=%llu\n",
        (unsigned long long)x, na-1,(unsigned long long)a[na-1],(long long)E,(long long)M,
        (unsigned long long)fmax,(unsigned long long)lmax,(unsigned long long)totalpairs,
        (unsigned long long)mg,(unsigned long long)mgat); fflush(stdout);
      if(x==next10) next10*=10; if(x==next2) next2*=2; }
    if(E<0){fprintf(stderr,"negative E impossible\n");return 3;}
  }
  fclose(tf); return 0; }
