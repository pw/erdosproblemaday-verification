# #1052: Daniel P.'s twelve-prime leaf (submission 5e7x5f) — compile + negative control

Claim checked: a unitary perfect number with exactly twelve distinct prime factors must be Wall's
146361946186458562560000 (one leaf of the Left to Solve decomposition of Erdős #1052; the problem stays open).

- `logs/proof_rerun.log`: our compile of the submitted file against Formal Conjectures 9097e2f (Lean 4.33.1, Mathlib)
  and the eight OMAReductions modules of its parent chain, warnings as errors: exit 0 after 5,014 s;
  `OMA.solution` depends on [propext, Classical.choice, Quot.sound]. (`logs/proof.log` is a first attempt that was
  killed for memory, exit 137; it is kept, not counted.)
- `negative_control.diff` + `logs/proofneg_rerun.log`: the same file with ONE table entry changed
  (`⟨16,0x8080⟩` -> `⟨16,0x8081⟩`) is rejected: 81 kernel error lines ("(kernel) application type mismatch"),
  LEAN_RC=1, `OMA.solution` then depends on sorryAx (7 December, 10:07–12:28Z).
- `lean_file_hashes.txt`: SHA-256 of the compiled file and of the control file (the file itself is the submitter's;
  see submission 5e7x5f on erdosproblemaday.com).
