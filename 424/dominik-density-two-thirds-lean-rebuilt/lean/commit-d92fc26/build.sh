#!/bin/bash
# erdos 2026-12-02: build #424 at Dominik's canonical d92fc26 in FC 9097e2f (Lean 4.33.1), then audit + controls + leanchecker per leaf module.
cd /tmp/e1130/fc; export PATH="$HOME/.elan/bin:$PATH"
S=/tmp/e1202/b424; st(){ echo "$(date -u +%FT%TZ) $*" >> $S/steps.tsv; }
st "start build d92fc26"
LEAN_NUM_THREADS=8 /tmp/e1202/memguard.sh 12000000 10800 nice -n 15 lake build E424 > $S/build.log 2>&1; rc=$?; st "build exit=$rc"
[ $rc -ne 0 ] && { st done; exit $rc; }
D=$S/audit; mkdir -p $D; cp /tmp/e1201/audit424/Audit424.lean $D/
( nice -n 15 lake env lean $D/Audit424.lean ) > $D/audit.log 2>&1; st "audit exit=$?"
( nice -n 15 lake env leanchecker NegCtl.Bad ) > $D/ctl_bad.log 2>&1; st "ctl_bad exit=$?"
( nice -n 15 lake env leanchecker NegCtl.Good ) > $D/ctl_good.log 2>&1; st "ctl_good exit=$?"
fails=0; n=0; skipped=0
for f in $(find E424 -name '*.lean' | sort); do m=$(echo ${f%.lean} | tr / .)
  # umbrella files that only import a folder have no declarations of their own; leanchecker on them loads the whole closure (~48 GB, earlyoom-killed on 12-01)
  if ! grep -qE '^(theorem|lemma|def|noncomputable|private|instance|abbrev|structure|inductive|@\[|protected|namespace|section)' $f; then skipped=$((skipped+1)); echo "$m" >> $D/umbrella_skipped.txt; continue; fi
  n=$((n+1))
  ( LEAN_NUM_THREADS=4 /tmp/e1202/memguard.sh 12000000 3600 nice -n 15 lake env leanchecker $m ) > $D/chk_$m.log 2>&1; rc=$?
  bad=$(grep -ciE 'exception|error|mismatch|problem' $D/chk_$m.log)
  { [ $rc -ne 0 ] || [ "$bad" -ne 0 ]; } && { fails=$((fails+1)); st "leanchecker $m exit=$rc badlines=$bad"; }
done
st "leanchecker modules=$n fails=$fails umbrella_skipped=$skipped"
st "check done"
