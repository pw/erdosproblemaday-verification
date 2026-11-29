#!/usr/bin/env python3
# DAG-parallel lake-free kernel replay of OpenAI's sunflower proof (openai/math @3344da5, family 379), erdos seat 2026-11-25.
# Adapted from the #507 driver (verification/507/.../replay/drive.py). Every module compiled by `lean -o` under rsscap.sh.
import os, subprocess, time, re, sys, threading
L='/tmp/e1125/sunflower/replay'; OUT=L+'/out'; ML='/tmp/erdos0300/lean/mathlib4'
ROOTS={'OAI':'/tmp/e1125/oaimath/repo/lean','ComparatorChallenges':'/tmp/e1125/oaimath/repo/lean',
       'Lemmata':'/tmp/e1125/sunflower/lemmata/lean','FixedPointTheorems':'/tmp/e1125/sunflower/fpt'}
W=int(sys.argv[1]) if len(sys.argv)>1 else 6; GATE=float(sys.argv[2]) if len(sys.argv)>2 else 22; RSSCAP_KB=int(float(os.environ.get('RSSCAP_GB','14'))*1024*1024)
TB='/home/exedev/.elan/toolchains/leanprover--lean4---v4.34.1/bin'
LP=[OUT, ML+'/.lake/build/lib/lean']+[f'{ML}/.lake/packages/{p}/.lake/build/lib/lean' for p in sorted(os.listdir(ML+'/.lake/packages'))]
env=dict(os.environ, PATH=TB+':/usr/local/bin:/usr/bin:/bin', LEAN_NUM_THREADS='1', LEAN_PATH=':'.join(LP))
open(L+'/lean_path.txt','w').write(env['LEAN_PATH']+'\n')
def log(*a):
    with open(L+'/driver.log','a') as f: f.write(time.strftime('[%Y-%m-%dT%H:%M:%SZ] ',time.gmtime())+' '.join(map(str,a))+'\n')
def memavail():
    for l in open('/proc/meminfo'):
        if l.startswith('MemAvailable'): return int(l.split()[1])/1048576
def diskfree():
    s=os.statvfs('/'); return s.f_bavail*s.f_frsize/2**30
order=[l.strip() for l in open(L+'/all_order.txt') if l.strip()]
S=set(order)
OPTS={'OAI':['-DautoImplicit=false'],'ComparatorChallenges':['-DautoImplicit=false'],'Lemmata':[],'FixedPointTheorems':['-DautoImplicit=false']}
def root(m): return ROOTS[m.split('.')[0]]
def imports(m):
    out=[]
    for x in open(f"{root(m)}/{m.replace('.','/')}.lean"):
        mm=re.match(r'^\s*(?:public\s+|meta\s+|private\s+)*import\s+(?:all\s+)?(\S+)',x)
        if mm and mm.group(1) in S: out.append(mm.group(1))
    return out
deps={m:imports(m) for m in order}
done=set()
if os.path.exists(L+'/modules.tsv'):
    for l in open(L+'/modules.tsv'):
        m=l.split()[0]
        if ' rc=0 errors=0 ' in l and os.path.exists(f"{OUT}/{m.replace('.','/')}.olean"): done.add(m)
failed=set(); running=set(); lock=threading.Lock()
def build(m):
    o=f"{OUT}/{m.replace('.','/')}"; os.makedirs(os.path.dirname(o),exist_ok=True)
    lg=f"{L}/logs/mod_{m}.txt"; t0=time.time()
    with open(lg,'w') as f:
        rc=subprocess.call(['bash',L+'/rsscap.sh',str(RSSCAP_KB),os.environ.get('MOD_TIMEOUT','7200'),'/usr/bin/time','-f','maxrss_kb=%M wall_s=%e','nice','-n','19','ionice','-c2','-n7','lean']+OPTS[m.split('.')[0]]+[m.replace('.','/')+'.lean','-o',o+'.olean','-i',o+'.ilean'],cwd=root(m),env=env,stdout=f,stderr=subprocess.STDOUT)
    t=open(lg).read(); rs=re.findall(r'maxrss_kb=\d+ wall_s=[\d.]+',t)
    errs=len(re.findall(r'(?m)^\S+:\d+:\d+: error',t)); sorries=len(re.findall(r"declaration uses 'sorry'",t))
    sha=subprocess.run(['sha256sum',o+'.olean'],capture_output=True,text=True).stdout[:16] if os.path.exists(o+'.olean') else '-'
    with lock:
        with open(L+'/modules.tsv','a') as f: f.write(f"{m} rc={rc} errors={errs} sorry_warnings={sorries} {rs[-1] if rs else ''} sha={sha}\n")
        running.discard(m)
        (done if rc==0 and errs==0 else failed).add(m)
    log(('built' if rc==0 and errs==0 else 'FAILED'), m, f'{time.time()-t0:.0f}s', f'{len(done)}/{len(order)}')
log(f'start W={W} GATE={GATE} done={len(done)} memavail={memavail():.1f}G disk={diskfree():.1f}G')
lastd=0
while True:
    with lock:
        if failed: break
        if len(done)==len(order): break
        ready=[m for m in order if m not in done and m not in running and all(d in done for d in deps[m])]
        nrun=len(running)
    if time.time()-lastd>300:
        lastd=time.time(); df=diskfree(); log(f'heartbeat done={len(done)}/{len(order)} running={nrun} memavail={memavail():.1f}G disk={df:.1f}G')
        if df<8:
            log('DISK LOW (<8G): pausing new modules'); time.sleep(60); continue
    if ready and nrun<W and memavail()>=GATE:
        m=ready[0]
        with lock: running.add(m)
        threading.Thread(target=build,args=(m,),daemon=True).start(); time.sleep(0.5); continue
    time.sleep(2)
while running: time.sleep(2)
st='0' if not failed and len(done)==len(order) else '1'
with open(L+'/steps.tsv','a') as f: f.write(f"build {st} {len(done)}/{len(order)} failed={','.join(sorted(failed))} {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}\n")
log('BUILD END', st, len(done), 'failed', sorted(failed))
