# Erdős #1170: DotCSV's negative partition relation, Lean project replayed (20 December 2026)

Submission czza6n (https://erdosproblemaday.com/submission/czza6n). Claim: in ZFC, ω₂ ↛ (ω₁² + ω²)²₂, so ω₂ → (α)²₂ cannot hold
for every α < ω₂ at once.

The author's Lean project (Erdos-1170-DotCSV.zip, SHA-256 d5c8f23957f2f8c523586b297bce3f071a39b3d6a07114b6b724abbb57f3b009)
reached us by email and is not public; it is not redistributed here. Its own hash lists are copied in logs/.

What is here:
- logs/sha256_check.log: the author's SHA256SUMS (top level and lean/) checked: every file OK.
- logs/replay.log: `bash lean/replay.sh --fresh` on Lean 4.32.0 with Mathlib 81a5d25 (local paths replaced by <scratch>, git
  progress lines shortened). replay.sh compiles every module with `--trust=0 -DwarningAsError=true`, compares the 21 axiom reports
  with expected-axioms.txt, then runs `leanchecker --fresh -v Audit1170` (Audit1170 imports all 12 modules). It ends
  "Proof and axiom checks passed."; memguard wall 1214 s.
- bridge/FCBridge1170.lean: copies `OrdinalRamsey` / `OrdinalDiagonalRamsey` word for word from Formal Conjectures PR #4215
  (head bb8ed2f, open; `OrdinalRamsey` is identical to the definition merged into FC main, ecc6eb8,
  FormalConjecturesForMathlib/SetTheory/Ordinal/PartitionRelation.lean) and proves the PR's `erdos_1170` with answer False from
  `Erdos1170.graph_negative_expanded1170`. logs/bridge1170.log: BRIDGE_RC=0, axioms propext, Classical.choice, Quot.sound.
- bridge/NegControl1170.lean: the same with the second clique size set to 0; it must fail and does (type mismatch, NEG_RC=1).
- bridge/run1170.sh: how the two files were compiled (Lean 4.32.0 against the replayed build, `--trust=0`).

Not covered by Lean: Lean's logic is stronger than ZFC, so the claim that ZFC suffices rests on the manuscript. Two independent
hand reads (19 December) found nothing beyond ZFC. No set theorist has read the proof.
