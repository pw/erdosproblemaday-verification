#!/bin/bash
cd /tmp/e1204/jsp452
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=4
echo "start $(date -u +%FT%TZ) commit $(git rev-parse HEAD)"
/usr/bin/time -v nice -n 12 lake build JSP452 2>&1
echo "lake rc=$? end $(date -u +%FT%TZ)"
