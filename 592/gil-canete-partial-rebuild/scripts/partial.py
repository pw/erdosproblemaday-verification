"""Rebuild the finite certificates and verify Erdős 592.

Run from a fresh distribution with the Formal Conjectures path as the
only argument. The sole destination is a new work/ next to this file.
Existing work can be resumed at the last completed stage by running again.
"""
from pathlib import Path
import hashlib, json, os, shutil, subprocess, sys, time

if not __debug__:
    raise RuntimeError("Enable Python assertions")
if sys.byteorder != "little":
    raise RuntimeError("Use a little-endian Linux system")
here = Path(__file__).resolve().parent
src = here / "src"
work = here / "work"
proof = json.loads((src / "proof.json").read_text())
fc = Path(sys.argv[1]).resolve(strict=True)
pkgs = fc / ".lake/packages"
tool = ["lean", "--version"]
assert "4.33.1" in subprocess.check_output(tool, text=True)
libs = [fc / ".lake/build/lib/lean"] + [p / ".lake/build/lib/lean" for p in sorted(pkgs.iterdir())]
assert (libs[0] / "FormalConjecturesForMathlib/SetTheory/Cardinal/SimpleGraph.olean").is_file()
order = "outer issuer319 blocks310 ordinal modules2 modules stream".split()
os.environ.update(LEAN_PATH=os.pathsep.join(map(str, [work / p for p in order] + libs)),
                  LEAN_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
def run(path, *cmd, log=None, check=True, **kw):
    print(time.asctime(), path.name, *cmd, flush=True)
    return subprocess.run(cmd, check=check, cwd=path, stdout=log, stderr=subprocess.STDOUT, **kw)
def cc(d, program):
    run(d, "g++", "-std=c++17", "-O3", "-include", "numeric", program + ".cpp", "-o", program)
def py(d, *args):
    run(d, sys.executable, "-B", *args)
def check(path):
    assert sha(work / path) == proof[path], path
def compile_one(path):
    check(path)
    p = work / path
    obj, log, seal = (p.with_suffix(x) for x in (".olean", ".log", ".ok"))
    if seal.is_file():
        assert seal.read_text() == sha(obj), obj
        return
    with log.open("xb") as out:
        r = run(p.parent, "lean", "-j1", "-DwarningAsError=true", "-o", obj.name, p.name, log=out, check=False)
    if r.returncode:
        print(log.read_text(errors="replace")[-3500:])
        r.check_returncode()
    seal.write_text(sha(obj))
def done(name):
    return work / (name + ".done")
def stage(name,fn):
    if not done(name).exists():
        fn()
        done(name).touch(exist_ok=False)
    print("Completed",name,flush=True)

for line in (here / "INPUTS.sha256").read_text().splitlines():
    digest, filename = line.split('  ',1)
    assert sha(here / filename) == digest, filename
if not work.exists():
    shutil.copytree(src,work)
    done("source").touch(exist_ok=False)
assert done("source").is_file()
if False:
    print("The prior verification finished. Use a fresh copy for an independent run.")
    sys.exit(0)


I, B, Q, O = (work / f for f in ("issuer319","blocks310","study","outer"))
phase=sys.argv[2]
def batch():
    cc(Q,"batches")
    run(Q,"./batches","../issuer319/clocks.cert")
    cc(B,"blocks")
def issuer():
    (I / "raw").mkdir()
    cc(I, "mapping")
    cc(I, "atoms")
    run(I, "./atoms", "clocks.cert", "1", "5500000", "raw")
    for line in ("wire", "material Draw", "tickets Tickets Draw", "glue Dressed",
                 "cards Cards", "plays Plays", "levels Levels", "gather Gather",
                 "basis Basis", "simple Tuned Basis"):
        name,*params=line.split()
        py(I,name+".py",*params)
    for path in proof:
        if path.startswith("issuer319/"):
            check(path)
def tables():
    for name in ("forge","pairs","image","scanners"):
        cc(O,name)
    (O / "live").mkdir()
    run(O,"./forge","../issuer319/clocks.cert","../study/batches.dat","live")
    py(O,"orders.py","index")
    for program, dest in (("pairs","pairsData"),("image","imageData"),("scanners","scanData")):
        (O / dest).mkdir()
        run(O,"./"+program,dest)
    py(O,"pages.py","Atlas")
    py(O,"lanes.py","Partitions","part","12500000")
    py(O,"lanes.py","Incline","full","12500000")
    py(O,"directions.py","Lattice","bars")
    py(O,"directions.py","Domains","ordinary")
    for path in proof:
        if path.startswith("outer/"):
            check(path)
if phase=="A":
    stage("batch",batch); stage("issuer",issuer); stage("tables",tables)
    n=0
    for path in proof:
        if not path.startswith("blocks310/"):
            check(path); n+=1
    print("SEATF phase A: all",n,"non-automaton module sources match proof.json",flush=True)
elif phase=="B":
    k=0
    for path in proof:
        if path.split('/')[0] in {"ordinal","modules","stream","modules2"}:
            compile_one(path); k+=1
    print("SEATF phase B: compiled",k,"supplied modules with warnings as errors",flush=True)
