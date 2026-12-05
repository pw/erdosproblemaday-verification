import itertools, sys, json
from functools import lru_cache
import networkx as nx
H7=[(0,5),(0,6),(1,3),(1,5),(2,4),(2,6),(3,4),(3,5),(4,6)]
H8=[(0,4),(0,7),(1,6),(1,7),(2,3),(2,5),(3,5),(3,7),(4,5),(4,6),(5,6)]
H15=[(0,9),(0,14),(1,12),(1,13),(2,5),(2,6),(3,4),(3,5),(3,7),(4,6),(4,14),(5,7),(6,14),(7,8),(8,10),(8,12),(9,11),(9,13),(10,11),(10,12),(11,13)]
GAD={0:(7,H7),1:(8,H8),2:(15,H15)}
def adjl(n,E):
    A=[[] for _ in range(n)]
    for u,v in E: A[u].append(v); A[v].append(u)
    return A
def path_spectrum(n,E,s,t):
    A=adjl(n,E); out=set()
    def dfs(v,seen,L):
        if v==t: out.add(L); return
        for w in A[v]:
            if w not in seen: seen.add(w); dfs(w,seen,L+1); seen.remove(w)
    dfs(s,{s},0); return out
def cycle_spectrum(n,E):
    A=adjl(n,E); out=set()
    for s in range(n):
        def dfs(v,seen,L):
            for w in A[v]:
                if w==s and L>=2: out.add(L+1)
                elif w>s and w not in seen: seen.add(w); dfs(w,seen,L+1); seen.remove(w)
        dfs(s,{s},0)
    return out
SPEC={}
for g,(n,E) in GAD.items():
    deg=[len(a) for a in adjl(n,E)]
    SPEC[g]={(i,j):path_spectrum(n,E,i,j) for i in range(3) for j in range(3) if i!=j}
    print('gadget',g,'n',n,'e',len(E),'deg',deg,'cycles',sorted(cycle_spectrum(n,E)),
          {f'{i}{j}':(min(s),max(s),len(s)==max(s)-min(s)+1) for (i,j),s in SPEC[g].items() if i<j})
# base Tutte-Coxeter
def chord(v):
    for t in range(5):
        for a,b in [(29+6*t,12+6*t),(28+6*t,7+6*t),(26+6*t,3+6*t)]:
            a%=30;b%=30
            if v==a: return b
            if v==b: return a
B=nx.Graph(); B.add_edges_from((i,(i+1)%30) for i in range(30)); B.add_edges_from((v,chord(v)) for v in range(30))
print('BTC', B.number_of_nodes(), B.number_of_edges(), 'cubic', all(d==3 for _,d in B.degree()), 'bip', nx.is_bipartite(B), 'girth', nx.girth(B))
NB={v:[(v-1)%30,(v+1)%30,chord(v)] for v in range(30)}; NB[0]=[1,29,chord(0)]
cyc=list(nx.simple_cycles(B))
from collections import Counter
cl=Counter(len(c) for c in cyc); print('BTC cycles total',len(cyc),'by length',dict(sorted(cl.items())))
PM={0:[(0,1,2),(1,0,2),(1,2,0)],1:[(2,0,1),(0,2,1),(0,1,2)]}
def portmap(g,u,inverse=False):
    t=PM[1 if g==1 else 0][u]
    if inverse: t=tuple(t.index(k) for k in range(3))
    return t  # t[neighbour index] = port
def build(gv,uv,inverse=False):
    off=[];tot=0
    for v in range(30): off.append(tot); tot+=GAD[gv[v]][0]
    E=[]
    for v in range(30):
        E+=[(off[v]+a,off[v]+b) for a,b in GAD[gv[v]][1]]
    port={v:{NB[v][k]:portmap(gv[v],uv[v],inverse)[k] for k in range(3)} for v in range(30)}
    for a,b in B.edges(): E.append((off[a]+port[a][b], off[b]+port[b][a]))
    return tot,E,port
def lemma_check(gv,port,targets=(4,8,16,32)):
    hits=[];minexp={}
    for c in cyc:
        l=len(c); sums={l}
        for r,v in enumerate(c):
            p,q=port[v][c[r-1]],port[v][c[(r+1)%l]]
            S=SPEC[gv[v]][(p,q)]
            sums={a+s for a in sums for s in S if a+s<=64}
        for T in targets:
            if T in sums: hits.append((T,c))
        if sums: minexp[l]=min(minexp.get(l,999),min(sums))
    internal=[t for g in set(gv) for t in targets if t in cycle_spectrum(*GAD[g])]
    return hits, internal, minexp
def summary(name,gv,uv,inverse=False):
    n,E,port=build(gv,uv,inverse)
    G=nx.Graph(); G.add_edges_from(E)
    deg=Counter(d for _,d in G.degree())
    hits,internal,minexp=lemma_check(gv,port)
    print(name,'inverse' if inverse else 'stated','n',n,'V',G.number_of_nodes(),'E',G.number_of_edges(),'simple',len(set(map(frozenset,E)))==len(E),
          'deg',dict(deg),'conn',nx.is_connected(G),'gadgets',dict(Counter(gv)),'lemma hits',len(hits),'internal hits',internal,'min expanded by base length',{k:minexp[k] for k in sorted(minexp) if k<=12})
    return n,E,port,hits
g345=[1,2,2,2,2,2,1,2,1,1,1,2,2,2,1,1,1,1,2,1,1,2,2,2,2,1,2,1,1,1]; u345=[1,1,1,1,2,0,1,0,2,0,0,2,0,0,1,1,1,2,2,2,0,1,2,0,0,2,2,2,0,0]
g370=[2,2,0,0,2,2,0,2,2,2,0,0,0,2,0,2,0,0,2,2,2,0,2,2,2,2,2,2,2,2]; u370=[1,0,0,1,1,2,1,2,0,0,0,2,1,2,1,2,0,1,1,1,2,1,2,0,0,0,0,0,0,0]
out={}
for nm,gv,uv in [('G345',g345,u345),('G370',g370,u370)]:
    for inv in (False,True):
        n,E,port,hits=summary(nm,gv,uv,inv)
        out[f'{nm}_{"inv" if inv else "st"}']=E
# positive control: Exoo's literal G450 = H15 everywhere with port u (=0) facing the chord: neighbours (prev,next,chord)->(1,2,0)
gE=[2]*30; uE=[2]*30   # PM[0][2]=(1,2,0): chord->port 0
n,E,port,hits=summary('ExooG450_u_on_chord',gE,uE)
out['G450exoo']=E
if hits: print('  example 32-hit base cycle', hits[0])
json.dump({k:v for k,v in out.items()},open('/home/exedev/MathDyad/subs-1205/K/64/graphs.json','w'))
