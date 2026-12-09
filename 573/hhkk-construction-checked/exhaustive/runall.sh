#!/bin/bash
cd /home/exedev/MathDyad/subs-1209/C573
for m in 0 1 2; do /usr/bin/time -v nice -n 19 ./g573 $m 6 > mode$m.out 2> mode$m.time; done
echo DONE > done.flag
