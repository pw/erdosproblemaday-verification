// exhaustive h(n) for n<=7: min over graphs with 4e>n^2 of max triangle degree sum
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){int n=atoi(argv[1]);int P=n*(n-1)/2;int pu[28],pv[28],k=0;
for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){pu[k]=i;pv[k]=j;k++;}
int best=1<<30;long cnt=0;
for(long m=0;m<(1L<<P);m++){int e=__builtin_popcountl(m);if(4*e<=n*n)continue;cnt++;
 int adj[8]={0},deg[8]={0};for(int t=0;t<P;t++)if(m>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];deg[pu[t]]++;deg[pv[t]]++;}
 int M=-1;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(adj[a]>>b&1)for(int c=b+1;c<n;c++)if((adj[a]>>c&1)&&(adj[b]>>c&1)){int s=deg[a]+deg[b]+deg[c];if(s>M)M=s;}
 if(M<0){printf("NO TRIANGLE n=%d m=%ld\n",n,m);return 1;}
 if(M<best)best=M;}
printf("n=%d graphs=%ld h=%d ratio=%.6f\n",n,cnt,best,(double)best/n);return 0;}
