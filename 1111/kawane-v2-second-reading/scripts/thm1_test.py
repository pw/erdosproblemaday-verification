# Independent test of Kawane Theorem 1 EXPLICIT colourings (not just chi=3).
# (A) word conditions for Case 2 for all odd g in [9, 1001];
# (B) random graphs: C_g + X with odd girth >= g (g=7,9,11); apply HIS colouring rule; check proper.
# (C) negative control: same rule on graphs with odd girth 5 (C7 + X allowing 5-cycles) must sometimes fail.
import random, sys
from collections import deque
def words(g):
    k=(g-7)//2
    a=[0,1]*k+[0,1,2,1,2,0,2]; c=[0,1]*k+[0,1,0,1,2,0,1]
    return a,c
badw=0
for g in range(9,1002,2):
    a,c=words(g)
    for i in range(g):
        if a[i]==a[(i+1)%g] or a[i]==a[(i+3)%g] or c[i]==c[(i+1)%g] or c[i] in (a[(i-1)%g],a[(i+1)%g]): badw+=1
print("A: word-condition failures over odd g in [9,1001]:",badw)
def oddgirth(n,adj):
    best=10**9
    for s in range(n):
        dist={(s,0):0}; q=deque([(s,0)])
        while q:
            u,p=q.popleft(); d=dist[(u,p)]
            if d>=best: break
            for w in adj[u]:
                st=(w,1-p)
                if st not in dist: dist[st]=d+1; q.append(st)
        if (s,1) in dist: best=min(best,dist[(s,1)])
    return best
def build(g,nx,tries,rng,enforce=True):
    n=g+nx; adj=[set() for _ in range(n)]
    for i in range(g): adj[i].add((i+1)%g); adj[(i+1)%g].add(i)
    typ={}
    for x in range(g,n):
        i=rng.randrange(g)
        if rng.random()<0.5: nb=[i]; typ[x]=('S',i)
        else: nb=[(i-1)%g,(i+1)%g]; typ[x]=('D',i)
        for v in nb: adj[x].add(v); adj[v].add(x)
    if enforce: assert oddgirth(n,adj)>=g
    for _ in range(tries):
        x,y=rng.sample(range(g,n),2)
        if y in adj[x]: continue
        adj[x].add(y); adj[y].add(x)
        og=oddgirth(n,adj)
        if (enforce and og<g) or og<5:  # never allow triangles even in negative control
            adj[x].discard(y); adj[y].discard(x)
    return n,adj,typ
def colour(g,n,adj,typ):
    col={}
    if g==7:
        I1v={1,3,6}; I2v={2,4,0}; I3v={5}
        I1S={0,2}; I1D={1,3,6}; I2S={1,3}; I2D={2,4,0}; I3S={4,6}; I3D={5}
        for i in range(7): col[i]=0 if i in I1v else (1 if i in I2v else 2)
        for x,(t,i) in typ.items():
            if t=='S' and i==5: continue
            if t=='S': col[x]=0 if i in I1S else (1 if i in I2S else 2)
            else: col[x]=0 if i in I1D else (1 if i in I2D else 2)
        for x,(t,i) in typ.items():
            if t=='S' and i==5:
                col[x]=0 if not any(col.get(w)==0 for w in adj[x] if w>=7) else 1
    else:
        a,c=words(g)
        for i in range(g): col[i]=c[i]
        for x,(t,i) in typ.items(): col[x]=a[(i+1)%g] if t=='S' else a[i]
    return all(col[u]!=col[w] for u in range(n) for w in adj[u])
rng=random.Random(20261208)
for g in (7,9,11):
    ok=0;tot=0;edges=0
    for t in range(40):
        n,adj,typ=build(g,rng.choice([14,20,28]),rng.choice([60,120,200]),rng)
        edges+=sum(len(a) for a in adj)//2 - g - sum(1 if typ[x][0]=='S' else 2 for x in typ)
        tot+=1; ok+=colour(g,n,adj,typ)
    print(f"B: g={g}: {ok}/{tot} random graphs (odd girth>={g}) properly coloured by Kawane's rule; mean X-X edges {edges/tot:.1f}")
# negative control: g=7 rule on graphs that DO contain 5-cycles
fail=0;tot=0
for t in range(40):
    n,adj,typ=build(7,20,200,rng,enforce=False); tot+=1
    fail+= (not colour(7,n,adj,typ))
print(f"C: negative control (odd girth 5 allowed, rule for g=7): rule FAILS on {fail}/{tot}")
