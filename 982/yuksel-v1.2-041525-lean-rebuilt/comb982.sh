#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd ~/MathDyad/subs-1218/G_misc/dl/erdos-982-lean
S=$(date +%s)
echo "=== BUILD"; lake build Solution Challenge; echo "BUILD_RC=$? wall=$(( $(date +%s)-S ))s"
echo "=== CheckG"; lake env lean CheckG.lean; echo "CheckG rc=$?"
echo "=== NegG (must FAIL)"; lake env lean NegG.lean; echo "NegG rc=$?"
echo "=== NegG2 (must FAIL)"; lake env lean NegG2.lean; echo "NegG2 rc=$?"
echo "=== CellOkG (must PASS)"; lake env lean CellOkG.lean; echo "CellOkG rc=$?"
echo "=== CellTamperG (must FAIL)"; lake env lean CellTamperG.lean; echo "CellTamperG rc=$?"
