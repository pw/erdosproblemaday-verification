#!/bin/bash
# remaining 58 cases (the four largest run separately), 8 at a time, normal priority
cd ~/MathDyad/subs-1222/e176
xargs -P 8 -I{} bash -c '/usr/bin/time -f "time %e s elapsed %U s user %M KB" ./goss_check {} > logs/k{}.log 2>&1; echo "k={} rc=$?" >> logs/done.txt' < rest.txt
echo RESTDONE >> logs/done.txt
