import re,os,sys
root=sys.argv[1]; start=sys.argv[2]
imp=re.compile(r'^\s*(?:public\s+|meta\s+)*import\s+(?:all\s+)?([\w.«»]+)',re.M)
def path(m): return os.path.join(root,*m.split('.'))+'.lean'
seen=set(); ext=set(); stack=[m for m in imp.findall(open(start).read())]
while stack:
    m=stack.pop()
    if m in seen: continue
    seen.add(m)
    p=path(m)
    if os.path.exists(p):
        stack+=imp.findall(open(p).read())
    else: ext.add(m.split('.')[0])
oai=[m for m in seen if os.path.exists(path(m))]
print("OAI modules in cone:",len(oai)); print("external roots:",sorted(ext))
print("lines:",sum(sum(1 for _ in open(path(m))) for m in oai))
