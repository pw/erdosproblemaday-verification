#!/bin/bash
set -x
cd ~/MathDyad/subs-1218/F_new/e690
export PATH=$HOME/.elan/bin:$PATH
lake exe cache get || exit 3
~/MathDyad/subs-1218/leanslot.sh lake build +PrimeFactorUnimodality.Proof.CompleteClassificationElementary
~/MathDyad/subs-1218/leanslot.sh lake build +PrimeFactorUnimodality +Challenge +Solution
echo BUILD_DONE rc=$?
