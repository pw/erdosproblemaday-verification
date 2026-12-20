# Independent brute-force check of the 5- and 6-label tests in marked-pairs Section 6.
import itertools
def arc(T,i,j):  # T: dict frozenset->(a,b) meaning a->b
    return T[(i,j)] if (i,j) in T else not T[(j,i)]
def word(T,vs):  # vs ordered list of 5 vertices; bit C(j,2)+i set iff vs[i]->vs[j]
    w=0
    for j in range(5):
        for i in range(j):
            if arc(T,vs[i],vs[j]): w|=1<<(j*(j-1)//2+i)
    return w
# orbit set A: all relabellings of words 66 and 200
def tour_from_word(w,n=5):
    T={}
    for j in range(n):
        for i in range(j):
            T[(i,j)]=bool(w>>(j*(j-1)//2+i)&1)
    return T
A=set()
for w0 in (66,200):
    T0=tour_from_word(w0); orb=set()
    for perm in itertools.permutations(range(5)):
        orb.add(word(T0,list(perm)))
    print('orbit of',w0,'size',len(orb)); A|=orb
print('|A|=',len(A),'prob',len(A)/1024)
def full(n,bits):
    T={}; b=0
    for j in range(n):
        for i in range(j):
            T[(i,j)]=bool(bits>>b&1); b+=1
    return T
def pass5(T,S): return word(T,sorted(S)) in A
def sinknorm(T,S,ref):
    # reverse arcs across cut between out-neighbours of ref and others (within S), so ref becomes sink
    out={v for v in S if v!=ref and arc(T,ref,v)}
    def a2(i,j):
        x=arc(T,i,j)
        return (not x) if ((i in out)!=(j in out)) else x
    return a2
def pass6(T,S,ref=None):
    S=sorted(S); ref=S[0] if ref is None else ref
    a2=sinknorm(T,S,ref); rest=[v for v in S if v!=ref]
    Tn={(i,j):a2(i,j) for i in rest for j in rest if i<j}
    return word(Tn,rest) in A
# 5-set cap: every tournament on 6 points, number of passing 5-subsets <=2 ; also negative control
mx=0; cnt5=0
for bits in range(1<<15):
    T=full(6,bits)
    c=sum(pass5(T,S) for S in itertools.combinations(range(6),5)); mx=max(mx,c)
    cnt5+=pass5(T,range(5))
print('5-label: max passing deletions on 6 points =',mx,' density',cnt5/(1<<15))
# 6-label: reference independence on all 6-point tournaments, density
dep=0; cnt6=0
for bits in range(1<<15):
    T=full(6,bits); vals={pass6(T,range(6),r) for r in range(6)}
    dep+= len(vals)>1; cnt6+= pass6(T,range(6))
print('6-label: reference-dependent tournaments',dep,' density',cnt6/(1<<15))
# 6-label cap on 7 points (2^21 tournaments) -- sampled exhaustively in chunks
import random
mx6=0
for bits in range(1<<21):
    T=full(7,bits)
    c=0
    for S in itertools.combinations(range(7),6):
        if pass6(T,S):
            c+=1
            if c>2: break
    if c>mx6: mx6=c
    if c>2: print('VIOLATION',bits); break
print('6-label: max passing deletions on 7 points =',mx6)
# negative control: a test accepting a fixed-orientation pattern of density 1/2 must violate the cap
mxn=0
for bits in range(1<<15):
    T=full(6,bits); c=sum(arc(T,min(S),max(S)) for S in itertools.combinations(range(6),5)); mxn=max(mxn,c)
print('control (accept if min->max): max passing deletions',mxn,'(must exceed 2)')
