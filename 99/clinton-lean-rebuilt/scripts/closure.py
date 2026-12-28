import re,sys,os
def imps(m):
    p=m.replace('.','/')+'.lean'
    if not os.path.exists(p): return []
    return [x for x in re.findall(r'^import\s+(\S+)',open(p).read(),re.M) if x.split('.')[0] in ('E99Hoop','Erdos99Lean','Reduction','SkeletonChain')]
seen=set(); st=list(sys.argv[1:])
while st:
    m=st.pop()
    if m in seen: continue
    seen.add(m); st+=imps(m)
cert=[m for m in seen if re.search(r'\.(S04\.Dat|W6\.Fast|W6\.Tip)\.',m)]
print(len(seen),'modules;',len(cert),'certificate-evaluation modules')
print(' '.join(sorted(cert)[:5]))
