import sys, time
sys.path.insert(0, '/home/exedev/MathDyad/subs-1228/D30K/own')
from ex import read_line, Inst, solve_class
from prop import prefilter
lines = open(sys.argv[1]).readlines()
st = int(sys.argv[2]) if len(sys.argv) > 2 else 0; step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
sat = len(sys.argv) > 4 and sys.argv[4] == 'sat'
for li in range(st, len(lines), step):
    rows, n = read_line(lines[li]); t0 = time.time()
    if n < 11: print(li, n, 'EXCL order 0', flush=True); continue
    r = prefilter(Inst(rows, n)); t1 = time.time()
    if r is not None: print(li, n, 'EXCL1', r.replace(' ', '_'), f'{t1-t0:.3f}', flush=True); continue
    if not sat: print(li, n, 'PASS1', f'{t1-t0:.3f}', flush=True); continue
    res, info = solve_class(rows, n, kmax_eager=1)
    inf = {k: v for k, v in info.items() if k != 'model'} if isinstance(info, dict) else info
    print(li, n, res + '2', f'{time.time()-t0:.3f}', inf, ('MODEL ' + ' '.join(map(str, info['model']))) if res == 'SURV' else '', flush=True)
