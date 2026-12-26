"""check_defs.py BRIDGE FC_778_LEAN : each of the five Formal Conjectures definitions copied into BRIDGE
must equal the one in FC_778_LEAN (whitespace-normalised, doc comments ignored). Exit 0 all equal, 1 otherwise."""
import re, sys
def defs(text):
    text = re.sub(r'/--.*?-/', '', text, flags=re.S)
    out = {}
    for name in ['boardEdges', 'FirstWins', 'BiasedFirstWins', 'graphOf', 'AliceWinsClique']:
        m = re.search(r'(?m)^(?:abbrev|def) ' + name + r'\b.*?(?=\n\s*\n|\Z)', text, re.S)
        out[name] = ' '.join(m.group(0).split()) if m else None
    return out
b, f = defs(open(sys.argv[1]).read()), defs(open(sys.argv[2]).read())
ok = True
for k in b:
    same = b[k] is not None and b[k] == f[k]
    ok &= same
    print(f"{k}: {'identical' if same else 'DIFFERENT'}")
sys.exit(0 if ok else 1)
