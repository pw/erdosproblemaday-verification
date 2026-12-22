// max length L of a +-1 word with every k-AP sum in {-1,0,1} (k odd: +-1 only; k even: 0). N(k,2)=L+1.
#include <bits/stdc++.h>
using namespace std;
int k, best=0; int f[200]; long long nodes=0; int cap;
bool ok_last(int n){ // check all k-APs ending at n (1-indexed positions 1..n)
  for(int d=1; n-(k-1)*d>=1; d++){
    int s=0; for(int i=0;i<k;i++) s+=f[n-i*d];
    if(abs(s)>=2) return false;
  }
  return true;
}
void dfs(int n){
  nodes++;
  if(n>best){best=n; }
  if(n>=cap) return;
  for(int v: {1,-1}){
    if(n==0 && v==-1) continue; // symmetry
    f[n+1]=v;
    if(ok_last(n+1)) dfs(n+1);
  }
}
int main(int argc,char**argv){ k=atoi(argv[1]); cap=atoi(argv[2]); dfs(0);
  printf("k=%d max avoiding length L=%d (cap %d) => N(k,2)=%d%s  k^2=%d nodes=%lld\n",k,best,cap,best+1,best>=cap?" (CAPPED)":"",k*k,nodes); }
