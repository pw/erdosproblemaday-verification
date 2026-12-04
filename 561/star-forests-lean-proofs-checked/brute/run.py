import subprocess, sys, os, re, time, math
from concurrent.futures import ThreadPoolExecutor
from gen import formula
BIN=os.environ.get("BIN","./arrow")
def sh(cmd): return subprocess.run(['bash','-c',f'ulimit -v 6000000; exec nice -n 19 timeout 40000 {cmd}'],capture_output=True,text=True).stdout
def chunks(e,K=16):
    lines=open(f"graphs_e{e}.g6").read().split()
    out=[]
    for k in range(K):
        fn=f"chunk_e{e}_{k}.g6"; open(fn,"w").write("\n".join(lines[k::K])+"\n"); out.append(fn)
    return out
def lower(pairsfile,e):
    t=time.time(); fs=chunks(e) if e>0 else []
    with ThreadPoolExecutor(3) as ex: outs=list(ex.map(lambda f: sh(f"{BIN} lower {pairsfile} {f}"),fs))
    tot={}
    for o in outs:
        for line in o.splitlines():
            m=re.match(r"(.*) \| graphs=(\d+) arrowing=(\d+) first=(\S+)",line)
            key=m.group(1); d=tot.setdefault(key,[0,0,"-"])
            d[0]+=int(m.group(2)); d[1]+=int(m.group(3)); 
            if m.group(4)!="-" and d[2]=="-": d[2]=m.group(4)
    return tot,time.time()-t
def parse(key):
    a=list(map(int,key.split())); s=a[0]; return tuple(a[1:1+s]),tuple(a[2+s:])
if __name__=="__main__":
    mode=sys.argv[1]; Ls=list(map(int,sys.argv[2:]))
    for L in Ls:
        pf=f"pairs_L{L}.txt"
        if mode=="lowerL1":   # real lower bound: graphs with L-1 edges
            tot,dt=lower(pf,L-1)
        elif mode=="atL":      # mutation/control: graphs with exactly L edges
            tot,dt=lower(pf,L)
        res=[]
        for key,(ng,na,first) in sorted(tot.items()):
            n,m=parse(key); res.append((n,m,formula(n,m),ng,na,first))
        with open(f"result_{os.environ.get("TAG","")}{mode}_L{L}.txt","w") as f:
            for r in res: f.write(f"{r[0]} {r[1]} L={r[2]} graphs={r[3]} arrowing={r[4]} first={r[5]}\n")
        bad=[r for r in res if (r[4]!=0 if mode=="lowerL1" else r[4]==0)]
        print(f"{mode} L={L}: pairs={len(res)} graphs/pair={res[0][3] if res else 0} violations={len(bad)} time={dt:.1f}s",flush=True)
        for b in bad[:10]: print("  VIOLATION",b)
