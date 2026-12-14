#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1214/N/lean/oai
T=/home/exedev/MathDyad/subs-1214/tools/leanslot.sh
echo "== cache get $(date -u)"; $T 2400 lake exe cache get; echo "rc=$?"
echo "== build $(date -u)"; $T 9000 lake build Erdos887 2>&1 | grep -v "^✔"; echo "rc=${PIPESTATUS[0]}"
echo "== done $(date -u)"
