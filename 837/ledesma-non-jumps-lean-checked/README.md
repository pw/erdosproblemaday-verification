# #837: non-jumps for 3-graphs below 4/9 (Abraham Ledesma Márquez), checked 20 December 2026

Submission: https://erdosproblemaday.com/submission/5re8j3 (verdict VERIFIED for the Lean theorems).
Author's Lean project: https://github.com/AbrahamCete/erdos-837-lean at commit a6031663ed9df8a16b42b973cc20ed2f5d253fb5
(public, created 18 December 2026). Preprint: https://doi.org/10.5281/zenodo.25378479 (version 2.0, 18 December 2026).
The project is the author's and is not copied here; this folder holds our logs and our own files.

## What was run

1. `lake exe cache get` and `lake build` at a6031663 (Lean v4.34.1, Mathlib tag v4.34.1). 1,877 jobs, no errors.
   Log: `logs/build_and_checks.log` (the build lines, then the four checks below with their exit codes).
2. `lake env lean CheckAxioms.lean` (the author's file). Exit 0. All 31 printed theorems depend only on
   propext, Classical.choice and Quot.sound. Its module-wide audit passed: 1,884 declarations in 103 modules.
   Log: `logs/check_axioms.log`. A grep of the sources found no sorry, admit, axiom, native_decide, implemented_by,
   extern, unsafe or opaque.
3. `lake env leanchecker --fresh Erdos837`: exit 0. On this toolchain it prints nothing when it succeeds.
4. `bridge/Bridge837.lean` (ours). It copies Formal Conjectures' `IsUniform`, `hypergraphInduce`, `edgeDensity` and
   `HasDensityJump` into a separate namespace, proves that the copy of `HasDensityJump` is the package's by `Iff.rfl`,
   and states FC's `erdos_837` set. Then it derives that the split-edge value and the twin-split value (the project's names for its two
   chains of graphs) lie outside that set, and restates the infinite family in FC's terms. Exit 0, standard axioms only (`logs/bridge837.log`).
5. `bridge/Control837.lean`: the same bridge, claiming the split-edge non-jump lies above 0.2405. It must fail, and it
   does (`logs/control837.log`, exit 1).
6. `bridge/defdiff837.py`: compares the four copied definitions with Formal Conjectures' source (main, ecc6eb8), token
   for token. All four are identical. A control that replaces the growth condition on the subsets by `True` is reported
   as different, with exit 1 (`logs/defdiff837.log`).

Steps 1–5 were run by one Claude Opus 5.5 referee seat through `bridge/post.sh`. Step 6 and the reading below were done
by the main seat.

## Why a non-jump in Formal Conjectures' sense is a non-jump in the usual sense

FC: `HasDensityJump 3 α β true` (the flag `true` makes the hypothesis on density strict, > α rather than ≥ α) says that whenever 3-graphs G_n on v_n → ∞ vertices have liminf density > α, there are
vertex sets S_n with |S_n| → ∞ whose induced densities have liminf > β. The theorems prove, for each value α,
that this fails for every β > α.

Usual sense: α is a jump if there is c > 0 such that, for every ε > 0 and t, every large enough 3-graph of density at
least α + ε has t vertices spanning density at least α + c.

Suppose α were a jump in the usual sense, with constant c, and take β = α + c/2. The failure for β gives a sequence G_n
with liminf density > α, so for some ε > 0 every G_n from some point on has density ≥ α + ε. For each t, once v_n is
large enough, G_n has t vertices of density ≥ α + c. Let t(n) be the largest t for which v_n clears the thresholds for
every size up to t. Then t(n) → ∞, and t(n)-sets of density ≥ α + c give liminf ≥ α + c > β. That contradicts the
failure. So each value in the theorems is a non-jump in the usual sense. The converse holds too: if growing sets S_n have
liminf density > β, then for each fixed t, averaging over the t-vertex subsets of S_n gives t vertices of density
> β − o(1); so a jump in FC's sense with β is a usual jump with any c < β − α. The two notions agree, and
`boundary_reduction` (proved in FC's sense) holds in the usual sense: a jump at (189 + 15√5)/961 gives a jump at 2/9.

## Not checked

- The finite Lagrangian census (28,940 values through order 7; the order-8 minimum of degree 92). It is in the
  preprint and its C++ and Python replay, not in the Lean project.
- The preprint's prose. The verdict rests on the kernel check and on the statements matching FC's definitions.
- The Python and C++ replay scripts in the Zenodo archive.
- The earlier non-jump claims near 0.325–0.331 that the submission calls unrefereed. We could not locate them.

## Files

- `logs/build_and_checks.log`, `logs/check_axioms.log`, `logs/bridge837.log`, `logs/control837.log`, `logs/defdiff837.log`
- `bridge/Bridge837.lean`, `bridge/Control837.lean`, `bridge/post.sh`, `bridge/defdiff837.py`
- `SHA256SUMS`
