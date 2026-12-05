// exact set of simple-cycle lengths <= L: DFS from each start s over vertices > s, BFS-distance pruning
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,m,L,*adj[40000],deg[40000],dist[40000],onp[40000],found[200];long long steps=0;
int s;
void dfs(int v,int len){ steps++;
  for(int k=0;k<deg[v];k++){int w=adj[v][k];
    if(w==s){ if(len>=2) found[len+1]=1; continue;}
    if(w<s||onp[w]) continue;
    if(len+1+dist[w]>L) continue;
    onp[w]=1; dfs(w,len+1); onp[w]=0;}
}
int main(int argc,char**argv){ L=atoi(argv[1]); scanf("%d %d",&n,&m);
  int *eu=malloc(m*sizeof(int)),*ev=malloc(m*sizeof(int));
  for(int i=0;i<m;i++){scanf("%d %d",&eu[i],&ev[i]);deg[eu[i]]++;deg[ev[i]]++;}
  for(int i=0;i<n;i++){adj[i]=malloc(deg[i]*sizeof(int));deg[i]=0;}
  for(int i=0;i<m;i++){adj[eu[i]][deg[eu[i]]++]=ev[i];adj[ev[i]][deg[ev[i]]++]=eu[i];}
  int *q=malloc(n*sizeof(int));
  for(s=0;s<n;s++){ // BFS from s restricted to vertices >= s
    for(int i=0;i<n;i++)dist[i]=1<<20; dist[s]=0; int h=0,t=0; q[t++]=s;
    while(h<t){int v=q[h++]; for(int k=0;k<deg[v];k++){int w=adj[v][k]; if(w>=s&&dist[w]>dist[v]+1){dist[w]=dist[v]+1;q[t++]=w;}}}
    onp[s]=1; dfs(s,0); onp[s]=0; }
  printf("cycle lengths <= %d:",L); for(int i=3;i<=L;i++) if(found[i]) printf(" %d",i); printf("\nsteps %lld\n",steps); return 0;}
