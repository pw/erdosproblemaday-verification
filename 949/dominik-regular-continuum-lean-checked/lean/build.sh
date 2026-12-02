#!/bin/bash
cd /tmp/e1202/d949/repo; export PATH="$HOME/.elan/bin:$PATH"; S=/tmp/e1202/d949; st(){ echo "$(date -u +%FT%TZ) $*" >> $S/steps.tsv; }
st "start build 28b5289"
LEAN_NUM_THREADS=4 /tmp/e1202/memguard.sh 12000000 7200 nice -n 15 lake build Erdos949Regular Erdos949Singular > $S/build.log 2>&1; st "build exit=$?"
st done
