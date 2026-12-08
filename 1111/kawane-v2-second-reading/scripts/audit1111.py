import itertools, sys
Z='/home/exedev/MathDyad/subs-1208/KB8/u1111/zip/'
def load(p):
    L=open(p).read().split(); n=int(L[0]); E=[(int(L[i]),int(L[i+1])) for i in range(1,len(L),2)]
    adj=[0]*n
    for u,v in E: adj[u]|=1<<v; adj[v]|=1<<u
    return n,E,adj
def cnf(p):
    cl=[];hdr=None
    for line in open(p):
        if line.startswith('c') or not line.strip(): continue
        if line.startswith('p'): hdr=line.split(); continue
        xs=list(map(int,line.split())); assert xs[-1]==0; cl.append(tuple(xs[:-1]))
    return hdr,cl
def c5s(n,adj):
    out=set()
    for S in itertools.combinations(range(n),5):
        m=sum(1<<v for v in S)
        if all(bin(adj[v]&m).count('1')==2 for v in S):
            # 2-regular on 5 vertices => C5 (only option)
            out.add(frozenset(S))
    return out
def bip(adj,R):
    seen=0
    while R&~seen:
        r=(R&~seen)&-(R&~seen); side=[r,0]; fr=r; p=0; seen|=r
        while fr:
            nb=0; f=fr
            while f:
                b=f&-f; f^=b; nb|=adj[b.bit_length()-1]
            nb&=R
            if nb&side[p]: return False
            nw=nb&~seen; side[1-p]|=nb; seen|=nw; fr=nw; p=1-p
    return True
# 1. independent C5-transversal CNFs
for g,f in [('G22','G22_chi5_in_F'),('G24','G24_7reg_chi5_in_F'),('M4','Refute_M4_Grotzsch_chi4_in_F')]:
    n,E,adj=load(Z+'01_graphs/'+f+'.edges'); hdr,cl=cnf(Z+'06_table3_refutations/'+g+'_indep_c5_transversal.cnf')
    edgecl={frozenset((-(u+1),-(v+1))) for u,v in E}; C=c5s(n,adj); c5cl={frozenset(v+1 for v in S) for S in C}
    got=[frozenset(c) for c in cl]; gs=set(got)
    extra=[c for c in got if c not in edgecl and c not in c5cl]
    print(f"{g}: n={n} m={len(E)} my C5={len(C)} | cnf clauses={len(cl)} hdr={hdr[2:]} | missing edges={len(edgecl-gs)} missing C5={len(c5cl-gs)} unjustified={len(extra)}")
# 2. Dense G*32 3col CNF audit (var v*k+c+1)
n,E,adj=load(Z+'01_graphs/Refute_Dense_Gstar32_chi4_in_F.edges'); hdr,cl=cnf(Z+'06_table3_refutations/Dense_Gstar32_3col.cnf'); k=3
alo={frozenset(v*k+c+1 for c in range(k)) for v in range(n)}
amo={frozenset((-(v*k+a+1),-(v*k+b+1))) for v in range(n) for a in range(k) for b in range(a+1,k)}
ed={frozenset((-(u*k+c+1),-(v*k+c+1))) for u,v in E for c in range(k)}
allowed=alo|amo|ed; got={frozenset(c) for c in cl}
print(f"G*32 3col: n={n} m={len(E)} clauses={len(cl)} unjustified={len(got-allowed)} missing_edge_clauses={len(ed-got)} missing_ALO={len(alo-got)}")
tri=sum(1 for u,v in E for w in range(n) if adj[u]>>w&1 and adj[v]>>w&1)//3
print("G*32 triangles:",tri)
# 3. Circ(41) domination
S={1,4,10,16,18,23,25,31,37,40}; n=41
adj=[sum(1<<((v+d)%n) for d in S) for v in range(n)]; ALL=(1<<n)-1
def dom(T):
    N=0
    for t in T: N|=adj[t]|(1<<t)
    return bip(adj,ALL&~N)
trip=sum(dom(T) for T in itertools.combinations(range(n),3))
print("Circ41 dominating triples:",trip,"of",41*40*39//6)
# negative control for the domination test: G22 has gamma_odd=3 (paper/KB2), so some triple must succeed
n2,E2,adj2=load(Z+'01_graphs/G22_chi5_in_F.edges'); A2=(1<<n2)-1
def dom2(T):
    N=0
    for t in T: N|=adj2[t]|(1<<t)
    return bip(adj2,A2&~N)
print("control G22: dominating pairs",sum(dom2(T) for T in itertools.combinations(range(n2),2)),"triples",sum(dom2(T) for T in itertools.combinations(range(n2),3)))
four=0; domsets=set()
for T in itertools.combinations(range(n),4):
    if dom(T): four+=1; domsets.add(frozenset(T))
print("Circ41 dominating 4-sets:",four,"of",sum(1 for _ in itertools.combinations(range(n),4)))
paths=0; pathsets=set(); tot=0
for a in range(n):
    for b in range(n):
        if not adj[a]>>b&1: continue
        for c in range(n):
            if c==a or not adj[b]>>c&1: continue
            for d in range(n):
                if d in (a,b) or not adj[c]>>d&1: continue
                tot+=1
                if frozenset((a,b,c,d)) in domsets: paths+=1; pathsets.add(frozenset((a,b,c,d)))
print("Circ41 4-vertex paths (unordered):",tot//2," dominating:",paths//2," distinct dominating vertex sets spanning a P4:",len(pathsets))
