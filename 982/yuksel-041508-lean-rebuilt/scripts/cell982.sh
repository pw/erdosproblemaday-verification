#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd ~/MathDyad/subs-1216/B/lean/e982
T=~/MathDyad/subs-1216/tools/leanslot.sh
echo "=== CellOkB (untampered copy of cell0, must PASS)"; $T 900 lake env lean CellOkB.lean; echo "CellOkB rc=$?"
echo "=== CellTamperB (one witness changed, must FAIL)"; $T 900 lake env lean CellTamperB.lean; echo "CellTamperB rc=$?"
