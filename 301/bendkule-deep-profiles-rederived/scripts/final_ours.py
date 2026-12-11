import sys, os, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser("~/MathDyad/erdos301/analysis"))
from lattice import read_ours_out, propagate, C_of, divs
from fractions import Fraction as Fr
import final2
R = os.path.expanduser("~/MathDyad/subs-1211/B301/runs/")
new = {10080: read_ours_out(R + "ours_10080_10080.out", 10080), 110880: read_ours_out(R + "fast_110880_180.out", 110880),
       131040: read_ours_out(R + "fast_131040_234.out", 131040), 720720: read_ours_out(R + "fast_720720_91.out", 720720)}
for M, T in ((10080, 10080), (110880, 180), (131040, 234), (720720, 91)):
    need = [d for d in divs(M) if d <= T]; print(M, "re-derived", len(new[M]), "of", len(need), "complete" if set(need) <= set(new[M]) else "INCOMPLETE")
H = propagate(1441440, new); W, C = C_of(1441440, H[1441440])
print("C from OUR re-derived values on his four checkpoint sets:", C, float(C), "== claim:", C == Fr(192041, 244608))
with contextlib.redirect_stdout(io.StringIO()):
    ours = {M: final2.load(M)[0] for M in (315, 3465, 45045, 5040, 55440, 720720, 10080, 110880, 1441440)}
comb = {M: dict(v) for M, v in ours.items()}
for M, v in new.items():
    for d, h in v.items():
        if d in comb.get(M, {}) and comb[M][d] != h: print("CONFLICT", M, d, comb[M][d], h)
        comb.setdefault(M, {})[d] = h
H = propagate(1441440, comb); W, C = C_of(1441440, H[1441440]); print("C ours Nov21-confirmed + today's re-derived:", C, float(C), "W =", W)
