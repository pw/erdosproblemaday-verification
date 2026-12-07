# Independent class-F checker for #1111 (KB2). Reads .edges files (line1 n, then u v).
import sys, itertools, json
from pysat.solvers import Cadical153
def load(path):
    L=[l.split() for l in open(path) if l.strip()]
    n=int(L[0][0]); E=[(int(a),int(b)) for a,b in L[1:]]
    return n,E
def adj(n,E):
    A=[0]*n
    for a,b in E: A[a]|=1<<b; A[b]|=1<<a
    return A
def triangles(n,A):
    return sum(bin(A[u]&A[v]).count('1') for u in range(n) for v in range(u+1,n) if A[u]>>v&1)//3
def bipartite(n,A,mask):
    col={}
    for s in range(n):
        if not mask>>s&1 or s in col: continue
        col[s]=0; st=[s]
        while st:
            x=st.pop(); nb=A[x]&mask
            while nb:
                y=(nb&-nb).bit_length()-1; nb&=nb-1
                if y not in col: col[y]=col[x]^1; st.append(y)
                elif col[y]==col[x]: return False
    return True
def chordless_cycles(n,A,root_only=None):
    out=[]
    roots=range(n) if root_only is None else [root_only]
    for r in roots:
        allowed=((1<<n)-1) & ~((1<<(r+1))-1) if root_only is None else ((1<<n)-1)&~1
        def ext(path,forb):
            pk=path[-1]; cand=A[pk]&allowed&~forb
            while cand:
                w=(cand&-cand).bit_length()-1; cand&=cand-1
                if A[w]>>r&1:
                    if len(path)>=2 and path[1]<w: out.append(path+[w])
                    continue
                ext(path+[w], forb|A[pk]|(1<<pk))
        # forb: vertices adjacent to path[0..k-1] (excluding root adjacency handled separately) plus path vertices
        for p1 in range(n):
            if A[r]>>p1&1 and allowed>>p1&1:
                ext([r,p1], (1<<r)|(1<<p1))
    return out
def classF(n,A,cycles):
    full=(1<<n)-1; bad=None; nodd=0
    for C in cycles:
        if len(C)%2==0: continue
        nodd+=1; NC=0
        for v in C: NC|=A[v]|(1<<v)
        if not bipartite(n,A,full&~NC): bad=C; break
    return bad,nodd
def colorable(n,E,k):
    s=Cadical153(); v=lambda x,c:x*k+c+1
    for x in range(n): s.add_clause([v(x,c) for c in range(k)])
    for a,b in E:
        for c in range(k): s.add_clause([-v(a,c),-v(b,c)])
    r=s.solve(); s.delete(); return r
def chi(n,E,lo=2,hi=8):
    for k in range(lo,hi+1):
        if colorable(n,E,k): return k
def gamma_odd(n,A,maxk=5,trans=False):
    full=(1<<n)-1
    for k in range(0,maxk+1):
        it=( (0,)+c for c in itertools.combinations(range(1,n),k-1)) if (trans and k>0) else itertools.combinations(range(n),k)
        for T in it:
            NT=0
            for t in T: NT|=A[t]|(1<<t)
            if bipartite(n,A,full&~NT): return k
    return None
def oddgirth(cycles):
    o=[len(c) for c in cycles if len(c)%2]; return min(o) if o else None
if __name__=='__main__':
    for p in sys.argv[1:]:
        n,E=load(p); A=adj(n,E)
        tri=triangles(n,A); cyc=chordless_cycles(n,A)
        from collections import Counter
        cnt=Counter(len(c) for c in cyc if len(c)%2)
        bad,nodd=classF(n,A,cyc)
        deg=sorted(set(bin(a).count('1') for a in A))
        print(p.split('/')[-1], f"n={n} m={len(E)} deg={deg} triangles={tri} oddgirth={oddgirth(cyc)} chordless_odd={nodd if bad is None else 'stopped'} bylen={dict(sorted(cnt.items()))} inF={bad is None}", ("anticomplete_partner_of="+str(bad)) if bad else "", flush=True)
