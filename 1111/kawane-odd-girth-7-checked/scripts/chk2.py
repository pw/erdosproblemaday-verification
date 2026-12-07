import sys, json, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from fcheck import *
Z=sys.argv[1]
cat=json.load(open(Z+'/01_graphs/graphs_catalog.json'))
def cnf_audit(cnf, n, E, k):
    Es=set(tuple(sorted(e)) for e in E)
    hdr=open(cnf).read().split('\n')
    cl=[];cur=[]
    for l in hdr:
        if not l or l[0] in 'cp': continue
        for t in l.split():
            t=int(t)
            if t==0: cl.append(cur); cur=[]
            else: cur.append(t)
    dec=lambda lit:((abs(lit)-1)//k,(abs(lit)-1)%k,lit>0)
    bad=[];units=[];kinds={'alo':0,'edge':0,'amo':0,'unit':0}
    for c in cl:
        d=[dec(l) for l in c]
        if any(x[0]>=n for x in d): bad.append(c); continue
        if all(x[2] for x in d) and len(d)==k and len({x[0] for x in d})==1 and len({x[1] for x in d})==k: kinds['alo']+=1; continue
        if len(d)==2 and not d[0][2] and not d[1][2]:
            (a,ca,_),(b,cb,_)=d
            if ca==cb and tuple(sorted((a,b))) in Es: kinds['edge']+=1; continue
            if a==b and ca!=cb: kinds['amo']+=1; continue
        if len(d)==1 and d[0][2]: units.append(d[0]); kinds['unit']+=1; continue
        bad.append(c)
    # units: allow at most two, on an edge, distinct colors
    ok_units = len(units)==0 or (len(units)==2 and tuple(sorted((units[0][0],units[1][0]))) in Es and units[0][1]!=units[1][1])
    missing_edges = len(E)*k - kinds['edge']
    return dict(nclauses=len(cl),kinds=kinds,unjustified=len(bad),units=[(u[0],u[1]) for u in units],units_ok=ok_units,missing_edge_clauses=missing_edges)
for name,meta in cat.items():
    p=Z+'/01_graphs/'+name+'.edges'
    if not os.path.exists(p): print(name,'NO FILE'); continue
    n,E=load(p); A=adj(n,E)
    col=meta.get('explicit_proper_coloring') or meta.get('coloring') or meta.get('explicit_coloring')
    proper = col is not None and len(col)==n and all(col[a]!=col[b] for a,b in E)
    ncol = len(set(col)) if col else None
    out=dict(n=n,m=len(E),claim_m=meta.get('m'),tri=triangles(n,A),coloring_proper=proper,colors_used=ncol,claim_chi=meta.get('exact_chi'))
    if n<=41:
        out['chi_sat']=chi(n,E,2,6)
        cyc=chordless_cycles(n,A); bad,nodd=classF(n,A,cyc); out['inF']=bad is None; out['oddgirth']=oddgirth(cyc)
        if name.startswith(('G22','G24','Circ41')): out['gamma_odd']=gamma_odd(n,A,5,trans=name.startswith('Circ41')); out['claim_gamma']=meta.get('exact_gamma_odd')
    for cnf in glob.glob(Z+'/02_chromatic_drat_proofs/'+name+'_*.cnf'):
        k=4 if '4col' in cnf else 5
        out['cnf_'+str(k)]=cnf_audit(cnf,n,E,k)
    print(name, json.dumps(out), flush=True)
