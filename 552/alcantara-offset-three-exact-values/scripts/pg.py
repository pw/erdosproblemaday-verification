import sys, itertools
a=int(sys.argv[1]); q=2**a
poly={4:0b10011,3:0b1011,5:0b100101,6:0b1000011}[a]
def mul(x,y):
    r=0
    while y:
        if y&1: r^=x
        y>>=1; x<<=1
        if x>>a &1: x^=poly
    return r
pts=[]
for v in itertools.product(range(q),repeat=3):
    if v==(0,0,0): continue
    # normalize: first nonzero coord =1
    f=next(c for c in v if c)
    if f==1: pts.append(v)
assert len(pts)==q*q+q+1
idx={p:i for i,p in enumerate(pts)}
def dot(x,y): return mul(x[0],y[0])^mul(x[1],y[1])^mul(x[2],y[2])
n=len(pts)
adj=[set() for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i!=j and dot(pts[i],pts[j])==0: adj[i].add(j)
self_orth=[i for i in range(n) if dot(pts[i],pts[i])==0]
pole=idx[(1,1,1)]
assert len(self_orth)==q+1 and all(pole in adj[i] for i in self_orth)
# delete q-3 self-orth points, then one more surviving self-orth point and its neighbours
dele=set(self_orth[:q-3]); keep_so=self_orth[q-3]
dele|={keep_so}|adj[keep_so]
V=[i for i in range(n) if i not in dele]
print('q',q,'order',len(V),'expected',q*q-q+3)
Vs=set(V)
deg=[len(adj[i]&Vs) for i in V]
print('min deg',min(deg),'need >=',q-1)
# C4-free: every pair has <=1 common neighbour within V
c4free=all(len(adj[i]&adj[j]&Vs)<=1 for i in V for j in V if i<j) if len(V)<1500 else None
print('C4-free (all pairs <=1 common nbr):',c4free)
n_leaves=(q-1)**2+3
print('n=',n_leaves,'=> R(C4,K_{1,n}) >',len(V),'i.e. f(n)>=',len(V)+1,'target',n_leaves+q)
