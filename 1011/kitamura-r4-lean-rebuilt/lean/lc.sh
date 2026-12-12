#!/bin/bash
cd /home/exedev/MathDyad/subs-1212/MAIN/k1011
export PATH="$HOME/.elan/bin:$PATH"
step(){ name=$1; shift; s=$(date -u +%FT%TZ); /usr/bin/time -v -o lc/$name.time "$@" > lc/$name.log 2>&1; rc=$?; echo -e "$name\t$s\t$(date -u +%FT%TZ)\t$rc" >> lc/steps.tsv; }
step leanchecker timeout 5400 lake env leanchecker Erdos1011R4
step negctl_build timeout 1800 lake build NegCtl.Bad NegCtl.Good
step negctl_Bad timeout 1800 lake env leanchecker NegCtl.Bad
step negctl_Good timeout 1800 lake env leanchecker NegCtl.Good
echo ALLDONE >> lc/steps.tsv
step leanchecker_fresh timeout 9000 lake env leanchecker --fresh Erdos1011R4
echo FRESHDONE >> lc/steps.tsv
