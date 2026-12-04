#!/bin/bash
cd /tmp/e1204/b561
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=8
echo "start $(date -u +%FT%TZ) commit $(git rev-parse HEAD)"
/usr/bin/time -v nice -n 10 lake build Erdos561 2>&1
echo "lake rc=$? end $(date -u +%FT%TZ)"
