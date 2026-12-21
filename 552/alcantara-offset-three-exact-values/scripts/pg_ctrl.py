import importlib.util,sys,io,contextlib
spec=importlib.util.spec_from_file_location("pg","scripts/pg_u.py"); pg=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(pg)
keep,adj=pg.run(4,0b10011,1)
K=set(keep); v=keep[0]; a,b=sorted(adj[v]&K)[:2]
u=next(w for w in sorted(adj[a]&K) if w!=v and w!=b and w not in adj[b])
adj[u].add(b); adj[b].add(u)   # creates 4-cycle v-a-u-b-v
cnt={};bad=0
for x in keep:
    nb=sorted(adj[x]&K)
    for i in range(len(nb)):
        for j in range(i+1,len(nb)):
            k=(nb[i],nb[j]); cnt[k]=cnt.get(k,0)+1; bad+=cnt[k]>1
print("negative control (one edge added): C4-violations =",bad,"-> must be >0:",bad>0)
