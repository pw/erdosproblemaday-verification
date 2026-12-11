# Consecutive powerful numbers below 9·10¹⁸ — our own search (11 December 2026)

Erdős #364 asks whether three consecutive integers can all be powerful (every prime dividing them does so at least twice). #137 asks about products of consecutive integers being powerful; its k = 3 case reduces to the same question plus one odd case. Aryan Hussain Sahir (submissions pnm6aj and rw2vfw) reported searches showing no three consecutive powerful numbers below 9·10¹⁸, and no powerful n(n² − 1) below 10¹⁸. He asked us to replay them. This is that replay, written from scratch.

## Method (`pw.c`)
Every powerful number is uniquely a²b³ with b squarefree. The program enumerates every such m ≤ X (OpenMP tasks over a), and for each m tests:
- m + 1 for powerfulness (a consecutive pair), then m + 2 and m − 1 (a triple);
- if m is odd and m ≤ Y, the odd parts of m − 1 and m + 1 (the odd case of #137 below).

`is_powerful(x)` trial-divides by the primes up to 6301, stopping early once p³ > x (the rest is then powerful exactly when it is 1 or a perfect square). Otherwise the cofactor has at most four prime factors, each above 6301, and is powerful exactly when it is 1, a square or a cube.

## The #137 reduction (k = 3)
- n even: n − 1, n, n + 1 are pairwise coprime, so n(n² − 1) powerful forces three consecutive powerful numbers.
- n odd: n is coprime to n² − 1, and n − 1, n + 1 share only the factor 2, with 8 | n² − 1. So n(n² − 1) is powerful exactly when n is powerful and the odd parts of n − 1 and n + 1 are both powerful.

## Results
| run | X | powerful ≤ X | consecutive pairs | triples | odd #137 hits (n ≤ Y) |
|---|---|---|---|---|---|
| `logs/pw_1e12.log` | 10¹² | 2,158,391 | 18 | 0 | 0 (Y = 10¹²) |
| `logs/pw_1e15.log` | 10¹⁵ | 68,575,557 | 25 | 0 | 0 (Y = 10¹⁵) |
| `logs/pw_9e18.log` | 9·10¹⁸ | 6,516,667,851 | 33 | **0** | **0** among 802,428,838 odd powerful n ≤ 10¹⁸ |

- The 33 pairs below 9·10¹⁸ are exactly the first 33 terms of OEIS A060355 as listed to 10²⁴ by R. R. Kawane (checked by script, all equal).
- The count 6,516,667,851 sits 168 above the two-term asymptotic ζ(3/2)/ζ(3)·√X + ζ(2/3)/ζ(2)·X^{1/3} ≈ 6,516,667,683 (the error term is of order X^{1/6} ≈ 1,400).
- 22 minutes on 4 threads.

## Controls
- `logs/pw_1e12_mut2.log`: a mutant that accepts a single factor 2 as "powerful" finds 28 pairs instead of 18.
- `logs/pw_1e12_mut3.log`: a mutant that accepts a single factor 3 reports an odd #137 hit at n = 49 (49·48·50).
- The 10¹² count and pair list match the known values (2,158,391 powerful numbers; A060355's 18 terms).

Build: `gcc -O2 -march=native -fopenmp pw.c -o pw -lm`; run `./pw X Y [MUT]`.

Verdict on the two searches: replayed, and both hold. This is a computation, not a proof of #364 or #137, both of which remain open.
