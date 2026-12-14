# Positive-direction audit: models from MY encoder (scripts/myenc.py) -> check predicate true (my encoder sound)
# -> fix those edges in THEIR CNF -> must be SAT (their encoder complete on that graph). And models of THEIR CNF -> predicate.
import sys, random, itertools, subprocess, importlib.util, tempfile, os
sys.path.insert(0,"/home/exedev/MathDyad/subs-1214/C/scripts")
exec(open("/home/exedev/MathDyad/subs-1214/C/scripts/audit.py").read().split("random.seed")[0])
import myenc
from pysat.solvers import Cadical153
random.seed(7); ok=bad=sat_cases=0
tf={m:sub.enum_triangle_free(m) for m in range(2,5)}
def models_of(nv,cls,limit):
    with Cadical153(bootstrap_with=cls) as s:
        out=[]
        while len(out)<limit and s.solve():
            m=s.get_model(); out.append(m)
            s.add_clause([-x for x in m[:200]])
        return out
for trial in range(120):
    n=random.choice([7,8,9,10]); k=random.choice([3,4,5]); d=random.choice([1,2,3])
    if d>k: continue
    H=random.choice(tf[d]) if d>=2 else []
    pool,cls,e=myenc.build(n,k,d,H,sb=True)
    for m in models_of(pool.top,cls,5):
        ms=set(x for x in m if x>0)
        E=[(u,v) for u,v in itertools.combinations(range(n),2) if e(u,v) in ms]
        assert pred(n,k,d,E), ("MY ENCODER UNSOUND",n,k,d,E)
        sat_cases+=1
        nv,tcl=sub.build_static_cmps_cnf(n,k,d,H); ids=edge_ids(n,d,H)
        units=[(ids[p] if p in set(E) else -ids[p]) for p in ids]
        if solve(nv,tcl,units): ok+=1
        else: bad+=1; print("THEIR CNF REJECTS VALID GRAPH",n,k,d,H,E)
    # their models -> predicate
    nv,tcl=sub.build_static_cmps_cnf(n,k,d,H); ids=edge_ids(n,d,H)
    for m in models_of(nv,tcl,3):
        ms=set(x for x in m if x>0)
        E=[(0,v) for v in range(1,d+1)]+[(a+1,b+1) for a,b in H]+[p for p in ids if ids[p] in ms]
        if not pred(n,k,d,E): print("THEIR MODEL VIOLATES PREDICATE",n,k,d,E); bad+=1
print(f"my-models checked={sat_cases} accepted_by_theirs={ok} problems={bad}")
