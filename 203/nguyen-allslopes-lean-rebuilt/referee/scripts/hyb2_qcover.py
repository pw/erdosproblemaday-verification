"""Every odd prime q>=5 dividing some e_p (e_p<=10000) must be in strat2 or peeled at level 1,
else Cor 4(2)'s 'mu(A_q)=0 for all q' needs one more sentence. Uses the submitter's peelRounds (from Lean)."""
import re, sys
src = open(sys.argv[1]).read()
blk = src[src.index('def peelRounds'):src.index('def applyPeeling')]
rounds = [[tuple(map(int, t)) for t in re.findall(r'\((\d+), (\d+)\)', r)] for r in blk.split('],')]
lvl1 = {q for rd in rounds for (q, j) in rd if j == 1}
strat2 = {5, 7, 11, 13, 17, 19, 23, 29, 31}
def pf(n):
    s, d = set(), 2
    while d * d <= n:
        while n % d == 0: s.add(d); n //= d
        d += 1
    if n > 1: s.add(n)
    return s
qs = set()
for l in open(sys.argv[2]):
    p, e = map(int, l.split()[:2]); qs |= {q for q in pf(e) if q >= 5}
print('odd q>=5 in pool period:', len(qs), ' in strat2:', len(qs & strat2), ' level-1 peeled:', len(qs & lvl1))
print('neither (need delta measure):', sorted(qs - strat2 - lvl1))
