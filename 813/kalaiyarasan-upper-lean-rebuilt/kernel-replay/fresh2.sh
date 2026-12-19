#!/bin/bash
# direct run (slots held by seats): leanchecker --fresh on the #813 headline module, under memguard
export PATH=$HOME/.elan/bin:$PATH
M=~/MathDyad/subs-1219/M813
cd ~/MathDyad/subs-1218/F_new/d813/repo
( time nice -n 5 ~/MathDyad/subs-1201/e424/memguard.sh 10000000 10800 lake env leanchecker --fresh Lean813.Budget ) > $M/fresh_Budget.log 2>&1; echo "$(date -u +%FT%TZ) fresh2_Budget exit=$?" >> $M/steps.tsv
echo FRESH2_DONE >> $M/steps.tsv
