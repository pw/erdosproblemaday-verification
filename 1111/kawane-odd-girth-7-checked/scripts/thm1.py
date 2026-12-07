import random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fcheck import colorable
# (a) words
bad=[]
for g in range(9,502,2):
    k=(g-7)//2; a=[0,1]*k+[0,1,2,1,2,0,2]; c=[0,1]*k+[0,1,0,1,2,0,1]
    for i in range(g):
        if not (a[i]!=a[(i+1)%g] and a[i]!=a[(i+3)%g] and c[i]!=c[(i+1)%g] and c[i] not in (a[(i-1)%g],a[(i+1)%g])): bad.append((g,i))
print('word check odd g in [9,501]:', 'all OK' if not bad else bad[:5])
# (b) random greedy graphs of odd girth >= G0, chi(G[N[C]]) for shortest odd cycles C
def short_odd_cycle(n,adj):
    best=None
    for s in range(n):
        dist={(s,0):0}; par={(s,0):None}; q=[(s,0)]
        for st in q:
            v,p=st
            for w in adj[v]:
                ns=(w,p^1)
                if ns not in dist: dist[ns]=dist[st]+1; par[ns]=st; q.append(ns)
        if (s,1) in dist and (best is None or dist[(s,1)]<len(best)):
            st=(s,1); walk=[]
            while st: walk.append(st[0]); st=par[st]
            walk=walk[:-1]
            if len(set(walk))==len(walk): best=walk
    return best
def min_odd_through(n,adj,u,v,lim):
    # shortest even walk u->v (length<=lim) ; adding uv makes odd closed walk of length +1
    dist={(u,0):0}; q=[(u,0)]
    for st in q:
        x,p=st
        if dist[st]>=lim: continue
        for w in adj[x]:
            ns=(w,p^1)
            if ns not in dist: dist[ns]=dist[st]+1; q.append(ns)
    return dist.get((v,0))
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
for G0 in (7,9):
    worst=0; tested=0
    for trial in range(60):
        n=random.randint(25,70); adj=[set() for _ in range(n)]
        pairs=[(u,v) for u in range(n) for v in range(u+1,n)]; random.shuffle(pairs)
        for u,v in pairs:
            d=min_odd_through(n,adj,u,v,G0-2)
            if d is None or d+1>=G0: adj[u].add(v); adj[v].add(u)
        C=short_odd_cycle(n,adj)
        if C is None or len(C)!=G0: continue
        NC=set(C)
        for x in C: NC|=adj[x]
        idx={v:i for i,v in enumerate(sorted(NC))}
        E=[(idx[u],idx[v]) for u in NC for v in adj[u] if v in NC and u<v]
        r=3 if colorable(len(idx),E,3) else 4; worst=max(worst,r); tested+=1
    print('odd girth',G0,': tested',tested,'graphs; max chi(G[N[C]]) =',worst)
# (c) negative control: Grotzsch, C5 through the hub -> N[C] = whole graph, chi 4
E=[(i,(i+1)%5) for i in range(5)]+[(5+i,(i+1)%5) for i in range(5)]+[(5+i,(i-1)%5) for i in range(5)]+[(10,5+i) for i in range(5)]
print('Grotzsch 3-colourable?', colorable(11,E,3), '(expect False)')
