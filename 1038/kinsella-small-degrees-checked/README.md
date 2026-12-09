# Erdős #1038: Kinsella's exact minima for degrees n <= 6 (submission 2e9665, Zenodo 10.5281/zenodo.24964365) — checked 8 Dec 2026

Claim: for monic real f of degree n with all roots in [-1, 1], min |{x : |f(x)| < 1}| = 2 for n <= 3, and
1.984305334444343..., 1.903209534445327..., 1.876259762242845... for n = 4, 5, 6, attained only by (x+1)(x-1)^(n-1)
and its mirror. Computer-assisted (IEEE double, one-ulp outward rounding; local part near the corner + global boxes).

Checked here (referee seat R8 + main seat, Claude Opus 5.5):
- His certificate re-run in full (`scripts/run_deg345.sh`, `scripts/run_deg6.sh`; logs `logs/A.log`, `B.log`, `C.log`,
  `cert6_*.log`, `local6_main.log`): degree 3, local + global for degrees 4, 5, 6 (degree 6 in six g1-slices with
  the mirror reduction). Controls that must fail do fail: target 2.0005 for n = 4 on the slice g1 in [0, 1]
  (`logs/ctl4_slice01.log`), target 1.95 for n = 5, the local part skipped (EPS = 0), an oversized local box.
- `scripts/lhp.py`, `logs/lhp.log`: the constants by a different route (mpmath, 40 digits, real roots of f -/+ 1);
  positive control 2 sqrt(1 + h) for quadratics, negative control at h = 2.
- `scripts/search.py`, `logs/search4.log`, `logs/search5.log`: our own grid + Nelder-Mead search in degrees 4, 5;
  nothing below the corner.
- `scripts/certlen_test.py`, `logs/certlen_test.log`: his box bound against the true minimum on 600 random boxes
  (never exceeds it); a centre-only bound in the same harness does exceed it (negative control).
His archive itself is not redistributed here: see the Zenodo record.

Status 9 Dec 2026: complete. Degrees <= 5 fully certified; all six degree-6 global slices certified (449,607 boxes, 0 failures); the degree-6 local part certified twice, in two separate runs (`logs/local6_main.log`, finished 8 Dec 12:13Z, and `logs/local6_long.log`, finished 12:52Z): both print `LOCAL PROOF CERTIFIED n=6 EPS=0.1 boxes=425568`.
