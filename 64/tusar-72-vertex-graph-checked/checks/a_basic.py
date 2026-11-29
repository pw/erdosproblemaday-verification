import sys
from collections import Counter
lines=open(sys.argv[1]).read().split('\n')
n,m=map(int,lines[0].split())
E=[tuple(map(int,l.split())) for l in lines[1:] if l.strip()]
assert len(E)==m, (len(E),m)
assert all(len(e)==2 for e in E)
assert all(0<=u<n and 0<=v<n for u,v in E)
assert all(u!=v for u,v in E), "loop"
S={frozenset(e) for e in E}
assert len(S)==m, "duplicate edge"
deg=Counter()
for u,v in E: deg[u]+=1; deg[v]+=1
print("n",n,"m",m,"min deg",min(deg[v] for v in range(n)),"max",max(deg.values()))
print("deg4:",sorted(v for v in range(n) if deg[v]==4))
print("deg dist",Counter(deg[v] for v in range(n)))
