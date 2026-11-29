# Compare the theorem statement text (from 'theorem' to ':=') in OpenAI's challenge file, OpenAI's FixedBase.lean
# and our Probe.lean, whitespace-normalised. Controls: a one-character mutant must differ.
import re, sys
def stmt(path, name):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'/-.*?-/', ' ', s, flags=re.S); s = re.sub(r'--[^\n]*', ' ', s)
    m = re.search(r'theorem\s+' + re.escape(name) + r'(.*?):=', s, flags=re.S)
    return ' '.join(m.group(1).split()) if m else None
ch = stmt('ComparatorChallenges_Sunflower.lean', 'erdosRadoSunflower') or stmt('ComparatorChallenges_Sunflower.lean', 'OAI.Combinatorics.Sunflower.erdosRadoSunflower')
fb = stmt('Sunflower_FixedBase.lean', 'erdosRadoSunflower')
pr = stmt('../real/src/Probe.lean', 'challenge_statement_holds')
print('challenge:', ch); print('fixedbase:', fb); print('probe    :', pr)
ok = ch is not None and ch == fb == pr
mut = ch.replace('C ^ k <', 'C ^ k ≤') if ch else None
print('MATCH' if ok else 'DIFFER', '| mutant control:', 'DIFFER (good)' if mut != fb else 'SAME (BAD)')
sys.exit(0 if ok and mut != fb else 1)
