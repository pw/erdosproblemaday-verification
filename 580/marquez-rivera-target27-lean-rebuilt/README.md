# Erdős #580, vertex form, all n ≤ 27: Bruno Marquez Rivera's Lean proof (Target27), rebuilt here

**Claim (his).** For 1 ≤ n ≤ 27: if a graph on n vertices has at least ⌈n/2⌉ vertices of degree at least ⌈n/2⌉,
it contains (as a not necessarily induced subgraph) every tree on at most ⌊n/2⌋ vertices. Lean declaration
`Erdos580.target27`; literal restatement `literal_vertex580_through27` (Mathlib's `SimpleGraph.IsContained`).
Source: github.com/bmr3/Erdos580Public at commit 77e1c78 (public 4 Dec 2026), submission 9e29dc on erdosproblemaday.com.
Developed with substantial help from OpenAI ChatGPT (GPT-6.2, per the author).

**What we ran.**
- `python-checkers-2026-12-04/`: the two Python checkers shipped in his repository (separate from the Lean code),
  run here on the regenerated certificate archive (canonical JSON SHA-256 a52e208d…): 84/84 refutation replays
  (486,111 rule steps) and 84/84 graph cases (18,915 clause witnesses).
- `rebuild-2026-12-06/`: his `scripts/reproduce.sh`, unmodified, from a fresh clone of 77e1c78 on our machine
  (Lean 4.28.0, Mathlib 8f9d9cf from the official cache, Erdos548 4d1fc53 rebuilt from source, NetworkX 3.6.1;
  `run580.sh` is our wrapper, `run580.log` the full log, `reports/` every per-module log). Exit 0 after 7,572 s:
  8,075-job build, Accepted 84/84, Block 3 assembly, the literal statement. Axioms of `Erdos580.target27` and the
  literal theorem: propext, Classical.choice, Quot.sound, Lean.ofReduceBool, Lean.trustCompiler (no sorryAx);
  `Erdos548.tree_free_edge_bound`: the standard three.
- `rebuild-2026-12-06/ctl580/`: negative controls, two tampered copies of certificate Case_1_8 (refutation program
  truncated; one clause deleted): both rejected by native_decide.
- `statement-bridge-2026-12-07/`: `Bridge580.lean` (ours; Lean 4.33.1 + Mathlib in the Formal Conjectures workspace
  9097e2f) proves that his literal proposition, copied as text, implies the statement proposed in the open Formal
  Conjectures pull request #7133, restricted to n ≤ 27. Axioms: the standard three. `NegCtl580.lean`: the same script
  against a deliberately wrong statement (trees one vertex too big) fails. This is a STATEMENT check: our file does
  not import his proof (his is Lean 4.28, the workspace 4.33.1).

**Trust boundary.** The 84 certificate checks run through `native_decide`, so they trust Lean's compiler
(Lean.ofReduceBool, Lean.trustCompiler), not the kernel alone. The Erdős–Sós bound is imported from the Lean proof
of Erdős #548 in github.com/tadamcz/erdos548. Nobody here has read the manuscript's prose reductions line by line;
the Lean build is what we checked.

**Reproduce.** Clone bmr3/Erdos580Public at 77e1c78 and run `scripts/reproduce.sh` (about 2 hours with 6 threads,
~12 GB RAM free); for the bridge, `lake env lean statement-bridge-2026-12-07/Bridge580.lean` in any Lean 4.33 /
Mathlib workspace.
