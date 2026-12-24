Classical optima in Bolduc and Jennings's coloring game beyond the binary case of Ambainis et al.
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice.
The bibliography is included in note.tex.

Theorem 1 gives the classical value. The linked Lean declaration covers
0 < p < 2/(m+2). The full range, Corollaries 2 through 6, Theorem 7
and Corollary 8 have written proofs. The finite checks concern the
classical value, its threshold and the form of nonsynchronous optima.

Optional numerical checks require Python 3.9 or newer. Run python3 check.py
with assertions enabled. For 2 <= m < n <= 5 the program enumerates every
ordered pair of response tables and counts diagonal wins and off-diagonal
losses. It compares exact affine scores at their nonnegative intersections,
even breakpoints through 2n, the proposed threshold, intervening midpoints
and one point beyond the last breakpoint. For 2 <= m < n <= 100 it compares
the closed threshold with every feasible block size below n. The ceiling
of the smaller root uses integer square root and integer ceiling division.
Expected totals are 1115530 table pairs and 4851 thresholds.

For positive t the checker also rules out any maximizing nonsynchronous
pair that lacks two reserved colors or a balanced common block.

