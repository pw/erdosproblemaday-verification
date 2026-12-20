#!/bin/bash
# post.sh <num> : run after lake build in erdos-<num>-lean (cwd). Axioms, bridge, control, leanchecker.
n=$1; L=~/MathDyad/subs-1220/L
echo "== CheckAxioms $(date -u +%T)"; lake env lean CheckAxioms.lean > $L/axioms_$n.log 2>&1; echo "axioms rc=$?"
echo "== Bridge $(date -u +%T)"; lake env lean $L/bridges/Bridge$n.lean > $L/bridge_$n.log 2>&1; echo "bridge rc=$?"
echo "== Control $(date -u +%T)"; lake env lean $L/bridges/Control$n.lean > $L/control_$n.log 2>&1; echo "control rc=$? (must be nonzero)"
echo "== leanchecker $(date -u +%T)"; lake env leanchecker --fresh Erdos$n > $L/leanchecker_$n.log 2>&1; echo "leanchecker rc=$?"
echo "== done $(date -u +%T)"
