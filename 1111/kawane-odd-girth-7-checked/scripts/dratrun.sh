#!/bin/bash
# usage: dratrun.sh base  (base.cnf base.drat)
b=$1; o=/home/exedev/MathDyad/subs-1207/KB2/logs/drat/$(basename $b).log
s=$(date +%s.%N)
nice -n 19 bash -c "ulimit -v 8000000; exec timeout 1200 /home/exedev/MathDyad/tools/drat-trim/drat-trim $b.cnf $b.drat" > $o 2>&1; rc=$?
e=$(date +%s.%N)
echo "$(basename $b) rc=$rc $(grep -E '^s ' $o | head -1) t=$(echo "$e-$s"|bc)"
