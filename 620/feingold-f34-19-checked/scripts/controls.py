import sys, itertools, subprocess, time, json, importlib.util
sys.path.insert(0,"/home/exedev/MathDyad/subs-1214/C/scripts")
import myenc
spec=importlib.util.spec_from_file_location("sub","/home/exedev/MathDyad/subs-1214/C/scripts/verify_and_emit_620.py")
sub=importlib.util.module_from_spec(spec); spec.loader.exec_module(sub)
B="/home/exedev/MathDyad/subs-1214/C/"
def run(f,proof=False):
    t=time.time(); p=f+".drat"
    r=subprocess.run(["cadical","-q",f]+([p] if proof else []),capture_output=True,text=True)
    st={10:"SAT",20:"UNSAT"}.get(r.returncode,str(r.returncode)); out=dict(file=f.split('/')[-1],status=st,s=round(time.time()-t,1))
    if proof and st=="UNSAT":
        q=subprocess.run(["/home/exedev/.local/bin/drat-trim",f,p,"-t","7200"],capture_output=True,text=True)
        out["drat"]="VERIFIED" if "s VERIFIED" in q.stdout else "FAIL"
    subprocess.run(["rm","-f",p]); print(json.dumps(out),flush=True); return r
# G18* neighbourhood of vertex 0 for split-form positive controls
adj={v:set() for v in range(18)}
for u,v in sub.G18_EDGES: adj[u].add(v); adj[v].add(u)
N0=sorted(adj[0]); H=[(i,j) for i,j in itertools.combinations(range(8),2) if N0[j] in adj[N0[i]]]
print("G18* N(0) induced edges:",H, flush=True)
jobs=[]
for (n,k) in [(12,6),(13,6),(14,7),(15,7)]:
    pool,cls,_=myenc.build(n,k); f=B+f"cnf/my_{n}_{k}.cnf"; myenc.write(f,pool.top,cls); jobs.append(f)
pool,cls,_=myenc.build(18,8,8,H); f=B+"cnf/my_18_8_d8_G18N0.cnf"; myenc.write(f,pool.top,cls); jobs.append(f)
nv,cls=sub.build_static_cmps_cnf(18,8,8,H); f=B+"cnf/their_18_8_d8_G18N0.cnf"; sub.write_cnf(__import__('pathlib').Path(f),nv,cls,"ctl"); jobs.append(f)
nv,cls=sub.build_static_cmps_cnf(13,6); f=B+"cnf/their_13_6.cnf"; sub.write_cnf(__import__('pathlib').Path(f),nv,cls,"ctl"); jobs.append(f)
jobs+= [B+"cnf/ctl/n14_k7_control_sat.cnf", B+"cnf/ctl/n15_k7_lower_unsat.cnf"]
for f in jobs: run(f,proof=True)
