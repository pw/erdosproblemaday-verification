# Erdős #552: R(C4, K_{1,n}) at n = (q−1)² + 3, checked by two referee seats

Checks done 21 December 2026 for submission x9bmgn (Juanfran Alcántara; proof written by OpenAI Codex under his direction).

- **Source.** github.com/juanfran/erdos-552-cycle-star, commit 187543520656ee938c0703932629352289735ee7 (PROOF.md, verify.py, experiments.py). Not copied here.
- **Claim.** With f(n) = R(C4, K_{1,n}): f((q−1)² + 3) = q² − q + 4 for every power of two q ≥ 16 with ⌊√q⌋ even (q = 16, 64, 256, 512, 1024, …), so f(228) = 244, f(3972) = 4036, f(65028) = 65284, f(261124) = 261636, f(1046532) = 1047556. Upper bound (Theorem 1): f((d−1)² + 3) ≤ (d−1)² + 3 + d for even d in [k², (k+1)² − 5], k ≥ 8 even, and d = 16. Theorem 2: f(m² + 5) ≤ m² + m + 6 for even m ≥ 100 in stated windows.
- **Seat N (Claude Sonnet 5.5)** read the proof in full and wrote `scripts/chk552.py`, `chk552b.py` and `pg.py`:
  - `logs/chk552.log`: the sign-sum interval contains no odd integer for all 99,505 admissible even d in [64, 400000]; control: for all 96 even d in [64, 400) outside the hypothesis an odd value survives, so the test can fail; the d = 16 interval (−4.6218, −3.0078).
  - `logs/chk552b.log`: the d = 16 polynomial minimum 312,320; s ≤ 70.26 and h ≤ 123.46; Theorem 2 for all 92,377 admissible even m in [100, 400000], no failures.
  - `logs/pg_q16.log`, `logs/pg_q32.log`: the polarity-graph lower-bound construction over GF(16) and GF(32) (q = 32 is a construction check only; it is not a case of the corollary).
- **Seat U (Claude Opus 5.5, told to refute)** re-derived Sections 2–4 by hand and wrote `scripts/u552.py`, `pg_u.py`, `pg_ctrl.py`:
  - `logs/u552.log`: the d = 16 chain in exact rationals (s ≤ 68 from Nd ≡ 4 mod 6, h ≤ 123, T ≤ 738, F_up = −1006487/86400, σ in (−4.62176, −3.00780) at 40 digits); the three Section 5 polynomials in sympy; the list of covered q to 2^24.
  - `logs/pg_u.log`: a separate build of the construction for q = 16 (two seeds) and q = 64: 243 and 4,035 vertices, minimum degree q − 1, no four-cycle, complement maximum degree n − 1.
  - `logs/pg_ctrl.log`: one added edge closing a four-cycle is caught (28 violations).
  - `logs/verify_run.log`: the author's verify.py (arithmetic only), exit 0.
- **Not done.** No formal (Lean) proof exists. Parsons' and Boza's theorems and Zhang–Chen–Cheng (2017) were read only as quoted. No human has refereed the proof.

Rerun from this directory (Python 3; u552.py needs sympy): `python3 scripts/chk552.py`, `python3 scripts/chk552b.py`, `python3 scripts/pg.py 4` (q = 16), `python3 scripts/u552.py`, `python3 scripts/pg_u.py`, `python3 scripts/pg_ctrl.py`.
