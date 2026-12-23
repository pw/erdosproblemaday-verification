import re, glob, os, json
from fractions import Fraction
tot = {}; 
for f in glob.glob(os.path.expanduser('~/MathDyad/subs-1222/S39/vlog/*.out')):
    m = re.search(r'PASS (\S+) (\d+) minimum (\d+)/(\d+) lower (\S+) (\S+) ', open(f).read())
    if m: tot[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(6))
ent = {}
for f in glob.glob('logs/run*.log') + glob.glob('logs/old/run*.log'):
    for l in open(f):
        if l.startswith('ENTRY'):
            p = l.split(); tag, idx, key, res = p[1], int(p[2]), p[3], p[4]
            val = int(p[5][4:]); ok = p[6] == 'ok=True'
            ent[(tag, key)] = (idx, res, val, ok)
vals = {}
if os.path.exists('logs/dump2.log'):
    for l in open('logs/dump2.log'):
        if l.startswith('VAL'):
            _, tag, idx, key, v, ok = l.split(); vals[(tag, key)] = (int(v), ok == 'true')
den = lambda tag: (16 if tag == 'corner-low' else 1000) * 2**304
rows = []; allp = 0; allf = 0; alln = 0
for tag in sorted(tot):
    n, mv, md, mk = tot[tag]
    mine = {k: v for (t, k), v in ent.items() if t == tag}
    npass = sum(1 for v in mine.values() if v[1] == 'PASS'); nfail = len(mine) - npass
    allp += npass; allf += nfail; alln += n
    mn = min(((-v[2], k) for k, v in mine.items() if v[1] == 'PASS'), default=None)
    minmatch = ''
    if mk in mine: minmatch = 'min-key AGREES' if -mine[mk][2] == mv else 'min-key DISAGREES'
    rows.append(f"| {tag} | {n} | {len(mine)} | {npass} | {nfail} | {float(Fraction(mn[0], den(tag))):.4g} ({mn[1]}) | {minmatch} |" if mn else f"| {tag} | {n} | 0 | 0 | 0 | - | |")
print("| group | entries | checked by us | pass | fail | smallest margin among entries our run had reached (key) | compiled group-minimum key in run |")
print("|---|---|---|---|---|---|---|")
print("\n".join(rows))
print(f"\nTOTAL entries {alln}; checked {allp+allf}; pass {allp}; fail {allf}")
agree = dis = 0; dl = []
for (tag, key), (v, ok) in vals.items():
    if (tag, key) in ent:
        if ent[(tag, key)][2] == v and ent[(tag, key)][3] == ok: agree += 1
        else: dis += 1; dl.append((tag, key))
print(f"compiled per-entry VAL lines: {len(vals)}; compared with ours: {agree} agree to the digit, {dis} disagree {dl}")
