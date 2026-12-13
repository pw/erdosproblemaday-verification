#!/bin/bash
cd /home/exedev/MathDyad/subs-1213/MAIN/e708/lean
export PATH=/home/exedev/.elan/bin:/usr/bin:/bin HOME=/home/exedev
O=/home/exedev/MathDyad/subs-1213/MAIN/lc708/permodule.tsv
for m in Expect Farkas Gap LP S1Lemmas Section1 S2Basic S2Decomp S2Expand S2Transfer Section2 L6Basic L6Small L6Mid L6Large L6Tail L6Main Main; do
  s=$(date +%s); timeout 900 lake env leanchecker Erdos708.$m > /home/exedev/MathDyad/subs-1213/MAIN/lc708/mod_$m.log 2>&1; rc=$?
  echo -e "$m\t$rc\t$(( $(date +%s)-s ))s" >> $O
done
echo DONE >> $O
