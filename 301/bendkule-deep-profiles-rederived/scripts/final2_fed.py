import sys, os, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser("~/MathDyad/erdos301/analysis"))
from lattice import read_his, propagate, C_of
import final2
from bound import delta, W_of
from fractions import Fraction as Fr
HIS = os.path.expanduser("~/MathDyad/subs-1211/B301/his/profiles")
his = {M: read_his(f"{HIS}/verif_{M}.txt") for M in (10080, 110880, 131040, 720720)}
with contextlib.redirect_stdout(io.StringIO()):
    ours = {M: final2.load(M)[0] for M in (315, 3465, 45045, 5040, 55440, 720720, 10080, 110880, 1441440)}
def chain(ex):
    L = final2.lower
    lb315 = L(315, ex.get(315, {}), []); lb3465 = L(3465, ex.get(3465, {}), []); lb45045 = L(45045, ex.get(45045, {}), [])
    lb5 = L(5040, ex.get(5040, {}), [])
    lb55 = L(55440, ex.get(55440, {}), [[(5040, lb5, 1), (5040, lb5, 11)]])
    lb72 = L(720720, ex.get(720720, {}), [[(55440, lb55, 1), (55440, lb55, 13)]])
    lb10 = L(10080, ex.get(10080, {}), [[(5040, lb5, 1), (315, lb315, 32)]])
    lb110 = L(110880, ex.get(110880, {}), [[(10080, lb10, 1), (10080, lb10, 11)], [(55440, lb55, 1), (3465, lb3465, 32)]])
    lb144 = L(1441440, ex.get(1441440, {}), [[(110880, lb110, 1), (110880, lb110, 13)], [(720720, lb72, 1), (45045, lb45045, 32)]])
    C = 1 - delta(1441440) * W_of(1441440, lb144); return C
def merge(a, b):
    out = {M: dict(v) for M, v in a.items()}
    for M, v in b.items(): out.setdefault(M, {}).update(v)
    return out
print("final2 chain, ours confirmed only (control, expect 743221/943488):", chain(ours))
print("final2 chain, his profiles only:", chain(his), float(chain(his)))
print("final2 chain, ours confirmed + his:", chain(merge(ours, his)), float(chain(merge(ours, his))))
for name, ex in (("lattice ours confirmed only", ours), ("lattice his only", his), ("lattice ours+his", merge(ours, his))):
    H = propagate(1441440, ex); W, C = C_of(1441440, H[1441440]); print(name, C, float(C))
# negative control: raise one of his h values by 1 (as if a bogus infeasibility) -> C must change
bad = merge(his, {10080: {d: v + (1 if d >= 1120 else 0) for d, v in his[10080].items()}})
H = propagate(1441440, bad); print("NEG control (+1 on 10080 tail):", C_of(1441440, H[1441440])[1], "differs:", C_of(1441440, H[1441440])[1] != Fr(192041, 244608))
