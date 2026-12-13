#!/bin/bash
cd ~/MathDyad/subs-1213/MAIN/p373/src; export PATH=$HOME/.elan/bin:$PATH; L=~/MathDyad/subs-1213/MAIN/p373
st(){ echo -e "$1\t$2\t$(date -u +%T)" >> $L/steps.tsv; }
nice -n 19 timeout 1800 lake exe cache get > $L/cache.log 2>&1; st cache $?
nice -n 19 timeout 7200 lake build > $L/build.log 2>&1; st build $?
cat > Ax373.lean <<'EOT'
import Solution
#print axioms Erdos373.erdos_373
#check @Erdos373.erdos_373
EOT
nice -n 19 timeout 1800 lake env lean Ax373.lean > $L/axioms.log 2>&1; st axioms $?
echo DONE >> $L/steps.tsv
