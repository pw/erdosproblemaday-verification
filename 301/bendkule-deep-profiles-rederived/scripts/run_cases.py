import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lattice import *
HIS = os.path.expanduser("~/MathDyad/subs-1211/B301/his/profiles")
M = 1441440
his = {10080: read_his(f"{HIS}/verif_10080.txt"), 110880: read_his(f"{HIS}/verif_110880.txt"),
       131040: read_his(f"{HIS}/verif_131040.txt"), 720720: read_his(f"{HIS}/verif_720720.txt")}
def run(name, ex):
    H = propagate(M, ex); W, C = C_of(M, H[M]); print(f"{name:55s} W={W}  C={C} = {float(C):.10f}", flush=True); return C, H
C0, H0 = run("A his four profiles", his)
print("matches claim:", C0 == Fr(192041, 244608))
# sensitivity: truncate each of his profiles to what we had on 21 Nov
def trunc(p, T): return {d: v for d, v in p.items() if d <= T}
for name, mod in [("10080 cut to d<=1008", {10080: trunc(his[10080], 1008)}),
                  ("110880 cut to d<=112", {110880: trunc(his[110880], 112)}),
                  ("131040 removed", {131040: {}}),
                  ("720720 removed", {720720: {}}),
                  ("10080 cut to d<=5040", {10080: trunc(his[10080], 5040)}),
                  ("10080 cut to d<=2520", {10080: trunc(his[10080], 2520)}),
                  ("131040 cut to d<=180", {131040: trunc(his[131040], 180)}),
                  ("110880 cut to d<=154", {110880: trunc(his[110880], 154)}),
                  ]:
    ex = dict(his); ex.update(mod); run("B " + name, ex)
