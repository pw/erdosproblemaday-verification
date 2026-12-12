#!/bin/bash
# B1011 main enumeration: n=15 41:50 then n=16 48:57, 3 slices each, own checker
cd /home/exedev/MathDyad/subs-1212/B1011
for s in 0 1 2; do
  nice -n 19 bash -c "ulimit -v 8000000; exec timeout 3000 nauty-geng -q -t -c -d3 -D9 15 41:50 $s/3" | ./col3 n15s$s > out/n15_s$s.txt &
done
wait
for s in 0 1 2; do
  nice -n 19 bash -c "ulimit -v 8000000; exec timeout 5400 nauty-geng -q -t -c -d3 -D10 16 48:57 $s/3" | ./col3 n16s$s > out/n16_s$s.txt &
done
wait
echo ALLDONE > out/main_done
