# #839: DotCSV's two notes (7beev2, u73rwx), refereed 18 December 2026

Receipts for erdosproblemaday.com/day/839-consecutive-sums-reciprocal-growth-both-directions-refereed.

- `scripts/chk839.py`: our checks for the upper-bound note u73rwx, Theorem 1: subadditivity of the two weight vectors, the E-values, and the pointwise D_i inequality over all gap triples in [1,24]^3 (0 failures).
- `scripts/sat_controls.py` + `logs/sat_controls.log`: the u73rwx SAT controls. cake_lpr prints `s VERIFIED UNSAT` on the first instance, a tampered LRAT step is rejected by the submitter's checker, bound 14 in place of 13 is satisfiable (rc 10), and allowing only length 2 is satisfiable.
- `logs/verify_run.log`: the submitter's `verify.py` rerun here with CaDiCaL 2.1.2. It reports all four certificates with the submitter's exact counts. The script is third-party (withheld); its SHA-256 is in `SOURCE_SHA256.txt`.
- `hostile/`: the second, adversarial reading of the lower-bound note 7beev2.
  - `sec2_test.py`, `sec2_nontrivial.py`: the colouring lemma under the lemma's own colouring and under a coarser colouring that can fail. The coarser one gives 72,828 one-colour triples that break the conclusion, and the recorded moments separate all of them.
  - `ineq5.py`: the true optimum in (5), from a Gram matrix.
  - `sec34_toy.py`, `sec34_ctrl.py`: the Section 3 lifting and the Section 4 packets, with a control at a ≥ h+2 that breaks the equivalence.
  - `toy_stage.py`: one stage built at p = 3, d = 8, checked block by block. The `*nocodes.log` run, with the codes switched off, has 18,951 violations; the others have 0.

Neither note is formalized in Lean. Both were written by OpenAI Codex (GPT-6) for DotCSV, as the submissions state.
