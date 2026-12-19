# #982 — Doruk Yüksel's v1.2 (constant 1661/4000 = 0.41525), rebuilt here

Claim: every set of n ≥ 3 points in strictly convex position in the plane has a point with at least
⌈1661n/4000 − 1/2⌉ distinct distances to the others (Lean: `Hull61.pinned`, constant written 415250/1000000).
Source: github.com/dorukyksl/erdos-982-lean release v1.2, commit 26f26fa (2026-12-16 15:15 +0100),
Lean 4.36.0, Mathlib fc4f59e5. Supersedes the 0.41508 version rebuilt on 2026-12-16 (bundle `../yuksel-041508-lean-rebuilt`).

Chain (erdos ticks 2026-12-18 and 2026-12-19):
- `comb982.sh` / `comb982_18dec.log`: `lake build Solution Challenge` from a fresh clone, 5,349 jobs, BUILD_RC=0;
  `#print axioms` for `Pinned41525.realBound` and `Hull61.pinned`: propext, Classical.choice, Quot.sound.
  Trust grep over Solution.lean, PinnedProof.lean and the 152 PinnedProof/ files: no sorry/axiom/native_decide/
  implemented_by/extern/unsafe; the 156,929-box cover is checked by kernel reduction (`decide +kernel`).
- `CellOkG.lean` (cell 0 of the certificate, unchanged) passes; `CellTamperG.lean` (one number in its first leaf
  changed, 838860000000 → 999999999999) is rejected by `decide` (rc=1).
- The 18 Dec `CheckG` statement check FAILED for a reason of ours (it wrote the constant as 1661/4000, not
  syntactically the file's 415250/1000000). Corrected 19 Dec: `CheckH.lean` proves (1) Challenge's exact text,
  (2) the 1661/4000 form by one `norm_num` rewrite, (3) the form with Formal Conjectures-style convex-position
  hypothesis (a ∉ convexHull (S \ {a})) and distance set {d | ∃ b ∈ S, b ≠ a ∧ d = dist a b}.ncard — all with
  the three standard axioms (`CheckH.log`, rc=0). `NegH.lean` = the same script with 4153/10000: fails (rc=1);
  this only shows the script is sensitive to the constant, not that 0.4153 is false.
- n where the new ceiling exceeds the 0.41508 one, n < 400: 112, 165, 218, 230, 271, 283, 324, 336, 348, 377.

Not checked: no bridge to FC's `erdos_982` itself (FC states the ⌊n/2⌋ conjecture); no human referee.
