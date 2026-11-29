"""Score J. P. Samar's N=37,632 step function (c1b_37632/construction.json @ 3d74740) with OUR three
scorers from verification/36/hallllllll-overlap-bound-checked/scripts (copied read-only, run unchanged
except: input reader adapted (JSON keys), and overlap_eval.py's N < 2^14 guard -> see note below).
Writes adapted input files into ../work/ and prints exact results."""
import json, sys, subprocess, os, hashlib
from fractions import Fraction as F
BUNDLE = '/home/exedev/ErdosProblemADay-1128/verification/36/hallllllll-overlap-bound-checked/scripts'
src = sys.argv[1]
raw = open(src, 'rb').read()
print('input', src, 'sha256', hashlib.sha256(raw).hexdigest())
d = json.loads(raw)
a = [int(v) for v in d['values']]; D = int(d['denominator'])
assert all(type(v) is int for v in d['values']), 'non-int heights in JSON'
W = '/home/exedev/MathDyad/subs-1129/C36b/work'
json.dump({'numerators': a, 'denominator': D}, open(W + '/samar75k_numden.json', 'w'))
json.dump({'heights_int': [str(x) for x in a], 'D': str(D)}, open(W + '/samar75k_heights.json', 'w'))
print('N', len(a), 'D', D)
