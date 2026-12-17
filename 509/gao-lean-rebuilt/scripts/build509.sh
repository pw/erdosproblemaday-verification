#!/bin/bash
# seat D: fetch mathlib cache then build every module of the #509 package
cd /home/exedev/MathDyad/subs-1217/D/lean/e509
export PATH=$HOME/.elan/bin:$PATH
S=/home/exedev/MathDyad/subs-1217/tools/leanslot.sh
echo "START $(date -u)"
$S 2400 lake exe cache get; echo "CACHE rc=$? $(date -u)"
$S 7000 lake build Split509All; echo "BUILD rc=$? $(date -u)"
