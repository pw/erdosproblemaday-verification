#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1214/N/lean/b943
T=/home/exedev/MathDyad/subs-1214/tools/leanslot.sh
$T 900 bash -c 'lake env lean Check943.lean > ../check943.log 2>&1; echo "CHECK rc=$?" >> ../check943.log; lake env lean Neg943.lean > ../neg943.log 2>&1; echo "NEG rc=$?" >> ../neg943.log'
echo "done $(date -u)"
