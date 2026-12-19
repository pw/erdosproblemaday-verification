#!/bin/bash
cd ~/MathDyad/subs-1218/F_new/d813/repo
export PATH=$HOME/.elan/bin:$PATH
until grep -q BUILD_DONE ~/MathDyad/subs-1218/F_new/build813.log; do sleep 60; done
B=~/MathDyad/subs-1218/F_new/bridge813
for f in Bridge813 Tamper813; do echo "== $f"; lake env lean $B/$f.lean; echo "rc=$?"; done
echo "== repo checks/Axioms.lean"; lake env lean checks/Axioms.lean | grep -v "depends on axioms: \[propext, Classical.choice, Quot.sound\]" ; echo "rc=$?"
echo "== AllLocal"; lake env lean checks/AllLocal.lean | tail -5
MODS=$(find Lean813 -name '*.lean' | sed 's/\.lean$//; s#/#.#g' | sort | tr '\n' ' ')
echo "== leanchecker (non-fresh) on $(echo $MODS | wc -w) Lean813 modules + Lean813"
~/MathDyad/subs-1218/leanslot.sh lake env leanchecker Lean813 $MODS > ~/MathDyad/subs-1218/F_new/leanchecker813.log 2>&1; echo "leanchecker rc=$?"
grep -ciE "error|fail|uncaught" ~/MathDyad/subs-1218/F_new/leanchecker813.log
echo POST813_DONE
