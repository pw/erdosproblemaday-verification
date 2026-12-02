#!/bin/bash
# erdos 2026-12-02: leanchecker over every declaration-bearing module of the #725 repo and of the Goel–Sah modules built here, 4 at a time.
cd /tmp/e1202/m725/repo; export PATH="$HOME/.elan/bin:$PATH"; S=/tmp/e1202/m725; D=$S/audit
st(){ echo "$(date -u +%FT%TZ) $*" >> $S/steps.tsv; }
grep -oE "Built (LatinAsymptotics|Erdos725Proof|Erdos725Target|MainResults|MajorityDynamics)[A-Za-z0-9_.«»]*" $S/build.log | awk '{print $2}' | sort -u > $D/built_modules.txt
: > $D/modules.txt; : > $D/umbrella_skipped.txt
while read m; do f=$(echo "$m" | tr . /).lean; [ -f "$f" ] || f=.lake/packages/majorityDynamics/$f
  if [ ! -f "$f" ]; then echo "$m MISSING" >> $D/umbrella_skipped.txt; continue; fi
  if grep -qE '^(theorem|lemma|def|noncomputable|private|instance|abbrev|structure|inductive|@\[|protected|namespace|section|example|open|variable)' "$f"; then echo "$m" >> $D/modules.txt; else echo "$m" >> $D/umbrella_skipped.txt; fi
done < $D/built_modules.txt
st "leanchecker start: $(wc -l < $D/modules.txt) modules, $(wc -l < $D/umbrella_skipped.txt) skipped"
mkdir -p $D/chk
one(){ m=$1; D=/tmp/e1202/m725/audit; ( /tmp/e1202/memdiskguard.sh 10000000 3600 nice -n 15 lake env leanchecker $m ) > $D/chk/$m.log 2>&1; rc=$?
  bad=$(grep -ciE 'exception|error|mismatch|problem' $D/chk/$m.log); echo "$m $rc $bad" >> $D/results.tsv; }
export -f one; : > $D/results.tsv
xargs -P 4 -I{} bash -c 'one {}' < $D/modules.txt
fails=$(awk '$2!=0 || $3!=0' $D/results.tsv | wc -l)
st "leanchecker modules=$(wc -l < $D/results.tsv) fails=$fails"
st "check done"
