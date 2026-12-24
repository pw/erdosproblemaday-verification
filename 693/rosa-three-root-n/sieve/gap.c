#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
/* usage: gap k n0 n1 step : prints n, G_k(n) (internal gaps in [n,n^k]), Glast (gap from last element <= n^k to next element of untruncated set), ratio G/sqrt(n) */
int main(int argc,char**argv){int k=atoi(argv[1]);long n0=atol(argv[2]),n1=atol(argv[3]),st=atol(argv[4]);
 for(long n=n0;n<=n1;n+=st){ long top=1; for(int i=0;i<k;i++) top*=n; long L=top+2*n+2;
  unsigned char*m=calloc(L+1,1); for(long d=n+1;d<2*n;d++) for(long x=d;x<=L;x+=d) m[x]=1;
  long prev=-1,G=0,argG=0; for(long x=n;x<=top;x++) if(m[x]){ if(prev>=0 && x-prev>G){G=x-prev;argG=prev;} prev=x;}
  long nx=prev+1; while(!m[nx]) nx++; long Gl=nx-prev;
  printf("%ld %ld %ld %ld %.4f %.4f\n",n,G,argG,Gl,G/sqrt((double)n),(G>Gl?G:Gl)/sqrt((double)n)); fflush(stdout); free(m);} }
