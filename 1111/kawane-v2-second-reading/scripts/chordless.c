// KB8 own enumerator of chordless (induced) cycles, n<=64, uint64 masks.
// usage: chordless edgesfile   OR   chordless circ n d1 d2 ...   (connection set closed under negation automatically)
// prints counts by length, and for ODD cycles: #bad (R=V\N[C] non-bipartite), max |R|, #cycles attaining max |R|.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int n; static u64 adj[64], ALL;
static long long cnt[65], oddbad, maxR=-1, maxRcnt, maxRlen[65];
static int bip(u64 R){ // is G[R] bipartite
  u64 seen=0;
  while(R & ~seen){
    int r=__builtin_ctzll(R&~seen); u64 side[2]={1ULL<<r,0}; u64 frontier=1ULL<<r; int p=0; seen|=frontier;
    while(frontier){
      u64 nb=0; for(u64 f=frontier;f;f&=f-1) nb|=adj[__builtin_ctzll(f)]; nb&=R;
      if(nb & side[p]) return 0;
      u64 nw=nb&~seen; side[1-p]|=nb; seen|=nw; frontier=nw; p=1-p;
    }
  }
  return 1;
}
static void record(u64 cyc,int len){
  cnt[len]++;
  if(len&1){
    u64 N=cyc; for(u64 c=cyc;c;c&=c-1) N|=adj[__builtin_ctzll(c)];
    u64 R=ALL&~N; int r=__builtin_popcountll(R);
    if(!bip(R)) oddbad++;
    if(r>maxR){maxR=r;maxRcnt=0;memset(maxRlen,0,sizeof maxRlen);}
    if(r==maxR){maxRcnt++;maxRlen[len]++;}
  }
}
static int s,p1;
static void dfs(int last,u64 path,u64 inner,int len,u64 greater){
  u64 cand=adj[last]&~path&greater&~inner;
  for(u64 c=cand;c;c&=c-1){
    int w=__builtin_ctzll(c);
    if(adj[s]>>w&1){ if(p1<w) record(path|(1ULL<<w),len+2); }
    else dfs(w,path|(1ULL<<w), inner|(last==s?0:adj[last]) , len+1, greater);
  }
}
int main(int argc,char**argv){
  if(argc>=3 && !strcmp(argv[1],"circ")){
    n=atoi(argv[2]); for(int i=3;i<argc;i++){int d=atoi(argv[i]); for(int v=0;v<n;v++){int w=((v+d)%n+n)%n; adj[v]|=1ULL<<w; adj[w]|=1ULL<<v;}}
  } else { FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%d",&n)!=1) return 2; int u,v; while(fscanf(f,"%d %d",&u,&v)==2){adj[u]|=1ULL<<v;adj[v]|=1ULL<<u;} }
  if(n>64) return 2;
  ALL = n==64? ~0ULL : ((1ULL<<n)-1);
  long long m=0, tri=0; for(int v=0;v<n;v++){ m+=__builtin_popcountll(adj[v]); if(adj[v]>>v&1){fprintf(stderr,"loop\n");return 2;} }
  for(s=0;s<n;s++){
    u64 greater = ALL & ~((2ULL<<s)-1);
    for(u64 c=adj[s]&greater;c;c&=c-1){ p1=__builtin_ctzll(c); dfs(p1,(1ULL<<s)|(1ULL<<p1),0,1,greater); }
  }
  // note: when last==p1 the inner mask excludes adj[s] (s handled via closure) -- inner accumulates adj of internal vertices only
  printf("n=%d m=%lld\n",n,m/2);
  long long tot=0, odd=0;
  for(int L=3;L<=64;L++) if(cnt[L]){ printf("C%d %lld\n",L,cnt[L]); tot+=cnt[L]; if(L&1) odd+=cnt[L]; }
  printf("total_chordless %lld odd %lld odd_bad %lld maxR %lld attained_by %lld (",tot,odd,oddbad,maxR,maxRcnt);
  for(int L=3;L<=64;L++) if(maxRlen[L]) printf(" C%d:%lld",L,maxRlen[L]);
  printf(" )\n");
  return 0;
}
