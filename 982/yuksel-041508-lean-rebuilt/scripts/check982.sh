#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd ~/MathDyad/subs-1216/B/lean/e982
T=~/MathDyad/subs-1216/tools/leanslot.sh
echo "=== CheckB"; $T 1500 lake env lean CheckB.lean; echo "CheckB rc=$?"
echo "=== NegB (must fail)"; $T 1500 lake env lean NegB.lean; echo "NegB rc=$?"
