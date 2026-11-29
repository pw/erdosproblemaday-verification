// Independent design search: cubic base B (n<=12), each vertex -> piece from library, window lemma.
// Library (pair index: 0=(s0,s1),1=(s0,s2),2=(s1,s2) over neighbour slots s0<s1<s2 by label):
// U1 [0,0]x3 size1; K3 [1,2]x3 size3; H7 d: pairs with d [2,6], other [3,6] size7;
// H8 d: pairs with d [3,7], other [2,7] size8; H15 d: pairs with d [3,14], other [5,14] size15.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 12
#define MAXC 20000
int NOPT; int olo[32][3], ohi[32][3], osz[32]; char oname[32][8];
int n, nc, nb[MAXN][3];
int clen[MAXC], cv[MAXC][MAXN], cpair[MAXC][MAXN], cclose[MAXC];
int byclose_start[MAXN+1], byclose[MAXC];
int asg[MAXN]; int best, bestasg[MAXN]; long long nodes; int useH15, bound;
int pairidx(int v,int a,int b){int i=-1,j=-1;for(int k=0;k<3;k++){if(nb[v][k]==a)i=k;if(nb[v][k]==b)j=k;} if(i>j){int t=i;i=j;j=t;} if(i==0&&j==1)return 0; if(i==0&&j==2)return 1; return 2;}
void addopt(const char*nm,int sz,int l0,int h0,int l1,int h1,int l2,int h2){strcpy(oname[NOPT],nm);osz[NOPT]=sz;olo[NOPT][0]=l0;ohi[NOPT][0]=h0;olo[NOPT][1]=l1;ohi[NOPT][1]=h1;olo[NOPT][2]=l2;ohi[NOPT][2]=h2;NOPT++;}
void lib(){NOPT=0; addopt("U1",1,0,0,0,0,0,0); addopt("K3",3,1,2,1,2,1,2);
 // d=slot0: pairs 0,1 involve slot0; d=slot1: pairs 0,2; d=slot2: pairs 1,2
 addopt("H7d0",7,2,6,2,6,3,6); addopt("H7d1",7,2,6,3,6,2,6); addopt("H7d2",7,3,6,2,6,2,6);
 if(useH15!=2){addopt("H8d0",8,3,7,3,7,2,7); addopt("H8d1",8,3,7,2,7,3,7); addopt("H8d2",8,2,7,3,7,3,7);}
 if(useH15==1){addopt("H15d0",15,3,14,3,14,5,14); addopt("H15d1",15,3,14,5,14,3,14); addopt("H15d2",15,5,14,3,14,3,14);} }
int bad(int lo,int hi){return (lo<=4&&4<=hi)||(lo<=8&&8<=hi)||(lo<=16&&16<=hi);}
void dfs(int i,int size){
 nodes++;
 if(size+(n-i)>bound) return;
 if(i==n){ if(size<best){best=size;memcpy(bestasg,asg,sizeof(asg));} if(size<=bound) bound=size-1; return; }
 for(int o=0;o<NOPT;o++){
  asg[i]=o; int ok=1;
  for(int k=byclose_start[i];k<byclose_start[i+1]&&ok;k++){int c=byclose[k]; int lo=clen[c],hi=clen[c];
    for(int t=0;t<clen[c];t++){int v=cv[c][t];lo+=olo[asg[v]][cpair[c][t]];hi+=ohi[asg[v]][cpair[c][t]];}
    if(bad(lo,hi)) ok=0;}
  if(ok) dfs(i+1,size+osz[o]);
 }
}
int main(int argc,char**argv){
 useH15=atoi(argv[1]); int B0=atoi(argv[2]); lib();
 char line[4096]; FILE*f=fopen("bases.txt","r"); int gi=0;
 while(fgets(line,sizeof line,f)){
  char g6[64]; sscanf(line,"G %d %d %63s",&n,&nc,g6);
  for(int v=0;v<n;v++){fgets(line,sizeof line,f); sscanf(line,"%d %d %d",&nb[v][0],&nb[v][1],&nb[v][2]);}
  for(int c=0;c<nc;c++){ char*p=line; fgets(line,sizeof line,f); int len=strtol(p,&p,10); clen[c]=len; int mx=0;
    for(int t=0;t<len;t++){cv[c][t]=strtol(p,&p,10); if(cv[c][t]>mx)mx=cv[c][t];} cclose[c]=mx;
    for(int t=0;t<len;t++){int v=cv[c][t]; cpair[c][t]=pairidx(v,cv[c][(t+len-1)%len],cv[c][(t+1)%len]);} }
  int k=0; for(int i=0;i<n;i++){byclose_start[i]=k; for(int c=0;c<nc;c++) if(cclose[c]==i) byclose[k++]=c;} byclose_start[n]=k;
  best=1000000; bound=B0; nodes=0; dfs(0,0);
  if(best<1000000){ printf("base#%d n=%d %s cycles=%d best=%d nodes=%lld :",gi,n,g6,nc,best,nodes); for(int v=0;v<n;v++) printf(" %s",oname[bestasg[v]]); printf("\n"); }
  else printf("base#%d n=%d %s cycles=%d none<=%d nodes=%lld\n",gi,n,g6,nc,B0,nodes);
  fflush(stdout); gi++;
 }
}
