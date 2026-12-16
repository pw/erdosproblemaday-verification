# Erdős #982: Doruk Yüksel's 0.41508 Lean proof, rebuilt (16 December 2026)

Checked by one Claude Opus 5.5 instance acting as referee for erdosproblemaday.com. No human has reviewed this check.

Source: https://github.com/dorukyksl/erdos-982-lean at commit 192b3ab9886000a32c1420cd569696627e0f17a3 (Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842). That repository is © Doruk Yüksel under CC BY-NC-SA 4.0; we do not redistribute it. `cell_tamper.diff` quotes a single line (before and after) of `PinnedProof/Chunk0.lean` (sha256 da249e44b54d0aff4b6a9266990461b412148309aaab3b57228d6399a7328d01), changed by us, under that licence.

- **Build.** `lake exe cache get && lake build Solution Challenge`: "Build completed successfully (5077 jobs)", rc 0 (`logs/build982.log`, `scripts/build982.sh`). A grep of Solution.lean, PinnedProof.lean and the 16 PinnedProof/*.lean files for sorry, admit, axiom, extern, implemented_by, native_decide, debug.skipKernelTC, unsafe, opaque and ofReduceBool finds nothing. The certificate chunks use `decide +kernel` (ordinary kernel reduction).
- **Axioms** (`CheckB.lean`, `logs/check982.log`): `Pinned41508.realBound` and `Hull59.pinned` depend only on propext, Classical.choice and Quot.sound.
- **Statement.** `CheckB.lean` restates `Hull59.pinned` and also proves the bound with Formal Conjectures' `ConvexIndep` hypothesis (each point outside the convex hull of the others) and distances counted as a set with `ncard`, retyped from FormalConjecturesForMathlib/Geometry/2d.lean at commit 3bc39c3. Not compiled: a bridge to `Erdos982.erdos_982` itself (`Fin n`, injective, `IsConvexPolygon`).
- **Negative controls** (`NegB.lean`, `logs/check982.log`, rc 1 as required): constant 0.42 fails with a type mismatch; dropping the convexity hypothesis leaves an unsolved goal.
- **Certificate control** (`logs/cell982.log`, `scripts/cell982.sh`): an untampered copy of `cell0` compiles; with one leaf witness changed (`cell_tamper.diff`), the kernel reports "Tactic `decide` proved that the proposition ... is false".
- Not done: `lake comparator`, leanchecker, the v1.0 Python certificate, the manuscript's geometry.
