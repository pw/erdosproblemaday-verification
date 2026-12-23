import subprocess, re, glob, os, datetime
summ = subprocess.run(['python3', 'summarize.py'], capture_output=True, text=True).stdout
mk = [l for f in ['logs/minkeys1.log', 'logs/minkeys2.log', 'logs/minkeys3.log'] if os.path.exists(f) for l in open(f) if l.startswith('MIN')]
mk_agree = sum('AGREE=True' in l for l in mk); mk_tags = sorted(l.split()[1] for l in mk if 'AGREE=True' in l)
mk_dis = [l.split()[1] for l in mk if 'AGREE=False' in l]
ctl = [l.strip() for l in open('logs/controls.log') if l.startswith(('==', 'CONTROL'))]
cov = [l.strip() for f in ['logs/coverage.log'] if os.path.exists(f) for l in open(f)]
m = re.search(r'TOTAL entries (\d+); checked (\d+); pass (\d+); fail (\d+)', summ); tot, chk, ps, fl = map(int, m.groups())
vm = re.search(r'compiled per-entry VAL lines: (\d+); compared with ours: (\d+) agree to the digit, (\d+) disagree (.*)', summ)
dumped = len(glob.glob('dump/*.json'))
body = open('report_text.md').read()
for k, v in {'{SUMM}': summ, '{MKN}': str(len(mk)), '{MKA}': str(mk_agree), '{MKTAGS}': ', '.join(mk_tags), '{MKDIS}': ', '.join(mk_dis) or 'none',
             '{CTL}': '\n'.join('    ' + c for c in ctl), '{COV}': '\n'.join('    ' + c for c in cov), '{TOT}': str(tot), '{CHK}': str(chk), '{PASS}': str(ps), '{FAIL}': str(fl),
             '{VALN}': vm.group(1), '{VALA}': vm.group(2), '{VALD}': vm.group(3), '{DUMPED}': str(dumped), '{RUNNING}': open('running.txt').read() if os.path.exists('running.txt') else '', '{FULL}': str(sum(1 for l in summ.splitlines() if l.startswith('| ') and l.split('|')[2].strip().isdigit() and l.split('|')[2].strip()==l.split('|')[3].strip())), '{NOW}': datetime.datetime.utcnow().strftime('%H:%MZ')}.items():
    body = body.replace(k, v)
open(os.path.expanduser('~/MathDyad/subs-1223/reports/HC.md'), 'w').write(body)
print(body)
