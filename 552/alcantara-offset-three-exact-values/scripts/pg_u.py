import sys, random
def field(a, poly):
    q=1<<a
    def mul(x,y):
        r=0
        while y:
            if y&1: r^=x
            y>>=1; x<<=1
            if x&q: x^=poly
        return r
    M=[[mul(x,y) for y in range(q)] for x in range(q)]
    for x in range(1,q): assert any(M[x][y]==1 for y in range(q)), "not a field"
    return q,M
def run(a,poly,seed):
    q,M=field(a,poly)
    pts=[]
    for x in range(q):
        for y in range(q):
            pts.append((1,x,y))
    for y in range(q): pts.append((0,1,y))
    pts.append((0,0,1)); assert len(pts)==q*q+q+1
    dot=lambda P,Q: M[P[0]][Q[0]]^M[P[1]][Q[1]]^M[P[2]][Q[2]]
    V=len(pts); adj=[set() for _ in range(V)]
    for i in range(V):
        for j in range(i+1,V):
            if dot(pts[i],pts[j])==0: adj[i].add(j); adj[j].add(i)
    absol=[i for i in range(V) if dot(pts[i],pts[i])==0]; assert len(absol)==q+1
    rnd=random.Random(seed); rnd.shuffle(absol)
    dele=set(absol[:q-3]); P=absol[q-3]
    dele|={P}|adj[P]
    keep=[i for i in range(V) if i not in dele]
    K=set(keep)
    degs=[len(adj[i]&K) for i in keep]
    # C4-free: every pair of kept vertices has <=1 common kept neighbour
    cnt={}
    bad=0
    for v in keep:
        nb=sorted(adj[v]&K)
        for i in range(len(nb)):
            for j in range(i+1,len(nb)):
                key=(nb[i],nb[j]); cnt[key]=cnt.get(key,0)+1
                if cnt[key]>1: bad+=1
    n=(q-1)**2+3; Nv=len(keep)
    print(f"q={q} seed={seed}: vertices={Nv} (q^2-q+3={q*q-q+3}) mindeg={min(degs)} C4-violations={bad} "
          f"complement maxdeg={Nv-1-min(degs)} vs n-1={n-1} -> R(C4,K1,{n}) > {Nv}: {bad==0 and Nv-1-min(degs)<=n-1}")
    return keep,adj
run(4,0b10011,1); run(4,0b10011,2); run(6,0b1000011,1)
# negative control: delete one fewer absolute point's neighbourhood step skipped -> pole keeps degree 4? check a graph with an extra vertex
q,M=field(4,0b10011)
