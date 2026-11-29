#!/usr/bin/env python3
"""lcwatch.py (2026-11-28, erdos seat): replaces rsscap.sh's 24 h WALL-TIME cap on the sunflower leanchecker --fresh.
rsscap (PID RSSCAP) is SIGSTOPped by the caller, so its child leanchecker (PID LC) becomes a zombie on exit and its exit
status stays readable in /proc/LC/stat field 52. This watcher: enforces the 40 GiB RSS cap; no time cap until HARD_S;
on exit writes the result line to real/steps.tsv (same format as lc_fresh.sh), then SIGKILLs lc_fresh.sh (so it cannot
write a misleading line) and the stopped rsscap (which lets init reap the zombie)."""
import os, re, sys, time, signal
E = os.environ.get
LC, RSSCAP, LCSH = int(E("LC","915862")), int(E("RSSCAP","915861")), int(E("LCSH","915857"))
START = int(E("START","1795813052"))  # lc_fresh start 2026-11-27T20:57:32Z
HARD_S = int(E("HARD_S", str(96*3600)))
CAP_KB = int(E("CAP_KB", str(40*1024*1024)))
D = E("D","/tmp/e1125/sunflower")
STEPS, LOG, HB = f"{D}/real/steps.tsv", f"{D}/real/lc_fresh.log", f"{D}/real/lcwatch.log"
def say(msg):
    with open(HB, "a") as f: f.write(time.strftime("%Y-%m-%dT%H:%M:%SZ ", time.gmtime()) + msg + "\n")
def stat(pid):
    try: s = open(f"/proc/{pid}/stat").read()
    except (FileNotFoundError, ProcessLookupError): return None, None
    r = s[s.rindex(")")+2:].split(); return r[0], int(r[49])
def cmd(pid):
    try: return open(f"/proc/{pid}/cmdline","rb").read().replace(b"\0",b" ").decode()
    except Exception: return ""
def rss(pid):
    try:
        for l in open(f"/proc/{pid}/status"):
            if l.startswith("VmRSS:"): return int(l.split()[1])
    except Exception: pass
    return 0
def finish(desc):
    wall = int(time.time()) - START
    try: txt = open(LOG, errors="replace").read()
    except Exception: txt = ""
    probs = len(re.findall(r"(?i)problem|exception|mismatch|kernel", txt))  # same pattern as lc_fresh.sh (counts matches)
    probl = sum(1 for l in txt.splitlines() if re.search(r"(?i)problem|exception|mismatch|kernel", l))
    with open(STEPS, "a") as f:
        f.write(f"leanchecker_fresh FixedBase\t{desc}\twall={wall}s\tproblem_lines={probl}\t(lcwatch.py; log_bytes={len(txt)})\n")
    say(f"RESULT {desc} wall={wall}s problem_lines={probl} log_bytes={len(txt)}")
    for pid, needle in ((LCSH, "lc_fresh.sh"), (RSSCAP, "rsscap.sh")):
        if needle in cmd(pid):
            os.kill(pid, signal.SIGKILL); say(f"SIGKILL {pid} ({needle})")
    sys.exit(0)
assert "leanchecker" in cmd(LC) and "rsscap.sh" in cmd(RSSCAP) and "lc_fresh.sh" in cmd(LCSH), "PID check failed"
say(f"watching LC={LC} rsscap={RSSCAP} (stopped) lc_fresh.sh={LCSH}; cap {CAP_KB} kB, hard stop at {HARD_S}s")
last_hb = 0; peak = 0
while True:
    st, ec = stat(LC)
    if st is None:
        finish("exit=UNKNOWN(vanished-before-zombie-read)")
    if st == "Z":
        if (ec & 0x7f) == 0: finish(f"exit={(ec>>8)&0xff}")
        else: finish(f"exit=signal{ec & 0x7f}")
    r = rss(LC); peak = max(peak, r)
    if r > CAP_KB:
        say(f"RSSCAP KILL rss_kb={r}"); os.kill(LC, signal.SIGTERM); time.sleep(10); continue
    if int(time.time()) - START > HARD_S:
        say(f"HARD TIME STOP at {HARD_S}s peak_kb={peak}"); os.kill(LC, signal.SIGTERM); time.sleep(10); continue
    if time.time() - last_hb > 600:
        say(f"alive state={st} rss_kb={r} peak_kb={peak} elapsed={int(time.time())-START}s"); last_hb = time.time()
    time.sleep(5)
