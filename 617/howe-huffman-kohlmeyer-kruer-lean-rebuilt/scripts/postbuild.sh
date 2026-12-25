#!/bin/bash
# runs inside the big lane after the build: bridge, controls, axioms, leanchecker --fresh
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1224/T3/erdos-617-proof/Lean
B=/home/exedev/MathDyad/subs-1224/T3/bridge
for f in Bridge Tamper1 Tamper2 Tamper3; do echo "=== $f $(date -u +%T)"; lake env lean $B/$f.lean > $B/$f.log 2>&1; echo "rc=$?" >> $B/$f.log; cat $B/$f.log | head -20; done
echo "=== Check.lean $(date -u +%T)"; lake env lean Check.lean > $B/Check.log 2>&1; echo "rc=$?" >> $B/Check.log; head -40 $B/Check.log
echo "=== leanchecker --fresh $(date -u +%T)"; /usr/bin/time -v lake env leanchecker --fresh Erdos617 > $B/leanchecker_fresh.log 2>&1; echo "rc=$?" >> $B/leanchecker_fresh.log; tail -30 $B/leanchecker_fresh.log
echo "=== done $(date -u +%T)"
