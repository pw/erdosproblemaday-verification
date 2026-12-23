import os, re, sys, subprocess, pathlib, time, runpy
from concurrent.futures import ThreadPoolExecutor, FIRST_COMPLETED, wait
S = pathlib.Path("/home/exedev/MathDyad/subs-1222/S39"); R = S/"repo"; src = R/"src"; out = S/"olib"
core = runpy.run_path(str(R/"ci/verify-lean-core.py"))
import json
meta = json.loads((R/"meta/lean-closure.json").read_bytes())
env, lean, checker, ver, rev = core["prepare_environment"](meta, S/"mathlib4")
core["verify_source_hashes"](meta)
env["LEAN_PATH"] = str(out)+os.pathsep+env["MATHLIB_PATHS"]
(S/"leanpath.txt").write_text(env["LEAN_PATH"])
def path(m): return src/(m.replace(".","/")+".lean")
deps = {}
st = ["Erdos1020General.DyadStatement"]
while st:
    m = st.pop()
    if m in deps: continue
    d = [x for x in re.findall(r"^(?:public )?(?:meta )?import (?:all )?([\w.]+)", path(m).read_text(), re.M) if path(x).exists()]
    deps[m] = d; st += d
done = {m for m in deps if (out/(m.replace(".","/")+".olean")).exists()}
print("closure", len(deps), "prebuilt", len(done), flush=True)
def build(m):
    o = out/(m.replace(".","/")+".olean"); o.parent.mkdir(parents=True, exist_ok=True)
    t = time.time()
    r = subprocess.run([str(lean), "-j1", "-M12000", "-s131072", "-R", str(src), "-o", str(o), str(path(m))], env=env, capture_output=True, text=True)
    return m, r.returncode, r.stdout + r.stderr, time.time()-t
running = {}
with ThreadPoolExecutor(5) as ex:
    while len(done) < len(deps):
        for m, d in deps.items():
            if len(running) >= 5: break
            if m not in done and m not in running.values() and all(x in done for x in d):
                running[ex.submit(build, m)] = m
        f, _ = wait(running, return_when=FIRST_COMPLETED)
        for x in f:
            m, rc, log, dt = x.result(); del running[x]
            if rc or "declaration uses `sorry`" in log or "declaration uses 'sorry'" in log:
                print(log); sys.exit("FAILED " + m)
            done.add(m); print("built", len(done), m, int(dt), "s", flush=True)
print("ALL BUILT", len(done), flush=True)
