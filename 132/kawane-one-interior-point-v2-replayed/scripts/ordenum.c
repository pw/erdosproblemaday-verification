/* KX independent ordinal enumerator for convex N-gons (own code, not the submitter's).
   Colours = ranks of distances (equal colour = equal distance).
   Constraints used (both valid for every strictly convex polygon, vertices labelled in cyclic order):
   Q: in convex quadrilateral i<j<k<l, |ik|+|jl| > |ij|+|kl| and > |jk|+|il|  (ordinal form)
   B: (checked at leaf, reported as flag) no pair {b,c} has 3 other vertices equidistant from b and c
      (they would be collinear on the bisector).
   Usage: ordenum N D [g]   -- if g given: pair (0,g) gets colour D-1 and every other pair 0..D-2.
   Output: one line per leaf passing Q and using all D colours: colour string (pairs in order (0,1),(0,2),...,(N-2,N-1)) then B flag. */
#include <stdio.h>
#include <stdlib.h>
int N,D,G=-1,P; int idx[8][8]; int col[28]; int ordr[28]; int pos[28];
int nq[28]; int qd[28][80][4];
long nodes=0, leaves=0;
static int c2(int a,int b){return col[idx[a][b]];}
static int qok(int i,int j,int k,int l){
  int a=c2(i,j),b=c2(j,k),c=c2(k,l),d=c2(i,l),e=c2(i,k),f=c2(j,l);
  if((e<=a&&f<=c)||(e<=c&&f<=a)) return 0;
  if((e<=b&&f<=d)||(e<=d&&f<=b)) return 0;
  return 1;}
static int bok(void){
  for(int b=0;b<N;b++)for(int c=b+1;c<N;c++){int cnt=0;for(int x=0;x<N;x++){if(x==b||x==c)continue; if(c2(x,b)==c2(x,c))cnt++;} if(cnt>=3)return 0;}
  return 1;}
static void rec(int t){
  nodes++;
  if(t==P){ int used[8]={0}; for(int p=0;p<P;p++)used[col[p]]=1; for(int c=0;c<D;c++) if(!used[c]) return;
    leaves++; for(int p=0;p<P;p++) putchar('0'+col[p]); printf(" %d\n",bok()); return; }
  int p=ordr[t]; int lo=0,hi;
  if(G>=0){ if(p==idx[0][G]){lo=D-1;hi=D-1;} else hi=D-2; } else hi=D-1;
  for(int c=lo;c<=hi;c++){ col[p]=c; int ok=1;
    for(int q=0;q<nq[t]&&ok;q++) ok=qok(qd[t][q][0],qd[t][q][1],qd[t][q][2],qd[t][q][3]);
    if(ok) rec(t+1); }
  col[p]=-1; }
int main(int argc,char**argv){
  N=atoi(argv[1]); D=atoi(argv[2]); if(argc>3) G=atoi(argv[3]);
  P=0; for(int i=0;i<N;i++)for(int j=i+1;j<N;j++) idx[i][j]=idx[j][i]=P++;
  /* assignment order: vertex by vertex, so quads complete early */
  int t=0; for(int j=1;j<N;j++) for(int i=0;i<j;i++){ ordr[t]=idx[i][j]; pos[idx[i][j]]=t; t++; }
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)for(int k=j+1;k<N;k++)for(int l=k+1;l<N;l++){
    int pr[6]={idx[i][j],idx[j][k],idx[k][l],idx[i][l],idx[i][k],idx[j][l]}; int m=0; for(int z=0;z<6;z++) if(pos[pr[z]]>m)m=pos[pr[z]];
    int*q=qd[m][nq[m]++]; q[0]=i;q[1]=j;q[2]=k;q[3]=l; }
  for(int p=0;p<P;p++)col[p]=-1;
  rec(0); fprintf(stderr,"N=%d D=%d G=%d nodes=%ld leaves=%ld\n",N,D,G,nodes,leaves); return 0; }
