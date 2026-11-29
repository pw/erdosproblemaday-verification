"""Build the lifted graph of a Petersen design and count its short cycles (positive/negative control for the CP-SAT model)."""
import sys, json, networkx as nx
from collections import Counter
H7=[(0,3),(0,4),(1,3),(1,5),(2,4),(2,6),(3,5),(4,6),(5,6)]; H7p=[0,1,2]
H8=[(0,3),(0,4),(1,3),(1,6),(2,5),(2,7),(3,5),(4,6),(4,7),(5,7),(6,7)]; H8p=[2,0,1]
K3=[(0,1),(1,2),(0,2)]
P=nx.petersen_graph(); nbr={v:sorted(P[v]) for v in P}
design=json.loads(sys.argv[1])
G=nx.Graph(); port={}
for v in P:
    g=design[str(v)]
    if g=='U1':
        G.add_node((v,0)); 
        for u in nbr[v]: port[(v,u)]=(v,0)
        continue
    name,_,d=g.partition('@')
    E,ports={'K3':(K3,[0,1,2]),'H7':(H7,H7p),'H8*':(H8,H8p)}[name]
    G.add_edges_from(((v,a),(v,b)) for a,b in E)
    if name=='K3': m=dict(zip(nbr[v],ports))
    else:
        d=int(d); others=[u for u in nbr[v] if u!=d]; m={d:ports[0],others[0]:ports[1],others[1]:ports[2]}
    for u in nbr[v]: port[(v,u)]=(v,m[u])
for u,v in P.edges(): G.add_edge(port[(u,v)],port[(v,u)])
c=Counter(len(x) for x in nx.simple_cycles(G,length_bound=16))
print('n',G.number_of_nodes(),'m',G.number_of_edges(),'mindeg',min(d for _,d in G.degree()),'cycles<=16:',dict(sorted(c.items())),'forbidden:',{L:c.get(L,0) for L in (4,8,16)})
