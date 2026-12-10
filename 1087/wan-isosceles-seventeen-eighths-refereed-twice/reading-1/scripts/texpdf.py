import re, sys
tex = open(sys.argv[1]).read(); pdf = open(sys.argv[2]).read()
tex = tex[tex.find('\\begin{abstract}'):tex.find('\\begin{thebibliography}')]
tex = re.sub(r'%.*', '', tex)
tex = re.sub(r'\\\[.*?\\\]|\\begin\{(align\*?|equation)\}.*?\\end\{\1\}', ' MATH ', tex, flags=re.S)
tex = re.sub(r'\$[^$]*\$', ' MATH ', tex)
tex = re.sub(r'\\(cite|ref|eqref|label|href|url)(\[[^]]*\])?\{[^}]*\}(\{[^}]*\})?', ' ', tex)
tex = re.sub(r'\\[a-zA-Z]+\*?', ' ', tex); tex = re.sub(r'[{}~]', ' ', tex)
def words(s): return [w for w in re.findall(r"[A-Za-z]+", s.replace('-\n', '')) if len(w) > 2 and w != 'MATH']
tw = words(tex); pw = words(pdf.replace('ﬁ', 'fi').replace('ﬀ', 'ff').replace('ﬂ', 'fl'))
P5 = set(tuple(pw[i:i+5]) for i in range(len(pw)-4))
miss = [i for i in range(len(tw)-4) if tuple(tw[i:i+5]) not in P5]
print('tex words', len(tw), 'pdf words', len(pw), 'tex 5-grams missing from pdf:', len(miss), 'of', len(tw)-4)
last = -10
for i in miss:
    if i > last + 5: print('  MISSING near:', ' '.join(tw[max(0,i-3):i+8]))
    last = i
