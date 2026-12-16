#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd ~/MathDyad/subs-1216/B/lean/e982
T=~/MathDyad/subs-1216/tools/leanslot.sh
date; $T 1800 lake exe cache get; echo "cache rc=$?"; date
$T 7000 lake build Solution Challenge; echo "build rc=$?"; date
