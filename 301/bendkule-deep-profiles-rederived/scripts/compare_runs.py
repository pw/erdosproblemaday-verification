"""compare our prof.c outputs (runs/ours_M_T.out) with his profiles; exit 1 on any disagreement.
--mutate M d : negative control, adds +1 to his h at (M,d) before comparing (must be flagged)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lattice import read_his, read_ours_out, divs
HIS = os.path.expanduser("~/MathDyad/subs-1211/B301/his/profiles"); RUN = os.path.expanduser("~/MathDyad/subs-1211/B301/runs")
mut = None
if "--mutate" in sys.argv: i = sys.argv.index("--mutate"); mut = (int(sys.argv[i + 1]), int(sys.argv[i + 2]))
bad = 0
for M, T in ((10080, 10080), (110880, 180), (131040, 234), (720720, 91)):
    his = read_his(f"{HIS}/verif_{M}.txt")
    if mut and mut[0] == M: his[mut[1]] += 1
    ours = read_ours_out((f"{RUN}/ours_{M}_{T}.out" if M == 10080 else f"{RUN}/fast_{M}_{T}.out"), M)
    done = open((f"{RUN}/ours_{M}_{T}.out" if M == 10080 else f"{RUN}/fast_{M}_{T}.out")).read().rstrip().endswith("s") and "done cpu" in open((f"{RUN}/ours_{M}_{T}.out" if M == 10080 else f"{RUN}/fast_{M}_{T}.out")).read()
    ov = [d for d in divs(M) if d <= T and d in ours]
    dis = [(d, his[d], ours[d]) for d in ov if his[d] != ours[d]]
    bad += len(dis)
    print(f"M={M}: ours through d={max(ov) if ov else 0} ({len(ov)}/{len([d for d in divs(M) if d<=T])} checkpoints) finished={done} disagreements(d,his,ours)={dis}")
sys.exit(1 if bad else 0)
