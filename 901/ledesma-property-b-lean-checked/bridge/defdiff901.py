"""defdiff901.py FC_ROOT BRIDGE : compare the bridge's copies of FC's five hypergraph-colouring definitions with FC's source,
token for token, after removing the bridge's namespace prefixes (FCB., _root_.) and FC's dot-notation sugar. Exit 0 = identical, 1 = differ."""
import re, sys
fc, br = sys.argv[1], open(sys.argv[2]).read()
src = open(fc + '/FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean').read()
def grab(text, name):
    m = re.search(r'(noncomputable )?def ' + name + r'\b.*?(?=\n\s*\n|\n/--|\nend |\ndef |\nnoncomputable def |\ntheorem |\nomit )', text, re.S)
    return m.group(0) if m else None
def norm(s):
    s = s.replace('_root_.', '').replace('FCB.Finset.', '').replace('FCB.Hypergraph.', '')
    s = s.replace('H.IsUniform r', 'IsUniform H r').replace('H.HasHypergraphChromaticNumber k', 'HasHypergraphChromaticNumber H k')
    s = s.replace('H.IsProperHypergraphColoring c', 'IsProperHypergraphColoring H c').replace('H.HypergraphColorable', 'HypergraphColorable H')
    return re.findall(r'[A-Za-z_][A-Za-z_0-9.]*|\S', s)
bad = 0
for name in ['IsUniform', 'IsProperHypergraphColoring', 'HypergraphColorable', 'HasHypergraphChromaticNumber', 'minChromaticEdges']:
    a, b = grab(src, name), grab(br, name)
    ok = a is not None and b is not None and norm(a) == norm(b)
    bad += not ok
    print(name, 'IDENTICAL' if ok else 'DIFFER', len(norm(a or '')), 'tokens')
    if not ok: print(' FC:', a, '\n BR:', b)
sys.exit(1 if bad else 0)
