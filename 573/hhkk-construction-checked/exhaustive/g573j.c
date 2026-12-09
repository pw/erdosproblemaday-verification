/* Exhaustive vertex-level check of the q = 659 (h = 1) graph of Howe–Huffman–Kohlmeyer–Kruer (Erdős #573),
   written by the erdos seat on 2026-12-09 from the manuscript's definitions only.
   For EVERY vertex u (no translation-invariance shortcut): mark N(u); walk all 2-paths u-w-x;
   x marked => triangle; x reached twice (x != u) => 4-cycle. Counts vertices and edges.
   Modes (argv[1]): 0 = the construction; 1 = NEG: drop the J-restriction on leaf edges (expect triangles);
   2 = NEG: R = all nonzero a (expect 4-cycles). argv[2] = thread count. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#define P 659
static int inv[P];
static int mode, nthreads;
static int M[47] = {1,14,15,24,31,41,43,44,46,47,50,53,57,63,73,80,83,85,91,108,118,128,136,139,
  145,156,173,185,190,194,196,198,207,210,214,223,225,232,262,274,286,296,299,302,304,323,325};
/* types: roots first, then for each mu: 7 B-types then 7 C-types */
static int ntypes, nroot;
static int tkind[2000], tval[2000], tmu[2000], tpar[2000]; /* kind 0 root,1 B,2 C; val = a or b or c; par = v or w */
static int *nbT[2000], *nbS[2000], deg[2000];
static long long nverts;
static int JMAX=10;
static int inJ(int t){ t%=P; if(t<0)t+=P; return t>=1 && t<=JMAX; }
static int pw(int b,int e){ long long r=1,x=b%P; while(e){ if(e&1) r=r*x%P; x=x*x%P; e>>=1;} return (int)r; }
static void addnb(int T,int T2,int s){ s%=P; if(s<0)s+=P; nbT[T][deg[T]]=T2; nbS[T][deg[T]]=s; deg[T]++; }
static long long tri_found=0, c4_found=0, edges2=0;
static pthread_mutex_t mu_lock=PTHREAD_MUTEX_INITIALIZER;
static void *work(void *arg){
  long id=(long)arg; unsigned char *cnt=calloc(nverts,1), *mark=calloc(nverts,1);
  long long tri=0,c4=0,e2=0;
  for(long long u=id; u<nverts; u+=nthreads){
    int T=u/P, x=u%P;
    for(int i=0;i<deg[T];i++){ long long w=(long long)nbT[T][i]*P+(x+nbS[T][i])%P; mark[w]=1; e2++; }
    for(int i=0;i<deg[T];i++){
      int T2=nbT[T][i], y=(x+nbS[T][i])%P;
      for(int j=0;j<deg[T2];j++){
        long long z=(long long)nbT[T2][j]*P+(y+nbS[T2][j])%P;
        if(z==u) continue;
        if(mark[z]) tri++;
        if(++cnt[z]==2) c4++;
      }
    }
    for(int i=0;i<deg[T];i++){ int T2=nbT[T][i], y=(x+nbS[T][i])%P; long long w=(long long)T2*P+y; mark[w]=0;
      for(int j=0;j<deg[T2];j++){ long long z=(long long)nbT[T2][j]*P+(y+nbS[T2][j])%P; cnt[z]=0; } }
  }
  pthread_mutex_lock(&mu_lock); tri_found+=tri; c4_found+=c4; edges2+=e2; pthread_mutex_unlock(&mu_lock);
  free(cnt); free(mark); return 0;
}
int main(int argc,char**argv){
  mode=atoi(argv[1]); nthreads=atoi(argv[2]); if(argc>3) JMAX=atoi(argv[3]);
  for(int a=1;a<P;a++) for(int b=1;b<P;b++) if(a*b%P==1) inv[a]=b;
  /* check the multiplicative partition: every nonzero residue = eps*mu*i uniquely */
  int seen[P]; memset(seen,0,sizeof seen);
  for(int k=0;k<47;k++){ if(pw(M[k],94)!=1){printf("FAIL mu^94 %d\n",M[k]);return 1;}
    for(int e=0;e<2;e++) for(int i=1;i<=7;i++){ int r=(int)((long long)(e?P-1:1)*M[k]%P*i%P); seen[r]++; } }
  for(int r=1;r<P;r++) if(seen[r]!=1){ printf("FAIL representation r=%d count=%d\n",r,seen[r]); return 1; }
  printf("partition: all 658 nonzero residues represented exactly once\n");
  ntypes=0;
  for(int a=1;a<P;a++){ int root = (mode==2) ? 1 : !inJ(inv[a]); if(root){ tkind[ntypes]=0; tval[ntypes]=a; ntypes++; } }
  nroot=ntypes;
  for(int k=0;k<47;k++){ int mu=M[k];
    for(int v=1;v<=7;v++){ tkind[ntypes]=1; tmu[ntypes]=mu; tpar[ntypes]=v; tval[ntypes]=inv[(mu*v)%P]; ntypes++; }
    for(int w=1;w<=7;w++){ tkind[ntypes]=2; tmu[ntypes]=mu; tpar[ntypes]=w; tval[ntypes]=(P-inv[(mu*w)%P])%P; ntypes++; } }
  /* slope sets of leaf types must be pairwise distinct values */
  int used[P]; memset(used,0,sizeof used);
  for(int T=nroot;T<ntypes;T++){ if(used[tval[T]]){printf("FAIL slope collision\n");return 1;} used[tval[T]]=1; }
  nverts=(long long)ntypes*P;
  for(int T=0;T<ntypes;T++){ nbT[T]=malloc(2000*sizeof(int)); nbS[T]=malloc(2000*sizeof(int)); deg[T]=0; }
  for(int T=0;T<ntypes;T++) for(int T2=0;T2<ntypes;T2++){
    int k1=tkind[T],k2=tkind[T2];
    if(k1==0 && k2!=0) addnb(T,T2,(long long)tval[T]*tval[T2]%P);           /* (a,x)~(d,x+ad) */
    else if(k1!=0 && k2==0) addnb(T,T2,P-(long long)tval[T2]*tval[T]%P);     /* (d,y)~(a,y-ad) */
    else if(k1==1 && k2==2 && tmu[T]==tmu[T2]){ int v=tpar[T],w=tpar[T2];
      if(mode==1 || inJ(v+w)) addnb(T,T2,(long long)tmu[T]*tval[T]%P*tval[T2]%P); } /* (b,y)~(c,y+mu b c) */
    else if(k1==2 && k2==1 && tmu[T]==tmu[T2]){ int w=tpar[T],v=tpar[T2];
      if(mode==1 || inJ(v+w)) addnb(T,T2,P-(long long)tmu[T]*tval[T2]%P*tval[T]%P); }
  }
  pthread_t th[64]; for(long i=0;i<nthreads;i++) pthread_create(&th[i],0,work,(void*)i);
  for(int i=0;i<nthreads;i++) pthread_join(th[i],0);
  long long q=P;
  long long T=0; for(int i=1;i<=7;i++) for(int j=1;j<=7;j++) if(i+j<=JMAX) T++;
  long long A=2*P-JMAX-1, B=(long long)(P-JMAX)*(P-1)+47*T;
  printf("JMAX %d T %lld: mode %d: types %d (roots %d) vertices %lld formula %lld\n",JMAX,T,mode,ntypes,nroot,nverts,A*q-q);
  printf("edges %lld formula %lld\n",edges2/2,B*q-(P-1)*q);
  printf("triangle 2-path hits %lld (=6x triangles), vertex pairs with >=2 common nbrs (ordered) %lld\n",tri_found,c4_found);
  printf(tri_found==0 && c4_found==0 ? "RESULT: no triangle, no 4-cycle\n" : "RESULT: SHORT CYCLES PRESENT\n");
  return 0;
}
