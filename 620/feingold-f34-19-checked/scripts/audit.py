# Seat C semantic audit of the submitter's encoder vs brute force, on small (n,k,d,H) instances.
# For random graphs G satisfying the case structure (vertex 0 nbhd = {1..d}, G[1..d]=H), fix all edge variables by
# unit clauses (edge var ids recovered by replaying their elit allocation order) and compare cadical SAT/UNSAT with
# predicate: K4-free & alpha_tri<=k & all degrees in [d,k] & lex order of consecutive M rows (cols excl. the pair).
import sys, random, itertools, subprocess, importlib.util, tempfile, os
spec=importlib.util.spec_from_file_location("sub","/home/exedev/MathDyad/subs-1214/C/scripts/verify_and_emit_620.py")
sub=importlib.util.module_from_spec(spec); spec.loader.exec_module(sub)
def edge_ids(n,d,H):
    # replay: T=1, top starts 1; free pairs get ids in order of first elit() call: first the K4 loop
    fixed=set()
    if d is not None:
        fixed|={(0,v) for v in range(1,n)}|{(a,b) for a in range(1,d+1) for b in range(a+1,d+1)}
    ids={};top=1
    for q in itertools.combinations(range(n),4):
        for x,y in itertools.combinations(q,2):
            if (x,y) not in fixed and (x,y) not in ids: top+=1; ids[(x,y)]=top
    return ids
def pred(n,k,d,E):
    adj=[set() for _ in range(n)]
    for u,v in E: adj[u].add(v); adj[v].add(u)
    for q in itertools.combinations(range(n),4):
        if all(y in adj[x] for x,y in itertools.combinations(q,2)): return False
    for S in itertools.combinations(range(n),k+1):
        if not any(b in adj[a] and c in adj[a] and c in adj[b] for a,b,c in itertools.combinations(S,3)): return False
    if any(len(adj[v])>k or (d is not None and len(adj[v])<d) for v in range(n)): return False
    rows=list(range(d+1,n)) if d is not None else list(range(n))
    for i,j in zip(rows,rows[1:]):
        ri=[1 if c in adj[i] else 0 for c in range(n) if c not in (i,j)]
        rj=[1 if c in adj[j] else 0 for c in range(n) if c not in (i,j)]
        if ri>rj: return False
    return True
def solve(nv,cls,units):
    with tempfile.NamedTemporaryFile('w',suffix='.cnf',delete=False) as f:
        f.write(f"p cnf {nv} {len(cls)+len(units)}\n")
        for c in cls+[[u] for u in units]: f.write(" ".join(map(str,c))+" 0\n")
        fn=f.name
    r=subprocess.run(["cadical","-q",fn],capture_output=True); os.unlink(fn)
    return {10:True,20:False}[r.returncode]
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
tf={m:sub.enum_triangle_free(m) for m in range(2,5)}
agree=dis=npos=0
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 300):
    n=random.choice([8,9,10]); k=random.choice([3,4,5]); d=random.choice([2,3,4]); 
    if d>k: continue
    H=random.choice(tf[d])
    nv,cls=sub.build_static_cmps_cnf(n,k,d,H)
    ids=edge_ids(n,d,H)
    # random graph with case structure; bias to dense-ish, sort M rows sometimes
    p=random.choice([0.3,0.45,0.6])
    E=[(0,v) for v in range(1,d+1)]+[(a+1,b+1) for a,b in H]
    E+=[(u,v) for u in range(1,n) for v in range(max(u+1,d+1),n) if random.random()<p]
    units=[(ids[(u,v)] if (u,v) in set(E) else -ids[(u,v)]) for (u,v) in ids]
    s=solve(nv,cls,units); t=pred(n,k,d,E); npos+=t
    if s==t: agree+=1
    else: dis+=1; print("DISAGREE",n,k,d,H,E,s,t)
print(f"agree={agree} disagree={dis} predicate_true={npos}")
