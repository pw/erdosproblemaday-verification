// KB2 independent checker. stdin: "n m" + edges. args: LSHORT LFORB
// (1) exhaustive enumeration of ALL simple cycles of length <= LSHORT (rooted at min vertex, each cycle counted twice -> halved)
// (2) edges lying on some enumerated short cycle = "internal"; the rest = connectors. Components of internal edges.
//     Every cycle using only internal edges lies in one component; if every component has <= LSHORT vertices, all such cycles were enumerated in (1).
// (3) for each connector e=uv: shortest cycle through e = 1 + dist_{G-e}(u,v) (own BFS). Any cycle using a connector is at least that long.
// Report: short-cycle histogram, component sizes, min connector cycle, quotient graph stats.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,m,*eu,*ev,*off,*adjv,*adje,LS,LF; long long hist[256]; char *oncyc; int *path,*pe,*onp,root;
void dfs(int v,int len){ // path[0..len] vertices, pe[0..len-1] edges
  for(int k=off[v];k<off[v+1];k++){int w=adjv[k],e=adje[k]; if(len>0 && e==pe[len-1]) continue;
    if(w==root){ if(len+1>=3){hist[len+1]++; for(int i=0;i<len;i++) oncyc[pe[i]]=1; oncyc[e]=1;} continue;}
    if(w<root||onp[w]||len+1>=LS) continue;
    onp[w]=1; path[len+1]=w; pe[len]=e; dfs(w,len+1); onp[w]=0; }}
int par[1<<24]; int find(int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;}
int main(int c,char**a){LS=atoi(a[1]);LF=atoi(a[2]); if(scanf("%d %d",&n,&m)!=2) return 2;
  eu=malloc(4*m);ev=malloc(4*m);int*deg=calloc(n,4);
  for(int i=0;i<m;i++){if(scanf("%d %d",&eu[i],&ev[i])!=2) return 2; deg[eu[i]]++;deg[ev[i]]++;}
  off=calloc(n+1,4);for(int i=0;i<n;i++)off[i+1]=off[i]+deg[i]; adjv=malloc(8*m);adje=malloc(8*m);int*f=calloc(n,4);
  for(int i=0;i<m;i++){int x=eu[i],y=ev[i]; adjv[off[x]+f[x]]=y;adje[off[x]+f[x]++]=i;adjv[off[y]+f[y]]=x;adje[off[y]+f[y]++]=i;}
  int dmin=99,dmax=0,loops=0,multi=0; for(int i=0;i<n;i++){if(deg[i]<dmin)dmin=deg[i];if(deg[i]>dmax)dmax=deg[i];
    for(int x=off[i];x<off[i+1];x++){ if(adjv[x]==i) loops++; for(int y=x+1;y<off[i+1];y++) if(adjv[x]==adjv[y]) multi++;}}
  printf("n=%d m=%d mindeg=%d maxdeg=%d loops=%d multi=%d\n",n,m,dmin,dmax,loops,multi);
  oncyc=calloc(m,1);path=malloc(4*(LS+2));pe=malloc(4*(LS+2));onp=calloc(n,4);
  for(root=0;root<n;root++){onp[root]=1;path[0]=root;dfs(root,0);onp[root]=0;}
  printf("cycles of length <=%d (exhaustive):",LS); for(int L=3;L<=LS;L++) if(hist[L]) printf(" L%d:%lld",L,hist[L]/2); printf("\n");
  int bad=0; for(int j=4;j<=LS;j*=2) if(hist[j]) {printf("FORBIDDEN SHORT CYCLE LENGTH %d PRESENT\n",j); bad=1;}
  for(int i=0;i<n;i++)par[i]=i; int ncon=0; for(int e=0;e<m;e++){ if(oncyc[e]){int x=find(eu[e]),y=find(ev[e]); if(x!=y)par[x]=y;} else ncon++;}
  int*cs=calloc(n,4); for(int i=0;i<n;i++)cs[find(i)]++; int big=0,nc=0; int sh[64]={0};
  for(int i=0;i<n;i++) if(find(i)==i){nc++; if(cs[i]>big)big=cs[i]; if(cs[i]<64)sh[cs[i]]++;}
  printf("connectors=%d internal-components=%d max_component=%d sizes:",ncon,nc,big); for(int s=0;s<64;s++) if(sh[s]) printf(" %d:%d",s,sh[s]); printf("\n");
  if(big>LS) printf("WARNING component bigger than LSHORT: internal cycles not all enumerated\n");
  // (3) BFS per connector
  int*dist=malloc(4*n),*q=malloc(4*n); int minc=1<<30; long long ch[4096]={0};
  for(int e=0;e<m;e++){ if(oncyc[e]) continue; int s=eu[e],t=ev[e]; for(int i=0;i<n;i++)dist[i]=-1; int h=0,tl=0; q[tl++]=s; dist[s]=0;
    while(h<tl && dist[t]<0){int x=q[h++]; for(int k=off[x];k<off[x+1];k++){ if(adje[k]==e) continue; int y=adjv[k]; if(dist[y]<0){dist[y]=dist[x]+1;q[tl++]=y;}}}
    int g= dist[t]<0 ? 1<<29 : dist[t]+1; if(g<minc)minc=g; if(g<4096) ch[g]++; }
  printf("shortest cycle through a connector: min=%d hist:",minc); for(int i=0;i<4096;i++) if(ch[i]) printf(" %d:%lld",i,ch[i]); printf("\n");
  for(int j=4;j<=LF;j*=2) if(ch[j]) {printf("A CONNECTOR LIES ON A SHORTEST CYCLE OF FORBIDDEN LENGTH %d\n",j); bad=1;}
  // quotient
  int*id=calloc(n,4); int k=0; for(int i=0;i<n;i++) if(find(i)==i) id[i]=k++;
  int*qd=calloc(k,4); for(int e=0;e<m;e++) if(!oncyc[e]){qd[id[find(eu[e])]]++; qd[id[find(ev[e])]]++;}
  int qmin=99,qmax=0; for(int i=0;i<k;i++){if(qd[i]<qmin)qmin=qd[i]; if(qd[i]>qmax)qmax=qd[i];}
  printf("quotient: %d vertices, %d edges, degree %d..%d\n",k,ncon,qmin,qmax);
  if(!bad && big<=LS && minc>LF) printf("RESULT CLEAN: no cycle of length 4,8,..,%d (short ones by enumeration <=%d, long ones via connector bound %d)\n",LF,LS,minc);
  else printf("RESULT NOT CLEAN\n");
  return bad?1:0; }
