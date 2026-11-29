#!/bin/bash
cd ~/MathDyad/subs-1129/C36b
echo "### kronecker.py (ours, 27 Nov) start $(date -u +%T)"; ulimit -v 12000000; nice -n 19 timeout 10800 python3 /home/exedev/ErdosProblemADay-1128/verification/36/hallllllll-overlap-bound-checked/scripts/kronecker.py work/samar75k_numden.json; echo "rc=$? end $(date -u +%T)"
echo "### c1b_exact.py (ours) start $(date -u +%T)"; nice -n 19 timeout 10800 python3 /home/exedev/ErdosProblemADay-1128/verification/36/hallllllll-overlap-bound-checked/scripts/c1b_exact.py work/samar75k_heights.json; echo "rc=$? end $(date -u +%T)"
echo "### overlap_eval (ours, guard 2^22) start $(date -u +%T)"; nice -n 19 timeout 10800 python3 ~/MathDyad/subs-1128/C36/scripts/upper_overlap_eval.py work/samar75k_numden.json; echo "rc=$? end $(date -u +%T)"
