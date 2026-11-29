#!/bin/bash
# Post-build checks for the sunflower replay, erdos seat 2026-11-25. Writes steps.tsv + logs here.
cd /tmp/e1125/sunflower/real
export PATH=/home/exedev/.elan/toolchains/leanprover--lean4---v4.34.1/bin:/usr/bin:/bin
export LEAN_PATH=/tmp/e1125/sunflower/real/out:$(cat /tmp/e1125/sunflower/replay/lean_path.txt)
mk(){ m=$1; s=$(date +%s); (cd src && lean -DautoImplicit=false $m.lean -o ../out/$m.olean) > log_$m.txt 2>&1; rc=$?; e=$(grep -c ": error" log_$m.txt); echo -e "$m\trc=$rc\terrors=$e\twall=$(( $(date +%s)-s ))s" >> steps.tsv; }
mk Erdos535Lynn
mk Bridge20
mk Probe
mk Planted
(cd src && lean -DautoImplicit=false Bridge20Mut.lean) > log_Bridge20Mut.txt 2>&1; echo -e "Bridge20Mut(must fail)\trc=$?\terrors=$(grep -c ': error' log_Bridge20Mut.txt)" >> steps.tsv
echo "POST DONE $(date -u +%FT%TZ)" >> steps.tsv
