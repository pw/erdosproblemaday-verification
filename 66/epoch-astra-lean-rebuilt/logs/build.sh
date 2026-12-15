#!/bin/bash
# erdos tick 2026-12-15: rebuild Epoch's GPT-6.2 Astra swarm32 #66 submission (prover-9) on FC f5f23b4 (Epoch erdos FC_COMMIT pin)
cd /home/exedev/MathDyad/subs-1215/EP66/fcpin
export PATH=/home/exedev/.elan/bin:$PATH
T=/home/exedev/MathDyad/subs-1215/tools/leanslot.sh
$T 2400 lake exe cache get > ../cache.log 2>&1; echo "cache rc=$?" >> ../cache.log
$T 14400 lake build Submission.Spec > ../build.log 2>&1; echo "build rc=$?" >> ../build.log
$T 1800 lake env lean SeatEP66.lean > ../bridge.log 2>&1; echo "bridge rc=$?" >> ../bridge.log
$T 1800 lake env lean SeatEP66Neg.lean > ../neg.log 2>&1; echo "neg rc=$? (must be nonzero)" >> ../neg.log
echo "ALL DONE $(date -u +%FT%TZ)" >> ../build.log
