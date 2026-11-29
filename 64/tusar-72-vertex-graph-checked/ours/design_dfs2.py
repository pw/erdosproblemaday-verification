"""Independent check (main seat, 2026-11-28) of: in the family 'Petersen base, each vertex -> single vertex U1, triangle K3,
H7 or H8* (any port assignment)', no design on <= 71 vertices avoids cycles of length 4, 8, 16; minimum is 72.
Path-length sets are recomputed here from the pieces of the submitted graph (simple paths inside the piece);
Petersen cycles enumerated by our own DFS; search = exhaustive DFS with branch-and-bound on size."""
import itertools, sys
E=[tuple(map(int,l.split())) for l in open('/home/exedev/MathDyad/subs-1128/E11_64_1035/A64/edges.txt').read().split('\n')[1:] if l.strip()]
adj={}
for a,b in E: adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
pieces={'K3':[38,39,40],'H7':[16,17,18,19,20,21,22],'H8':[0,1,2,3,4,5,6,7]}
def ports(p):
    S=set(p); return sorted(v for v in p if adj[v]-S)
def pathlens(p,s,t):
    S=set(p); out=set()
    def go(v,seen,L):
        if v==t: out.add(L); return
        for w in adj[v]:
            if w in S and w not in seen: go(w,seen|{w},L+1)
    go(s,{s},0); return out
def cycles_inside(p):
    S=set(p); out=set()
    for s in p:
        def go(v,seen,L):
            for w in adj[v]:
                if w==s and L>=2: out.add(L+1)
                if w in S and w not in seen and w>s: go(w,seen|{w},L+1)
        go(s,{s},0)
    return out
LIB={'U1':(1,{(0,1):{0},(0,2):{0},(1,2):{0}})}
for nm,p in pieces.items():
    P=ports(p); assert len(P)==3, (nm,P)
    ps={(i,j):pathlens(p,P[i],P[j]) for i,j in [(0,1),(0,2),(1,2)]}
    for k,v in ps.items(): assert v==set(range(min(v),max(v)+1)), (nm,k,sorted(v))   # interval
    LIB[nm]=(len(p),ps); print(nm,len(p),'ports',P,{k:(min(v),max(v)) for k,v in ps.items()},'inside cycles',sorted(cycles_inside(p)))
# Petersen
PE=[(i,(i+1)%5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]+[(i,i+5) for i in range(5)]
pa={v:set() for v in range(10)}
for a,b in PE: pa[a].add(b); pa[b].add(a)
cyc=set()
for s in range(10):
    def go(v,path):
        for w in pa[v]:
            if w==s and len(path)>=3: cyc.add(tuple(path) if path[1]<path[-1] else tuple([path[0]]+path[1:][::-1]))
            if w>s and w not in path: go(w,path+[w])
    go(s,[s])
cyc=sorted(cyc); from collections import Counter; print('Petersen cycles',len(cyc),Counter(len(c) for c in cyc))
# options per vertex: (name,size, {frozenset({a,b}): (lo,hi)}) over all port bijections (deduped)
OPT={}
for v in range(10):
    nb=sorted(pa[v]); seen=set(); OPT[v]=[]
    for nm,(sz,ps) in LIB.items():
        for perm in itertools.permutations(range(3)):
            port={nb[i]:perm[i] for i in range(3)}
            iv={}
            for a,b in itertools.combinations(nb,2):
                i,j=sorted((port[a],port[b])); s=ps[(i,j)]; iv[frozenset((a,b))]=(min(s),max(s))
            key=(nm,tuple(sorted((tuple(sorted(k)),x) for k,x in iv.items())))
            if key not in seen: seen.add(key); OPT[v].append((nm,sz,iv))
BAD={4,8,16}
order=list(range(10))
cyc_by_last={}
for c in cyc: cyc_by_last.setdefault(max(order.index(x) for x in c),[]).append(c)
def ok(c,asg):
    r=len(c); lo=hi=r
    for k in range(r):
        v=c[k]; e=frozenset((c[k-1],c[(k+1)%r])); a,b=asg[v][2][e]; lo+=a; hi+=b
    return not any(lo<=x<=hi for x in BAD)
INSIDE={'U1':set(),'K3':{3},'H7':cycles_inside(pieces['H7']),'H8':cycles_inside(pieces['H8'])}
assert not any(INSIDE[n]&BAD for n in INSIDE)

GAPS=[(-10**9,3),(5,7),(9,15),(17,10**9)]
MAXLO=max(iv[0] for v in OPT for o in OPT[v] for iv in o[2].values())   # largest possible run start contributed by one piece
order=[0,1,2,3,4,5,7,9,6,8]
pos={v:i for i,v in enumerate(order)}
cyc_at={i:[c for c in cyc if any(pos[x]==i for x in c)] for i in range(10)}
def feasible(c,asg):
    r=len(c); plo=phi=r; u=0
    for k in range(r):
        v=c[k]
        if v in asg:
            a,b=asg[v][2][frozenset((c[k-1],c[(k+1)%r]))]; plo+=a; phi+=b
        else: u+=1
    if u==0: return not any(plo<=x<=phi for x in BAD)
    return any(phi<=gh and plo+MAXLO*u>=gl for gl,gh in GAPS)   # necessary condition (sound prune)
best=[10**9,None]; nodes=[0]; sols=[0]
def dfs(i,asg,size,bound):
    nodes[0]+=1
    if size+(10-i)>bound: return
    if i==10:
        sols[0]+=1
        if size<best[0]: best[0]=size; best[1]=dict(asg)
        return
    v=order[i]
    for o in OPT[v]:
        asg[v]=o
        if all(feasible(c,asg) for c in cyc_at[i]): dfs(i+1,asg,size+o[1],bound)
        del asg[v]
B=int(sys.argv[1]) if len(sys.argv)>1 else 80
print('MAXLO',MAXLO,'options per vertex',[len(OPT[v]) for v in range(10)])
dfs(0,{},0,B)
print('bound',B,'nodes',nodes[0],'designs_within_bound',sols[0],'best',best[0], {v:best[1][v][0] for v in sorted(best[1])} if best[1] else None)
