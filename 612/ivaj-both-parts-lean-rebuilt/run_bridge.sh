#!/bin/bash
# How the bridge was run (26 Dec 2026), after `lake build` of github.com/Ivaj1/erdos-612-even-case at commit 794d78b
# (Lean 4.37.1, pinned Mathlib). Run from the repository root:
cp Bridge612.lean lean/Bridge612.lean
cd lean && lake env lean Bridge612.lean > ../Bridge612.log 2>&1; echo "rc=$?" >> ../Bridge612.log
# Expected: the four `#print axioms` lines list only propext, Classical.choice and Quot.sound;
# errors appear only at lines 153-165 (the three negative controls in `namespace Controls`), so rc=1.
