#!/bin/bash
# erdos tick 2026-12-18: #592 Enrique Gil Cañete full-environment check (cw45q8, 9ck28b)
set -u
H=/home/exedev/MathDyad/subs-1218/H592
ENV=$H/full/Erdos592-FullEnvironment
export PATH=/home/exedev/.elan/bin:$PATH
export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
FC=$H/fc
echo "== start $(date -u +%T)"
# 1. pinned Formal Conjectures with the predicate module built
if [ ! -d $FC ]; then cp -a /home/exedev/MathDyad/subs-1217/F/lean/fc592 $FC; fi
cd $FC && git log -1 --format=%H
( cd $FC && lake exe cache get > $H/cacheget.log 2>&1 ); echo "cache get rc=$? $(date -u +%T)"
( cd $FC && LEAN_NUM_THREADS=4 lake build FormalConjecturesForMathlib.SetTheory.Cardinal.SimpleGraph Mathlib.SetTheory.Ordinal.Principal Mathlib.SetTheory.Ordinal.Family Mathlib.Data.Sigma.Order Mathlib.Data.List.Sublists Mathlib.Data.Nat.Pairing Mathlib.Order.Filter.Ultrafilter.Basic Mathlib.Order.UpperLower.Basic > $H/fcbuild.log 2>&1 ); echo "fc build rc=$? $(date -u +%T)"
# 2. restore the 256 objects, no network
cd $ENV && sha256sum -c SHA256SUMS > $H/sums.log 2>&1; echo "sums rc=$?"
if [ ! -d $H/restored ]; then ( cd $ENV && unshare -rn python3 -B unpack_full.py $H/restored ) > $H/restore.log 2>&1; echo "restore rc=$? $(date -u +%T)"; fi
# 3. submitter's wrapper: fresh kernel replay + AuditFull + controls (1 thread)
( cd $ENV && unshare -rn python3 -B check_full.py $H/restored/modules $FC ) > $H/check_full.log 2>&1; echo "check_full rc=$? $(date -u +%T)"
# 4. our bridge on the imported theorem
LP="$H/restored/modules:$FC/.lake/build/lib/lean"; for lib in $FC/.lake/packages/*/.lake/build/lib/lean; do LP="$LP:$lib"; done
( cd $H/bridge && LEAN_PATH="$LP" lean -j1 Bridge592Final.lean ) > $H/bridge.log 2>&1; echo "bridge rc=$? $(date -u +%T)"
echo "== end $(date -u +%T)"
