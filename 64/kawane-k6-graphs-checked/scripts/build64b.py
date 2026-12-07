import json, sys, itertools
from collections import deque
W='/home/exedev/MathDyad/subs-1207/KB2/u64/zip/witnesses_k6_sextet_S31/'; O='/home/exedev/MathDyad/subs-1207/KB2/g64/'
def wel(path,n,E):
    with open(path,'w') as f:
        f.write(f"{n} {len(E)}\n"); f.writelines(f"{a} {b}\n" for a,b in E)
for tag,fn in (('cubic','witness_k6_S31_cubic_n8564.json'),('mindeg3','witness_k6_S31_mindeg3_n8360.json')):
    d=json.load(open(W+fn)); n=d['n']; E=[tuple(e) for e in d['edges']]
    assert all(0<=a<n and 0<=b<n and a!=b for a,b in E)
    wel(O+tag+'.el',n,E)
    B=d['base_graph']; be=B.get('edges') or [(u,v) for u,nb in enumerate(B['adj']) for v in nb if u<v]
    wel(O+'base_'+tag+'.el',B['n'],[tuple(e) for e in be])
    print(tag,'n',n,'m',len(E),'distinct edges',len(set(frozenset(e) for e in E)),'base',B['n'],len(be),'g_choice values',sorted(set(d['g_choice'])), 'u_choice values', sorted(set(d['u_choice'])))
    adj=[set() for _ in range(n)]
    for a,b in E: adj[a].add(b); adj[b].add(a)
    cyc=d['verification']['negative_tamper_control']['explicit_64_cycle_vertices']
    miss=[(cyc[i],cyc[(i+1)%len(cyc)]) for i in range(len(cyc)) if cyc[(i+1)%len(cyc)] not in adj[cyc[i]]]
    print('  tamper 64-cycle: len',len(cyc),'distinct',len(set(cyc)),'pairs not edges in G:',miss)
    # internal edges: lie on a cycle of length <= 15 (depth-limited BFS in G-e)
    def short(a,b,lim=14):
        dist={a:0}; q=deque([a])
        while q:
            x=q.popleft()
            if dist[x]>=lim: continue
            for y in adj[x]:
                if (x,y) in ((a,b),(b,a)): continue
                if y not in dist: dist[y]=dist[x]+1; q.append(y)
        return b in dist
    par=list(range(n))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    conn=[]
    for a,b in E:
        if short(a,b): par[find(a)]=find(b)
        else: conn.append((a,b))
    X=find(miss[0][0]) if any(find(m[0])==find(c) for m in miss for c in cyc) else None
    # gadget containing an endpoint of a missing pair that is a port being rewired: choose the gadget hit by both missing pairs
    for X in dict.fromkeys(find(v) for p in miss for v in p):
      if True:
        ports=[v for v in range(n) if find(v)==X and any(find(w)!=X for w in adj[v])]
        ext={p:[w for w in adj[p] if find(w)!=X] for p in ports}
        print('  flipped gadget size',sum(1 for v in range(n) if find(v)==X),'ports',ports,'external',ext)
        outs=[ext[p][0] for p in ports]
        for perm in itertools.permutations(range(len(ports))):
            E2=[e for e in E if not ((e[0] in ports and find(e[1])!=X) or (e[1] in ports and find(e[0])!=X))]
            E2+= [(ports[i],outs[perm[i]]) for i in range(len(ports))]
            A2=[set() for _ in range(n)]
            for a,b in E2: A2[a].add(b); A2[b].add(a)
            if all(cyc[(i+1)%64] in A2[cyc[i]] for i in range(64)) and len(set(cyc))==64:
                wel(O+tag+'_tamper.el',n,E2); print('  tampered graph written; port permutation',perm,'-> explicit 64-cycle is a cycle of it'); break
        else: print('  NO port permutation at this gadget realises the stated 64-cycle')
