#!/bin/bash
cd /home/exedev/MathDyad/subs-1217/B/lean/e938
T0=$(date +%s)
/home/exedev/MathDyad/subs-1217/tools/leanslot.sh 2400 lake exe cache get
echo "CACHE_RC=$? t=$(( $(date +%s)-T0 ))"
/home/exedev/MathDyad/subs-1217/tools/leanslot.sh 3000 lake build
echo "BUILD_RC=$? t=$(( $(date +%s)-T0 ))"
/home/exedev/MathDyad/subs-1217/tools/leanslot.sh 900 lake env lean CheckAxioms.lean
echo "AX_RC=$? t=$(( $(date +%s)-T0 ))"
