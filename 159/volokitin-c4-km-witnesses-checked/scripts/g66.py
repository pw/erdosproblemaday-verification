import sys, os, itertools, networkx as nx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sat import loadmat
R=os.path.expanduser('~/MathDyad/subs-1211/R159/')
def G(A): 
    n=len(A); g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]); return g
g66=G(loadmat(R+'mats/R_C4_K17_N66.mat')); g63=G(loadmat(R+'mats/R_C4_K16_N63.mat'))
from collections import Counter
print('G66 degree histogram', sorted(Counter(dict(g66.degree()).values()).items()))
low=[v for v,d in g66.degree() if d<=4]; print('low-degree vertices', low, [g66.degree(v) for v in low], 'edges among them', g66.subgraph(low).edges())
for T in itertools.combinations(sorted(g66.nodes()),3):
    if g66.subgraph(T).number_of_edges()<3: continue
    H=g66.copy(); H.remove_nodes_from(T)
    if H.number_of_edges()!=252 or set(dict(H.degree()).values())!={8}: continue
    print('triangle T', T, 'G66 - T: 8-regular 252 edges; iso to G63:', nx.is_isomorphic(H,g63), '; edges from T to rest:', [(t,[w for w in g66[t] if w not in T]) for t in T])
# also: does G66 contain ER_8 minus fewer vertices?  compare to ER8
er8=G(loadmat(R+'mats/ER8.mat'))
print('triangles: G66', sum(nx.triangles(g66).values())//3, 'G63', sum(nx.triangles(g63).values())//3, 'ER8', sum(nx.triangles(er8).values())//3)
for nm in ('R_C4_K12_N43','R_C4_K14_N52'):
    g=G(loadmat(R+f'mats/{nm}.mat')); print(nm, 'degree hist', sorted(Counter(dict(g.degree()).values()).items()), 'triangles', sum(nx.triangles(g).values())//3, 'components', nx.number_connected_components(g), 'diameter', nx.diameter(g) if nx.is_connected(g) else '-')
