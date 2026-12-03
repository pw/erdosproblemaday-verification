# Seat C: independent checks of Sections 2.4 (Q4 decomposition), 3.1 (group F), 3.2 (step formula, 2825),
# 3.3 (girth 8 + Table 2 square-switch construction).  Own implementation of the group law.
import sys, itertools, numpy as np
from collections import deque
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]        # certificate bit order for z
PIDX = {p:k for k,p in enumerate(PAIRS)}
def beta(x, y, bil=True):
    z = 0
    for k,(i,j) in enumerate(PAIRS):
        if (y>>i)&1 and (x>>j)&1: z ^= 1<<k
    if not bil and (x&1) and (y&1) and ((y>>1)&1): z ^= 1   # non-bilinear perturbation (negative control)
    return z
def enc(x,z): return x | (z<<4)
def mul(a,b,bil=True):
    x,z = a&15, a>>4; y,w = b&15, b>>4
    return enc(x^y, z^w^beta(x,y,bil))
# ---- 1. Q4 Hamilton decomposition from Theorem 2.4
def check_hd(cycles, nverts, edges):
    used=set()
    for C in cycles:
        if sorted(C)!=list(range(nverts)) : return "not spanning"
        for a,b in zip(C, C[1:]+C[:1]):
            e=frozenset((a,b))
            if e not in edges: return f"non-edge {a}-{b}"
            if e in used: return f"edge reused {a}-{b}"
            used.add(e)
    return "OK" if used==edges else f"edges uncovered {len(edges)-len(used)}"
Q4E = {frozenset((v, v^(1<<i))) for v in range(16) for i in range(4)}
A=[0,1,3,2,6,4,5,7,15,11,9,13,12,14,10,8]; B=[0,2,10,11,3,7,6,14,15,13,5,1,9,8,12,4]
print("Q4 HD (paper):", check_hd([A,B],16,Q4E))
Bbad=B[:]; Bbad[3],Bbad[4]=Bbad[4],Bbad[3]
print("Q4 HD (neg control, swapped two vertices):", check_hd([A,Bbad],16,Q4E))
# ---- 2. associativity of F, all 1024^3 triples, + non-bilinear negative control
for bil in (True, False):
    P = np.array([[mul(a,b,bil) for b in range(1024)] for a in range(1024)], dtype=np.int32)
    bad=0
    for a in range(1024):
        lhs = P[P[a]][:, :]          # (a b) c  : rows b, cols c
        rhs = P[a][P]                # a (b c)
        bad += int((lhs!=rhs).sum())
    print(f"associativity bilinear={bil}: failing triples = {bad}")
    if bil: PT = P
P = PT
# identity, inverses, involutions, commutators, generation, centre
assert all(P[0,a]==a and P[a,0]==a for a in range(1024))
assert all((P[a]==0).sum()==1 for a in range(1024))
t=[enc(1<<i,0) for i in range(4)]
print("t_i involutions:", all(P[ti,ti]==0 for ti in t))
inv = {a:int(np.where(P[a]==0)[0][0]) for a in range(1024)}
def comm(a,b): return P[P[P[inv[a],inv[b]],a],b]
cs = {(i,j): comm(t[i],t[j]) for i in range(4) for j in range(i+1,4)}
print("[t_i,t_j] = (0,e_ij):", all(cs[(i,j)]==enc(0,1<<PIDX[(i,j)]) for (i,j) in cs))
centre=[a for a in range(1024) if all(P[a,b]==P[b,a] for b in range(1024))]
print("centre size", len(centre), "== {0}xW:", sorted(centre)==sorted(enc(0,z) for z in range(64)))
gen={0}; fr=[0]
while fr:
    nf=[]
    for g in fr:
        for ti in t:
            h=int(P[g,ti])
            if h not in gen: gen.add(h); nf.append(h)
    fr=nf
print("|<t0..t3>| =", len(gen))
allcomm_central = all(comm(a,b) in set(centre) for a in range(0,1024,7) for b in range(0,1024,11))
print("sampled commutators central (class<=2):", allcomm_central)
# ---- 3. step formula of Sec 3.2 == right multiplication by t_i (N=0 coordinates)
ok=True
for a in range(1024):
    x,z=a&15,a>>4
    for i in range(4):
        dz=0
        for j in range(i+1,4):
            if (x>>j)&1: dz ^= 1<<PIDX[(i,j)]
        if enc(x^(1<<i), z^dz)!=P[a,t[i]]: ok=False
print("Sec 3.2 step formula == right mult by t_i:", ok)
# Gaussian binomial count
def gb(n,k,q=2):
    num=den=1
    for i in range(k): num*=q**(n-i)-1; den*=q**(i+1)-1
    return num//den
