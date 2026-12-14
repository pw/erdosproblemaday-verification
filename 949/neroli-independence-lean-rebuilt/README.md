# Erdős #949: Ziyu Neroli's Lean independence proof, rebuilt (14 December 2026)

**What was rebuilt.** OurGoldbachProofs/Our-Proof-Nero at commit c1ab04a (13 December 2026), the Lean development
accompanying Ziyu Neroli's paper "Erdos problem: Sum-free sets and the size of the continuum"
(GitHub Nero-17/Our-Erdos-Problems f5f16aa; Zenodo 10.5281/zenodo.25158089). Toolchain leanprover/lean4:v4.36.0
with the Mathlib pinned by the project.

**How.** The project's lakefile declares no library, so, as the author's own `build.py` does, each file is compiled
directly with `lean` in dependency order. `scripts/build3.py` is the author's script with the parallelism lowered
(3 workers, `-j4`); `scripts/build2.sh` is the wrapper we ran under our memory guard. Wall time 1,607 s.

**Result.** All 528 modules compiled (`logs/rebuild.log` ends `VERIFIED 528`), with no error and no `sorry`.
`logs/axioms.txt` lists every `#print axioms` line in the build; every declaration, including the headline
`E949.independence949 : Consistent ZFC → Consistent (insert sentence949 ZFC) ∧ Consistent (insert sentence949.not ZFC)`,
depends on at most `propext`, `Classical.choice` and `Quot.sound`.

**What this does not show.** A build checks the proofs, not the definitions. We have not yet audited whether
`sentence949`, a sentence in a deep embedding of first-order set theory, says exactly what Erdős #949 (and Formal
Conjectures' `erdos_949`) says, nor how `Consistent` (defined as `Theory.IsSatisfiable`) and the forcing machinery
(adapted from Chucheng Xiang's zfc-forcing-lean) are set up. That audit is the next step. Nothing here is refereed.
