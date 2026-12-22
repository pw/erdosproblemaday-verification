#!/bin/bash
# run every case, 4 at a time, biggest first; one log per k
cd ~/MathDyad/subs-1222/e176
mkdir -p logs
xargs -P 4 -I{} bash -c 'nice -n 5 /usr/bin/time -f "time %e s elapsed %U s user %M KB" ./goss_check {} > logs/k{}.log 2>&1; echo "k={} rc=$?" >> logs/done.txt' < cases.txt
echo ALLDONE >> logs/done.txt
