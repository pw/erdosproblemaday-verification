#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
M=~/MathDyad/subs-1219/M690
cd ~/MathDyad/subs-1218/F_new/e690
( time nice -n 5 ~/MathDyad/subs-1201/e424/memguard.sh 10000000 10800 lake env leanchecker --fresh PrimeFactorUnimodality.Proof.CompleteClassificationElementary ) > $M/fresh_CCE.log 2>&1; echo "$(date -u +%FT%TZ) fresh2_CCE exit=$?" >> $M/steps.tsv
echo FRESH2_DONE >> $M/steps.tsv
