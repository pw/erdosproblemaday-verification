# J. P. Samar's 75,264-step function (jsamar/erdos-min-overlap-record @49d5ca6, c1b_75264/construction.json), scored 29 Nov 2026
Three programs of ours (kronecker.py and c1b_exact.py from this bundle's scripts/, unchanged; upper_overlap_eval.py = overlap_eval.py with the
N < 2^14 guard raised to 2^22, int64-safe at N = 75,264) all give U = 4777453090833910465782899096267999/12544000000000000000000000000000000
≈ 0.38085563542999923 (Samar's stated rational), attained at one shift (|k| = 12796; sign = convention); next-best shift lower by
256431113295611/150528000000000000000000000000000 ≈ 1.70e-18; 33 shifts within 1e-15 (a float FFT cannot pick the maximum).
Side conditions (mass, 0 <= h <= 1) pass. 1.0024e-14 below his 37,632-step value (submission vfwjz3). Input not redistributed; sha256 in input_sha256.txt.
