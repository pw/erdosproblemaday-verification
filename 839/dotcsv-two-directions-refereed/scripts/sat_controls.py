import sys, subprocess
sys.path.insert(0,'/home/exedev/MathDyad/subs-1218/C_dotcsv1')
import verify as V
cad=sys.argv[1]
def dimacs(nv,cl): return 'p cnf %d %d\n'%(nv,len(cl))+''.join(' '.join(map(str,c))+' 0\n' for c in cl)
# second checker: dump CNF + LRAT for (weighted=False, short=False) and run cake_lpr
nv,cl=V.model(False,False)
open('/tmp/c839_a.cnf','w').write(dimacs(nv,cl))
r=subprocess.run([cad,'-q','--plain','--lrat','--no-binary','/tmp/c839_a.cnf','/tmp/c839_a.lrat'],capture_output=True,text=True)
print('cadical rc',r.returncode)
r=subprocess.run(['/home/exedev/MathDyad/tools/cake_lpr/cake_lpr','/tmp/c839_a.cnf','/tmp/c839_a.lrat'],capture_output=True,text=True)
print('cake_lpr:',r.stdout.strip()[-200:],r.stderr.strip()[-200:])
# negative control 1: tampered LRAT (drop last hint of 50th addition) must be rejected by their checker
lines=open('/tmp/c839_a.lrat').read().splitlines()
adds=[i for i,l in enumerate(lines) if len(l.split())>1 and l.split()[1]!='d']
i=adds[50]; p=lines[i].split(); k=p.index('0'); 
hints=p[k+1:-1]
p2=p[:k+1]+hints[:-1]+['0']; lines2=lines[:]; lines2[i]=' '.join(p2)
try:
    V.lrat(nv,cl,lines2); print('TAMPER ACCEPTED (bad)')
except ValueError as e: print('tampered LRAT rejected:',str(e)[:80])
# negative control 2: weaken the model (bound 14 unweighted would claim >=14); and drop the pair rule by removing length 3 etc.
src=open('/home/exedev/MathDyad/subs-1218/C_dotcsv1/verify.py').read()
for name,a,b in [('bound14',"(22 if weighted else 13)","(22 if weighted else 14)"),('only_len2',"lengths = 32, (22 if weighted else 13), (2,3,4,6,8)","lengths = 32, (22 if weighted else 13), (2,)")]:
    if a not in src: print('pattern missing',name); continue
    ns={}; exec(compile(src.replace(a,b),'v','exec'),ns)
    nv2,cl2=ns['model'](False,False)
    r=subprocess.run([cad,'-q','--plain','-'],input=dimacs(nv2,cl2),capture_output=True,text=True)
    print(name,'rc',r.returncode,'(10=SAT,20=UNSAT)')
