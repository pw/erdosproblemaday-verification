#!/usr/bin/env python3
# Import closure for the OpenAI sunflower proof (openai/math @3344da5, lean/), erdos seat 2026-11-25 09Z.
# Scans EVERY line for import / public import / meta import / import all (the #371 lesson). Roots below.
import sys, re, os, json
ROOTS={'OAI':'/tmp/e1125/oaimath/repo/lean','ComparatorChallenges':'/tmp/e1125/oaimath/repo/lean',
       'Lemmata':'/tmp/e1125/sunflower/lemmata/lean','FixedPointTheorems':'/tmp/e1125/sunflower/fpt'}
STD=('Mathlib','Init','Std','Lean','Batteries','Aesop','Qq','Plausible','ProofWidgets','ImportGraph','LeanSearchClient','Lake')
def path(m): return os.path.join(ROOTS[m.split('.')[0]], m.replace('.','/')+'.lean')
seen=set(); order=[]; ext=set(); missing=[]
sys.setrecursionlimit(100000)
def imps(src):
    out=[]
    for line in src.split('\n'):
        mm=re.match(r'^\s*(?:public\s+|meta\s+|private\s+)*import\s+(?:all\s+)?(\S+)',line)
        if mm: out.append(mm.group(1))
    return out
def visit(m):
    if m in seen: return
    seen.add(m)
    r=m.split('.')[0]
    if r not in ROOTS: ext.add(m); return
    p=path(m)
    if not os.path.exists(p): missing.append(m); return
    for n in imps(open(p).read()): visit(n)
    order.append(m)
for t in sys.argv[1:]: visit(t)
open('all_order.txt','w').write('\n'.join(order)+'\n')
nonstd=sorted(e for e in ext if not e.startswith(STD))
print(len(order),'local modules; missing',missing,'; non-std externals',nonstd)
import collections; print(collections.Counter(m.split('.')[0] for m in order))
