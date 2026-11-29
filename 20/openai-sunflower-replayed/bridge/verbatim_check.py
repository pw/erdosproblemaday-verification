#!/usr/bin/env python3
# Verbatim statement match, erdos seat 2026-11-25. Exit 0 = all blocks match (whitespace-normalised), 1 = mismatch.
# Blocks compared: FC 535 `def f` + `theorem erdos_535` statement vs Lynn Hughes's erdos535.lean;
# FC 20 `def f` + `theorem erdos_20` statement and FC's IsSunflower/IsSunflowerWithKernel defs vs our Bridge20.lean;
# OpenAI's FixedBase statement vs the Comparator challenge statement.
import re, sys, os
os.chdir('/tmp/e1125/sunflower/bridge')
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def block(src, start, end_pat=r':= by'):
    i = src.index(start); j = src.index(end_pat, i) if end_pat else len(src)
    return norm(src[i:j])
def deffblock(src, start):  # a def up to the next blank line / docstring / theorem
    i = src.index(start); m = re.search(r'\n\s*\n|\n/--|\n@\[|\ntheorem|\nprivate', src[i:])
    return norm(src[i:i+m.start()])
R = {}
fc535 = open('FC_535.lean').read(); lyn = open('/tmp/e1125/dl535/erdos535.lean').read()
R['535 def f'] = deffblock(fc535, 'noncomputable def f (r N : ℕ)') == deffblock(lyn, 'noncomputable def f (r N : ℕ)')
R['535 erdos_535'] = block(fc535, 'theorem erdos_535 :') == block(lyn, 'theorem erdos_535 :')
fc20 = open('FC_20.lean').read(); br = open('/tmp/e1125/sunflower/stub/src/Bridge20.lean').read(); ut = open('FC_Sunflower_util.lean').read()
R['20 def f'] = deffblock(fc20, 'noncomputable def f (n k : ℕ)') == deffblock(br, 'noncomputable def f (n k : ℕ)')
R['20 erdos_20'] = block(fc20, 'theorem erdos_20 :') == block(br, 'theorem erdos_20 :')
R['IsSunflowerWithKernel'] = deffblock(ut, 'def IsSunflowerWithKernel') == deffblock(br, 'def IsSunflowerWithKernel')
R['IsSunflower'] = norm(re.search(r'def IsSunflower \(F[^\n]*', ut).group(0)) == norm(re.search(r'def IsSunflower \(F[^\n]*', br).group(0))
fb = open('/tmp/e1125/oaimath/repo/lean/OAI/Combinatorics/Sunflower/FixedBase.lean').read(); ch = open('/tmp/e1125/oaimath/repo/lean/ComparatorChallenges/Sunflower.lean').read()
R['OpenAI statement = challenge'] = block(fb, 'theorem erdosRadoSunflower') == block(ch, 'theorem erdosRadoSunflower')
for k, v in R.items(): print(('MATCH   ' if v else 'MISMATCH'), k)
# negative control: a one-character mutation of each FC block must be caught
mut = block(fc20, 'theorem erdos_20 :').replace('<', '≤'); ctl = mut != block(br, 'theorem erdos_20 :')
print('control (mutated FC erdos_20 must mismatch):', 'OK' if ctl else 'FAILED')
sys.exit(0 if all(R.values()) and ctl else 1)
