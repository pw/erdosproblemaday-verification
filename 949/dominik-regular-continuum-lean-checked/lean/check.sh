#!/bin/bash
cd /tmp/e1202/d949/repo; export PATH="$HOME/.elan/bin:$PATH"; D=/tmp/e1202/d949/audit; S=/tmp/e1202/d949; st(){ echo "$(date -u +%FT%TZ) $*" >> $S/steps.tsv; }
fails=0; n=0
for m in Erdos949Regular $(ls Erdos949Singular/*.lean | sed 's/\.lean$//; s#/#.#g') Erdos949Singular; do n=$((n+1))
  ( /tmp/e1202/memguard.sh 12000000 3600 nice -n 15 lake env leanchecker $m ) > $D/chk_$m.log 2>&1; rc=$?
  bad=$(grep -ciE 'exception|error|mismatch|problem' $D/chk_$m.log); { [ $rc -ne 0 ] || [ "$bad" -ne 0 ]; } && { fails=$((fails+1)); st "leanchecker $m exit=$rc bad=$bad"; }
done
st "leanchecker modules=$n fails=$fails"
