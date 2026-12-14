# SB soundness/equisatisfiability: their CNF (lex SB on M rows) vs my CNF without any SB, small random cases.
import sys, random, itertools, importlib.util
sys.path.insert(0,"/home/exedev/MathDyad/subs-1214/C/scripts")
import myenc
from pysat.solvers import Cadical153
spec=importlib.util.spec_from_file_location("sub","/home/exedev/MathDyad/subs-1214/C/scripts/verify_and_emit_620.py")
sub=importlib.util.module_from_spec(spec); spec.loader.exec_module(sub)
tf={m:sub.enum_triangle_free(m) for m in range(2,6)}
def sat(cls):
    with Cadical153(bootstrap_with=cls) as s: return s.solve()
random.seed(3); stats={}
for (n,k) in [(8,4),(9,4),(9,5),(10,5),(11,5),(11,6),(12,6)]:
    for d in range(2,min(k,5)+1):
        for H in tf[d]:
            a=sat(sub.build_static_cmps_cnf(n,k,d,H)[1]); b=sat(myenc.build(n,k,d,H,sb=False)[1])
            stats[(a,b)]=stats.get((a,b),0)+1
            if a!=b: print("MISMATCH",n,k,d,H,a,b,flush=True)
print("their_SB vs my_noSB (sat,sat):count", stats)
