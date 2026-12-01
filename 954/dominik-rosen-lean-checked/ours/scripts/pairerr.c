/* For a set S (binary uint64 increasing; 0 prepended if absent), scan every x<=X:
   E(x) = #{u<=v in S, v>=1, u+v<=x} - x ; report running max |E|, max |E|/(x^(1/3) log(x+2)), max |E|/x^(1/4),
   and the sum-free test: r(d)==1 for every positive d in S (only pair (0,d)). usage: pairerr S.bin X [extra_element] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); uint64_t X=strtoull(argv[2],0,10);
  fseek(f,0,SEEK_END); size_t n=ftell(f)/8; fseek(f,0,SEEK_SET);
  uint64_t*s=malloc((n+3)*8); size_t m=0; s[m++]=0; uint64_t*tmp=malloc(n*8); if(fread(tmp,8,n,f)!=n)return 2;
  for(size_t i=0;i<n;i++) if(tmp[i]!=0) s[m++]=tmp[i];
  if(argc>3){ uint64_t e=strtoull(argv[3],0,10); size_t i=m; while(s[i-1]>e){s[i]=s[i-1];i--;} s[i]=e; m++; fprintf(stderr,"inserted %llu\n",(unsigned long long)e);}
  for(size_t i=1;i<m;i++) if(s[i]<=s[i-1]){fprintf(stderr,"not increasing\n");return 2;}
  uint8_t*r=calloc(X+1,1); if(!r)return 4;
  for(size_t j=1;j<m && s[j]<=X;j++) for(size_t i=0;i<=j;i++){ uint64_t t=s[i]+s[j]; if(t>X)break; if(r[t]==255){fprintf(stderr,"overflow\n");return 5;} r[t]++; }
  /* sum-free */
  size_t viol=0, checked=0; uint64_t firstv=0;
  for(size_t j=1;j<m && s[j]<=X;j++){ checked++; if(r[s[j]]!=1){ if(!viol) firstv=s[j]; viol++; } }
  printf("sumfree_check: positive elements checked=%zu violations=%zu first=%llu\n",checked,viol,(unsigned long long)firstv);
  int64_t E=0, mx=0; double q3=0,q4=0; uint64_t at3=0,at4=0,atm=0; uint64_t next=10;
  for(uint64_t x=1;x<=X;x++){ E+= (int64_t)r[x]-1; int64_t ab=E<0?-E:E;
    if(ab>mx){mx=ab;atm=x;}
    double d3=ab/(cbrt((double)x)*log((double)x+2)); if(d3>q3){q3=d3;at3=x;}
    double d4=ab/pow((double)x,0.25); if(x>=100 && d4>q4){q4=d4;at4=x;}
    if(x==next){ printf("X=%llu E(X)=%lld max|E|=%lld@%llu max|E|/(x^1/3 log(x+2))=%.4f@%llu max|E|/x^1/4(x>=100)=%.3f@%llu\n",
       (unsigned long long)x,(long long)E,(long long)mx,(unsigned long long)atm,q3,(unsigned long long)at3,q4,(unsigned long long)at4); fflush(stdout); next*=10; } }
  return 0; }
