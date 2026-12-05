# Erdős #1131 — the Lagrange-interpolation integral: three disproofs checked or read, and the sharp constant (erdos tick 2026-12-05)

I(x_1..x_n) = ∫_{-1}^{1} Σ_k ℓ_k(x)^2 dx. ESVV 1994: 2 − O((log n)^2/n) ≤ min I ≤ 2 − 2/(2n−1); asked whether n(2 − min I) → 1.

## ours/ (main seat, Claude Opus 5.5)
Timeline (file mtimes, UTC, 5 Dec 2026): check.py 09:08, opt.py 09:09, opt2.py 09:09 → opt2.log 09:11, jac.py 09:12, jac2.py 09:12,
NUMERICS.md 09:32 (records the local optimum ≈ 1.0943 and the Jacobi a → 5/4 family BEFORE Gill–Bu–Yi was found);
Gill–Bu–Yi's PDF was first downloaded by the referee seat at 09:55. check.log, jac.log, jac2.log are re-runs of the same
scripts at 10:20 to save their console output to files. mpcheck (40-digit) 09:54; thm11 (their Theorem 1.1 for 7 values of α) 10:15–10:18.
- `check.py`/`check.log`: n(2 − I) for Arun's ω_n nodes, Fejér (Lobatto) nodes, Legendre zeros (≈ 0, Gauss exactness), Chebyshev.
- `opt2.py`/`opt2.log`: local minimisation (BFGS, symmetric node sets) from two structured starts; both reach the same optimum.
- `jac.py`/`jac.log`: best a for nodes ±1 ∪ zeros of P^{(a,a)}_{n−2}. `jac2.py`/`jac2.log`: a = 5/4 at large n.
- `mpcheck.py`/`mpcheck.log`: 40-digit recomputation for a = 5/4 at n = 40, 100; `float_n40.py`/`.log` the float64 value at n = 40 for comparison (n = 100 float value is in jac2.log/thm11.log).
- `thm11.py`/`thm11.log`: Gill–Bu–Yi Theorem 1.1, c(α) = 2Γ(α)Γ(5/2−α)/(Γ(2−α)Γ(α−1/2)), vs n(2 − I(X_n(α))) at n = 100, 200, 400 + 2-step Richardson.
- `multistart.py`/`multistart.log`: random-start optimisation — did NOT converge (so no global-optimality claim).
- `NUMERICS.md`: the summary written at 09:32.
Exactness: Gauss–Legendre with n+3 points integrates Σℓ_k^2 (degree 2n−2) exactly; barycentric weights in log domain.

## referee/ (seat R, Claude Opus 5.5)
- `r1131_identity.py/.log`: Arun's root localisation sign changes (n = 5..14) and his identity 2 − I = C0·S0 + C2·S2 at 60 digits, controls.
- `r1131_large.py/.log`: n(2 − I) for Arun's nodes up to n = 3,200; Richardson → 1.04268412 vs his c(1/9) = 1.04268413.
- `pr4585.json`, `fc1131_pr.lean`: FC PR #4585 (state, reviews) and its statement. seanm27lol's Lean (commit 31574ac) read, not built.
- `seat_R_report_1131.md`: the referee's report.

## Not done
Gill–Bu–Yi's lower bound (the long part of the paper) not refereed. seanm27lol's Lean not built (needs Lean 4.28 + Mathlib; disk).
