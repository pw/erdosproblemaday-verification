"""Find the piece decomposition (pieces = connected vertex sets with exactly 3 boundary edges, sizes 3..8),
check the quotient is the Petersen graph, and compute the FULL cycle-length spectrum by lifting base cycles
(product of port-to-port path-length polynomials) plus in-piece cycles."""
import sys, itertools
from collections import Counter, defaultdict
import networkx as nx
lines=open(sys.argv[1]).read().split('\n'); n,m=map(int,lines[0].split())
E=[tuple(map(int,l.split())) for l in lines[1:] if l.strip()]
extra=[tuple(map(int,x.split('-'))) for x in sys.argv[2:]]  # optional extra edges (planted control)
E=E+extra
adj=defaultdict(set)
for u,v in E: adj[u].add(v); adj[v].add(u)
def boundary(S): return [(u,v) for u in S for v in adj[u] if v not in S]
# enumerate connected sets of size<=8 with boundary exactly 3
found=set()
def grow(S,frontier_min):
    pass
seen=set()
stack=[frozenset([v]) for v in range(n)]
while stack:
    S=stack.pop()
    if S in seen: continue
    seen.add(S)
    if 3<=len(S)<=8 and len(boundary(S))==3: found.add(S)
    if len(S)<8:
        for u in S:
            for w in adj[u]:
                if w not in S: stack.append(S|{w})
print("candidate 3-boundary connected sets:",len(found), Counter(len(s) for s in found))
# exact cover of V by candidates
cands=sorted(found,key=lambda s:(min(s),len(s)))
bymin=defaultdict(list)
for s in cands: bymin[min(s)].append(s)
sols=[]
def cover(used,chosen):
    if len(used)==n: sols.append(list(chosen)); return
    v=min(set(range(n))-used)
    for s in found:
        if v in s and not (s&used): cover(used|s,chosen+[s])
cover(frozenset(),[])
print("partitions into such pieces:",len(sols))
for P in sols:
    P=sorted(P,key=min)
    piece={v:i for i,S in enumerate(P) for v in S}
    Q=nx.MultiGraph(); Q.add_nodes_from(range(len(P)))
    join=[]
    for u,v in E:
        if piece[u]!=piece[v]: Q.add_edge(piece[u],piece[v]); join.append((u,v))
    simpleQ=nx.Graph(Q)
    print(" pieces sizes",[len(S) for S in P],"joining edges",len(join),"quotient simple:",simpleQ.number_of_edges()==Q.number_of_edges(),
          "isomorphic to Petersen:",nx.is_isomorphic(simpleQ,nx.petersen_graph()))
    print(" pieces:",[sorted(S) for S in P])
PIECES=sorted(sols[0],key=min)
piece={v:i for i,S in enumerate(PIECES) for v in S}
join=[(u,v) for u,v in E if piece[u]!=piece[v]]
# port of piece i towards piece j
port={}
for u,v in join: port[(piece[u],piece[v])]=u; port[(piece[v],piece[u])]=v
def paths_poly(S,a,b):
    """Counter of lengths of simple a-b paths inside S."""
    c=Counter()
    if a==b: c[0]+=1; return c
    def dfs(x,vis,d):
        if x==b: c[d]+=1; return
        for y in adj[x]:
            if y in S and y not in vis:
                vis.add(y); dfs(y,vis,d+1); vis.remove(y)
    dfs(a,{a},0); return c
def cycles_in(S):
    G=nx.Graph(); G.add_edges_from((u,v) for u,v in E if u in S and v in S)
    return Counter(len(c) for c in nx.simple_cycles(G))
spec=Counter()
for i,S in enumerate(PIECES):
    ports=sorted(set(port[(i,j)] for j in range(len(PIECES)) if (i,j) in port))
    pc=cycles_in(S)
    spec+=pc
    G=nx.Graph(); G.add_edges_from((u,v) for u,v in E if u in S and v in S)
    dist={ (a,b): nx.shortest_path_length(G,a,b) for a,b in itertools.combinations(ports,2)}
    print(f"piece {i} size {len(S)} edges {G.number_of_edges()} ports {ports} in-piece cycle lengths {dict(sorted(pc.items()))} port distances {list(dist.values())}",
          "| degseq",sorted((d for _,d in G.degree()),reverse=True))
Qs=nx.Graph(); Qs.add_edges_from((piece[u],piece[v]) for u,v in join)
base_cycles=list(nx.simple_cycles(Qs))
print("base cycles:",len(base_cycles),Counter(len(c) for c in base_cycles))
def mul(A,B):
    C=Counter()
    for a,x in A.items():
        for b,y in B.items(): C[a+b]+=x*y
    return C
minlen={}
pent=[]
for cyc in base_cycles:
    r=len(cyc); poly=Counter({r:1}); dsum=0
    for k in range(r):
        prev,cur,nxt=cyc[k-1],cyc[k],cyc[(k+1)%r]
        a,b=port[(cur,prev)],port[(cur,nxt)]
        pp=paths_poly(PIECES[cur],a,b); poly=mul(poly,pp); dsum+=min(pp)
    spec+=poly
    minlen.setdefault(r,[]).append(r+dsum)
    if r==5: pent.append(dsum)
print("pentagon shortest-internal-distance sums:",pent)
print("min lifted length by base length:",{r:min(v) for r,v in sorted(minlen.items())})
print("SPECTRUM (length:count):",dict(sorted(spec.items())))
for L in (4,8,16,32,64): print(" L",L,":",spec.get(L,0))
print("total cycles",sum(spec.values()))
