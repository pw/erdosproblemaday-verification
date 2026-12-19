#!/bin/bash
# fresh replay of the module that HOLDS complete_upper / complete_eventual_explicit (Lean813.Complete);
# the 09:34 run on Lean813.Budget did not include them (Complete imports Budget, not the reverse).
export PATH=$HOME/.elan/bin:$PATH
M=~/MathDyad/subs-1219/M813
cd ~/MathDyad/subs-1218/F_new/d813/repo
( time nice -n 5 ~/MathDyad/subs-1201/e424/memguard.sh 10000000 10800 lake env leanchecker --fresh Lean813.Complete ) > $M/fresh_Complete.log 2>&1; echo "$(date -u +%FT%TZ) fresh3_Complete exit=$?" >> $M/steps.tsv
echo FRESH3_DONE >> $M/steps.tsv
