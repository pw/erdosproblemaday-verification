#!/bin/bash
# emits one gen573 command line per job
for p in 5 7 11 13 17 19 23 29 31 37 41 43 47 53; do for m in 0 5; do for f in 0 1; do for s in $(seq 1 8); do echo "$p 1 $m $s $f 0"; done; done; done
  for m in 1 2 3 4; do for s in $(seq 1 5); do echo "$p 1 $m $s 0 0"; done; done; done
for p in 5 7 11; do for m in 0 5; do for f in 0 1; do for s in 1 2 3 4; do echo "$p 2 $m $s $f 0"; done; done; done; for m in 1 2 3 4; do for s in 1 2 3; do echo "$p 2 $m $s 0 0"; done; done; done
for m in 0 5; do for f in 0 1; do echo "13 2 $m 1 $f 0"; echo "13 2 $m 2 $f 1"; done; done
for p in 17 19 23; do for m in 0 5; do for f in 0 1; do echo "$p 2 $m 1 $f 1"; done; done; echo "$p 2 2 1 0 1"; echo "$p 2 1 1 0 1"; done
for p in 29 31 37; do echo "$p 2 0 1 0 2"; done
for m in 0 5; do for f in 0 1; do for s in 1 2 3; do echo "3 3 $m $s $f 0"; echo "5 3 $m $s $f 0"; done; done; done
for m in 1 2 3 4; do echo "5 3 $m 1 0 0"; echo "7 3 $m 1 0 1"; done
for m in 0 5; do for f in 0 1; do echo "7 3 $m 1 $f 1"; done; done
