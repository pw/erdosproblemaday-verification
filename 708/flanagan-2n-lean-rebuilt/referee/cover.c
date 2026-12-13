// min |B| for given A, M over windows {K+1..K+M}; DP over demand-capped lattice of primes dividing prod A.
// usage: cover M mode args...   reads A from stdin (count then elements)
// mode "range K0 K1" : all K in [K0,K1);  mode "near X0 step cnt": windows containing X0+t*step (t<cnt), all offsets
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int np,pr[32],cap[32],rad[32],NS; long M;
int vp(long x,int p){int e=0;while(x%p==0){x/=p;e++;}return e;}
int *best,*nb; int bv[200000][12]; int nbv;
int solve(long K){
  nbv=0; for(long b=K+1;b<=K+M;b++){int any=0,v[32];for(int i=0;i<np;i++){int e=vp(b,pr[i]);v[i]=e>cap[i]?cap[i]:e;if(e)any=1;}if(any){memcpy(bv[nbv],v,sizeof(int)*np);nbv++;}}
  for(int s=0;s<NS;s++)best[s]=999;best[0]=0;
  for(int j=0;j<nbv;j++){memcpy(nb,best,NS*sizeof(int));
    for(int s=0;s<NS;s++)if(best[s]<999){int t=0,mul=1,r=s;for(int i=0;i<np;i++){int d=r%rad[i];r/=rad[i];d+=bv[j][i];if(d>cap[i])d=cap[i];t+=d*mul;mul*=rad[i];}if(best[s]+1<nb[t])nb[t]=best[s]+1;}
    memcpy(best,nb,NS*sizeof(int));}
  return best[NS-1];}
int main(int argc,char**argv){
  M=atol(argv[1]); int n; long A[64]; scanf("%d",&n); for(int i=0;i<n;i++)scanf("%ld",&A[i]);
  for(int i=0;i<n;i++){long x=A[i];for(long p=2;p*p<=x;p++)if(x%p==0){int f=-1;for(int k=0;k<np;k++)if(pr[k]==p)f=k;if(f<0){pr[np]=p;cap[np]=0;f=np++;}while(x%p==0){x/=p;cap[f]++;}}
    if(x>1){int f=-1;for(int k=0;k<np;k++)if(pr[k]==x)f=k;if(f<0){pr[np]=x;cap[np]=0;f=np++;}cap[f]++;}}
  NS=1;for(int i=0;i<np;i++){rad[i]=cap[i]+1;NS*=rad[i];}
  best=malloc(NS*sizeof(int));nb=malloc(NS*sizeof(int));
  fprintf(stderr,"n=%d primes=%d states=%d\n",n,np,NS);
  int worst=0;long wk=-1;long cntK=0;
  if(!strcmp(argv[2],"range")){long K0=atol(argv[3]),K1=atol(argv[4]);for(long K=K0;K<K1;K++){int r=solve(K);cntK++;if(r>worst){worst=r;wk=K;}}}
  else {long X0=atol(argv[3]),st=atol(argv[4]),c=atol(argv[5]);for(long t=0;t<c;t++){long X=X0+t*st;for(long o=0;o<M;o++){long K=X-1-o;if(K<0)continue;int r=solve(K);cntK++;if(r>worst){worst=r;wk=K;}}}}
  printf("n=%d M=%ld windows=%ld worst min|B|=%d at K=%ld\n",n,M,cntK,worst,wk);
  return 0;}
