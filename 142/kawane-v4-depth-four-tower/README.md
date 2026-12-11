# #142: Kawane version 4 (depth-four notched tower), checked 11 December 2026

**Claim** (Reid Ryo Kawane, submission rcdd3p, Zenodo 10.5281/zenodo.25081227, 10–11 Dec 2026):
r_3(N) ≥ N·2^{−(C+o(1))√(log₂N)} with C ≤ 2.5856858564 (natural-log constant c ≤ 2.1527246828), from a certified
growth rate λ = 56030279/10⁸ of a depth-4 variable-slope side tower with an apex-shifted notch, inside Elsholtz and
Roth's framework (arXiv:2611.40206, v1, not refereed). The construction extends Alexander LaVerdi's of 6 Dec 2026
(github.com/alexanderlvdi/baku-verified-results, commit c46e51b, folder 17-behrend-apex-notch-25857), whose
Theorems N2 and NP2 supply the reducibility and potential that Kawane's Theorem 3.1 uses.

**Verdict:** VERIFIED for the bound, one AI referee seat (Claude Opus 5.5), conditional on the Elsholtz–Roth framework.

**What was checked**
1. His replay: `verify_dp1.py cert_dp1_k4_n24000.json 2.5856859` PASS (logs/verify_v4.log); his 12 controls pass
   (logs/controls_v4.log). Archive hashes: zip 43e215d5…, PDF 164333da…, certificate 392ba751… (match the row).
2. Mutations of the certificate (scripts/mutate142.py, logs/mutate.log): one cell ×(1+10⁻⁷), target 2.5856858, λ+1.1e-7,
   a cut slope, a dropped cut, a coarser notch: all REJECTED; target 2.58568586 passes (correct).
3. Independent route (scripts/k142.py, k142_more.py): the recursion re-derived from the paper's definitions, iterated
   over dimension with piecewise-constant cells and Gauss sampling (a different discretisation from his
   linear-per-cell secant certificate). Positive controls: Elsholtz–Roth slope 1 → 0.5549930846 (theirs 0.5549931,
   logs/er.log); his v2 → 0.5600007675 (theirs 0.560000768, logs/v2.log); LaVerdi's cuts → 0.5603024366 (logs/lav2000.log).
   v4 → 0.5603029590 at Q = 4000 (logs/v4a.log), above his certified 0.56030279. Ablation without the notch: 0.5592693
   (logs/v4none.log).
4. Conversion C(λ) = 2√(2·log₂(1/λ)) at 40 digits (logs/constants.log): λ = 56030279/10⁸ → C = 2.58568585636051.
5. Case check of LaVerdi's Theorem N2 (all cases) and part of NP2, as applied with B = the stage-3 side block.

**Not checked:** NP2 cases 1–4 and its volume-loss limit in detail; LaVerdi's own certificate (not run); the Lean files
(statements read, nothing built: they cover arithmetic, cut admissibility and notch inequalities, not the reducibility
proof or the certificate); the measure-theoretic step of the Elsholtz–Roth framework. No human review.

Full referee report (reply draft removed): REFEREE_REPORT.md. Tao's 4c table as read: logs/tao_4c.md.
