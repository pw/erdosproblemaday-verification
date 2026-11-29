# Erdős #20 (sunflower) — OpenAI's Lean proof rebuilt from source; our bridge to Formal Conjectures; #535 (Lynn Hughes)

Claim checked: `OAI.Combinatorics.Sunflower.erdosRadoSunflower` (openai/math @3344da59, lean/OAI/Combinatorics/Sunflower/FixedBase.lean)
compiles from source with only Lean's standard axioms, and its statement is the challenge file's verbatim. Ours: `Erdos20.erdos_20`
(Formal Conjectures 20.lean @9097e2f, definitions copied verbatim) proved from it. Lynn Hughes's `Erdos535.erdos_535` (FC 535.lean verbatim)
checked against the rebuilt files.

## Chain
1. replay/: lake-free DAG driver (drive.py, closure.py) compiled all 7,315 modules (FixedBase's non-Mathlib closure, 7,314 incl. itself, by an import-line scan, + the challenge file) with `lean` (Lean v4.34.1) over Mathlib
   d13f23b7 from Mathlib's published cache (pins in PINS.txt: openai/math, Mathlib, Lemmata a2dd430, FixedPointTheorems 770940d).
   25 Nov 09:11Z -> 27 Nov 20:56Z wall; 348 h summed module time; per-module time/RSS caps (rsscap.sh) stopped six heavy BorderVNP modules
   on earlier attempts (rc 124 = our time cap, rc 137 = our memory cap, 0 errors each); the driver resumed and they compiled with rc 0.
   modules.tsv = every attempt; final row per module: rc 0, errors 0, all 7,315. NOTE: the driver's sorry_warnings column is always 0 because its regex expects 'sorry' in straight quotes and Lean 4.34 prints `sorry` in backticks; recount with the right pattern: exactly one module warns, ComparatorChallenges.Sunflower (OpenAI's deliberate placeholder statement). The axiom check is what rules out sorry. steps.tsv: `build 0 7315/7315`.
   Largest module: 5.9 h, 26.2 GB peak. logs/: the Sunflower family, the challenge module and the recompiled heavy modules.
2. real/: Probe.lean = `#print axioms` (erdosRadoSunflower, challenge_statement_holds, Erdos20.erdos_20, Erdos535.erdos_535: each
   [propext, Classical.choice, Quot.sound]); challenge_statement_holds restates the challenge text under a new name, proved by citing
   OpenAI's theorem (kernel statement match). Controls: Planted.lean shows sorryAx; Bridge20Mut.lean (C + 1 for C + 2) FAILS.
3. checker/ + real/lc_fresh.log: `leanchecker --fresh OAI.Combinatorics.Sunflower.FixedBase` (Lean v4.34.1's bundled checker) re-checked
   the whole environment incl. Mathlib from the compiled files: exit 0, 59,837 s, log empty. Control in the SAME mode (negctl/: a module with NegCtl.bad : False := True.intro added under debug.skipKernelTC;
   it tests that the checker can fail, not specifically the re-checking of imported files): --fresh exit 1, "(kernel) declaration type mismatch"; the good
   control's log is empty. A pass = empty log + exit 0.
4. statement/stmt_match.py: challenge text == FixedBase text == Probe text (whitespace-normalised; mutant control differs).
   bridge/verbatim_check.py: FC def f + erdos_20 + IsSunflower(WithKernel) == Bridge20; FC 535 def f + erdos_535 == Hughes's file.
5. world/: 25 Nov world report + 29 Nov re-check.

Not covered: the paper (36 pp.) was not refereed; its explicit B_r is not formalized; "at most k" is paper-only.
Reproduce: replay/drive.py with the pins (needs ~25 GB disk, up to 26 GB RAM per module); then real/post.sh and checker/lc_fresh.sh.
