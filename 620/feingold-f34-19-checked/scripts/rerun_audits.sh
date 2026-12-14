#!/bin/bash
cd /home/exedev/MathDyad/subs-1214/C
run(){ name=$1; shift; echo "### $name start $(date -u +%T)"; nice -n 19 bash -c "ulimit -v 8000000; exec timeout 1500 $*"; echo "### $name rc=$? end $(date -u +%T)"; }
run submitter_selfcheck python3 -I scripts/verify_and_emit_620.py
run hcheck python3 -I scripts/hcheck.py
run witness python3 -I scripts/witness.py
run audit_s1 python3 -I scripts/audit.py 1 300
run audit_s2 python3 -I scripts/audit.py 2 300
run audit2 python3 -I scripts/audit2.py
run sbcheck python3 -I scripts/sbcheck.py
