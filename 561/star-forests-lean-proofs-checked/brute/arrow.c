// Exhaustive check of the star-forest size Ramsey formula (Erdos #561). Independent of any Lean proof.
// Modes:
//   lower PAIRS GRAPHS   : per pair (F,G), count graphs in GRAPHS (graph6) that arrow (F,G)
//   upper PAIRS          : per pair, build BEFRS construction, check it arrows (all 2^L colourings)
//   selftest SEED N      : routine A (Hall/centres) vs routine B (brute-force injective maps) on random graphs
//   hand                 : hand-made containment tests
// Compile with -DMUT=1 (leaves may coincide with centres) or -DMUT=2 (Hall only per-star) for mutants.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
#define MAXS 16
#ifdef PERM
#define PERMF(k,m) (((k)*0x9E3779B1ULL)&((1ULL<<(m))-1))
#else
#define PERMF(k,m) (k)
#endif
#ifndef MUT
#define MUT 0
#endif
typedef struct { int s; int n[MAXS]; } Forest;
static inline int pc(u64 x){ return __builtin_popcountll(x); }

// ---------- Routine A: choose centres, then Hall's condition for leaf assignment ----------
static u64 un_[1<<MAXS]; static int sm_[1<<MAXS];
static int hall_ok(const u64*adj,const Forest*F,const int*cent,int k,u64 C){
  un_[0]=0; sm_[0]=0;
  for(int S=1;S<(1<<k);S++){
    int low=__builtin_ctz(S), rest=S&(S-1);
#if MUT==2
    if(rest) continue;
#endif
#if MUT==1
    un_[S]=un_[rest]|adj[cent[low]];
#else
    un_[S]=un_[rest]|(adj[cent[low]]&~C);
#endif
    sm_[S]=sm_[rest]+F->n[low];
    if(pc(un_[S])<sm_[S]) return 0;
  }
  return 1;
}
typedef struct { const u64*adj; int V; const Forest*F; int cent[MAXS]; } Ctx;
static int dfs(Ctx*x,int i,u64 C){
  const Forest*F=x->F;
  if(i==F->s) return hall_ok(x->adj,F,x->cent,F->s,C);
  int start=(i>0&&F->n[i]==F->n[i-1])? x->cent[i-1]+1:0;
  for(int c=start;c<x->V;c++){
    if((C>>c)&1) continue;
    if(pc(x->adj[c])<F->n[i]) continue;
    x->cent[i]=c; u64 C2=C|(1ULL<<c);
    if(i+1<=6){ if(!hall_ok(x->adj,F,x->cent,i+1,C2)) continue; }
    else {
      u64 u=0; int tot=0, bad=0;
      for(int j=0;j<=i;j++){ u|=x->adj[x->cent[j]]&~C2; tot+=F->n[j]; if(pc(x->adj[x->cent[j]]&~C2)<F->n[j]) bad=1; }
      if(bad||pc(u)<tot) continue;
    }
    if(dfs(x,i+1,C2)) return 1;
  }
  return 0;
}
static int containsA(const u64*adj,int V,const Forest*F){
  Ctx x; x.adj=adj; x.V=V; x.F=F; return dfs(&x,0,0);
}
// ---------- Routine B: brute force over injective maps of the explicit forest ----------
static int B_nv, B_par[64], B_img[64], B_V; static const u64*B_adj;
static int bt(int p,u64 used){
  if(p==B_nv) return 1;
  for(int h=0;h<B_V;h++){
    if((used>>h)&1) continue;
    if(B_par[p]>=0 && !((B_adj[B_img[B_par[p]]]>>h)&1)) continue;
    B_img[p]=h; if(bt(p+1,used|(1ULL<<h))) return 1;
  }
  return 0;
}
static int containsB(const u64*adj,int V,const Forest*F){
  B_nv=0; for(int i=0;i<F->s;i++){ int cp=B_nv; B_par[B_nv++]=-1; for(int j=0;j<F->n[i];j++) B_par[B_nv++]=cp; }
  B_adj=adj; B_V=V; return bt(0,0);
}
// ---------- helpers ----------
static int parse_forest(char**p,Forest*F){ // "s n1 .. ns"
  int k; if(sscanf(*p,"%d%n",&F->s,&k)!=1) return 0; *p+=k;
  for(int i=0;i<F->s;i++){ sscanf(*p,"%d%n",&F->n[i],&k); *p+=k; }
  return 1;
}
static int formulaL(const Forest*F,const Forest*G,int*l){ // l[k], k=2..s+t
  int L=0;
  for(int k=2;k<=F->s+G->s;k++){ int mx=0;
    for(int i=1;i<=F->s;i++){ int j=k-i; if(j<1||j>G->s) continue; int v=F->n[i-1]+G->n[j-1]-1; if(v>mx) mx=v; }
    l[k]=mx; L+=mx; }
  return L;
}
typedef struct { int V,m; unsigned char a[32],b[32]; } Graph;
static int parse_g6(const char*s,Graph*g){
  int n=s[0]-63; g->V=n; g->m=0; int bit=0; const char*p=s+1; int cur=0,left=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){
    if(left==0){ cur=*p++-63; left=6; }
    int b=(cur>>(left-1))&1; left--; (void)bit;
    if(b){ if(g->m>=32) return 0; g->a[g->m]=i; g->b[g->m]=j; g->m++; }
  }
  return 1;
}
// does colouring `mask` (bit=red) of graph g avoid red F and blue G ?
static int good(const Graph*g,u64 mask,const Forest*F,const Forest*G){
  u64 R[64],B[64]; for(int v=0;v<g->V;v++){R[v]=0;B[v]=0;}
  for(int e=0;e<g->m;e++){ int a=g->a[e],b=g->b[e];
    if((mask>>e)&1){R[a]|=1ULL<<b;R[b]|=1ULL<<a;} else {B[a]|=1ULL<<b;B[b]|=1ULL<<a;} }
  if(containsA(R,g->V,F)) return 0;
  if(containsA(B,g->V,G)) return 0;
  return 1;
}
// returns 1 if g arrows (F,G)
static int arrows(const Graph*g,const Forest*F,const Forest*G,u64*ngood){
  u64 cnt=0; 
  for(u64 k=0;k<(1ULL<<g->m);k++){ u64 mask=PERMF(k,g->m); if(good(g,mask,F,G)){ cnt++; if(!ngood) {return 0;} } }
  if(ngood) *ngood=cnt;
  return cnt==0;
}
int main(int argc,char**argv){
  if(argc<2) return 2;
  if(!strcmp(argv[1],"lower")){
    FILE*pf=fopen(argv[2],"r"),*gf=fopen(argv[3],"r"); if(!pf||!gf) return 2;
    static Graph gs[400000]; static char names[400000][48]; int ng=0; char line[256];
    while(fgets(line,sizeof line,gf)){ line[strcspn(line,"\r\n")]=0; if(!line[0]) continue;
      if(!parse_g6(line,&gs[ng])){fprintf(stderr,"bad g6\n");return 2;} strncpy(names[ng],line,47); ng++; }
    while(fgets(line,sizeof line,pf)){
      char*p=line; Forest F,G; if(!parse_forest(&p,&F)||!parse_forest(&p,&G)) continue;
      long arrowing=0; int first=-1;
      for(int i=0;i<ng;i++) if(arrows(&gs[i],&F,&G,NULL)){ arrowing++; if(first<0) first=i; }
      line[strcspn(line,"\r\n")]=0;
      printf("%s | graphs=%d arrowing=%ld first=%s\n",line,ng,arrowing,first>=0?names[first]:"-");
    }
    return 0;
  }
  if(!strcmp(argv[1],"upper")){
    FILE*pf=fopen(argv[2],"r"); char line[256];
    while(fgets(line,sizeof line,pf)){
      char*p=line; Forest F,G; if(!parse_forest(&p,&F)||!parse_forest(&p,&G)) continue;
      int l[64]; int L=formulaL(&F,&G,l);
      Graph g; g.V=0; g.m=0;
      for(int k=2;k<=F.s+G.s;k++){ int c=g.V++; for(int j=0;j<l[k];j++){ g.a[g.m]=c; g.b[g.m]=g.V++; g.m++; } }
      u64 ngood; int arr=arrows(&g,&F,&G,&ngood);
      line[strcspn(line,"\r\n")]=0;
      printf("%s | L=%d edges=%d V=%d arrows=%d goodcolourings=%llu\n",line,L,g.m,g.V,arr,(unsigned long long)ngood);
    }
    return 0;
  }
  if(!strcmp(argv[1],"selftest")){
    srand(atoi(argv[2])); long N=atol(argv[3]); long dis=0,pos=0,neg=0;
    for(long t=0;t<N;t++){
      int V=4+rand()%7; double pr=(double[]){0.1,0.15,0.2,0.3,0.45}[rand()%5];
      u64 adj[16]={0};
      for(int i=0;i<V;i++)for(int j=i+1;j<V;j++) if(rand()/(double)RAND_MAX<pr){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;}
      Forest F; F.s=1+rand()%3; int tot=0;
      for(int i=0;i<F.s;i++){ F.n[i]=1+rand()%4; }
      for(int i=0;i<F.s;i++)for(int j=i+1;j<F.s;j++) if(F.n[j]>F.n[i]){int x=F.n[i];F.n[i]=F.n[j];F.n[j]=x;}
      for(int i=0;i<F.s;i++) tot+=F.n[i]+1;
      if(tot>V) { t--; continue; } // keep some impossible cases but not hopeless ones
      int a=containsA(adj,V,&F), b=containsB(adj,V,&F);
      if(a!=b){ dis++; if(dis<5){ printf("DISAGREE V=%d s=%d n=",V,F.s); for(int i=0;i<F.s;i++)printf("%d,",F.n[i]); printf(" A=%d B=%d\n",a,b);} }
      if(b) pos++; else neg++;
    }
    printf("selftest trials=%ld positives=%ld negatives=%ld disagreements=%ld\n",N,pos,neg,dis); return 0;
  }
  if(!strcmp(argv[1],"hand")){
    // K_{2,3}: contains K_{1,3}+... but NOT 2K_{1,2} (needs 6 vertices); K_{2,4} contains 2K_{1,2}; P4 has no 2K_{1,1}... wait it does (2 disjoint edges)
    struct { const char*name; int V; int edges[20][2]; int ne; Forest F; int expect; } T[]={
     {"K23 vs (2,2)",5,{{0,2},{0,3},{0,4},{1,2},{1,3},{1,4}},6,{2,{2,2}},0},
     {"K24 vs (2,2)",6,{{0,2},{0,3},{0,4},{0,5},{1,2},{1,3},{1,4},{1,5}},8,{2,{2,2}},1},
     {"K23 vs (3,1)",5,{{0,2},{0,3},{0,4},{1,2},{1,3},{1,4}},6,{2,{3,1}},0}, // needs 6 vertices
     {"K24 vs (3,1)",6,{{0,2},{0,3},{0,4},{0,5},{1,2},{1,3},{1,4},{1,5}},8,{2,{3,1}},1},
     {"K13 vs (2,2)",4,{{0,1},{0,2},{0,3}},3,{2,{2,2}},0},
     {"P4 vs (1,1)",4,{{0,1},{1,2},{2,3}},3,{2,{1,1}},1},
     {"P3 vs (1,1)",3,{{0,1},{1,2}},2,{2,{1,1}},0},
     {"C5 vs (2,1)",5,{{0,1},{1,2},{2,3},{3,4},{4,0}},5,{2,{2,1}},1},
     {"C5 vs (2,2)",5,{{0,1},{1,2},{2,3},{3,4},{4,0}},5,{2,{2,2}},0},
     {"star K13 + K12 disjoint vs (3,2)",7,{{0,1},{0,2},{0,3},{4,5},{4,6}},5,{2,{3,2}},1},
     {"K14 vs (2,1) (leaf cannot be 2nd centre)",5,{{0,1},{0,2},{0,3},{0,4}},4,{2,{2,1}},0},
    };
    int bad=0;
    for(unsigned k=0;k<sizeof T/sizeof T[0];k++){
      u64 adj[16]={0}; for(int e=0;e<T[k].ne;e++){int a=T[k].edges[e][0],b=T[k].edges[e][1];adj[a]|=1ULL<<b;adj[b]|=1ULL<<a;}
      int a=containsA(adj,T[k].V,&T[k].F), b=containsB(adj,T[k].V,&T[k].F);
      printf("%-45s expect=%d A=%d B=%d %s\n",T[k].name,T[k].expect,a,b,(a==T[k].expect&&b==T[k].expect)?"ok":"WRONG");
      if(a!=T[k].expect||b!=T[k].expect) bad++;
    }
    printf("hand: %d wrong\n",bad); return bad!=0;
  }
  return 2;
}
