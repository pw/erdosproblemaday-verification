#!/bin/bash
set -x
export PATH=/home/exedev/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1216/E/lean/repo/lean
date -u; df -h / | tail -1
MATHLIB_NO_CACHE_ON_UPDATE=1 lake exe cache get Mathlib.Combinatorics.SimpleGraph.Clique Mathlib.SetTheory.Ordinal.Principal Mathlib.SetTheory.Cardinal.Ordinal Mathlib.Data.Nat.Pairing Mathlib.Data.Fintype.Powerset Mathlib.Data.Fintype.Pi Mathlib.Data.Fintype.Prod Mathlib.Data.Fintype.Sigma Mathlib.Data.Fintype.Option Mathlib.Data.Fintype.Sum Mathlib.Order.Filter.Ultrafilter.Basic Mathlib.Data.List.Sort || exit 3
date -u; du -sh .lake
python3 -B nucleo/verificar.py --conservar /home/exedev/MathDyad/subs-1216/E/lean/work --replay --trabajos 2
echo DRIVER_RC=$?
date -u; du -sh /home/exedev/MathDyad/subs-1216/E/lean/work
W=/home/exedev/MathDyad/subs-1216/E/lean/work
LP="$W:$(lake env printenv LEAN_PATH)"
cp ../../Bridge592.lean ../../Neg592.lean $W/
cd $W
LEAN_PATH="$LP" lean -DwarningAsError=true Bridge592.lean; echo BRIDGE_RC=$?
LEAN_PATH="$LP" lean Neg592.lean; echo NEG_RC=$?
date -u
