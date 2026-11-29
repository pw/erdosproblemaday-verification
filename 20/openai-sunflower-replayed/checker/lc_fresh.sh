#!/bin/bash
# leanchecker --fresh on OpenAI's sunflower module (replays every declaration in its closure, Mathlib included).
cd /tmp/e1125/sunflower/real
export PATH=/home/exedev/.elan/toolchains/leanprover--lean4---v4.34.1/bin:/usr/bin:/bin
export LEAN_PATH=/tmp/e1125/sunflower/real/out:$(cat /tmp/e1125/sunflower/replay/lean_path.txt)
s=$(date +%s); echo "lc_fresh start $(date -u +%FT%TZ)" >> steps.tsv
bash /tmp/e1125/sunflower/replay/rsscap.sh $((40*1024*1024)) 86400 nice -n 19 leanchecker --fresh OAI.Combinatorics.Sunflower.FixedBase > lc_fresh.log 2>&1; rc=$?
echo -e "leanchecker_fresh FixedBase\texit=$rc\twall=$(( $(date +%s)-s ))s\tproblem_lines=$(grep -ci 'problem\|exception\|mismatch\|kernel' lc_fresh.log)" >> steps.tsv
