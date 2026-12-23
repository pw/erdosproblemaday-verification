import sys, os, time, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hc_check as H, hc_fast as F
F.install()
w, W = int(sys.argv[1]), int(sys.argv[2]); datadir = os.path.expanduser('~/MathDyad/subs-1222/S39/data')
order = sys.argv[3].split(','); SAMPLE = 10
done = set()
for f in glob.glob('logs/run_*.log') + glob.glob('logs/old/run_*.log'):
    for l in open(f):
        if l.startswith('ENTRY'): p = l.split(); done.add((p[1], p[3]))
finished = set()
def run(tag, phase):
    T = H.load_table('dump/' + tag + '.json'); zone = tag.split('-')[1]
    idxs = [i for i in range(len(T['spots'])) if (i % SAMPLE == 0) == (phase == 1)]
    print(f"GROUP {tag} phase={phase} total={len(T['spots'])}", flush=True)
    for idx in idxs[w::W]:
        sp = T['spots'][idx]; k = H.key(sp)
        if (tag, k) in done: continue
        t = time.time()
        (val, ok), why = H.score_entry(T, sp, open(os.path.join(datadir, zone, k), 'rb').read())
        print(f"ENTRY {tag} {idx} {k} {'PASS' if (ok and val < 0) else 'FAIL'} val={val} ok={ok} why={why} phase={phase} {time.time()-t:.1f}s", flush=True)
    print(f"ENDGROUP {tag} phase={phase}", flush=True)
t0 = time.time()
while len(finished) < 2 * len(order) and time.time() - t0 < 36000:
    progressed = False
    for tag in order:          # missing groups get their sample pass as soon as their table exists
        if (tag, 1) not in finished and os.path.exists('dump/' + tag + '.json'):
            time.sleep(2); run(tag, 1); finished.add((tag, 1)); progressed = True
    for tag in order:
        if (tag, 1) in finished and (tag, 2) not in finished:
            run(tag, 2); finished.add((tag, 2)); progressed = True; break   # re-check for new tables after each group
    if not progressed: time.sleep(60)
print("WORKER-DONE", flush=True)
