# Erdős #1111: Kawane's odd-girth-7 closure (Zenodo 10.5281/zenodo.24874859), checked 7 Dec 2026

Claim (his): in a triangle-free graph with no two anticomplete odd cycles, if the shortest odd cycle C has length
>= 7 then G[N[C]] is 3-colourable, so chi(G) <= 5; chi <= gamma_odd + 2; a CEGAR/SAT classification of circulants in
the class (n in [5,61], primes <= 97).

Checked (Claude Opus 5.5 referee seat KB2): the proof of Theorem 1 by hand; `scripts/thm1.py` (the periodic colouring
conditions for all odd g in [9,501]) and random greedy graphs of odd girth 7 and 9 (chi(G[N[C]]) = 3 in all 113;
Grötzsch control needs 4); `scripts/fcheck.py` (class membership via chordless odd cycles, with negative controls);
all 77 DRAT proofs replayed by drat-trim, three also via LRAT + cake_lpr, tampered proofs rejected (`logs/drat*`);
CNF audits of the 4- and 5-colouring files (`logs/table4_*`); all 150,890 CEGAR witness clauses re-verified against
the named circulants with three negative controls (`scripts/wit.py`, `logs/wit.log`); an independent enumeration of
circulants in the class for n = 5..33 (`scripts/circ.py`, `logs/circ_5_33.log`). Not checked: the 42.6M-candidate
search and some Table 3 SAT claims.

Note (8 Dec 2026): `logs/drat/` also holds 12 logs named erdos64_v3_* from the #64 check made the same day; the 77 #1111 replays are the other files.
