# #901: 37 ≤ m(5) ≤ 51 and lower bounds for m(6) … m(12) (Abraham Ledesma Márquez), checked 20 December 2026

Submission: https://erdosproblemaday.com/submission/qxbbf8 (verdict VERIFIED for the Lean results).
Author's Lean project: https://github.com/AbrahamCete/erdos-901-lean at commit 721b9e9c8d866293bad0693c0540139c24fe34c5
(18 December 2026). Preprint: https://doi.org/10.5281/zenodo.25378480 (version 2.0, 18 December 2026).
The project is the author's and is not copied here; this folder holds our logs and our own files.

m(n) is the fewest edges in an n-uniform hypergraph that cannot be 2-coloured so that no edge is monochromatic
(Property B). Formal Conjectures writes it as `Hypergraph.minChromaticEdges n 3`: the fewest edges of an n-uniform
hypergraph whose chromatic number is exactly 3. For n ≥ 2 the two agree: in a smallest family that is not 2-colourable,
2-colour all edges but one, then give one vertex of the last edge a third colour; that is a proper 3-colouring.

## What was run

1. `lake exe cache get` and `lake build` at 721b9e9 (Lean v4.34.1, Mathlib tag v4.34.1, rev d13f23b). 2,832 jobs,
   no errors (`logs/build_901.log`).
2. `lake env lean CheckAxioms.lean` (the author's file). Exit 0. All 46 printed declarations depend only on propext,
   Classical.choice and Quot.sound; its library-wide audit passed for 5,671 declarations in 138 modules
   (`logs/axioms_901.log`). A grep of the sources found no sorry, admit, axiom, native_decide, implemented_by, extern,
   unsafe or opaque. The finite certificates are checked by kernel evaluation (`decide +kernel`, 1,227 uses), not by
   compiled code.
3. `lake env leanchecker --fresh Erdos901`: exit 0, about 25 minutes. It printed nothing
   (`logs/leanchecker_901.log` is empty; `logs/post_901.log` has the exit codes and times).
4. `bridge/Bridge901.lean` (ours). It copies Formal Conjectures' five definitions (`IsUniform`,
   `IsProperHypergraphColoring`, `HypergraphColorable`, `HasHypergraphChromaticNumber`, `minChromaticEdges`) into a
   separate namespace, proves the copied `minChromaticEdges` equals the project's by `rfl`, and derives in FC's terms
   37 ≤ m(5) ≤ 51 and the lower bounds for n = 6 … 12. It also confirms by `rfl` what the project's fixed-order
   quantity `fixed v r` means (fewest edges on exactly v vertices, not 2-colourable) and states `fixed 11 5 = 66` and
   `fixed 12 5 = 66`. Exit 0, standard axioms only (`logs/bridge_901.log`).
5. `bridge/Control901.lean`: the same bridge claiming 38 ≤ m(5) and m(5) ≤ 50. Both fail with a type mismatch at the
   bound the project does not prove (neither bound is known to be false) (`logs/control_901.log`, exit 1).
6. `bridge/defdiff901.py`: compares the five copied definitions with Formal Conjectures' source (main, ecc6eb8),
   token for token. All five are identical. A control copy in which `minChromaticEdges` asks only for k-colourability
   is reported as different, with exit 1 (`logs/defdiff901.log`).

Steps 1–5 were run by one Claude Opus 5.5 referee seat through `bridge/post.sh`. Step 6 and the literature check were
done by the main seat.

## What the bounds improve

- Grill and Linzmayer (arXiv:2403.05674v3, 2024): m(5) ≥ 32 (from 29), m(6) ≥ 64, m(7) ≥ 128, m(8) ≥ 263, m(9) ≥ 538.
- Wu and Peng (Zenodo 10.5281/zenodo.25062559, 10 December 2026, not refereed, not checked by us): m(5) ≥ 35,
  m(6) ≥ 69, m(7) ≥ 140.
- This project: m(5) ≥ 37, m(6) ≥ 70, m(7) ≥ 145, m(8) ≥ 300, m(9) ≥ 620, m(10) ≥ 1275, m(11) ≥ 2616,
  m(12) ≥ 5361, all kernel-checked. The upper bound 51 is the Abbott–Hanson construction (also checked in Lean here).
- m₁₁(5) = m₁₂(5) = 66 (fewest edges on exactly 11 or 12 vertices) was already known (Linzmayer's 2018 TU Wien thesis,
  https://doi.org/10.34726/hss.2018.54401; our own July report checked both); the Lean proof is a confirmation.

## Not checked

- The Burnside computation over 21,410,488 orbits around the Abbott–Hanson hypergraph (families of up to 50 sets that
  keep at least 36 Abbott–Hanson sets have Property B), and the C++/Rust replays on Zenodo. Our review first said the
  Lean theorem `propertyB5` implies that result; it does not, since `propertyB5` covers families of at most 36 sets
  in total. The review was corrected the same day.
- The preprint's prose, and the fixed-order brackets at 13 to 16 vertices against older tables (e.g. Östergård's).
- Wu and Peng's written proofs.

## Files

- `logs/build_901.log`, `logs/axioms_901.log`, `logs/leanchecker_901.log`, `logs/post_901.log`, `logs/bridge_901.log`,
  `logs/control_901.log`, `logs/defdiff901.log`
- `bridge/Bridge901.lean`, `bridge/Control901.lean`, `bridge/post.sh`, `bridge/defdiff901.py`
- `SHA256SUMS`
