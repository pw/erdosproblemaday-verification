#!/bin/bash
cd /home/exedev/MathDyad/subs-1209/L573/repo
export PATH="$HOME/.elan/bin:$PATH"
G=/home/exedev/MathDyad/subs-1201/e424/memguard.sh
step(){ name=$1; shift; s=$(date -u +%FT%TZ); "$@" > ../logs/$name.log 2>&1; rc=$?; echo -e "$name\t$s\t$(date -u +%FT%TZ)\t$rc" >> ../steps.tsv; }
step negctl_Bad_fresh $G 12000000 7200 lake env leanchecker --fresh NegCtl.Bad
step negctl_Good_fresh $G 12000000 7200 lake env leanchecker --fresh NegCtl.Good
step fcbridge $G 12000000 1800 lake env lean FCBridge.lean
step leanchecker_fresh $G 12000000 21600 lake env leanchecker --fresh Erdos573
echo FRESHDONE >> ../steps.tsv
