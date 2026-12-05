# erdos 2026-12-05 (main seat): second instrument — networkx simple_cycles with length_bound, independent of cyc.c
import sys, networkx as nx, collections
for f in sys.argv[1:]:
    L=open(f).read().split('\n'); n,m=map(int,L[0].split())
    G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(tuple(map(int,l.split())) for l in L[1:] if l.strip())
    assert G.number_of_edges()==m
    cnt=collections.Counter(len(c) for c in nx.simple_cycles(G, length_bound=33))
    print(f, 'n',n,'m',m,'degrees',sorted(collections.Counter(d for _,d in G.degree()).items()),'cycle-length counts <=33:',dict(sorted(cnt.items())), flush=True)
