#!/bin/bash
cd /home/exedev/MathDyad/subs-1212/B1011
run(){ nice -n 19 bash -c "ulimit -v 8000000; exec timeout 1800 nauty-geng -q $1" | ./col3 "$2" > out/ctrl_$2.txt; }
# restricted (submitter's reductions) n=11..14 from f-1 up to Andrasfai bound
run "-t -c -d3 -D5 11 20:26" r11 & run "-t -c -d3 -D6 12 25:31" r12 & run "-t -c -d3 -D7 13 30:37" r13 & wait
run "-t -c -d3 -D8 14 35:43" r14 &
# UNRESTRICTED (no -c, no -d, no -D; edges up to floor(n^2/4)) n=11..13: tests the reductions themselves
run "-t 11 20:30" u11 & run "-t 12 25:36" u12 & wait
run "-t 13 30:42" u13 &
wait; echo done > out/ctrl_small_done
