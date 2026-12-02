#!/bin/bash
# erdos 2026-12-02: leanchecker over every declaration-bearing E424 module at d92fc26, 3 at a time (sequential loop was too slow under load).
cd /tmp/e1130/fc; export PATH="$HOME/.elan/bin:$PATH"; S=/tmp/e1202/b424; D=$S/audit
st(){ echo "$(date -u +%FT%TZ) $*" >> $S/steps.tsv; }
: > $D/umbrella_skipped.txt; : > $D/modules.txt
for f in $(find E424 -name '*.lean' | sort); do m=$(echo ${f%.lean} | tr / .)
  if ! grep -qE '^(theorem|lemma|def|noncomputable|private|instance|abbrev|structure|inductive|@\[|protected|namespace|section)' $f; then echo "$m" >> $D/umbrella_skipped.txt; else echo "$m" >> $D/modules.txt; fi
done
st "parallel leanchecker start: $(wc -l < $D/modules.txt) modules, $(wc -l < $D/umbrella_skipped.txt) umbrellas skipped"
one(){ m=$1; D=/tmp/e1202/b424/audit; ( /tmp/e1202/memguard.sh 10000000 3600 nice -n 15 lake env leanchecker $m ) > $D/chk_$m.log 2>&1; rc=$?
  bad=$(grep -ciE 'exception|error|mismatch|problem' $D/chk_$m.log); echo "$m $rc $bad" >> $D/results.tsv; }
export -f one; : > $D/results.tsv
xargs -P 3 -I{} bash -c 'one {}' < $D/modules.txt
fails=$(awk '$2!=0 || $3!=0' $D/results.tsv | wc -l)
st "leanchecker modules=$(wc -l < $D/results.tsv) fails=$fails umbrella_skipped=$(wc -l < $D/umbrella_skipped.txt)"
st "check done"
