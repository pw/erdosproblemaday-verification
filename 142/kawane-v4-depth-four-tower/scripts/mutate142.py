# My mutation tests on Kawane's v4 certificate (imports his verifier from scratch copy; run with python3 -I)
import json, sys, importlib.util, copy
from fractions import Fraction as Fr
spec = importlib.util.spec_from_file_location('v', sys.argv[1]); v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
J = json.load(open(sys.argv[2]))
def run(lbl, J2, tg='2.5856859'):
    ok, msg = v.verify(J2, tg); print(f'{lbl:45s} -> {"PASS" if ok else "FAIL"} | {msg[:110]}', flush=True)
run('unmodified', J)
run('target 2.5856858 (below C)', J, '2.5856858')
run('target 2.58568586 (just above C)', J, '2.58568586')
J2 = copy.deepcopy(J); J2['A'][78] = J2['A'][78] + J2['A'][78] // 10**7; run('A[78] * (1+1e-7)', J2)
J2 = copy.deepcopy(J); J2['D'][20000] = J2['D'][20000] * 1001 // 1000; run('D[20000] * 1.001 (high zone)', J2)
J2 = copy.deepcopy(J); J2['A'][5000] = J2['A'][5000] * 999 // 1000; run('A[5000] * 0.999 (lowering one cell)', J2)
J2 = copy.deepcopy(J); J2['cuts'][2] = ['-2371/10000', '2913/2000']; run('cut_2 slope 1.4515 -> 1.4565', J2)
J2 = copy.deepcopy(J); J2['cuts'][4] = ['-1249/10000', '11847/10000']; run('cut_4 slope 1.1647 -> 1.1847', J2)
J2 = copy.deepcopy(J); J2['notch_sub'] = 1; run('notch_sub 4 -> 1', J2)
J2 = copy.deepcopy(J); J2['lambda'] = '5603029/10000000'; run('lambda 0.56030290 (+1.1e-7)', J2)
J2 = copy.deepcopy(J); J2['K'] = 3; J2['cuts'] = J2['cuts'][:3] + [J2['cuts'][4]]; run('K=3: drop cut_3', J2)
