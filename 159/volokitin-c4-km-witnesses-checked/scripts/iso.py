import sys, os, networkx as nx
def load(p):
    L=open(p).read().split(); n=int(L[0]); g=nx.Graph(); g.add_nodes_from(range(n))
    for i in range(n):
        for j in range(n):
            if L[1+i][j]=='1' and i<j: g.add_edge(i,j)
    return g
a=load(sys.argv[1])
for p in sys.argv[2:]:
    b=load(p)
    h1=nx.weisfeiler_lehman_graph_hash(a,iterations=4); h2=nx.weisfeiler_lehman_graph_hash(b,iterations=4)
    tri_a=sum(nx.triangles(a).values())//3; tri_b=sum(nx.triangles(b).values())//3
    iso = nx.is_isomorphic(a,b) if (h1==h2 and a.number_of_edges()==b.number_of_edges()) else False
    print(os.path.basename(sys.argv[1]), 'vs', os.path.basename(p), 'n,e', (a.number_of_nodes(),a.number_of_edges()),(b.number_of_nodes(),b.number_of_edges()), 'tri',tri_a,tri_b,'WLeq',h1==h2,'ISOMORPHIC' if iso else 'not isomorphic')
