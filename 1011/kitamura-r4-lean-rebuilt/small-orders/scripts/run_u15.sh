#!/bin/bash
# reduction-free n=15 check: ALL triangle-free graphs (no -c, no degree bounds) with 41..56 edges
cd /home/exedev/MathDyad/subs-1212/B1011
for s in 0 1 2; do
  nice -n 19 bash -c "ulimit -v 8000000; exec timeout 3600 nauty-geng -q -t 15 41:56 $s/3" | ./col3 u15s$s > out/u15_s$s.txt &
done
wait; echo done > out/u15_done
