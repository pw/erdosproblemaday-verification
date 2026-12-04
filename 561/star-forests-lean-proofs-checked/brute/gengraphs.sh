#!/bin/bash
# all graphs with exactly e edges and no isolated vertices (min degree 1), one per iso class
e=$1
vmin=2; while [ $((vmin*(vmin-1)/2)) -lt $e ]; do vmin=$((vmin+1)); done
[ $e -eq 0 ] && { echo; exit; }
for v in $(seq $vmin $((2*e))); do nauty-geng -q -d1 $v $e:$e; done > graphs_e$e.g6
wc -l < graphs_e$e.g6
