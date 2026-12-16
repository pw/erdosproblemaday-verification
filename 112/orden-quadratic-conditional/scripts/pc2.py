import sys, subprocess
W = sys.argv[1]
arcs=set()
for l in open(W):
    l=l.split('#')[0].strip()
    if not l: continue
    v,r=l.split(':'); arcs |= {(int(v),int(w)) for w in r.split()}
N0=29
adj=lambda x,y:(x,y) in arcs or (y,x) in arcs
for u in [0,7,13]:
    outs=[w for w in range(N0) if (u,w) in arcs]; ins=[w for w in range(N0) if (w,u) in arcs]
    I=[w for w in range(N0) if w!=u and not adj(u,w)]
    order=[u]+outs+ins+I; N=len(order)
    var={}; nv=0
    for x in range(N):
        for y in range(x+1,N): nv+=1; e=nv; nv+=1; var[(x,y)]=(e,nv)
    def units(tamper):
        A=set(arcs)
        if tamper:  # reverse one arc inside N+(u) x I(u) region to break things: add arc making a TT u->p, p->t? t in I: forbidden adjacency? choose: make u adjacent to first I vertex (t), arc u->t
            pass
        U=[]
        for x in range(N):
            for y in range(x+1,N):
                gx,gy=order[x],order[y]; e,o=var[(x,y)]
                a = adj(gx,gy); U.append(e if a else -e)
                U.append(o if (gx,gy) in A else -o)
        if tamper:
            # tamper: claim a pair inside N+(u) is adjacent (violates the encoder's fixed independence of N+(u))
            e,o=var[(1,2)]; U=[l for l in U if abs(l) not in (e,o)]+[e,o]
        return U
    cnf=open(f"u{u}.cnf").read().split('\n',1)
    for tamper in (False,True):
        body=cnf[1]+''.join(f"{l} 0\n" for l in units(tamper))
        hdr=cnf[0].split(); nc=int(hdr[3])+len(units(tamper))
        open("pin.cnf","w").write(f"p cnf {hdr[2]} {nc}\n"+body)
        r=subprocess.run(["timeout","600","cadical","-q","pin.cnf"],capture_output=True,text=True)
        print(f"u={u} a={len(outs)} b={len(ins)} |I|={len(I)} {'TAMPERED' if tamper else 'true graph pinned'}: cadical exit {r.returncode} = {'SAT' if r.returncode==10 else 'UNSAT' if r.returncode==20 else '?'}", flush=True)
