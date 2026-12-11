import sys, os, random, subprocess, itertools, networkx as nx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g6 import write_mat
from sat import loadmat, solve
R=os.path.expanduser('~/MathDyad/subs-1211/R159/')
def mis(A, tag):
    p=R+'mats/'+tag+'.mat'; write_mat(A,p)
    o=subprocess.run(['bash','-c',f'ulimit -v 8000000; exec timeout 900 nice -n 19 {R}scripts/mis < {p}'],capture_output=True,text=True).stdout.split('\n')
    return o[0].split(' C4free=')[1], int(o[1].split('alpha=')[1].split()[0]), [int(t) for t in o[1].split('set:')[1].split()]
def tomat(g):
    n=g.number_of_nodes(); m=nx.convert_node_labels_to_integers(g); A=[[0]*n for _ in range(n)]
    for u,v in m.edges(): A[u][v]=A[v][u]=1
    return A
def nx_alpha(A):
    n=len(A); g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from((i,j) for i in range(n) for j in range(i+1,n) if not A[i][j])
    return max(len(c) for c in nx.find_cliques(g))
# positive controls with known answers
for tag,g,exp in [('petersen',nx.petersen_graph(),4),('C63',nx.cycle_graph(63),31),('21K3',nx.disjoint_union_all([nx.complete_graph(3)]*21),21)]:
    A=tomat(g); c4,a,_=mis(A,'ctrl_'+tag); print(f'POS {tag}: C4free={c4} alpha={a} expected={exp} nx_alpha={nx_alpha(A) if len(A)<=40 else "-"}')
H=[l.split() for l in open(os.path.expanduser('~/MathDyad/subs-1207/KRS/z159/witnesses/ctrl_H1_N35_K10.edges')) if l.strip() and not l.startswith('#')]
g=nx.Graph(); g.add_nodes_from(range(35)); g.add_edges_from((int(a),int(b)) for a,b in H); A=tomat(g)
c4,a,_=mis(A,'ctrl_H1'); print(f'POS H1 (LLR (C4,K10;35)-graph): e={g.number_of_edges()} C4free={c4} alpha={a} expected=9 nx_alpha={nx_alpha(A)}', solve(A,10,'h1'), solve(A,9,'h1'))
for t in ('ER4','ER5'):
    A=loadmat(R+f'mats/{t}.mat'); print(f'AGREE {t}: mine={mis(A,t+"_r")[1]} nx={nx_alpha(A)}')
# negative controls on each witness
random.seed(159)
for nm,m in [('R_C4_K12_N43',12),('R_C4_K14_N52',14),('R_C4_K16_N63',16),('R_C4_K17_N66',17)]:
    A=loadmat(R+f'mats/{nm}.mat'); n=len(A)
    # (1) add one edge u-v closing a path u-a-b-v -> C4
    cands=[(u,v) for u in range(n) for v in range(u+1,n) if not A[u][v] and any(A[u][a] and A[a][b] and A[b][v] and len({u,a,b,v})==4 for a in range(n) if A[u][a] for b in range(n) if A[a][b])]
    u,v=random.choice(cands); B=[r[:] for r in A]; B[u][v]=B[v][u]=1
    c4,a,_=mis(B,f'neg1_{nm}'); print(f'NEG {nm} +edge({u},{v}) closing a 3-path: C4free={c4} (expect NO)')
    # (2) delete edges from x (not in a max independent set S) to S -> alpha >= m
    _,a0,S=mis(A,f'tmp_{nm}'); x=random.choice([w for w in range(n) if w not in S])
    C=[r[:] for r in A]
    for s in S: C[x][s]=C[s][x]=0
    c4,a,_=mis(C,f'neg2_{nm}'); print(f'NEG {nm} -edges(x={x} to S): alpha={a} (expect >= {m})', 'SAT@m:', solve(C,m,'n2')[0])
