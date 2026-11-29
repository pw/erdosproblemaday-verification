import sys, networkx as nx
from collections import Counter
lines=open(sys.argv[1]).read().split('\n')
E=[tuple(map(int,l.split())) for l in lines[1:] if l.strip()]
E+= [tuple(map(int,x.split('-'))) for x in sys.argv[3:]]
G=nx.Graph(); G.add_edges_from(E)
c=Counter(len(x) for x in nx.simple_cycles(G,length_bound=int(sys.argv[2])))
print(dict(sorted(c.items())))
