#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
T=/home/exedev/MathDyad/subs-1214/tools/leanslot.sh
L=/home/exedev/MathDyad/subs-1214/N/lean
( cd $L/b943 && $T 900 bash -c 'lake env lean Check2.lean > ../check2.log 2>&1; echo "CHECK2 rc=$?" >> ../check2.log; lake env lean Neg2.lean > ../neg2.log 2>&1; echo "NEG2 rc=$?" >> ../neg2.log' ) > $L/run943b.log 2>&1 &
cd $L/oai
echo "== rebuild $(date -u)"; $T 9000 lake build Erdos887 2>&1 | grep -v "^✔"; echo "rc=${PIPESTATUS[0]}"
echo "== bridge $(date -u)"; $T 1800 bash -c 'lake env lean Bridge887.lean > ../bridge887.log 2>&1; echo "BRIDGE rc=$?" >> ../bridge887.log; lake env lean Neg887.lean > ../neg887.log 2>&1; echo "NEG rc=$?" >> ../neg887.log'
wait
echo "== done $(date -u)"
