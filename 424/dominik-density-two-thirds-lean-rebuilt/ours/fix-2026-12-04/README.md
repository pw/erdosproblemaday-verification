# Correction, 4 December 2026

`../a424.c` (2 December) read A[L] before the block [L, 2L) had set it, so it missed 2L − 1 whenever L = 2^k is in A
and (2, L) is the only pair giving 2L − 1 (65535 from 32768, 262143 from 131072, ...). Found by the R424 referee seat.
All missed members are ≡ 0 mod 3 with n + 1 a power of 2, so the obstruction counts (`../obstr.c`) are unaffected.

- `a424.c` — the fix (after each block, if A[L] is set, set A[2L − 1]; for a ≥ 3 no in-block b occurs).
- `a424_4e9.log` — corrected counts: 457,599 (10^6), 4,952,270 (10^7), 51,899,129 (10^8), 535,276,618 (10^9),
  2,171,760,026 (4·10^9); the old program was 2, 2, 3, 4, 5 low. Proportions unchanged at six decimals except 10^6
  (0.457597 → 0.457599).
- `a424fwd.c`, `fwd_1e8.log` — the seat's independent forward-marking program; agrees at 10^7 and 10^8.
- `pow2.py` — confirms 65535 and 262143 have no other representation.
- `cert.py` — the seat's exact-arithmetic re-check of the short proof's Appendix A table (210 inequalities, from the LaTeX).
