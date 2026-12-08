#!/bin/bash
D=/home/exedev/MathDyad/subs-1208/R8/zip/erdos1038-small-degrees
L=/home/exedev/MathDyad/subs-1208/R8/logs
PY="nice -n 19 /home/exedev/.venv/bin/python3 -I"
cd "$D"; ulimit -v 8000000
( for n in 4 5 6 7; do $PY lstar_n.py $n; done
  echo "== deg3"; $PY certify_degree3.py
  echo "== local4"; $PY local_proof_n.py 4 0.1 0.01
  echo "== global4 0-1"; $PY global_cert_n.py 4 0.1 0.0 1.0 1.9843053344444
  echo "== global4 1-2"; $PY global_cert_n.py 4 0.1 1.0 2.0 1.9843053344444
  echo "== CONTROL n=4 target 2.0005 slice 1-2 (must fail)"; $PY global_cert_n.py 4 0.1 1.0 2.0 2.0005
  echo "== CONTROL n=4 EPS=0 skip local part, slice 1-2 (must fail)"; $PY global_cert_n.py 4 0.0 1.0 2.0 1.9843053344444
) > $L/A.log 2>&1 &
( for s in "0.0 0.5" "0.5 1.0" "1.0 1.5"; do echo "== global5 $s"; $PY global_cert_n.py 5 0.1 $s 1.9032095344454; done ) > $L/B.log 2>&1 &
( echo "== local5"; $PY local_proof_n.py 5 0.1 0.02
  echo "== global5 1.5 2.0"; $PY global_cert_n.py 5 0.1 1.5 2.0 1.9032095344454
  echo "== CONTROL n=5 target 1.95 slice 1.5-2 (must fail)"; $PY global_cert_n.py 5 0.1 1.5 2.0 1.95
  echo "== CONTROL n=5 oversize local EPS=0.6 (must fail)"; $PY local_proof_n.py 5 0.6 0.05
  echo "== local6"; $PY local_proof_n.py 6 0.1 0.025
) > $L/C.log 2>&1 &
wait; echo "ALL DONE $(date -u)"
