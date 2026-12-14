#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1214/N/lean/b943
T=/home/exedev/MathDyad/subs-1214/tools/leanslot.sh
echo "== cache get $(date -u)"; $T 1800 lake exe cache get; echo "rc=$?"
echo "== build $(date -u)"; $T 5400 lake build; echo "rc=$?"
echo "== done $(date -u)"
