import re,sys
s=open(sys.argv[1]).read()
for e in s.split('<entry>')[1:]:
    t=re.search(r'<title>(.*?)</title>',e,re.S).group(1).split(); p=re.search(r'<published>(.*?)</published>',e).group(1)[:10]; i=re.search(r'<id>(.*?)</id>',e).group(1)
    summ=re.search(r'<summary>(.*?)</summary>',e,re.S).group(1)
    flag = 'F_e' in summ or '786' in summ or 'edge Folkman' in summ or 'F_e(3' in summ or '(3,3;4)' in summ
    print(p,i.split('/abs/')[1],('**' if flag else '  '),' '.join(t)[:100])
