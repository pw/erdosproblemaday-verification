/* R159 own checker: C4-freeness via common-neighbour counts, exact alpha via
   max clique on the complement (Tomita-Seki style greedy-colouring bound).
   Input: n, then n lines of 0/1 chars. n <= 128. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int n; static u128 adj[128], cadj[128];
static int pc(u128 x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}
static int ctz(u128 x){unsigned long long lo=(unsigned long long)x; if(lo) return __builtin_ctzll(lo); return 64+__builtin_ctzll((unsigned long long)(x>>64));}
#define BIT(i) (((u128)1)<<(i))
static int best=0; static int cur[128], bestset[128]; static long long nodes=0;
static int order[128];
static void expand(u128 P, int depth){
  nodes++;
  /* greedy colouring of P in fixed order -> colour classes; vertices sorted by colour */
  int verts[128], col[128], cnt=0; u128 U=P; int c=0;
  while(U){ c++; u128 Q=U; while(Q){ int best_i=-1; /* pick by global order */
      for(int k=0;k<n;k++){int v=order[k]; if(Q&BIT(v)){best_i=v;break;}}
      int v=best_i; U&=~BIT(v); Q&=~BIT(v); Q&=~cadj[v]; verts[cnt]=v; col[cnt]=c; cnt++; } }
  for(int k=cnt-1;k>=0;k--){
    if(depth+col[k]<=best) return;
    int v=verts[k]; cur[depth]=v;
    u128 NP=P&cadj[v];
    if(!NP){ if(depth+1>best){best=depth+1; memcpy(bestset,cur,sizeof(int)*(depth+1));} }
    else expand(NP, depth+1);
    P&=~BIT(v);
  }
}
int main(int argc,char**argv){
  if(scanf("%d",&n)!=1||n>128||n<1){fprintf(stderr,"bad n\n");return 2;}
  char buf[256];
  for(int i=0;i<n;i++){ if(scanf("%255s",buf)!=1||(int)strlen(buf)!=n){fprintf(stderr,"bad row %d\n",i);return 2;}
    adj[i]=0; for(int j=0;j<n;j++){ if(buf[j]=='1') adj[i]|=BIT(j); else if(buf[j]!='0'){fprintf(stderr,"bad char\n");return 2;} } }
  int ok=1, e=0, dmin=999, dmax=0, maxcn=0, viol=0;
  for(int i=0;i<n;i++){ if(adj[i]&BIT(i)){printf("LOOP at %d\n",i);ok=0;}
    for(int j=0;j<n;j++) if(((adj[i]>>j)&1)!=((adj[j]>>i)&1)){ok=0;}
    int d=pc(adj[i]); e+=d; if(d<dmin)dmin=d; if(d>dmax)dmax=d; }
  e/=2;
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ int c=pc(adj[i]&adj[j]); if(c>maxcn)maxcn=c; if(c>=2)viol++; }
  int tri=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]&BIT(j)) tri+=pc(adj[i]&adj[j]&~((BIT(j+1))-1)&~(u128)0);
  /* tri counts each triangle once (k>j) */
  u128 all = (n==128)? ~(u128)0 : (BIT(n)-1);
  for(int i=0;i<n;i++) cadj[i]=(~adj[i])&all&~BIT(i);
  /* order: descending complement degree (=ascending G degree) */
  for(int i=0;i<n;i++) order[i]=i;
  for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) if(pc(cadj[order[b]])>pc(cadj[order[a]])){int t=order[a];order[a]=order[b];order[b]=t;}
  expand(all,0);
  /* verify the independent set */
  u128 S=0; for(int k=0;k<best;k++) S|=BIT(bestset[k]);
  int indep=1; for(int k=0;k<best;k++) if(adj[bestset[k]]&S) indep=0;
  printf("n=%d edges=%d deg=[%d,%d] symmetric_noloops=%d triangles=%d max_common_nbrs=%d pairs_with_>=2_common=%d C4free=%s\n",
     n,e,dmin,dmax,ok,tri,maxcn,viol,(viol==0?"YES":"NO"));
  printf("alpha=%d (nodes=%lld) witness_independent=%s set:",best,nodes,indep?"YES":"NO");
  for(int k=0;k<best;k++) printf(" %d",bestset[k]); printf("\n");
  return 0;
}
