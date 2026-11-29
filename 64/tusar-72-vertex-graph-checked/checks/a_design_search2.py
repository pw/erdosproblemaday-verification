"""Faster exhaustive Petersen design search. All gadget port-to-port path-length sets in the library are integer
INTERVALS (asserted), so a base cycle's lifted lengths form the interval [r+sum(min), r+sum(max)] (Minkowski sum of
intervals); the design is valid iff every such interval avoids 4, 8, 16 (gadget-internal cycles are 3,5,6,7)."""
import sys, itertools
sys_argv=sys.argv[:]; sys.argv=[sys.argv[0]]
src=open('scripts/a_design_search.py').read().split("found=Counter()")[0]
exec(src)
BOUND=int(sys_argv[1]) if len(sys_argv)>1 else 72
def interval(S):
    bits=[i for i in range(40) if S>>i&1]; lo,hi=bits[0],bits[-1]
    assert bits==list(range(lo,hi+1)), bits
    return lo,hi
IOPT={}
for v in P:
    IOPT[v]=[]
    for name,size,f in OPT[v]:
        IOPT[v].append((name,size,{(a,b):interval(f(a,b)) for a in nbr[v] for b in nbr[v] if a!=b}))
order=[0,1,2,3,4,5,7,9,6,8]
pos={v:i for i,v in enumerate(order)}
last={}
for c in cycles: last.setdefault(max(c,key=lambda v:pos[v]),[]).append(c)
def bad(lo,hi):
    return any(lo<=x<=hi for x in (4,8,16))
found=Counter(); examples={}
assign={}
nodes=0
def dfs(i,total):
    global nodes
    nodes+=1
    if total+(10-i)>BOUND: return
    if i==10:
        found[total]+=1
        examples.setdefault(total,[]).append({v:assign[v][0] for v in sorted(assign)}); return
    v=order[i]
    for opt in IOPT[v]:
        if total+opt[1]+(9-i)>BOUND: continue
        assign[v]=opt; ok=True
        for c in last.get(v,[]):
            r=len(c); lo=hi=r
            for k in range(r):
                a,b=assign[c[k]][2][(c[k-1],c[(k+1)%r])]; lo+=a; hi+=b
            if bad(lo,hi): ok=False; break
        if ok: dfs(i+1,total+opt[1])
        del assign[v]
dfs(0,0)
print('search nodes',nodes)
print('valid designs by order (<= %d):'%BOUND,dict(sorted(found.items())))
for t in sorted(examples): print(' order',t,': #',len(examples[t]),' first:',examples[t][0])
