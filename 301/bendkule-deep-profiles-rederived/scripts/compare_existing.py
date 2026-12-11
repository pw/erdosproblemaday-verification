import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser("~/MathDyad/erdos301/analysis"))
from lattice import read_his, divs
import final2
HIS = os.path.expanduser("~/MathDyad/subs-1211/B301/his/profiles")
for M, T in ((10080, 10080), (110880, 180), (720720, 91)):
    conf, either, info = final2.load(M)
    his = read_his(f"{HIS}/verif_{M}.txt")
    ov = sorted(set(his) & set(either)); dis = [(d, his[d], either[d]) for d in ov if his[d] != either[d]]
    ovc = sorted(set(his) & set(conf)); disc = [(d, his[d], conf[d]) for d in ovc if his[d] != conf[d]]
    print(M, "our exact through", max(either), "confirmed through", max(conf), "| overlap", len(ov), "divisors through", max(ov), "disagreements(his,ours):", dis, "vs confirmed:", disc)
