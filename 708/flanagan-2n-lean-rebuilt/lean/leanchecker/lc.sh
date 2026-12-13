#!/bin/bash
# lc.sh DIR ROOTMOD TAG : leanchecker normal + tamper controls + fresh
D=$1; ROOT=$2; T=$3
cd ~/MathDyad/subs-1213/MAIN/$D; mkdir -p ~/MathDyad/subs-1213/MAIN/lc$T; L=~/MathDyad/subs-1213/MAIN/lc$T
export PATH="$HOME/.elan/bin:$PATH"
step(){ name=$1; shift; s=$(date -u +%FT%TZ); /usr/bin/time -v -o $L/$name.time nice -n 19 "$@" > $L/$name.log 2>&1; rc=$?; echo -e "$name\t$s\t$(date -u +%FT%TZ)\t$rc" >> $L/steps.tsv; }
step negctl_build timeout 1800 lake build NegCtl.Bad NegCtl.Good
step negctl_Bad timeout 1800 lake env leanchecker NegCtl.Bad
step negctl_Good timeout 1800 lake env leanchecker NegCtl.Good
step leanchecker timeout 5400 lake env leanchecker $ROOT
step negctl_Bad_fresh timeout 5400 lake env leanchecker --fresh NegCtl.Bad
step leanchecker_fresh timeout 9000 lake env leanchecker --fresh $ROOT
echo ALLDONE >> $L/steps.tsv