print("Gaussian binomials [6,k]_2:", [gb(6,k) for k in range(7)], "sum", sum(gb(6,k) for k in range(7)))
# ---- 4. girth of Cay(F,{t_i})
adj=[[int(P[a,ti]) for ti in t] for a in range(1024)]
def girth(adj):
    n=len(adj); best=10**9
    for s in range(n):
        dist=[-1]*n; par=[-1]*n; dist[s]=0; dq=deque([s])
        while dq:
            u=dq.popleft()
            for w in adj[u]:
                if dist[w]<0: dist[w]=dist[u]+1; par[w]=u; dq.append(w)
                elif par[u]!=w: best=min(best, dist[u]+dist[w]+1)
    return best
print("girth Cay(F):", girth(adj))
print("girth Q4 (control, expect 4):", girth([[v^(1<<i) for i in range(4)] for v in range(16)]))
# ---- 5. Table 2: square switches + binary lifts -> HD of Cay(F)
ORDER=[(0,2),(1,3),(0,1),(2,3),(0,3),(1,2)]
SQ=[[0,64,320,256],[257,385,897,769],[512,576,706,642],[132,388,900,644],[397,456,968,909],[534,660,924,798]]
def step(lbl, i, s):          # graph with first s introduced bits; label 64x+z
    x,z=lbl>>6, lbl&63
    for k in range(s):
        p,q=ORDER[k]
        if i==p and (x>>q)&1: z^=1<<k
    return ((x^(1<<i))<<6)|z
def edges_of(s):
    V=[(x<<6)|z for x in range(16) for z in range(1<<s)]
    return V,{frozenset((v,step(v,i,s))) for v in V for i in range(4)}
def cyc_from_edges(E, V):
    nb={v:[] for v in V}
    for e in E:
        a,b=tuple(e); nb[a].append(b); nb[b].append(a)
    if any(len(nb[v])!=2 for v in V): return None
    start=V[0]; C=[start]; prev=None; cur=start
    while True:
        nxt=[w for w in nb[cur] if w!=prev][0] if prev is not None else nb[cur][0]
        if nxt==start: break
        C.append(nxt); prev,cur=cur,nxt
        if len(C)>len(V): return None
    return C if len(C)==len(V) else None
def run(skip=None):
    cycA=[x<<6 for x in A]; cycB=[x<<6 for x in B]
    for s in range(6):
        V,E=edges_of(s)
        r=check_hd([sorted(cycA),],0,set()) # dummy no-op
        EA={frozenset((a,b)) for a,b in zip(cycA,cycA[1:]+cycA[:1])}
        EB={frozenset((a,b)) for a,b in zip(cycB,cycB[1:]+cycB[:1])}
        assert EA|EB==E and not (EA&EB), f"stage {s}: not an HD of current graph"
        if s!=skip:
            sq=SQ[s]; se=[frozenset((sq[k],sq[(k+1)%4])) for k in range(4)]
            if not all(e in E for e in se): return f"stage {s}: square not in graph"
            inA=[e in EA for e in se]
            if inA not in ([True,False,True,False],[False,True,False,True]): return f"stage {s}: square not alternating {inA}"
            for e in se:
                if e in EA: EA.remove(e); EB.add(e)
                else: EB.remove(e); EA.add(e)
            cycA=cyc_from_edges(EA,V); cycB=cyc_from_edges(EB,V)
            if cycA is None or cycB is None: return f"stage {s}: switch broke a cycle"
        # lift in new bit s (pair ORDER[s])
        newV,newE=edges_of(s+1)
        def lift(C):
            L=[]; b=0
            for _ in range(2):
                for k,a in enumerate(C):
                    L.append(a|(b<<s))
                    nxt=C[(k+1)%len(C)]
                    i=[i for i in range(4) if step(a,i,s)==nxt][0]
                    p,q=ORDER[s]
                    if i==p and ((a>>6)>>q)&1: b^=1
                # end of one traversal
            return L if len(set(L))==len(L)==len(newV) else None
        cycA=lift(cycA); cycB=lift(cycB)
        if cycA is None or cycB is None: return f"stage {s}: lift not a single cycle (even voltage)"
    return cycA,cycB
res=run()
if isinstance(res,str): print("Table 2 construction FAILED:", res)
else:
    cA,cB=res
    # map labels 64x+z(intro order) -> my encoding, verify against Cayley graph of F built from mul()
    def tomine(l):
        x,z=l>>6,l&63; zz=0
        for k in range(6):
            if (z>>k)&1: zz|=1<<PIDX[ORDER[k]]
        return enc(x,zz)
    mA=[tomine(l) for l in cA]; mB=[tomine(l) for l in cB]
    CayE={frozenset((a,int(P[a,ti]))) for a in range(1024) for ti in t}
    print("Table 2 -> HD of Cay(F) (1024 vertices, 2048 edges):", check_hd([mA,mB],1024,CayE))
for sk in range(6):
    r=run(skip=sk); print(f"neg control skip switch {sk}:", r if isinstance(r,str) else "UNEXPECTED SUCCESS")
