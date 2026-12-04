#!/bin/bash
# erdos 2026-12-04: leanchecker (Lean 4.33.1, non-fresh: each module's own declarations replayed through the kernel
# on top of its imports) on every module of a project, in batches of B modules, P batches at a time, T threads each.
# usage: check.sh <workdir> <LEAN_PATH file> <modules.txt> <outdir> <P> <B> <T>
W=$1; LP=$(cat $2); MODS=$3; D=$4; P=${5:-3}; B=${6:-40}; T=${7:-4}
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin:$PATH LEAN_PATH=$LP LEAN_NUM_THREADS=$T
mkdir -p $D/chk; : > $D/results.tsv; cd $W; rm -f $D/chk/batch_*
split -l $B -d -a 3 $MODS $D/chk/batch_
echo "$(date -u +%FT%TZ) start $(wc -l < $MODS) modules in $(ls $D/chk/batch_* | wc -l) batches P=$P B=$B T=$T" >> $D/steps.tsv
one(){ b=$1; D=$2; s=$SECONDS; timeout 5400 nice -n 12 leanchecker $(cat $b) > $b.log 2>&1; rc=$?
  bad=$(grep -ciE 'exception|error|mismatch|problem|uncaught' $b.log); echo "$(basename $b) $(wc -l < $b) rc=$rc bad=$bad $((SECONDS-s))s" >> $D/results.tsv; }
export -f one
ls $D/chk/batch_??? | xargs -P $P -I{} bash -c 'one {} '"$D"
fails=$(grep -v "rc=0 bad=0" $D/results.tsv | wc -l)
echo "$(date -u +%FT%TZ) done batches=$(wc -l < $D/results.tsv) modules=$(cat $D/chk/batch_??? | wc -l) failing_batches=$fails" >> $D/steps.tsv
