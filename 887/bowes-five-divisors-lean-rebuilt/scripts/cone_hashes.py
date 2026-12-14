# Usage: python3 cone_hashes.py <dir containing OAI/> <start.lean>
# Prints "sha256  OAI/path.lean" for every OAI module in the import closure of start.lean,
# and the cone size. Same traversal as cone.py (imports, public/meta/all variants).
import re, os, sys, hashlib
root, start = sys.argv[1], sys.argv[2]
imp = re.compile(r'^\s*(?:public\s+|meta\s+)*import\s+(?:all\s+)?([\w.«»]+)', re.M)
def path(m): return os.path.join(root, *m.split('.')) + '.lean'
seen, stack = set(), list(imp.findall(open(start).read()))
while stack:
    m = stack.pop()
    if m in seen: continue
    seen.add(m)
    p = path(m)
    if os.path.exists(p): stack += imp.findall(open(p).read())
mods = sorted(m for m in seen if os.path.exists(path(m)))
for m in mods:
    print(hashlib.sha256(open(path(m), 'rb').read()).hexdigest() + "  " + os.path.relpath(path(m), root))
print("# modules:", len(mods), file=sys.stderr)
