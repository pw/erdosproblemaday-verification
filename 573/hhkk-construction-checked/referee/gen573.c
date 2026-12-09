/* R573: general-parameter version of the Howe-Huffman-Kohlmeyer-Kruer construction over GF(p^h),
   built at VERTEX level from the manuscript's adjacency rules, brute-force C3/C4 (codegree) check.
   usage: gen573 p h mode seed func starts
     mode 0 valid; 1 J misses one element of I; 2 I not a transversal; 3 keep ALL leaf pairs;
          4 H with -1 not in H (M = H); 5 valid but J chosen minimal (J = I)
     func 0 absolute trace, 1 random nonzero F_p-linear functional
     starts 0 = every vertex; 1 = every type at intercept 0 plus 3 random intercepts per type  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int p,h,q; static int *MUL,*ADD,*NEG,*INV,*FUN;
static uint64_t rs; static uint64_t rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int dig(int x,int i){for(int j=0;j<i;j++)x/=p;return x%p;}
static int pm(int a,int e){int r=1;while(e){if(e&1)r=MUL[r*q+a];a=MUL[a*q+a];e>>=1;}return r;}
static int fp_pow(int a,int e){long r=1,b=a%p;while(e){if(e&1)r=r*b%p;b=b*b%p;e>>=1;}return (int)r;}
/* types */
typedef struct{int part,slope,mu,v;} Type; static Type *T; static int nt;
static int inJ[4096];
static int keepf(int v,int w,int mode){ if(mode==3) return 1; return inJ[FUN[ADD[v*q+w]]]; }
static int mode;
/* neighbours of vertex (t,x) generated from the definition; returns count, fills out[] with ids t*q+y */
static int nbrs(int t,int x,int *out){
  int c=0; Type *A=&T[t];
  for(int u=0;u<nt;u++){ Type *B=&T[u];
    if(A->part==0 && B->part!=0){ out[c++]=u*q+ADD[x*q+MUL[A->slope*q+B->slope]]; }
    else if(A->part!=0 && B->part==0){ out[c++]=u*q+ADD[x*q+NEG[MUL[B->slope*q+A->slope]]]; }
    else if(A->part==1 && B->part==2 && A->mu==B->mu && keepf(A->v,B->v,mode)){
      int s=MUL[MUL[A->mu*q+A->slope]*q+B->slope]; out[c++]=u*q+ADD[x*q+s]; }
    else if(A->part==2 && B->part==1 && A->mu==B->mu && keepf(B->v,A->v,mode)){
      int s=MUL[MUL[B->mu*q+B->slope]*q+A->slope]; out[c++]=u*q+ADD[x*q+NEG[s]]; }
  }
  return c;
}
int main(int argc,char**argv){
  p=atoi(argv[1]);h=atoi(argv[2]);mode=atoi(argv[3]);rs=0x9E3779B97F4A7C15ULL^(uint64_t)atoll(argv[4])*2654435761ULL;
  int func=atoi(argv[5]),starts=atoi(argv[6]); for(int i=0;i<20;i++)rnd();
  q=1;for(int i=0;i<h;i++)q*=p;
  /* irreducible monic f of degree h (h<=3: irreducible iff no root); coefficients f0..f_{h-1} */
  int f[4]={0,0,0,1};
  if(h>1){ for(;;){ for(int i=0;i<h;i++)f[i]=rnd()%p; f[h]=1; int root=0;
      for(int r=0;r<p&&!root;r++){long s=0,pw=1;for(int i=0;i<=h;i++){s=(s+f[i]*pw)%p;pw=pw*r%p;} if(s==0)root=1;}
      if(!root)break; } }
  MUL=malloc(sizeof(int)*q*q);ADD=malloc(sizeof(int)*q*q);NEG=malloc(sizeof(int)*q);INV=malloc(sizeof(int)*q);FUN=malloc(sizeof(int)*q);
  for(int a=0;a<q;a++)for(int b=0;b<q;b++){ int pr[7]={0}; int ad=0,pw=1;
    for(int i=0;i<h;i++){ ad+=((dig(a,i)+dig(b,i))%p)*pw; pw*=p; for(int j=0;j<h;j++) pr[i+j]=(pr[i+j]+dig(a,i)*dig(b,j))%p; }
    for(int d=2*h-2;d>=h;d--){ int c=pr[d]; if(!c)continue; for(int i=0;i<=h;i++) pr[d-h+i]=((pr[d-h+i]-c*f[i])%p+p)%p; }
    int m=0;pw=1;for(int i=0;i<h;i++){m+=pr[i]*pw;pw*=p;} MUL[a*q+b]=m; ADD[a*q+b]=ad; }
  for(int a=0;a<q;a++){ for(int b=0;b<q;b++) if(ADD[a*q+b]==0){NEG[a]=b;break;} INV[a]=-1; if(a) for(int b=1;b<q;b++) if(MUL[a*q+b]==1){INV[a]=b;break;} }
  for(int a=1;a<q;a++) if(INV[a]<0){printf("FIELD ERROR no inverse\n");return 2;}
  /* sanity: field axioms on random triples */
  for(int k=0;k<20000;k++){int a=rnd()%q,b=rnd()%q,c=rnd()%q; if(MUL[a*q+ADD[b*q+c]]!=ADD[MUL[a*q+b]*q+MUL[a*q+c]]||MUL[MUL[a*q+b]*q+c]!=MUL[a*q+MUL[b*q+c]]||MUL[a*q+b]!=MUL[b*q+a]){printf("FIELD ERROR axioms\n");return 2;}}
  int coef[3]={0,0,0};
  if(func==0){ for(int x=0;x<q;x++){ int s=0,y=x; for(int j=0;j<h;j++){ s=ADD[s*q+y]; y=pm(y,p);} if(s>=p){printf("TRACE NOT IN F_p\n");return 2;} FUN[x]=s; } }
  else { do{for(int i=0;i<h;i++)coef[i]=rnd()%p;}while(!coef[0]&&!coef[1]&&!coef[2]);
         for(int x=0;x<q;x++){long s=0;for(int i=0;i<h;i++)s+=coef[i]*dig(x,i);FUN[x]=s%p;} }
  /* F_p-linearity of FUN, and F_p embedded as constants 0..p-1 */
  for(int k=0;k<20000;k++){int a=rnd()%q,b=rnd()%q,m=rnd()%p; if(FUN[ADD[a*q+b]]!=(FUN[a]+FUN[b])%p||FUN[MUL[m*q+a]]!=m*FUN[a]%p){printf("FUNCTIONAL NOT LINEAR\n");return 2;}}
  int fib[64]={0}; for(int x=0;x<q;x++)fib[FUN[x]]++; for(int i=0;i<p;i++) if(fib[i]!=q/p){printf("FIBRES NOT UNIFORM\n");return 2;}
  /* subgroup H of index k */
  int divs[64],nd=0; for(int k=1;k<p-1;k++) if((p-1)%k==0){ int hs=(p-1)/k; if(mode==4 ? (hs%2==1 && hs>1) : (hs%2==0)) divs[nd++]=k; }
  if(nd==0){printf("SKIP no suitable index\n");return 0;}
  int k=divs[rnd()%nd], hs=(p-1)/k; int inH[64]={0}; for(int x=1;x<p;x++) inH[x]=(fp_pow(x,hs)==1);
  int I[64],nI=0, cos_used[64]={0};
  for(int x=1;x<p;x++){ int cid=fp_pow(x,hs); if(!cos_used[cid]){ /* random rep of coset of x */
      int reps[64],nr=0; for(int y=1;y<p;y++) if(fp_pow(y,hs)==cid) reps[nr++]=y; I[nI++]=reps[rnd()%nr]; cos_used[cid]=1; } }
  if(mode==2 && nI>=2){ /* replace I[1] by a different element of I[0]'s coset (needs |H|>=2) */
    int y; do{ y=1+rnd()%(p-1);}while(fp_pow(y,hs)!=fp_pow(I[0],hs) || y==I[0]); I[1]=y; }
  int Mv[64],nM=0;
  if(mode==4){ for(int x=1;x<p;x++) if(inH[x]) Mv[nM++]=x; }
  else { int seen[64]={0}; for(int x=1;x<p;x++) if(inH[x]&&!seen[x]){ seen[x]=seen[p-x]=1; Mv[nM++]=(rnd()&1)?x:p-x; } }
  memset(inJ,0,sizeof inJ); for(int i=0;i<nI;i++) inJ[I[i]]=1;
  if(mode!=5){ int rho=rnd()%100; for(int x=1;x<p;x++) if(!inJ[x] && (int)(rnd()%100)<rho) inJ[x]=1; }
  if(mode==1){ inJ[I[rnd()%nI]]=0; }
  int nJ=0; for(int x=1;x<p;x++) nJ+=inJ[x];
  /* types */
  T=malloc(sizeof(Type)*(3*q+10)); nt=0;
  for(int a=1;a<q;a++) if(!inJ[FUN[INV[a]]]) T[nt++]=(Type){0,a,-1,-1};
  int nR=nt;
  int inI[64]={0}; for(int i=0;i<nI;i++) inI[I[i]]=1;
  for(int m=0;m<nM;m++) for(int v=1;v<q;v++) if(inI[FUN[v]]){ int mu=Mv[m];
      T[nt++]=(Type){1,INV[MUL[mu*q+v]],mu,v}; T[nt++]=(Type){2,NEG[INV[MUL[mu*q+v]]],mu,v}; }
  long nv=(long)nt*q;
  /* edge count from the formula and from vertex-level degrees */
  long nL=nt-nR, keptpairs=0; for(int t=nR;t<nt;t++) if(T[t].part==1) for(int u=nR;u<nt;u++) if(T[u].part==2&&T[u].mu==T[t].mu&&keepf(T[t].v,T[u].v,mode)) keptpairs++;
  long eform=(long)q*nR*nL + (long)q*keptpairs;
  int *buf=malloc(sizeof(int)*(nt+5)), *buf2=malloc(sizeof(int)*(nt+5));
  long degsum=0; for(int t=0;t<nt;t++) degsum+=(long)q*nbrs(t,0,buf);  /* degree independent of x by construction; spot-check below */
  for(int k2=0;k2<200;k2++){int t=rnd()%nt,x=rnd()%q; if(nbrs(t,x,buf)!=nbrs(t,0,buf2)){printf("DEGREE VARIES\n");return 2;}}
  /* symmetry spot check */
  for(int k2=0;k2<300;k2++){int t=rnd()%nt,x=rnd()%q,c=nbrs(t,x,buf); for(int i=0;i<c;i++){int c2=nbrs(buf[i]/q,buf[i]%q,buf2),f2=0; for(int j=0;j<c2;j++) if(buf2[j]==t*q+x)f2=1; if(!f2){printf("ASYMMETRIC\n");return 2;}}}
  /* codegree brute force */
  int *mark=calloc(nv,sizeof(int)), *via=malloc(sizeof(int)*nv); int stamp=0; long checked=0,tri=0,c4=0; char wit[256]="";
  int **adj=malloc(sizeof(int*)*nt); /* cache neighbour lists at x=0 per type is NOT used: neighbours recomputed per vertex */
  (void)adj;
  for(long sv=0; sv<nv; sv++){
    int t=sv/q, x=sv%q;
    if(starts==1){ /* intercept 0 + 3 random intercepts per type */
      if(x!=0 && (rnd()%q)>=3) continue; }
    if(starts==2 && x!=0) continue;
    checked++; stamp+=2; int u=t*q+x;
    int c=nbrs(t,x,buf); for(int i=0;i<c;i++) mark[buf[i]]=stamp;          /* stamp = neighbour of u */
    for(int i=0;i<c;i++){ int w=buf[i]; int c2=nbrs(w/q,w%q,buf2);
      for(int j=0;j<c2;j++){ int z=buf2[j]; if(z==u)continue;
        if(mark[z]==stamp){ if(!tri) snprintf(wit,256,"TRI %d %d %d",u,w,z); tri++; }
        else if(mark[z]==stamp+1){ if(!c4 && !tri) snprintf(wit,256,"C4 u=%d via %d and %d to %d",u,via[z],w,z); c4++; }
        else { mark[z]=stamp+1; via[z]=w; } } }
  }
  printf("p=%d h=%d q=%d mode=%d func=%s idx=%d |H|=%d I={",p,h,q,mode,func?"rand":"trace",k,hs);
  for(int i=0;i<nI;i++)printf("%d%s",I[i],i+1<nI?",":""); printf("} |M|=%d |J|=%d roots=%d leaftypes=%ld types=%d n=%ld (formula %ld) e=%ld (formula %ld) kept=%ld starts=%ld C3hits=%ld C4hits=%ld %s\n",
    nM,nJ,nR,nL,nt,nv,(long)q*nt,degsum/2,eform,keptpairs,checked,tri,c4,wit);
  int okcounts = (degsum%2==0) && degsum/2==eform && nR==(p-nJ)*(q/p)-1 && (mode==4 || nL==2L*nM*nI*(q/p));
  printf("PARAMS %d %d %d %d %d %d %d %d %d %d |",p,h,f[0],f[1],f[2],func,coef[0],coef[1],coef[2],mode);
  for(int i=0;i<nI;i++)printf(" %d",I[i]); printf(" |"); for(int i=0;i<nM;i++)printf(" %d",Mv[i]); printf(" |"); for(int x=1;x<p;x++) if(inJ[x]) printf(" %d",x); printf("\n");
  printf("RESULT %s counts=%s\n", (tri||c4)?"CYCLE_FOUND":"CLEAN", okcounts?"OK":"MISMATCH");
  return 0;
}
