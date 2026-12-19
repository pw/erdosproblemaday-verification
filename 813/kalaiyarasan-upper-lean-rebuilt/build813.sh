#!/bin/bash
set -x
cd ~/MathDyad/subs-1218/F_new/d813/repo
export PATH=$HOME/.elan/bin:$PATH
lake exe cache get || exit 3
git -C .lake/packages/formal_conjectures rev-parse HEAD
git -C .lake/packages/mathlib rev-parse HEAD
~/MathDyad/subs-1218/leanslot.sh lake build
echo BUILD_DONE rc=$?
