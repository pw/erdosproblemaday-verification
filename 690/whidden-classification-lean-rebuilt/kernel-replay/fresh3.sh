#!/bin/bash
# fresh replay of the module holding hasNaturalDensity_primeFactorDensity (not in CompleteClassificationElementary's closure)
export PATH=$HOME/.elan/bin:$PATH
M=~/MathDyad/subs-1219/M690
cd ~/MathDyad/subs-1218/F_new/e690
( time nice -n 5 ~/MathDyad/subs-1201/e424/memguard.sh 10000000 10800 lake env leanchecker --fresh PrimeFactorUnimodality.Definitions.DivisibilityPredicate ) > $M/fresh_DP.log 2>&1; echo "$(date -u +%FT%TZ) fresh3_DP exit=$?" >> $M/steps.tsv
echo FRESH3_DONE >> $M/steps.tsv
