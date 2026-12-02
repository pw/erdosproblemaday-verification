#!/bin/bash
# Build Dominik-O22/erdos424-density @20da16fb inside FC 9097e2f (Lean 4.33.1, Mathlib v4.33.1 cache) — erdos tick 2026-12-01
cd /tmp/e1130/fc; export PATH="$HOME/.elan/bin:$PATH"
st(){ echo "$(date -u +%FT%TZ) $*" >> /tmp/e1201/steps424.tsv; }
st "start build"
LEAN_NUM_THREADS=6 /tmp/e1201/memguard.sh 14000000 7200 nice -n 19 lake build E424 >> /tmp/e1201/build424.log 2>&1; st "build exit=$?"
st done
