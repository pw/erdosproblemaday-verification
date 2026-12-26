#!/bin/bash
# Reproduce: rebuild the submission and compile our bridge (needs elan; about 3 minutes after the Mathlib cache download).
set -e
git clone https://github.com/ToskElCalcetin/erdos-lean && cd erdos-lean && git checkout 83d13e93c9f9e091d2312bdc49f5db4357361e78
lake exe cache get
lake build Erdos778.CliqueGameLargeCliqueNumber.Check
lake env lean ../Bridge778.lean   # expect: two axiom lines [propext, Classical.choice, Quot.sound], then errors only inside namespace Controls
python3 -I ../check_defs.py ../Bridge778.lean /path/to/formal-conjectures/FormalConjectures/ErdosProblems/778.lean
