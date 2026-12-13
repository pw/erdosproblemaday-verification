// Exhaustive check of: for all A subset [1..M], all K: min |B|, B subset {K+1..K+M}, prod A | prod B, is <= 2|A|.
// Capped-exponent lattice DP; K ranges over a full period P = prod p^{v_p(M!)}.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int M,np,pr[8],cap[8],rad[8],NS;
int vp(long x,int p){int e=0;while(x%p==0){x/=p;e++;}return e;}
int enc(int*v){int s=0;for(int i=np-1;i>=0;i--)s=s*rad[i]+v[i];return s;}
void dec(int s,int*v){for(int i=0;i<np;i++){v[i]=s%rad[i];s/=rad[i];}}
int main(int argc,char**argv){
  M=atoi(argv[1]);
  for(int p=2;p<=M;p++){int ok=1;for(int q=2;q*q<=p;q++)if(p%q==0)ok=0;if(ok){pr[np]=p;int c=0;for(int a=1;a<=M;a++)c+=vp(a,p);cap[np]=c;rad[np]=c+1;np++;}}
  NS=1;long P=1;for(int i=0;i<np;i++){NS*=rad[i];for(int j=0;j<cap[i];j++)P*=pr[i];}
  printf("M=%d primes=%d states=%d period=%ld\n",M,np,NS,P);
  int *nmin=malloc(NS*sizeof(int));for(int s=0;s<NS;s++)nmin[s]=99;
  int *used=calloc(NS,sizeof(int));
  // FC-style: A with all a>=2 and max A = M: per state, min n (fc_nmin) -- worst-case g needs max over A of worst[D]; store per state list of n (bitmask)
  int *fcmask=calloc(NS,sizeof(int));
  for(int m=0;m<(1<<M);m++){int v[8]={0},n=0,mx=0,has1=0;for(int a=1;a<=M;a++)if(m>>(a-1)&1){n++;mx=a;if(a==1)has1=1;for(int i=0;i<np;i++)v[i]+=vp(a,pr[i]);}
    int s=enc(v);if(n<nmin[s])nmin[s]=n;used[s]=1; if(!has1&&mx==M&&n>0)fcmask[s]|=1<<n;}
  int *best=malloc(NS*sizeof(int)),*nb=malloc(NS*sizeof(int)),*worst=calloc(NS,sizeof(int));long *wK=calloc(NS,sizeof(long));
  int bv[16][8],cnt[8];
  for(long K=0;K<P;K++){
    for(int j=0;j<M;j++){long b=K+1+j;for(int i=0;i<np;i++){int e=vp(b,pr[i]);bv[j][i]=e>cap[i]?cap[i]:e;}}
    for(int s=0;s<NS;s++)best[s]=99;best[0]=0;
    for(int j=0;j<M;j++){memcpy(nb,best,NS*sizeof(int));int v[8];
      for(int s=0;s<NS;s++)if(best[s]<99){dec(s,v);for(int i=0;i<np;i++){v[i]+=bv[j][i];if(v[i]>cap[i])v[i]=cap[i];}int t=enc(v);if(best[s]+1<nb[t])nb[t]=best[s]+1;}
      memcpy(best,nb,NS*sizeof(int));}
    // superset closure: best_ge[D]=min_{s>=D} best[s]
    int stride=1;for(int i=0;i<np;i++){for(int s=NS-1;s>=0;s--){int d=(s/stride)%rad[i];if(d<cap[i]){int t=s+stride;if(best[t]<best[s])best[s]=best[t];}}stride*=rad[i];}
    for(int s=0;s<NS;s++)if(used[s]&&best[s]>worst[s]){worst[s]=best[s];wK[s]=K;}
  }
  int viol=0,maxexc=-99,viol_n1=0;int fcg[16]={0};long fck[16];int fcs[16];
  for(int s=0;s<NS;s++)if(used[s]){if(worst[s]>2*nmin[s]){viol++;}if(worst[s]-nmin[s]>maxexc)maxexc=worst[s]-nmin[s];if(worst[s]>nmin[s]+1)viol_n1++;
    for(int n=1;n<=M;n++)if(fcmask[s]>>n&1)if(worst[s]>fcg[n]){fcg[n]=worst[s];fck[n]=wK[s];fcs[n]=s;}}
  printf("strong-claim violations (worst>2*nmin): %d ; demand states needing >|A|+1: %d ; max(worst-nmin)=%d\n",viol,viol_n1,maxexc);
  for(int n=1;n<=M;n++)if(fcg[n]){int v[8];dec(fcs[n],v);printf(" maxA=M=%d n=%d: worst min|B|=%d at K=%ld demand(",M,n,fcg[n],fck[n]);for(int i=0;i<np;i++)printf("%d^%d ",pr[i],v[i]);printf(")\n");}
  // print one example needing > nmin+1
  for(int s=0;s<NS;s++)if(used[s]&&worst[s]>nmin[s]+1){int v[8];dec(s,v);printf("example: nmin=%d worst=%d K=%ld demand(",nmin[s],worst[s],wK[s]);for(int i=0;i<np;i++)printf("%d^%d ",pr[i],v[i]);printf(")\n");break;}
  return 0;}
