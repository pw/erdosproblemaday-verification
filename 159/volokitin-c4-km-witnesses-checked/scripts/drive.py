import sys, json, hashlib, itertools, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g6 import g6_decode, g6_encode, read_txt, write_mat
W = os.path.expanduser('~/MathDyad/subs-1211/R159/wit/')
OUT = os.path.expanduser('~/MathDyad/subs-1211/R159/mats/'); os.makedirs(OUT, exist_ok=True)
names = ['R_C4_K12_N43','R_C4_K14_N52','R_C4_K16_N63','R_C4_K17_N66']
G = {}
for nm in names:
    s = open(W+nm+'.g6').read().strip()
    A = g6_decode(s)
    T = read_txt(W+nm+'.txt')
    same = (A == T)
    reenc = (g6_encode(A) == s)
    n = len(A); e = sum(map(sum, A))//2
    print(nm, 'n=',n,'e=',e,'g6==txt:',same,'reencode==file:',reenc, 'sha', hashlib.sha256(open(W+nm+'.g6','rb').read()).hexdigest()[:12])
    write_mat(A, OUT+nm+'.mat'); G[nm] = A
# regenerate block-circulants from specs
spec = json.load(open(W+'circulant_specs.json'))
def build(sp):
    b, m = sp['blocks'], sp['m0']; n = b*m
    A = [[0]*n for _ in range(n)]
    def add(u, v):
        assert u != v
        A[u][v] = A[v][u] = 1
    for bi in range(b):
        for d in sp['intra'].get(f'B{bi}', []):
            for x in range(m): add(bi*m + x, bi*m + (x+d) % m)
    for key, ds in sp['cross'].items():
        i, j = [int(t[1:]) for t in key.split('-')]
        for d in ds:
            for x in range(m): add(i*m + x, j*m + (x+d) % m)
    return A
import networkx as nx
def nxg(A):
    g = nx.Graph(); g.add_nodes_from(range(len(A)))
    g.add_edges_from((i,j) for i in range(len(A)) for j in range(i+1,len(A)) if A[i][j]); return g
for key, nm in [('R_C4_K14_N52','R_C4_K14_N52'),('R_C4_K16_N63','R_C4_K16_N63')]:
    B = build(spec[key])
    eq = (B == G[nm])
    iso = nx.is_isomorphic(nxg(B), nxg(G[nm])) if not eq else True
    print('spec', key, 'regenerated e=', sum(map(sum,B))//2, 'identical-labelled:', eq, 'isomorphic:', iso)
    write_mat(B, OUT+key+'_fromspec.mat')
