import sys; sys.path.append('/home/exedev/.local/lib/python3.12/site-packages')
# Seat C independent encoder for f_{3,4}: n-vertex K4-free graph with every (k+1)-set containing a triangle.
# Optional case: vertex 0 has neighbourhood exactly {1..d}, G[{1..d}] = H (graph6 or edge list), all degrees in [d,k].
# Symmetry breaking (optional): rows of consecutive vertices in M={d+1..n-1} (or all vertices if no case) lex-ordered,
# columns of the two compared vertices excluded. Written independently of the submitter's script.
import sys, itertools, argparse
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def g6_edges(s):
    data=[ord(c)-63 for c in s.strip()]
    n=data[0]; bits=[]
    for x in data[1:]:
        for i in range(5,-1,-1): bits.append((x>>i)&1)
    E=[];p=0
    for j in range(1,n):
        for i in range(j):
            if bits[p]: E.append((i,j))
            p+=1
    return n,E

def build(n,k,d=None,H=None,sb=True,deg=True):
    pool=IDPool(); cls=[]
    e=lambda u,v: pool.id(('e',min(u,v),max(u,v)))
    for u,v in itertools.combinations(range(n),2): e(u,v)
    if d is not None:
        Hs={(min(a,b),max(a,b)) for a,b in H}
        for v in range(1,n): cls.append([e(0,v)] if v<=d else [-e(0,v)])
        for a,b in itertools.combinations(range(d),2):
            cls.append([e(a+1,b+1)] if (a,b) in Hs else [-e(a+1,b+1)])
    for q in itertools.combinations(range(n),4):
        cls.append([-e(x,y) for x,y in itertools.combinations(q,2)])
    t={}
    for a,b,c in itertools.combinations(range(n),3):
        x=pool.id(('t',a,b,c)); t[(a,b,c)]=x
        E3=[e(a,b),e(a,c),e(b,c)]
        for y in E3: cls.append([-x,y])
        cls.append([x]+[-y for y in E3])
    for S in itertools.combinations(range(n),k+1):
        cls.append([t[tr] for tr in itertools.combinations(S,3)])
    if deg:
        for v in range(n):
            L=[e(v,u) for u in range(n) if u!=v]
            c=CardEnc.atmost(lits=L,bound=k,top_id=pool.top,encoding=EncType.totalizer)
            pool.top=max(pool.top,c.nv); cls+=c.clauses
            if d is not None:
                c=CardEnc.atleast(lits=L,bound=d,top_id=pool.top,encoding=EncType.totalizer)
                pool.top=max(pool.top,c.nv); cls+=c.clauses
    if sb:
        rows=list(range(d+1,n)) if d is not None else list(range(n))
        for i,j in zip(rows,rows[1:]):
            cols=[c for c in range(n) if c not in (i,j)]
            eq_prev=None
            for c in cols:
                a,b=e(i,c),e(j,c)
                # under equality of prefix: a -> b
                cl=[-a,b]+([-eq_prev] if eq_prev else [])
                cls.append(cl)
                pool.top+=1; q=pool.top   # q <-> eq_prev & (a<->b)
                pre=[eq_prev] if eq_prev else []
                cls.append([-q,-a,b]); cls.append([-q,a,-b])
                if eq_prev: cls.append([-q,eq_prev])
                cls.append([q,a,b]+[-p for p in pre]); cls.append([q,-a,-b]+[-p for p in pre])
                eq_prev=q
    return pool,cls,e

def write(path,nv,cls):
    with open(path,'w') as f:
        f.write(f"p cnf {nv} {len(cls)}\n")
        for c in cls: f.write(" ".join(map(str,c))+" 0\n")

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('n',type=int); ap.add_argument('k',type=int)
    ap.add_argument('--g6'); ap.add_argument('--nosb',action='store_true'); ap.add_argument('out')
    a=ap.parse_args()
    d=H=None
    if a.g6: d,H=g6_edges(a.g6)
    pool,cls,_=build(a.n,a.k,d,H,sb=not a.nosb)
    nv=max(max(abs(x) for x in c) for c in cls)
    write(a.out,max(nv,pool.top),cls)
