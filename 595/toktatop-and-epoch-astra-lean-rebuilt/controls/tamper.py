import json, sys
lines = open(sys.argv[1]).read().split('\n')
names = {}
for l in lines:
    if l.startswith('{"in"'):
        o = json.loads(l); names[o['in']] = o.get('str') or o.get('num')
def nm(i):
    out=[]
    while i and i in names:
        e=names[i]; out.append(str(e.get('str',e.get('i','?')))); i=e['pre']
    return '.'.join(reversed(out))
idx={}
for i,l in enumerate(lines):
    if l.startswith('{"thm"'):
        o=json.loads(l); n=nm(o['thm']['name'])
        if n in ('erdos_595','erdos595_arrow'): idx[n]=(i,o)
(i1,a),(i2,b)=idx['erdos595_arrow'],idx['erdos_595']
print(i1,i2)
b['thm']['type']=a['thm']['type']
lines[i2]=json.dumps(b,separators=(',',':'))
open(sys.argv[2],'w').write('\n'.join(lines))
