"""Summarise tree2.c runs: per-pass counts, tuples among bad lines, instrumentation extremes, and sha256 of each
bad-line file next to the published one.  Usage: python3 summarise_runs.py RUNS_DIR [PUBLISHED_DATOS_DIR]"""
import sys, os, re, hashlib, collections
R = sys.argv[1]; D = sys.argv[2] if len(sys.argv) > 2 else None
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else '(missing)'
for T in ['A', 'C', 'IA', 'IC']:
    logs = [os.path.join(R, f'{T}_p{p}.log') for p in range(8)]
    if not all(os.path.exists(l) for l in logs): print(f'## {T}: not run (or incomplete)'); continue
    tot = collections.Counter(); tuples = collections.Counter(); inst = []
    print(f'## run {T}')
    for p in range(8):
        s = open(logs[p]).read()
        m = re.search(r'2-tori processed=(\d+) stuck2=(\d+) bigR=(\d+) maxR=([\d.]+) lines_cov=(\d+) lines_direct=(\d+) checked=(\d+) zero=(\d+) bad=(\d+)', s)
        if not m: print(f'  p{p}: NO SUMMARY LINE'); continue
        k = ['tori', 'stuck2', 'bigR', 'maxR', 'lines_cov', 'lines_direct', 'checked', 'zero', 'bad']
        v = dict(zip(k, m.groups()))
        for kk in k:
            if kk != 'maxR': tot[kk] += int(v[kk])
        tot['maxR'] = max(tot['maxR'], float(v['maxR']))
        if 'STUCK' in s or 'INCONCLUSIVE' in s or 'FATAL' in s: print(f'  p{p}: WARNING stuck/fatal text in log')
        bf = os.path.join(R, f'{T}_bad_p{p}.txt')
        for line in open(bf):
            tuples[line.strip()] += 1
        im = re.search(r'INSTR (.*)', s)
        if im: inst.append(dict(x.split('=') for x in im.group(1).split()))
        pub = os.path.join(D, f'{T}_bad_p{p}.txt') if D and T in ('A', 'C') else None
        line = f"  p{p}: tori={v['tori']} stuck2={v['stuck2']} maxR={v['maxR']} lines_cov={v['lines_cov']} direct={v['lines_direct']} bad={v['bad']}  sha256 {sha(bf)[:16]}"
        if pub: line += f"  published {sha(pub)[:16]}  {'IDENTICAL' if sha(pub) == sha(bf) else 'DIFFERENT'}"
        print(line)
    print(f"  TOTAL: tori={tot['tori']} stuck2={tot['stuck2']} bigR={tot['bigR']} maxR={tot['maxR']} lines_cov={tot['lines_cov']} direct={tot['lines_direct']} checked={tot['checked']} zero={tot['zero']} bad={tot['bad']}")
    print(f"  bad lines by tuple: {dict(tuples)}")
    if inst:
        mx = lambda key: max(float(d[key]) for d in inst); mn = lambda key: min(float(d[key]) for d in inst)
        print(f"  INSTR over 8 passes: max|V_i|={mx('maxnrm'):.4f}  max sum|V_i|={mx('maxsumnrm'):.4f}  min centre radius={mn('minrho'):.4e}"
              f"  min Lemma-4 factor={mn('minfactor'):.6f}  min |sin| at a centre={mn('minsv'):.6f}  max |u| covered={mx('maxL_cov'):.3f}"
              f"  min covering slack={mn('minslack_cov'):.4e}  min direct F/r={mn('min_direct_F_over_r'):.12f}  min checkline-dismissal F/r={mn('min_check_F_over_r'):.12f}"
              f"  lines reaching coarse grid={sum(int(d['reached_grid']) for d in inst)} (max entry {int(mx('maxent_grid'))})"
              f"  lines reaching fine grid={sum(int(d['reached_fine']) for d in inst)} (max entry {int(mx('maxent_fine'))})  max entry of any line sent to checkline={int(mx('maxent_checkline'))}")
