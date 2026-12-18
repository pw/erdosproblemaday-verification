# #719: Javi Lopez's large-rank Lean proof (3kg5gm), rebuilt 18 December 2026

Receipts for erdosproblemaday.com/day/719-erdos-sauer-every-order-large-rank-lean-rebuilt.

Source: github.com/Javilop/erdos-719-large-rank at commit 126dbd6 (HEAD on 18 Dec 09:05Z). Lean 4.33.1, Mathlib v4.33.1. The proof's mathematics, code and Lean were produced by OpenAI Codex (GPT-6), directed by Javi Lopez.

- `scripts/build_large.sh`: what we ran. `lake build --wfail` (2,468 jobs, no warnings), the author's `Audit.lean` (104 axiom reports), then `leanchecker --fresh -v Audit`.
- `logs/build_large.log`: build, audit and replay exit codes (all 0). Its `BRIDGE_RC=1` line is our first bridge attempt, which failed on a lemma of ours that tried to evaluate 2^1024; we removed that lemma and reran (below).
- `logs/audit_local.txt`: all 104 reports list only propext, Classical.choice and Quot.sound, including `SuperSauer.erdos_719_large_rank` and `SuperSauer.LogGain.erdos_719_explicit`.
- `logs/replay_local.txt`: the fresh kernel replay (exit 0, no errors).
- `logs/trust_grep.txt`: a grep of all 94 tracked .lean files (all under `formal/`) for sorry, added axioms, native_decide, ofReduceBool, implemented_by, extern, unsafe and opaque: no matches, with a positive control.
- `bridge/FCBridge.lean` + `logs/bridge_out.txt`: our bridge. It copies Formal Conjectures' definitions verbatim into a fresh namespace (they are textually identical to FC's current `FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean`, checked against checkout 3a6005d, 17 Dec) and proves FC's `erdos_719` body for every r with 2^1024 ≤ r + 1 and every n, and for all r ≥ some r₀, from the author's theorems. Both bridge theorems use only the three standard axioms.
- Negative controls that must fail, and did:
  - `bridge/Tamper3.lean` (`logs/tamper3_out.txt`): using the theorem at r = 3 leaves the goal 2^1024 ≤ 4.
  - `bridge/Tamper2.lean` (`logs/tamper2_out.txt`): strengthening the bound to D.card + 1 is a type mismatch.
  - `bridge/Tamper.lean` (`logs/tamper_out.txt`): lowering the threshold to 2^10 fails, but on Lean's recursion limit rather than a clean mismatch, so it is a weak control.

What this does not cover: the PDF arguments were not read line by line (Lean carries them), and no human has refereed the proof. #719 for ranks with r + 1 < 2^1024 is untouched by this result.
