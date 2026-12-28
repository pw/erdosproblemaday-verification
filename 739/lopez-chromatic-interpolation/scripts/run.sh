#!/bin/bash
# Fresh rebuild of the #739 Lean layer (7ec31f6 formal/) + bridge + controls + leanchecker --fresh with its own exit code.
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1228/F739/formal
L=/home/exedev/MathDyad/subs-1228/F739
echo "=== cache get $(date -u +%T)"; lake exe cache get > $L/cache.log 2>&1; echo "cache rc=$?"
echo "=== build $(date -u +%T)"; lake build > $L/build.log 2>&1; echo "build rc=$?"; tail -1 $L/build.log
mkdir -p jl13 && cp $L/JL13Bridge.lean $L/JL13Neg.lean jl13/
echo "=== bridge $(date -u +%T)"; lake env lean jl13/JL13Bridge.lean > $L/bridge.log 2>&1; echo "bridge rc=$?" | tee -a $L/bridge.log; grep axioms $L/bridge.log
echo "=== neg $(date -u +%T)"; lake env lean jl13/JL13Neg.lean > $L/neg.log 2>&1; echo "neg rc=$? (must be nonzero)" | tee -a $L/neg.log
echo "=== fresh $(date -u +%T)"; /usr/bin/time -v lake env leanchecker --fresh Bridge > $L/fresh.log 2>&1; rc=$?; echo "leanchecker rc=$rc" | tee -a $L/fresh.log
grep -E 'Elapsed|Maximum resident' $L/fresh.log; grep -iE 'error|exception|mismatch' $L/fresh.log | head -3
echo "=== done $(date -u +%T)"
