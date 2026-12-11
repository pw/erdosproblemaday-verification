# decode the n=12 model to a 3-colouring and check by my own DFS that colour0 has no C4, colour1 no C6, colour2 no C9
import itertools, sys
n=12; E=[(u,v) for u in range(n) for v in range(u+1,n)]
lits=set()
for l in open('k12.out'):
    if l.startswith('v'): lits.update(int(t) for t in l.split()[1:])
col={}
for i,(u,v) in enumerate(E):
    cs=[c for c in range(3) if 3*i+c+1 in lits]; assert len(cs)==1, (u,v,cs); col[(u,v)]=cs[0]
def adj(c):
    A=[set() for _ in range(n)]
    for (u,v),k in col.items():
        if k==c: A[u].add(v); A[v].add(u)
    return A
def has_cycle(A,L):
    # simple cycle of length exactly L: DFS from each start s, only through vertices > s
    for s in range(n):
        st=[(s,[s])]
        while st:
            x,path=st.pop()
            if len(path)==L:
                if s in A[x]: return path
                continue
            for y in A[x]:
                if y>s and y not in path: st.append((y,path+[y]))
    return None
for c,L in ((0,4),(1,6),(2,9)):
    print('colour',c,'edges',sum(1 for k in col.values() if k==c),'C%d'%L, has_cycle(adj(c),L))
# controls: the detector must find cycles where they exist
K=[set(range(n))-{i} for i in range(n)]
print('control K12 has C9:', has_cycle(K,9) is not None, '| C12 has C9:', has_cycle([{(i-1)%n,(i+1)%n} for i in range(n)],9) is not None)
