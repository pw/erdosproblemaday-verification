#!/bin/bash
export LEAN_PATH=$(cat /home/exedev/MathDyad/subs-1222/S39/leanpath.txt)
T=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1/bin; export PATH=$T:$PATH
cd /home/exedev/MathDyad/subs-1223/HM
date -u; $T/leanchecker --fresh Erdos1020General.DyadStatement; echo "leanchecker rc=$?"; date -u
