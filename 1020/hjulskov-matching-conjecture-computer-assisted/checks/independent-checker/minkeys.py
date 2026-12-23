import sys, os, re, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hc_check as H
dump, datadir, vlog = sys.argv[1:4]; tags = sys.argv[4:]
for tag in tags:
    out = open(os.path.join(vlog, tag + '.out')).read()
    m = re.search(r'PASS (\S+) (\d+) minimum (\d+)/(\d+) lower \S+ (\S+) ', out)
    T = H.load_table(os.path.join(dump, tag + '.json'))
    zone = tag.split('-')[1]
    sp = [s for s in T['spots'] if H.key(s) == m.group(5)][0]
    t = time.time()
    (val, ok), why = H.score_entry(T, sp, open(os.path.join(datadir, zone, m.group(5)), 'rb').read())
    den = T['den'] * 2**304
    agree = (-val == int(m.group(3)) and den == int(m.group(4)) and int(m.group(2)) == len(T['spots']))
    print(f"MIN {tag} key={m.group(5)} count_lean={m.group(2)} count_dump={len(T['spots'])} ours=-val={-val} theirs={m.group(3)} den_ok={den==int(m.group(4))} AGREE={agree} ok={ok} {time.time()-t:.1f}s", flush=True)
