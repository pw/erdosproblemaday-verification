#!/bin/bash
set -e
export PATH=/home/exedev/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1217/F/lean/fc592
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
lean --version
lake exe cache get
lake build FormalConjecturesForMathlib.SetTheory.Cardinal.SimpleGraph Mathlib.SetTheory.Ordinal.Principal Mathlib.SetTheory.Ordinal.Family Mathlib.Data.Sigma.Order Mathlib.Data.List.Sublists Mathlib.Data.Nat.Pairing Mathlib.Order.Filter.Ultrafilter.Basic Mathlib.Order.UpperLower.Basic
echo PREP_DONE
