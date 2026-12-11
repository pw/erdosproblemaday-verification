# Erdős #301: Shlok Bendkule's 192041/244608, re-derived, and 0.784298 (11 December 2026)

Shlok Bendkule (submission bt5932) sent f(N) ≤ (192041/244608 + o(1))N ≈ 0.7850970N, from Della Pietra's divisor-block method at M = 1441440. It rests on exact profiles (largest solution-free subsets of the divisors of m up to each divisor d) for 10080 (all 72 divisors), 110880 (to 180), 131040 = 13·10080 (to 234) and 720720 (to 91), joined by the split D(p^e·m₀) = D(p^{a−1}·m₀) ⊔ p^a·D(p^{e−a}·m₀).

His own script checks witnesses and arithmetic but not the infeasibility side ("no larger set exists"), which is what the bound rests on. So we re-derived all 242 values.

## Files
- `ours/prof.c`: our depth-first search from the 21 November page (byte-identical to `../divisor-block-bound/dfs/prof.c`). Used for 10080, all 72 divisors.
- `ours/prof_fast.c`: the same search with the bitset work limited to bits up to the running sum (higher bits are always zero); it walks the same tree, with identical node counts against `prof.c` wherever both ran. Used for 110880 (to 180), 131040 (to 234), 720720 (to 91).
- `ours/prof_mut.c`: a broken mutant (the newest reciprocal is not added), wrong from d = 6 on.
- `scripts/lattice.py`: our propagation over all 288 divisors of 1441440 with the general split.
- `scripts/compare_runs.py`: our values against his: **0 disagreements in 242**; a planted +1 is caught (exit 1).
- `scripts/final_ours.py` → `runs/final_ours.txt`: from **our values alone**, C = 192041/244608 exactly. Merged with our 21 November values (dual-checked by CP-SAT and SCIP, among them 720720 for d = 92–130): **C = 5179831/6604416 ≈ 0.7842981**. (`final_ours.py` imports `../divisor-block-bound/analysis/final2.py`.)
- `runs/cases1.txt`: which of his new profiles carries how much of the gain.
- `runs/final2_fed.txt`: positive control, our 21 November chain reproduces 743221/943488 from our own values.

## Result
- His bound is VERIFIED: f(N) ≤ (192041/244608 + o(1))N ≈ 0.785097N.
- With our 21 November data added, the same method gives f(N) ≤ (5179831/6604416 + o(1))N ≈ 0.784298N. Every profile value behind it was checked by two independent programs.
- The lower side is Della Pietra's (1/2 + ε)N. #301 remains open.
