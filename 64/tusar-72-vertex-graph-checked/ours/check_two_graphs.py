import networkx as nx, sys, collections
def load(p):
    L=open(p).read().split('\n'); n,m=map(int,L[0].split()); G=nx.Graph(); G.add_nodes_from(range(n))
    for l in L[1:]:
        if l.strip(): a,b=map(int,l.split()); G.add_edge(a,b)
    assert G.number_of_edges()==m; return G
def short_cycle_counts(G,bound):
    c=collections.Counter(len(cy) for cy in nx.simple_cycles(G,length_bound=bound)); return dict(sorted(c.items()))
A=load('../certificate/edges.txt'); B=load('design_D1_edges.txt')  # bundle-relative paths, 29 Nov
for nm,G in (('submitted',A),('second',B)):
    print(nm, G.number_of_nodes(), G.number_of_edges(), 'mindeg', min(d for _,d in G.degree()), 'degs', dict(collections.Counter(d for _,d in G.degree())), 'cycles<=17', short_cycle_counts(G,17))
print('isomorphic', nx.is_isomorphic(A,B))
# control: planted chord in submitted graph must create a 16-cycle (seat's chord 0-11)
C=A.copy(); C.add_edge(0,11); cc=short_cycle_counts(C,16); print('control +chord(0,11): 16-cycles', cc.get(16,0), '4-cycles', cc.get(4,0), '8-cycles', cc.get(8,0))
