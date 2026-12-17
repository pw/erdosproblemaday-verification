#!/bin/bash
cd /home/exedev/MathDyad/subs-1217/D/lean/e509
export PATH=$HOME/.elan/bin:$PATH
/home/exedev/MathDyad/subs-1217/tools/leanslot.sh 5400 lake env leanchecker --fresh -v Sharp
echo "REPLAY rc=$? $(date -u)"
