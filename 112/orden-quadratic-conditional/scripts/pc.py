import sys, subprocess
W, ENC = sys.argv[1], sys.argv[2]
arcs=set()
for l in open(W):
    l=l.split('#')[0].strip()
    if not l: continue
    v,r=l.split(':'); arcs |= {(int(v),int(w)) for w in r.split()}
N=1+max(max(a) for a in arcs)
adj=lambda x,y:(x,y) in arcs or (y,x) in arcs
deg=[sum(adj(v,w) for w in range(N) if w!=v) for v in range(N)]
print("N",N,"arcs",len(arcs),"deg range",min(deg),max(deg))
res=[]
for u in [0,7,13]:
    outs=[w for w in range(N) if (u,w) in arcs]; ins=[w for w in range(N) if (w,u) in arcs]
    I=[w for w in range(N) if w!=u and not adj(u,w)]
    masks=[sum(1<<j for j,y in enumerate(I) if (x,y) in arcs) for x in I]
    tl=f"t{u}.txt"; open(tl,"w").write(f"{len(I)} "+" ".join(format(m,'x') for m in masks)+"\n")
    for K,md,label in [(6,min(deg),"POS true params"),(6,max(deg)+1,"NEG mindeg above max possible? (expect UNSAT not guaranteed)")][:1]:
        cnf=subprocess.run([ENC,str(K),str(len(outs)),str(len(ins)),str(md),tl],capture_output=True).stdout
        open(f"u{u}.cnf","wb").write(cnf)
        r=subprocess.run(["cadical","-q",f"u{u}.cnf"],capture_output=True,text=True)
        print(f"u={u} a={len(outs)} b={len(ins)} m={len(I)} K={K} mindeg={md}: cadical exit {r.returncode} ({'SAT' if r.returncode==10 else 'UNSAT' if r.returncode==20 else '?'}) [{label}]")
