# Seat C driver: per case generate the submitter's CNF (their build_static_cmps_cnf, unmodified),
# solve with cadical writing a DRAT proof, check with drat-trim, delete both files. Resume-safe.
import sys, os, json, time, subprocess, importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location("sub", "/home/exedev/MathDyad/subs-1214/C/scripts/verify_and_emit_620.py")
sub=importlib.util.module_from_spec(spec); spec.loader.exec_module(sub)
w,nw=int(sys.argv[1]),int(sys.argv[2])
base=Path("/home/exedev/MathDyad/subs-1214/C"); cnfd=base/"cnf/n19"; prd=base/"proofs"; prd.mkdir(exist_ok=True)
cases=[(d,hi,hed) for d in range(4,9) for hi,hed in enumerate(sub.enum_triangle_free(d))]
assert len(cases)==576
hard=[c for c in cases if c[0]==5 and sorted(c[2])==sorted([(0,1),(1,2),(2,3),(3,4),(0,4)])]
order=[c for c in cases if c not in hard]+hard
mine=[c for i,c in enumerate(order) if i%nw==w]
out=base/f"logs/run_w{w}.jsonl"
done=set()
if out.exists():
    for l in out.read_text().splitlines(): r=json.loads(l); done.add((r['d'],r['h']))
DRAT=os.path.expanduser("~/.local/bin/drat-trim")
for d,hi,hed in mine:
    if (d,hi) in done: continue
    f=cnfd/f"n19_k8_d{d}_h{hi:03d}.cnf"
    if not f.exists():
        sub.write_cnf(f,*sub.build_static_cmps_cnf(19,8,d,hed),f"n=19 k=8 d={d} h={hi} edges={hed}")
    p=prd/f"d{d}_h{hi:03d}.drat"
    t0=time.time()
    r=subprocess.run(["bash","-c",f"ulimit -f 4000000; exec timeout 5400 cadical -q {f} {p}"],capture_output=True,text=True)
    ts=time.time()-t0
    status="UNSAT" if r.returncode==20 else ("SAT" if r.returncode==10 else f"rc{r.returncode}")
    psz=p.stat().st_size if p.exists() else -1
    chk="skip"; tc=0
    if status=="UNSAT":
        t1=time.time()
        q=subprocess.run(["bash","-c",f"exec timeout 7200 {DRAT} {f} {p} -t 7200"],capture_output=True,text=True)
        tc=time.time()-t1
        chk="VERIFIED" if "s VERIFIED" in q.stdout else ("NOT_VERIFIED:"+q.stdout[-300:].replace("\n"," | "))
    rec=dict(d=d,h=hi,edges=hed,status=status,solve_s=round(ts,2),proof_bytes=psz,drat=chk,check_s=round(tc,2))
    with open(out,"a") as fo: fo.write(json.dumps(rec)+"\n")
    if status=="SAT":
        (base/f"logs/SAT_d{d}_h{hi}.txt").write_text(r.stdout)
    for x in (p,f):
        try: x.unlink()
        except FileNotFoundError: pass
