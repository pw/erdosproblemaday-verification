/* B1011 own 3-colourability checker. Reads graph6 lines on stdin.
   For each graph: checks triangle-free, counts edges, decides 3-colourability by
   plain backtracking in a fixed BFS order (no MRV), and CERTIFIES every colouring found
   (re-checks properness). Prints per-edge-count totals and non-3-colourable graphs.
   Usage: col3 [tag] < graphs.g6 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int n; static u64 adj[64]; static int order[64], col[64];
static long long tot[2100], bad[2100], tri[2100];
static int decode(const char *s){
  const unsigned char *p=(const unsigned char*)s; if(*p=='>') return -1;
  if(*p<63||*p>126) return -1; n=*p-63; p++; if(n>62) return -1;
  for(int i=0;i<n;i++) adj[i]=0;
  int k=6, x=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){
    if(k==6){ if(*p<63||*p>126) return -1; x=*p-63; p++; k=0; }
    int b=(x>>(5-k))&1; k++;
    if(b){ adj[i]|=1ULL<<j; adj[j]|=1ULL<<i; }
  }
  return 0;
}
static int rec(int idx){
  if(idx==n) return 1;
  int v=order[idx];
  for(int c=0;c<3;c++){
    int ok=1; u64 a=adj[v];
    while(a){ int w=__builtin_ctzll(a); a&=a-1; if(col[w]==c){ok=0;break;} }
    if(!ok) continue;
    col[v]=c; if(rec(idx+1)) return 1; col[v]=-1;
    if(idx==0) break; /* symmetry: first vertex colour 0 only */
  }
  return 0;
}
static int three_col(void){
  /* BFS order from vertex 0 over all components */
  int seen[64]={0}, h=0, t=0;
  for(int s=0;s<n;s++){ if(seen[s]) continue; seen[s]=1; order[t++]=s;
    while(h<t){ int v=order[h++]; u64 a=adj[v]; while(a){int w=__builtin_ctzll(a);a&=a-1; if(!seen[w]){seen[w]=1;order[t++]=w;}}}}
  for(int i=0;i<n;i++) col[i]=-1;
  /* NOTE: symmetry break on idx 0 only valid for first vertex; other components handled since
     colours permutable per component -> breaking only at idx 0 is still sound */
  int r=rec(0);
  if(r){ /* certify */
    for(int v=0;v<n;v++){ if(col[v]<0||col[v]>2){fprintf(stderr,"CERT FAIL uncoloured\n");exit(3);}
      u64 a=adj[v]; while(a){int w=__builtin_ctzll(a);a&=a-1; if(col[w]==col[v]){fprintf(stderr,"CERT FAIL edge\n");exit(3);}}}
  }
  return r;
}
static int has_triangle(void){
  for(int i=0;i<n;i++){ u64 a=adj[i]&~((2ULL<<i)-1); while(a){int j=__builtin_ctzll(a);a&=a-1; if(adj[i]&adj[j]) return 1;}}
  return 0;
}
int main(int argc,char**argv){
  static char line[4096]; long long cnt=0; const char*tag=argc>1?argv[1]:"";
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\r\n")]=0; if(!line[0]) continue;
    if(decode(line)){ fprintf(stderr,"decode error: %s\n",line); exit(2); }
    int e=0; for(int i=0;i<n;i++) e+=__builtin_popcountll(adj[i]); e/=2;
    cnt++; tot[e]++;
    if(has_triangle()) tri[e]++;
    if(!three_col()){ bad[e]++; printf("NON3COL %s n=%d e=%d %s\n",tag,n,e,line); }
  }
  for(int e=0;e<2100;e++) if(tot[e]) printf("COUNT %s e=%d total=%lld non3col=%lld withtriangle=%lld\n",tag,e,tot[e],bad[e],tri[e]);
  printf("DONE %s graphs=%lld\n",tag,cnt);
  return 0;
}
