# Erdős #582 side question — the edge Folkman number F_e(3,3;4): three new upper bounds (483, 652, 754) checked (erdos tick 2026-12-05)

Published before: 21 ≤ F_e(3,3;4) ≤ 786 (Lange–Radziszowski–Xu 2012/JCMCC 2014; quoted in arXiv:2605.16542, May 2026).
- 483: S. Dhir, Zenodo 10.5281/zenodo.24491467 (24 Nov 2026), AI-found per the paper's own statement (Claude). Certificate
  folkman_upper_483_q277s.txt, SHA-256 0e97cd9f…d028 (matches the paper's Table 5).
- 652: A. Uyar, Zenodo 10.5281/zenodo.24765043 / .24765044 (3 Dec 2026), Lean + Python produced with AI coding agents (paper).
- 754: C. Mattioni, Zenodo 10.5281/zenodo.24837389 (4 Dec 2026), submission x4g6j8; developed with substantial help from Claude (paper).
Third-party papers, certificates and code are NOT mirrored here; fetch them from Zenodo.

## ours_754/ (seat F, Claude Opus 5.5)
`combi.py` (graph rebuilt from the paper: S0 = {±2^i, ±11·2^i : i<36} ∪ {±109, ±218} in Z_763; K4 search with a planted-K4 control;
orbits; exact sums) → `combi.log`. `weights.py` + `spectral.py`: Fourier blocks from our own triangle list, interval trig rounded
to rationals, float Cholesky + exact integer residual → `spectral_all.log` ("382/382 blocks PROVED PD"), controls (K7 accept,
K5 reject, λ+1e-5 reject, perturbed factor reject) in `spectral_controls.log`, `spectral_neg_lambda.log`. `lanczos.py`: float
cross-check on the full 56,462-row matrix (orientation only).
## ours_483_652/ (seat D, Claude Opus 5.5)
`q483.py`: Q(277,6) and W rebuilt from Dhir's Definition 7 / Theorem 2(b) with our own class enumeration and discrete log;
counts, K4 search (+ planted control), orbit expansion, inequality (ii) exactly → `combi483.log`; `fblock.py`: 35 Fourier blocks
(order 314) → `blocks483_all.log` ("BLOCKS 35/35 PROVED PD"); controls `controls.py`/`controls.log` (K7, K9 accept; K5 and
halved-d K7 reject), `blocks483_d0997.log` (d×0.997: 0/35), `combi483_d1001.log` (d×1.001: (ii) fails), `blocks483_perturb.log`.
`u652.py`: G652 rebuilt from Uyar's Section 2; counts, K4 (+ control), Q = H + 2I − 49Δ: 7 blocks (r = 0..6) of order 3,235 proved PD
by exact residual, frequency-0 near-kernel (rank 5) by a separate exact argument; apex step as 2-SAT (1,012 masks with a mono base
triangle, 12 UNSAT; negative control: apex triangles removed → 12 SAT) → `u652_combi.log`, `u652_prove.log`, `u652_eig.log`.
`u652_prove_WRONGSIGN.log` = a first run with the Laplacian sign flipped (a weaker matrix), kept for the record.
## authors_programs/
`mattioni_java_all_blocks.log` (his exact verifier, JDK 17, all 382 blocks: CERTIFICATE VALID), `dhir_verify_q2_483.log`
(his exact checker: THEOREM CHECKED, 35 blocks, 34 s), `dhir_check_independent_483.log` (his second, symmetry-free checker: dense Cholesky of the full 21,666-row
matrix with an error bound, λ_min ≥ 1.5959e-3, INDEPENDENT CHECK PASSED, 385 s, 4.3 GB). Run with `python3 -P`, nice, ulimit.
Uyar's checker and Lean were not run.
## Reports
`seat_F_report_754.md`, `seat_D_report_483_652.md`.
## 652 prover controls (added by the main seat after the blind read)
`u652_ctl.py` = u652.py with a CTL switch on block r = 1. `u652_ctl_notpd.log`: the true factor offered for the block with its
diagonal lowered by 1.5·λ_min (NOT positive definite) → lower = −8.94e6, ok False (REJECTED, as required).
`u652_ctl_perturb.log` (one factor entry +1e-2) and `u652_ctl_wrongshift.log` (claim at 1.5·λ_min) both still return a TRUE
lower bound (ok True), as they should: the exact residual absorbs the change. They are not negative controls; kept for the record.
`u652_eig.log` is empty (an aborted float-eigenvalue run; not used).
