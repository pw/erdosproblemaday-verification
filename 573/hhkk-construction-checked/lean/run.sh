#!/bin/bash
# #573 Howe-Huffman-Kohlmeyer-Kruer Lean replay, erdos tick 2026-12-09
cd /home/exedev/MathDyad/subs-1209/L573/repo
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
G=/home/exedev/MathDyad/subs-1201/e424/memguard.sh
step(){ name=$1; shift; s=$(date -u +%FT%TZ); "$@" > ../logs/$name.log 2>&1; rc=$?; echo -e "$name\t$s\t$(date -u +%FT%TZ)\t$rc" >> ../steps.tsv; return $rc; }
mkdir -p ../logs
step cache_get $G 12000000 3600 lake exe cache get || exit 1
step build $G 12000000 10800 lake build Erdos573
step lean_main $G 12000000 3600 lake env lean Erdos573.lean
step statement_check $G 12000000 3600 lake env lean verification/StatementCheck.lean
step leanchecker $G 12000000 14400 lake env leanchecker --verbose Erdos573
echo ALLDONE >> ../steps.tsv
