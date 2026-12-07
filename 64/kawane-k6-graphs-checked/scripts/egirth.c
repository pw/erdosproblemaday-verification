// egirth.c — label-free certificate that a graph has no cycle of length 2^j (2<=j<=K).
// Input (stdin): "n m" then m lines "u v" (0-based). Args: K T [CMAX]
//  1. g(e) = 1 + dist_{G-e}(u,v) for every edge e=uv (shortest cycle through e; BFS, exact).
//  2. E_long = {e : g(e) > T}, E_short = rest; components of (V, E_short).
//  3. every simple cycle using only E_short edges lies in one component: enumerate ALL its cycle lengths
//     exactly (DFS) when the component has <= CMAX vertices (else INCONCLUSIVE).
//  4. every cycle using an E_long edge e has length >= g(e) >= minLong.
//  Verdict: FOUND L (a real cycle of a forbidden length L exists: some g(e)==L or an internal cycle of length L)
//           CERTIFIED (internal lengths avoid {4..2^K} and minLong > 2^K) / INCONCLUSIVE.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,m,*eu,*ev,*off,*nb,*ne,*g,*par;
static int find(int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;}
// cycle enumeration inside a component (edges with flag short)
static int *inC,*onp,s0,found[4096],LMAX;
static long long steps;
static void dfs(int v,int len){steps++;
  for(int k=off[v];k<off[v+1];k++){int e=ne[k]; if(g[e]>LMAX) continue; int w=nb[k];
    if(!inC[w]) continue;
    if(w==s0){ if(len>=2) found[len+1]=1; continue;}
    if(w<s0||onp[w]) continue;
    onp[w]=1; dfs(w,len+1); onp[w]=0;}}
int main(int argc,char**argv){
  int K=atoi(argv[1]), T=atoi(argv[2]), CMAX=argc>3?atoi(argv[3]):40; LMAX=T;
  if(scanf("%d %d",&n,&m)!=2) return 2;
  eu=malloc(m*sizeof(int)); ev=malloc(m*sizeof(int)); int *deg=calloc(n,sizeof(int));
  for(int i=0;i<m;i++){ if(scanf("%d %d",&eu[i],&ev[i])!=2) return 2;
    if(eu[i]<0||eu[i]>=n||ev[i]<0||ev[i]>=n||eu[i]==ev[i]){fprintf(stderr,"bad edge %d\n",i);return 2;} deg[eu[i]]++;deg[ev[i]]++;}
  off=calloc(n+1,sizeof(int)); for(int i=0;i<n;i++) off[i+1]=off[i]+deg[i];
  nb=malloc(2*m*sizeof(int)); ne=malloc(2*m*sizeof(int)); int *fill=calloc(n,sizeof(int));
  for(int i=0;i<m;i++){int a=eu[i],b=ev[i]; nb[off[a]+fill[a]]=b; ne[off[a]+fill[a]++]=i; nb[off[b]+fill[b]]=a; ne[off[b]+fill[b]++]=i;}
  // simple-graph check
  long long dup=0; for(int v=0;v<n;v++) for(int a=off[v];a<off[v+1];a++) for(int b=a+1;b<off[v+1];b++) if(nb[a]==nb[b]) dup++;
  int dh[64]={0}; for(int v=0;v<n;v++) dh[deg[v]<63?deg[v]:63]++;
  printf("n=%d m=%d parallel_pairs=%lld degrees:",n,m,dup); for(int d=0;d<64;d++) if(dh[d]) printf(" %d^%d",d,dh[d]); printf("\n");
  // 1. g(e)
  g=malloc(m*sizeof(int)); int *dist=malloc(n*sizeof(int)), *q=malloc(n*sizeof(int)), *seen=calloc(n,sizeof(int)); int stamp=0;
  for(int e=0;e<m;e++){ int u=eu[e],v=ev[e]; stamp++; int h=0,t=0; q[t++]=u; seen[u]=stamp; dist[u]=0; int got=-1;
    while(h<t && got<0){int x=q[h++]; for(int k=off[x];k<off[x+1];k++){ if(ne[k]==e) continue; int y=nb[k];
        if(seen[y]==stamp) continue; seen[y]=stamp; dist[y]=dist[x]+1; if(y==v){got=dist[y];break;} q[t++]=y;}}
    g[e]= got<0 ? 1<<29 : got+1; }
  int full=1<<K; long long hist_long[1024]={0}; int minLong=1<<29, minLongE=-1, exactHit=-1; long long nlong=0;
  for(int e=0;e<m;e++){ for(int j=2;j<=K;j++) if(g[e]==(1<<j) && exactHit<0) exactHit=e;
    if(g[e]>T){ nlong++; if(g[e]<minLong){minLong=g[e];minLongE=e;} if(g[e]<1024) hist_long[g[e]]++; } }
  // 2. components of E_short
  par=malloc(n*sizeof(int)); for(int i=0;i<n;i++) par[i]=i;
  for(int e=0;e<m;e++) if(g[e]<=T){int a=find(eu[e]),b=find(ev[e]); if(a!=b) par[a]=b;}
  int *csz=calloc(n,sizeof(int)); for(int i=0;i<n;i++) csz[find(i)]++;
  int szh[4096]={0}, big=0, ncomp=0; for(int i=0;i<n;i++) if(find(i)==i){ncomp++; if(csz[i]<4096) szh[csz[i]]++; if(csz[i]>big) big=csz[i];}
  printf("T=%d  E_long=%lld  components=%d  max_component=%d  sizes:",T,nlong,ncomp,big); for(int s=0;s<4096;s++) if(szh[s]) printf(" %dx%d",s,szh[s]); printf("\n");
  // 3. internal cycle lengths
  int inconclusive=0;
  if(big>CMAX){ printf("component larger than CMAX=%d: internal cycles NOT enumerated\n",CMAX); inconclusive=1; }
  else { inC=calloc(n,sizeof(int)); onp=calloc(n,sizeof(int)); int *members=malloc(n*sizeof(int));
    for(int r=0;r<n;r++) if(find(r)==r){ int c=0; for(int i=0;i<n;i++) if(find(i)==r){members[c++]=i; inC[i]=1;}
      for(int a=0;a<c;a++){ s0=members[a]; onp[s0]=1; dfs(s0,0); onp[s0]=0; }
      for(int a=0;a<c;a++) inC[members[a]]=0; }
    printf("internal cycle lengths:"); for(int i=3;i<4096;i++) if(found[i]) printf(" %d",i); printf("  (dfs steps %lld)\n",steps); }
  printf("min g over E_long = %d (edge %d: %d-%d); g histogram on E_long (<1024):",minLong,minLongE,minLongE>=0?eu[minLongE]:-1,minLongE>=0?ev[minLongE]:-1);
  for(int i=0;i<1024;i++) if(hist_long[i]) printf(" %d:%lld",i,hist_long[i]); printf("\n");
  // verdict
  int bad=-1; for(int j=2;j<=K;j++) if(!inconclusive && found[1<<j]) {bad=1<<j;break;}
  if(exactHit>=0){ printf("VERDICT FOUND %d (edge %d lies on a shortest cycle of exactly that length)\n",g[exactHit],exactHit); return 1; }
  if(bad>0){ printf("VERDICT FOUND %d (internal cycle)\n",bad); return 1; }
  if(!inconclusive && minLong>full){ printf("VERDICT CERTIFIED: no cycle of length 4..%d among powers of two\n",full); return 0; }
  printf("VERDICT INCONCLUSIVE (minLong=%d vs 2^K=%d)\n",minLong,full); return 3;
}
