import sys, json, networkx as nx
exec(open('scripts/a_design_build.py').read().split("design=json.loads")[0])
def build(design):
    G=nx.Graph(); port={}
    for v in P:
        g=design[str(v)]; name,_,d=g.partition('@')
        E,ports={'K3':(K3,[0,1,2]),'H7':(H7,H7p),'H8*':(H8,H8p)}[name]
        G.add_edges_from(((v,a),(v,b)) for a,b in E)
        if name=='K3': m=dict(zip(nbr[v],ports))
        else:
            d=int(d); others=[u for u in nbr[v] if u!=d]; m={d:ports[0],others[0]:ports[1],others[1]:ports[2]}
        for u in nbr[v]: port[(v,u)]=(v,m[u])
    for u,v in P.edges(): G.add_edge(port[(u,v)],port[(v,u)])
    return G
lines=open('A64/edges.txt').read().split('\n')
T=nx.Graph(); T.add_edges_from(tuple(map(int,l.split())) for l in lines[1:] if l.strip())
for d in sys.argv[1:]:
    G=build(json.loads(d))
    print('isomorphic to submitted graph:', nx.vf2pp_is_isomorphic(G,T))
import random
perm=list(T.nodes()); random.seed(3); random.shuffle(perm)
R=nx.relabel_nodes(T,dict(zip(T.nodes(),perm)))
print('control: submitted graph vs random relabelling:',nx.vf2pp_is_isomorphic(R,T))
if len(sys.argv)>2:
    print('D1 vs D2:', nx.vf2pp_is_isomorphic(build(json.loads(sys.argv[1])),build(json.loads(sys.argv[2]))))
