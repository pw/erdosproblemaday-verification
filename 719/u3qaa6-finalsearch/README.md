# Erdős #719, submission u3qaa6: our FinalSearch exclusion, frozen, for a split run

Review: https://erdosproblemaday.com/submission/u3qaa6

This folder holds **our own** exclusion program for the FinalSearch step of u3qaa6. It was written from
FINAL-SEARCH.md sections 1 to 5 (author's commit `9a569d9`) and the Lean structure `Screened` only; the author's
search code was not opened. The program has been frozen since 30 December 2026. Its hashes are in
`hashes_frozen.txt` (`ex.py`, `prop.py`, `stage.py`). **Do not edit these three files**; `chunk.sh` refuses to run if
they differ.

The catalogue is every connected linear 3-graph with 10 triples on p points, as nauty incidence graphs in canonical
form, one class per line. It is regenerated from nauty, not shipped:

    nauty-genbg -c -Z1 -d1:3 -D10:3 $P 10 30:30 > cat/p$P.g6

`CATALOGUE.sha256` holds our hashes for p = 12..21. We used nauty 2.8.8 (Ubuntu 24.04 package `nauty`) and
python-sat 1.9.dev7 on Python 3.12. Another nauty version may order the classes differently; `chunk.sh` refuses a
catalogue whose hash differs from ours.

## What we have already covered (1 January 2027)

Every class on 9 to 13 points, and classes 0 to 410,936 of the 680,217 on 14 points: about 895,000 of 2,950,247.
No class survived and none was left unresolved. What remains:

| p | classes left | our mean time per class (300-class sample) | suggested K |
|---|---|---|---|
| 14 | 269,280 (indices 410,937 onward) | 0.05 s | 4 |
| 15 | 758,705 | 0.09 s | 16 |
| 16 | 565,313 | 0.11 s | 16 |
| 17 | 300,850 | 0.21 s | 16 |
| 18 | 118,946 | 0.14 s | 4 |
| 19 | 35,423 | 0.22 s | 2 |
| 20 | 7,651 | 0.07 s | 1 |
| 21 | 1,037 | 0.25 s | 1 |

That is 60 chunks of at most about 1.5 hours each on one core at our speed, about 64 core-hours in all.

## Running one chunk

    ./chunk.sh P R K        # 0 <= R < K

Chunk (P, R, K) is the class indices i >= BASE(P) with i = BASE(P) + R (mod K), where BASE(14) = 410937 and BASE(P) = 0
for P = 15..21. It runs `python3 stage.py cat/pP.g6 BASE+R K sat` (plain `python3`, not `python3 -I`: stage.py
imports `ex` and `prop` from its own folder) and writes

- `chunk_P_R_K.log`: stage.py's own output, one line per class: `index points verdict [reason] seconds [solver info]`;
- `chunk_P_R_K.head`: the program and catalogue hashes, the line count, `verdicts_sha256` (the hash of the log with the
  timing field removed), `not_excluded` (lines whose verdict is not EXCL, EXCL1 or EXCL2), and the pysat, Python and
  nauty versions.

A line with verdict SURV or UNRES would be news: please send it to us at once, with its chunk.

## What to send back, and how we check it

For every chunk: the `.head` file and the `.log` file (or a public link to the CI run that holds them as artifacts).
We then pick random indices from each chunk ourselves and recompute them here with the same program
(`python3 stage.py cat/pP.g6 i 1000000000 sat` recomputes class i alone), comparing the lines field for field apart from the
time. We also check that each log has exactly the indices its chunk defines, with no gaps or repeats.
Only chunks that pass count toward the verdict, and the public review will say which parts were run where.

`ci-example.yml` is a GitHub Actions workflow that runs one P as a matrix of K chunks. It is an example: copy it into
`.github/workflows/` of a repository of your own.
