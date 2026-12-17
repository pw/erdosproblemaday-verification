# Seat F: regenerate only the .port files of the 141 DFA groups (no Lean), mirroring build.py's generation step.
import json,subprocess,tempfile,shutil,sys
from pathlib import Path
root=Path('/home/exedev/MathDyad/subs-1217/F/run/Erdos592/work/blocks310'); study=root.parent/'study'
jobs=json.loads((root/'jobs.json').read_text()); group=jobs['groups']; data=jobs['rows']
n=0
for j in range(len(group)):
  ids=group[j]
  with tempfile.TemporaryDirectory(prefix='ports%03d-'%j,dir=root) as td:
    tmp=Path(td); inp=tmp/'in'; inp.mkdir()
    (tmp/'index').write_bytes(''.join(str(i)+' '+str(data[str(i)][1])+'\n' for i in ids).encode())
    r=subprocess.run([str(root/'blocks'),str(tmp/'index'),str(inp),'35000','210000'],cwd=study,stdout=subprocess.PIPE,check=True)
    rows=[list(map(int,k.split()[:10])) for k in r.stdout.decode().splitlines()]
    assert sorted(i[0] for i in rows)==sorted(ids)
    assert all(i[2]==data[str(i[0])][3] and i[5]<=21 for i in rows)
    for a in sorted(inp.glob('*.port')):
      shutil.copy(a,root/a.name); n+=1
  if j%20==0: print('group',j,'ports so far',n,flush=True)
print('SEATF ports done',len(group),'groups',n,'ports',flush=True)
