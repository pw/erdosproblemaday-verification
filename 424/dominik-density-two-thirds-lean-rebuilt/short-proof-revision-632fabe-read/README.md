# #424 — the revised short proof (commit 632fabe), read 6 December 2026

Claim read: Dominik Opwis's 28-page human-readable proof that the set has density exactly 2/3
(github.com/Dominik-O22/erdos424-density, paper/short-proof.pdf at 632fabe; the paper is unchanged at 880d923).
The 4 December reading found it leaned on the Lean for (G1) the Brun–Hooley coefficient bound and (G2) moving
windows under unbounded weights. The revision proves both in the text.

Who read it: one AI referee seat (Claude Opus 5.5), not a human. Verdict on that reading: complete as a written
proof; no error found; three cosmetic points (REFEREE_NOTES.md). Sections the revision did not change rest on the
4 December reading. The theorem's authority remains the Lean proof, kernel-checked here on 2 December.

Files
- diff_9ed85c4_632fabe.txt — LaTeX diff of the revision.
- bh_check.py — rebuilds the Hooley upper/lower sieve system exactly as Lemmas B.3–B.5 describe, on the primes in
  (K0, z] for (K0, z) = (3,60), (4,50), (2,40), (6,62), (12,70), and checks properties (S1)–(S4) over all 2^|P|
  subsets in exact rational arithmetic; also the appendix's constant arithmetic (9/32, 7/16, 24, levels z^8, z^9).
  Negative controls: odd b at the top layer breaks (S1) and (S3); replacing the constants 12/24 by 1 breaks (S4).
- logs_bh_check.txt — its output. Limitation: the layer sums of 1/p reach only about 0.56, so the 3/4 bound in
  the appendix is not stressed by these small cases; the test checks the construction's algebra, not Mertens.

Reproduce: python3 bh_check.py
