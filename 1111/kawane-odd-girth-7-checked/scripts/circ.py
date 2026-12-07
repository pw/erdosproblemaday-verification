# Independent recomputation: all circulants Circ(n,S), S symmetric, triangle-free, containing a C5, in class F; report max gamma_odd, max chi.
import sys, os, itertools
sys.path.insert(0, os.path.dirname(__file__))
from fcheck import bipartite, chordless_cycles, gamma_odd, chi
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for n in range(lo,hi+1):
    H=n//2; FULL=(1<<n)-1
    rot=lambda m,k: ((m<<(k%n))|(m>>(n-k%n)))&FULL if k%n else m
    def sumset(A,B):
        r=0;b=B
        while b:
            k=(b&-b).bit_length()-1; b&=b-1; r|=rot(A,k)
        return r
    stats=dict(subsets=0,trifree=0,has5=0,inF=0); maxg=-1; maxc=0; gdist={}; hits=[]
    for bits in range(1,1<<H):
        stats['subsets']+=1
        S=0
        for d in range(1,H+1):
            if bits>>(d-1)&1: S|=(1<<d)|(1<<(n-d))
        S2=sumset(S,S)
        if S2&S: continue
        stats['trifree']+=1
        if not (sumset(S2,S2)&S): continue
        stats['has5']+=1
        A=[rot(S,v) for v in range(n)]
        cyc=chordless_cycles(n,A,root_only=0); bad=None
        for C in cyc:
            if len(C)%2==0: continue
            NC=0
            for v in C: NC|=A[v]|(1<<v)
            if not bipartite(n,A,FULL&~NC): bad=C; break
        if bad: continue
        stats['inF']+=1
        g=gamma_odd(n,A,5,trans=True); gdist[g]=gdist.get(g,0)+1
        E=[(u,v) for u in range(n) for v in range(u+1,n) if A[u]>>v&1]
        c=chi(n,E,3,7); maxc=max(maxc,c)
        if g>=4 or c>=6: hits.append(([d for d in range(1,H+1) if bits>>(d-1)&1],g,c))
        maxg=max(maxg,g)
    print(n, stats, 'gamma_dist',dict(sorted(gdist.items())), 'max_chi',maxc, 'hits(g>=4 or chi>=6)',hits, flush=True)
