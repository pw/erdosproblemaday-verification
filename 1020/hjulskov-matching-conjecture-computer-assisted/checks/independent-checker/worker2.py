import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hc_check as H, hc_fast as F
F.install()
w, W = int(sys.argv[1]), int(sys.argv[2]); datadir = os.path.expanduser('~/MathDyad/subs-1222/S39/data')
order = sys.argv[3].split(','); SAMPLE = 10
def run(tag, phase):
    T = H.load_table('dump/' + tag + '.json'); zone = tag.split('-')[1]
    idxs = [i for i in range(len(T['spots'])) if (i % SAMPLE == 0) == (phase == 1)]
    print(f"GROUP {tag} phase={phase} total={len(T['spots'])}", flush=True)
    for idx in idxs[w::W]:
        sp = T['spots'][idx]; k = H.key(sp); t = time.time()
        (val, ok), why = H.score_entry(T, sp, open(os.path.join(datadir, zone, k), 'rb').read())
        print(f"ENTRY {tag} {idx} {k} {'PASS' if (ok and val < 0) else 'FAIL'} val={val} ok={ok} why={why} phase={phase} {time.time()-t:.1f}s", flush=True)
    print(f"ENDGROUP {tag} phase={phase}", flush=True)
for phase in (1, 2):
    pending = list(order); waited = 0
    while pending and waited < 20000:
        nxt = []
        for tag in pending:
            if os.path.exists('dump/' + tag + '.json'): time.sleep(1); run(tag, phase)
            else: nxt.append(tag)
        pending = nxt
        if pending: time.sleep(60); waited += 60
print("WORKER-DONE", flush=True)
