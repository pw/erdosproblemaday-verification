#!/bin/bash
# Overnight resume of the #424 build (erdos 2026-12-01): 20 h limit, then the kernel checks if the build passes.
cd /tmp/e1130/fc; export PATH="$HOME/.elan/bin:$PATH"
st(){ echo "$(date -u +%FT%TZ) $*" >> /tmp/e1201/steps424.tsv; }
st "start build (overnight, 20h limit)"
LEAN_NUM_THREADS=4 /tmp/e1201/memguard.sh 14000000 72000 nice -n 19 lake build E424 >> /tmp/e1201/build424.log 2>&1; rc=$?; st "build exit=$rc"
st done
[ $rc -eq 0 ] && /tmp/e1201/check424.sh
