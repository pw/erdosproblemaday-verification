#!/bin/bash
# R8: runs Kinsella's degree-6 global slices (exact args from his run_all.sh), 3 streams = 3 cores.
D=/home/exedev/MathDyad/subs-1208/R8/zip/erdos1038-small-degrees
L=/home/exedev/MathDyad/subs-1208/R8/logs
PY=/home/exedev/.venv/bin/python3
cd "$D"
ulimit -v 8000000
( for s in "0.4 0.8" "1.6 2.0"; do echo "== slice $s"; nice -n 19 $PY -I global_cert_n.py 6 0.1 $s 1.8762597622429 0.2; done ) > $L/cert6_A.log 2>&1 &
( for s in "0.8 1.2" "1.2 1.6"; do echo "== slice $s"; nice -n 19 $PY -I global_cert_n.py 6 0.1 $s 1.8762597622429 0.2; done ) > $L/cert6_B.log 2>&1 &
( echo "== slice 0.0 0.2 mirror"; nice -n 19 $PY -I global_cert_n.py 6 0.1 0.0 0.2 1.8762597622429 0.2 0.4; echo "== slice 0.2 0.4 mirror"; nice -n 19 $PY -I global_cert_n.py 6 0.1 0.2 0.4 1.8762597622429 0.2 0.4 ) > $L/cert6_C.log 2>&1 &
wait
echo "ALL DONE $(date -u)"
