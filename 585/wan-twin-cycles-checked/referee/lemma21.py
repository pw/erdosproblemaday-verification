# Seat C: test Lemma 2.1 (2-edge-cuts in connected regular covers of 4-edge-connected quartic graphs are necklaces)
import random, itertools, networkx as nx
random.seed(20261203)
def bases():
    Q4=nx.Graph([(v,v^(1<<i)) for v in range(16) for i in range(4)])
    K5=nx.complete_graph(5); K44=nx.complete_bipartite_graph(4,4)
    C9=nx.circulant_graph(9,[1,2]); C10=nx.circulant_graph(10,[1,3])
    return {"Q4":Q4,"K5":K5,"K44":K44,"C9(1,2)":C9,"C10(1,3)":C10}
def groups():
    G=[]
    for m in (2,3,4,5,6): G.append((f"Z{m}",[(a,) for a in range(m)],lambda a,b,m=m:((a[0]+b[0])%m,),lambda a,m=m:((-a[0])%m,)))
    G.append(("Z2xZ2",[(a,b) for a in (0,1) for b in (0,1)],lambda a,b:((a[0]+b[0])%2,(a[1]+b[1])%2),lambda a:a))
    return G
def lift(Bg, els, add, neg, volt):
    H=nx.Graph()
    for (u,v) in Bg.edges():
        w=volt[(u,v)]
        for g in els: H.add_edge((u,g),(v,add(g,w)))
    return H
def necklace(Bg,H,nb):
    # exists base edge e s.t. every component of H - p^{-1}(e) has exactly |V(B)| vertices (one sheet)
    for (u,v) in Bg.edges():
        H2=H.copy(); H2.remove_edges_from([(a,b) for (a,b) in H.edges() if {a[0],b[0]}=={u,v}])
        if all(len(c)==nb for c in nx.connected_components(H2)): return True
    return False
stats={}
for bn,Bg in bases().items():
    assert all(d==4 for _,d in Bg.degree()) and nx.edge_connectivity(Bg)==4
    E=list(Bg.edges())
    for gname,els,add,neg in groups():
        for trial in range(60):
            p=random.choice([0.08,0.15,0.3,0.6])
            volt={e:(random.choice(els[1:]) if random.random()<p else els[0]) for e in E}
            H=lift(Bg,els,add,neg,volt)
            if H.number_of_nodes()!=len(els)*Bg.number_of_nodes() or not nx.is_connected(H): continue
            lam=nx.edge_connectivity(H)
            key=(bn,gname,lam)
            ok = necklace(Bg,H,Bg.number_of_nodes()) if lam==2 else None
            stats.setdefault(key,[0,0]); stats[key][0]+=1
            if ok is False: stats[key][1]+=1; print("COUNTEREXAMPLE?",bn,gname,volt)
for k in sorted(stats): print(k, "covers:",stats[k][0], "lambda=2 non-necklace:",stats[k][1])
# negative control: NON-regular 3-sheet permutation cover of Q4 (e swaps sheets 0,1; f swaps 1,2)
Bg=bases()["Q4"]; E=list(Bg.edges()); e,f=E[0],E[5]
perm={x:(lambda s:s) for x in E}; perm[e]=lambda s:{0:1,1:0,2:2}[s]; perm[f]=lambda s:{0:0,1:2,2:1}[s]
H=nx.Graph([((u,s),(v,perm[(u,v)](s))) for (u,v) in E for s in range(3)])
print("neg control (irregular cover): connected",nx.is_connected(H),"lambda",nx.edge_connectivity(H),"necklace check:",necklace(Bg,H,16))
