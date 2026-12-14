import re,os,sys,shutil
root=sys.argv[1]; start=sys.argv[2]; dest=sys.argv[3]
imp=re.compile(r'^\s*(?:public\s+|meta\s+)*import\s+(?:all\s+)?([\w.«»]+)',re.M)
def path(r,m): return os.path.join(r,*m.split('.'))+'.lean'
seen=set(); stack=imp.findall(open(start).read())
while stack:
    m=stack.pop()
    if m in seen: continue
    seen.add(m)
    if os.path.exists(path(root,m)): stack+=imp.findall(open(path(root,m)).read())
miss=[m for m in seen if os.path.exists(path(root,m)) and not os.path.exists(path(dest,m))]
diff=[m for m in seen if os.path.exists(path(root,m)) and os.path.exists(path(dest,m)) and open(path(root,m),'rb').read()!=open(path(dest,m),'rb').read()]
print("missing",len(miss),sorted(miss)); print("differing",len(diff),diff[:5])
for m in miss:
    os.makedirs(os.path.dirname(path(dest,m)),exist_ok=True); shutil.copy(path(root,m),path(dest,m))
