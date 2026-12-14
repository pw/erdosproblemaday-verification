# Independent witness checker: omega via networkx max clique; alpha_tri via SAT (pysat, totalizer) for >=t.
import sys, itertools
sys.path.append('/home/exedev/.local/lib/python3.12/site-packages')
import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
def alpha_tri(G):
    n=G.number_of_nodes(); V=list(G.nodes()); x={v:i+1 for i,v in enumerate(V)}
    tris=[t for t in itertools.combinations(V,3) if G.has_edge(t[0],t[1]) and G.has_edge(t[0],t[2]) and G.has_edge(t[1],t[2])]
    best=0
    for t in range(1,n+1):
        c=CardEnc.atleast([x[v] for v in V],bound=t,top_id=n,encoding=EncType.totalizer)
        with Cadical153(bootstrap_with=[[-x[a],-x[b],-x[c2]] for a,b,c2 in tris]+c.clauses) as s:
            if s.solve():
                m=set(v for v in V if s.get_model()[x[v]-1]>0)
                assert not any(set(tr)<=m for tr in tris); best=t
            else: return best,len(tris)
    return best,len(tris)
def omega(G): return max(len(c) for c in nx.find_cliques(G))
def circ(n,S): return nx.Graph([(u,(u+s)%n) for u in range(n) for s in S])
G18=[[0,1],[0,2],[0,3],[0,4],[0,5],[0,6],[0,7],[0,8],[1,4],[1,6],[1,9],[1,10],[1,11],[1,12],[1,13],[2,5],[2,7],[2,9],[2,10],[2,11],[2,14],[2,15],[3,6],[3,7],[3,8],[3,9],[3,12],[3,14],[3,16],[4,7],[4,8],[4,10],[4,13],[4,15],[4,17],[5,8],[5,11],[5,12],[5,13],[5,16],[5,17],[6,11],[6,14],[6,15],[6,16],[6,17],[7,10],[7,12],[7,14],[7,17],[8,9],[8,13],[8,15],[8,16],[9,12],[9,13],[9,14],[9,15],[10,11],[10,12],[10,15],[10,16],[11,13],[11,14],[11,16],[12,16],[12,17],[13,14],[13,17],[14,17],[15,16],[15,17]]
tests={
 "Circ21{1,2,4,7,9,12,14,17,19,20}": circ(21,[1,2,4,7,9,12,14,17,19,20]),
 "G18*": nx.Graph(G18),
 "CTL+ Paley17 (expect omega 3, alpha_tri 8)": nx.Graph([(a,b) for a in range(17) for b in range(17) if a<b and pow(b-a,8,17)==1]),
 "CTL+ K_{3,3,3} (expect 6)": nx.complete_multipartite_graph(3,3,3),
 "CTL- Circ21 + chord 3 (expect K4 or bigger set)": circ(21,[1,2,3,4,7,9,12,14,17,18,19,20]),
 "CTL- Circ21 minus chord 9 (expect alpha_tri>10)": circ(21,[1,2,4,7,14,17,19,20]),
}
for name,G in tests.items():
    a,t=alpha_tri(G); print(f"{name}: n={G.number_of_nodes()} m={G.number_of_edges()} degs={sorted(set(d for _,d in G.degree()))} omega={omega(G)} triangles={t} alpha_tri={a}",flush=True)
