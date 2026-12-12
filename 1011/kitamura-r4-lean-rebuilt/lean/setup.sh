#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd ~/MathDyad/subs-1212/MAIN/k1011
date -u +%T start
timeout 1200 lake update mathlib 2>&1 | tail -5
timeout 900 lake exe cache get 2>&1 | tail -3
date -u +%T cache_done
/usr/bin/time -v -o build.time timeout 7200 lake build > build.log 2>&1; echo "build rc=$?" >> build.log
date -u +%T build_done
