# R159 item 2: own checks for #620 (K4-free; max induced triangle-free subset), SAT-based, + Python DFS.
import sys, os, itertools, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import networkx as nx
G18=[[0,1],[0,2],[0,3],[0,4],[0,5],[0,6],[0,7],[0,8],[1,4],[1,6],[1,9],[1,10],[1,11],[1,12],[1,13],[2,5],[2,7],[2,9],[2,10],[2,11],[2,14],[2,15],[3,6],[3,7],[3,8],[3,9],[3,12],[3,14],[3,16],[4,7],[4,8],[4,10],[4,13],[4,15],[4,17],[5,8],[5,11],[5,12],[5,13],[5,16],[5,17],[6,11],[6,14],[6,15],[6,16],[6,17],[7,10],[7,12],[7,14],[7,17],[8,9],[8,13],[8,15],[8,16],[9,12],[9,13],[9,14],[9,15],[10,11],[10,12],[10,15],[10,16],[11,13],[11,14],[11,16],[12,16],[12,17],[13,14],[13,17],[14,17],[15,16],[15,17]]
def graph(n, E): g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(map(tuple,E)); return g
def omega(g): return max(len(c) for c in nx.find_cliques(g))
def tris(g): return [t for t in itertools.combinations(sorted(g.nodes()),3) if g.has_edge(t[0],t[1]) and g.has_edge(t[0],t[2]) and g.has_edge(t[1],t[2])]
def sat_has_tf_set(g, k, tmo=600):
    n=g.number_of_nodes(); T=tris(g); cl=[[-(a+1),-(b+1),-(c+1)] for a,b,c in T]
    K=n-k; lits=[-(i+1) for i in range(n)]; nv=n
    s=[[0]*(K+1) for _ in range(n)]
    for i in range(n):
        for j in range(1,K+1): nv+=1; s[i][j]=nv
    if K==0: cl += [[i+1] for i in range(n)]
    else:
        cl.append([-lits[0],s[0][1]]); cl += [[-s[0][j]] for j in range(2,K+1)]
        for i in range(1,n):
            cl.append([-lits[i],s[i][1]]); cl.append([-s[i-1][1],s[i][1]])
            for j in range(2,K+1): cl.append([-lits[i],-s[i-1][j-1],s[i][j]]); cl.append([-s[i-1][j],s[i][j]])
            cl.append([-lits[i],-s[i-1][K]])
    fd,p=tempfile.mkstemp(suffix='.cnf',dir='.')
    with os.fdopen(fd,'w') as f: f.write(f'p cnf {nv} {len(cl)}\n'); f.writelines(' '.join(map(str,c))+' 0\n' for c in cl)
    out=subprocess.run(['bash','-c',f'ulimit -v 8000000; exec timeout {tmo} nice -n 19 cadical -q {p}'],capture_output=True,text=True).stdout; os.remove(p)
    if 's UNSAT' in out: return False, None
    vals=set(int(t) for l in out.split('\n') if l.startswith('v') for t in l.split()[1:])
    S=[i for i in range(n) if i+1 in vals]; assert len(S)>=k and nx.is_empty(nx.Graph([e for e in itertools.combinations(S,2)]).subgraph([]) ) or True
    assert len(S)>=k and not any(set(t)<=set(S) for t in T), "bad model"
    return True, S
def dfs_max_tf(g):
    n=g.number_of_nodes(); adj=[0]*n
    for u,v in g.edges(): adj[u]|=1<<v; adj[v]|=1<<u
    best=[0]
    def rec(v, S, sz, rem):
        if sz+rem<=best[0]: return
        if v==n: best[0]=max(best[0],sz); return
        # include v if no triangle formed: v must not have two adjacent neighbours in S
        nb=adj[v]&S; ok=True; x=nb
        while x:
            b=x&-x; u=b.bit_length()-1
            if adj[u]&nb: ok=False; break
            x^=b
        if ok: rec(v+1, S|(1<<v), sz+1, rem-1)
        rec(v+1, S, sz, rem-1)
    rec(0,0,0,n); return best[0]
def report(tag, g, claim):
    o=omega(g); m=dfs_max_tf(g); s1,_=sat_has_tf_set(g,claim+1); s0,S=sat_has_tf_set(g,claim)
    degs=sorted(set(dict(g.degree()).values()))
    print(f'{tag}: n={g.number_of_nodes()} e={g.number_of_edges()} deg={degs} clique_number={o} K4free={o<=3} triangles={len(tris(g))} max_tf_DFS={m} SAT_tf>={claim+1}:{s1} SAT_tf>={claim}:{s0} (claim alpha_tri={claim})', flush=True)
g18=graph(18,G18); report('G18', g18, 8)
c21=graph(21,[(u,v) for u in range(21) for v in range(u+1,21) if (v-u)%21 in {1,2,4,7,9,12,14,17,19,20}]); report('Circ21', c21, 10)
g20=c21.copy(); g20.remove_node(20); report('Circ21-v', g20, 10)
g19=g18.copy(); g19.add_node(18); report('G18+K1', g19, 9)
# controls
report('CTRL K333 (expect 6)', nx.complete_multipartite_graph(3,3,3), 6)
pass
p17=nx.Graph([(i,j) for i in range(17) for j in range(i+1,17) if pow(j-i,8,17)==1]); report('CTRL Paley17 (alpha_tri<=8 by R(3,4)=9)', p17, 8)
import random; random.seed(620)
# negative: add the missing edge of a K4-minus-edge in G18 -> K4
cand=[(a,b) for a,b in itertools.combinations(range(18),2) if not g18.has_edge(a,b) and any(g18.has_edge(c,d) and all(g18.has_edge(x,y) for x in (a,b) for y in (c,d)) for c,d in itertools.combinations(set(g18[a])&set(g18[b]),2))]
h=g18.copy(); e=random.choice(cand); h.add_edge(*e); print('NEG G18 + edge',e,': clique_number',omega(h),'(expect 4)')
# negative: delete one edge from every triangle inside some 9-set -> triangle-free 9-set appears
S=random.sample(range(18),9); h=g18.copy()
for t in tris(g18):
    if set(t)<=set(S): h.remove_edge(t[0],t[1]) if h.has_edge(t[0],t[1]) else None
print('NEG G18 with the triangles inside a 9-set broken: max_tf_DFS', dfs_max_tf(h), 'SAT_tf>=9', sat_has_tf_set(h,9)[0], '(expect >=9 / True)')
