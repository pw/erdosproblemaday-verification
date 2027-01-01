#!/bin/bash
# our own ten-row catalogue: connected linear 3-graphs, 10 triples, p points (incidence graphs, nauty canonical form), p=11..21
cd ~/MathDyad/subs-1228/D30K/own/cat
for p in $(seq 9 21); do nauty-genbg -c -Z1 -d1:3 -D10:3 $p 10 30:30 > p$p.g6 2> p$p.err; echo "p=$p $(wc -l < p$p.g6) $(tail -1 p$p.err)"; done
