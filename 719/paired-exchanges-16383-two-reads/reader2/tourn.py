import itertools, numpy as np
def pidx(n):
    d={};c=0
    for j in range(n):
        for i in range(j):
            d[(i,j)]=c;c+=1   # bit C(j,2)+i
    return d
P5=pidx(5);P6=pidx(6);P7=pidx(7)
def arc(w,P,i,j):  # True if i->j
    if i<j: return (w>>P[(i,j)])&1==1
    return (w>>P[(j,i)])&1==0
def relabel5(w,perm):  # new tournament where perm[u] = old vertex for new u
    out=0
    for (a,b),bit in P5.items():
        if arc(w,P5,perm[a],perm[b]): out|=1<<bit
    return out
A=set()
for w in (66,200):
    for perm in itertools.permutations(range(5)): A.add(relabel5(w,perm))
print('orbit total',len(A),'(expect 144)')
orb=[len({relabel5(w,pm) for pm in itertools.permutations(range(5))}) for w in (66,200)];print('orbit sizes',orb)
# 6 vertex test with reference vertex ref
def test6(w,ref):
    # vertices 0..5 ; make ref a sink by reversing arcs between O (out-nbrs of ref) and V\O
    O={v for v in range(6) if v!=ref and arc(w,P6,ref,v)}
    others=[v for v in range(6) if v!=ref]
    def a2(u,v):
        x=arc(w,P6,u,v)
        if (u in O)!=(v in O): x=not x   # cross cut arcs reversed (ref is outside O)
        return x
    # check ref is sink
    assert all(a2(u,ref) for u in others)
    out=0
    for (a,b),bit in P5.items():
        if a2(others[a],others[b]): out|=1<<bit
    return out in A
for ref in range(6):
    t=[test6(w,ref) for w in range(1<<15)]
    if ref==0: T0=np.array(t); print('pass count',sum(t),'of',1<<15,'=',sum(t)/(1<<15),'expect',9/64)
    else: print('ref',ref,'same as ref0:', (np.array(t)==T0).all())
# 5-vertex cap: any 6-set <=2 passing 5-subsets
def sub_idx(w,P_from,P_to,verts):
    out=0
    for a in range(len(verts)):
        for b in range(a):
            pass
    return out
# 6-vertex: count of passing 5-subsets over all 2^15
mx=0
Aarr=np.zeros(1<<10,bool)
for x in A: Aarr[x]=True
W=np.arange(1<<15,dtype=np.int64)
cnt=np.zeros(1<<15,int)
for v in range(6):
    vs=[u for u in range(6) if u!=v]
    idx=np.zeros(1<<15,dtype=np.int64)
    for b in range(5):
        for a in range(b):
            idx|=((W>>P6[(vs[a],vs[b])])&1)<<P5[(a,b)]
    cnt+=Aarr[idx]
print('max passing 5-subsets in a 6-set',cnt.max(), 'dist',np.bincount(cnt))
# 7-vertex cap for the six-label test
T0i=T0.astype(np.int64)
W=np.arange(1<<21,dtype=np.int64)
cnt=np.zeros(1<<21,dtype=np.int8)
for v in range(7):
    vs=[u for u in range(7) if u!=v]
    idx=np.zeros(1<<21,dtype=np.int64)
    for b in range(6):
        for a in range(b):
            idx|=((W>>P7[(vs[a],vs[b])])&1)<<P6[(a,b)]
    cnt+=T0i[idx].astype(np.int8)
print('max passing 6-subsets in a 7-set',cnt.max(),'dist',np.bincount(cnt))
# invariance of test under all relabellings of a 6-set (sample)
import random
bad=0
for _ in range(300):
    w=random.randrange(1<<15); perm=list(range(6)); random.shuffle(perm)
    w2=0
    for (a,b),bit in P6.items():
        if arc(w,P6,perm[a],perm[b]): w2|=1<<bit
    bad+= (T0[w]!=T0[w2])
print('relabel-invariance failures in 300 samples',bad)
