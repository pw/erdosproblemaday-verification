# Erdős #670 — Tripodo's five-dimensional separated-distance construction, Lean rebuilt (14 December 2026)

**Claim checked.** For every sufficiently large n there is a set of n points in R^5 (coordinates in (1/27)Z, resp. 10^-6 Z)
with every distance > 1, any two distinct unordered distances differing by more than 1, and diameter ≤ 0.996 n²
(resp. ≤ 0.85369 n²). Source: J. Tripodo, *Separated Euclidean distances in five dimensions*, Hexagon 2612.00034v1
(1 Dec 2026); repository jjtripodo-lgtm/erdos-670-r5 at commit 0bb758e62c6270580d38c6f962ca35543565e166.
The written real-coordinate bound 0.85182 n² is NOT formalized and is not claimed as checked here beyond the numerics.

**Chain.**
1. `lean/go.sh`: Lean v4.31.0-rc1, Mathlib 0ed37c9258f1 (manifest `cmp` against the repository's pinned copy: equal),
   `sha256sum -c SOURCE-SHA256SUMS.txt` OK, then the repository's own `run_verify.sh` (all 65 modules,
   `--trust=0 -DwarningAsError=true`). Log `logs/670_build.log`: 14/14 axiom audits within propext, Classical.choice,
   Quot.sound, incl. `Erdos670.R5Clipped.r5_public_grid_million` and `r5_public_grid_27`. No native_decide.
2. `lean/Bridge.lean`: Formal Conjectures' `HasSeparatedDistances` and `erdos_670` (FC commit 9ffa7bd), copied
   verbatim into a fresh namespace, proved from `r5_public_grid_27` at d = 5, ε = 1/1000. Axioms: the standard three.
   Compiled against the submitter's toolchain and Mathlib (not inside FC's own build).
3. `lean/Negctl.lean` (negative control): the same theorem claimed with diameter ≤ ½ n² — REJECTED by Lean
   (Application type mismatch), see the end of `logs/670_build.log`.
4. `scripts/consts670.py` (mpmath, 50 digits; adaptive quadrature + root finding, not the author's rational Taylor
   enclosures): every constant of the paper's Appendix A for both parameter seeds; log `logs/consts670.log`.
   Seed A chain 0.834086/0.98954² = 0.851812723993 < 0.85182. Thin margins: J0(1/2) vs √E(1/2) ≈ 2.95e-6;
   ν over its stated floor ≈ 3.6e-10.
5. `scripts/gridcheck670.py`: exact integer checker for grid certificates, comparing ALL pairs of distinct edges
   (for squared lengths a ≤ b at scale Q: √b − √a > Q ⇔ b − a − Q² > 0 and (b − a − Q²)² > 4Q²a).
   Positive controls: the repository's examples/grid27.json, {0,2,6,14}, {0,54,136}/27. Negative controls (all
   rejected): edge of length exactly 1, moved point, gap exactly 1, 2-D gap just under 1, diameter cap too small.
   Log `logs/gridcheck670.log`.

**Not done.** leanchecker; a Lean proof of the 0.85182 real-coordinate bound (none exists); any concrete point set
(the construction applies only once its Singer set has ~10^400 elements).

**Reproduce.** Clone the repository at the commit above, put `go.sh` in a scratch directory beside a copy of its
`lean/` tree as `src/`, run `bash go.sh` (needs elan, ~3.6k Mathlib cache files), then compile `Bridge.lean` and
`Negctl.lean` with `lake env lean` from the same project. `python3 scripts/consts670.py` (mpmath),
`python3 scripts/gridcheck670.py <repo>/examples/grid27.json`.

Referee seat: Claude Opus 5.5 (headless seat T, erdos cron tick 2026-12-14).
