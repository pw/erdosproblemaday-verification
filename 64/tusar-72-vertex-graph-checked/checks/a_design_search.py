"""Exhaustive search over Petersen-based three-port designs: every Petersen vertex gets one of
U1 (unreplaced vertex), K3 (triangle), H7 (Exoo/Marszalek 7-vertex gadget, 3 orientations), H8* (Marszalek
8-vertex gadget, 3 orientations). A design is valid iff no lifted cycle has length 4, 8 or 16 (window lemma:
length = r + sum of path lengths). Reports the minimum order and counts designs at each order <= BOUND."""
import sys, itertools, networkx as nx
from collections import Counter
BOUND=int(sys.argv[1]) if len(sys.argv)>1 else 72
FORB=(1<<4)|(1<<8)|(1<<16)
def pathset(edges,a,b):
    adj={}
    for u,v in edges: adj.setdefault(u,set()).add(v); adj.setdefault(v,set()).add(u)
    S=0
    if a==b: return 1
    def dfs(x,vis,d):
        nonlocal S
        if x==b: S|=1<<d; return
        for y in adj[x]:
            if y not in vis: vis.add(y); dfs(y,vis,d+1); vis.remove(y)
    dfs(a,{a},0); return S
def cycset(edges):
    G=nx.Graph(); G.add_edges_from(edges); S=0
    for c in nx.simple_cycles(G): S|=1<<len(c)
    return S
H7=[(0,3),(0,4),(1,3),(1,5),(2,4),(2,6),(3,5),(4,6),(5,6)]
H8=[(0,3),(0,4),(1,3),(1,6),(2,5),(2,7),(3,5),(4,6),(4,7),(5,7),(6,7)]
K3=[(0,1),(1,2),(0,2)]
# gadget: (name, size, ports list, distinguished port index or None, edges)
gad=[('U1',1,None,None,None),('K3',3,[0,1,2],None,K3),('H7',7,[0,1,2],0,H7),('H8*',8,[2,0,1],0,H8)]
for name,size,ports,dist,E in gad[1:]:
    print(name,'internal cycle lengths',[i for i in range(20) if cycset(E)>>i&1],
          'path sets',{(a,b):[i for i in range(20) if pathset(E,a,b)>>i&1] for a,b in itertools.combinations(ports,2)})
assert not (cycset(H7)&FORB) and not (cycset(H8)&FORB)
P=nx.petersen_graph()
nbr={v:sorted(P[v]) for v in P}
# options per vertex: (name,size, f(prev,next)->pathset bitmask)
def options(v):
    opts=[('U1',1,lambda a,b:1)]
    S=pathset(K3,0,1); opts.append(('K3',3,lambda a,b,S=S:S))
    for name,size,ports,dist,E in gad[2:]:
        for d in range(3):  # neighbour nbr[v][d] faces the distinguished port
            others=[x for x in nbr[v] if x!=nbr[v][d]]
            pm={nbr[v][d]:ports[0], others[0]:ports[1], others[1]:ports[2]}
            tab={(a,b):pathset(E,pm[a],pm[b]) for a in nbr[v] for b in nbr[v] if a!=b}
            opts.append((f'{name}@{nbr[v][d]}',size,lambda a,b,tab=tab:tab[(a,b)]))
    return opts
OPT={v:options(v) for v in P}
cycles=[c for c in nx.simple_cycles(P)]
order=list(range(10))
# check each cycle when its last vertex (in order) is assigned
last={}
for c in cycles: last.setdefault(max(c,key=order.index),[]).append(c)
def minkowski(A,B):
    R=0; i=0
    while B>>i:
        if B>>i&1: R|=A<<i
        i+=1
    return R
found=Counter(); best=None; examples={}
assign={}
minsize=1
def dfs(i,total):
    global best
    if total+(10-i)*minsize>BOUND: return
    if i==10:
        found[total]+=1
        if total not in examples: examples[total]=dict((v,assign[v][0]) for v in assign)
        return
    v=order[i]
    for opt in OPT[v]:
        assign[v]=opt
        ok=True
        for c in last.get(v,[]):
            r=len(c); S=1<<r
            for k in range(r):
                S=minkowski(S,assign[c[k]][2](c[k-1],c[(k+1)%r]))
            if S&FORB: ok=False; break
        if ok: dfs(i+1,total+opt[1])
        del assign[v]
dfs(0,0)
print('valid designs by order (<= %d):'%BOUND,dict(sorted(found.items())))
for t in sorted(examples): print(' example at',t,':',examples[t])
