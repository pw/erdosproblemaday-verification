"""Our own cycle-length checker: SAT model 'graph has a simple cycle of length L', solved by CaDiCaL.
Usage: a_sat.py <edgefile|builtin:NAME> L [--proof DIR]   prints SAT + verified cycle, or UNSAT (+ drat-trim verdict)."""
import sys, subprocess, os, tempfile, itertools
import networkx as nx
def load(spec):
    if spec.startswith('builtin:'):
        name=spec.split(':',1)[1]
        if name=='Q3': G=nx.hypercube_graph(3)
        elif name=='Q4': G=nx.hypercube_graph(4)
        elif name=='petersen': G=nx.petersen_graph()
        elif name=='heawood': G=nx.heawood_graph()
        else: raise SystemExit('unknown')
        G=nx.convert_node_labels_to_integers(G)
        return G.number_of_nodes(), sorted(tuple(sorted(e)) for e in G.edges())
    lines=open(spec).read().split('\n'); n,m=map(int,lines[0].split())
    E=[tuple(map(int,l.split())) for l in lines[1:] if l.strip()]
    return n,E
def solve(n,E,L,proofdir=None):
    adj={v:set() for v in range(n)}
    for u,v in E: adj[u].add(v); adj[v].add(u)
    var=lambda i,v: i*n+v+1
    C=[]
    for i in range(L):
        C.append([var(i,v) for v in range(n)])
        for v,w in itertools.combinations(range(n),2): C.append([-var(i,v),-var(i,w)])
    for v in range(n):
        for i,j in itertools.combinations(range(L),2): C.append([-var(i,v),-var(j,v)])
    for i in range(L):
        for v in range(n):
            C.append([-var(i,v)]+[var((i+1)%L,w) for w in adj[v]])
    # symmetry: position 0 holds the least vertex; orientation p1 < p_{L-1}
    for v in range(n):
        for w in range(v):
            for i in range(1,L): C.append([-var(0,v),-var(i,w)])
    for a in range(n):
        for b in range(a):
            C.append([-var(1,a),-var(L-1,b)])
    nv=L*n
    fd,path=tempfile.mkstemp(suffix='.cnf'); os.close(fd)
    with open(path,'w') as f:
        f.write(f"p cnf {nv} {len(C)}\n")
        for c in C: f.write(' '.join(map(str,c))+' 0\n')
    cmd=['cadical','-q',path]
    pf=None
    if proofdir:
        pf=os.path.join(proofdir,f'proof_L{L}.drat'); cmd=['cadical','-q','--no-binary',path,pf]
    r=subprocess.run(cmd,capture_output=True,text=True)
    out=r.stdout
    if r.returncode==10:
        vals=set()
        for line in out.split('\n'):
            if line.startswith('v '): vals.update(int(x) for x in line[2:].split() if int(x)>0)
        cyc=[]
        for i in range(L):
            vs=[v for v in range(n) if var(i,v) in vals]; assert len(vs)==1; cyc.append(vs[0])
        # independent verification of the witness
        assert len(set(cyc))==L
        assert all(cyc[(i+1)%L] in adj[cyc[i]] for i in range(L))
        os.unlink(path); return 'SAT',cyc
    elif r.returncode==20:
        res='UNSAT'
        if pf:
            d=subprocess.run(['/home/exedev/MathDyad/tools/drat-trim/drat-trim',path,pf],capture_output=True,text=True)
            ok=[l for l in d.stdout.split('\n') if l.startswith('s ')]
            res+=' drat-trim:'+(ok[0] if ok else 'NO-VERDICT')
            os.unlink(pf)
        os.unlink(path); return res,None
    else:
        raise SystemExit('solver error '+str(r.returncode)+r.stderr[:500])
if __name__=='__main__':
    spec=sys.argv[1]; L=int(sys.argv[2]); pd=sys.argv[4] if len(sys.argv)>4 and sys.argv[3]=='--proof' else None
    n,E=load(spec)
    res,c=solve(n,E,L,pd)
    print(spec,'L=',L,res,('cycle='+' '.join(map(str,c))) if c else '')
