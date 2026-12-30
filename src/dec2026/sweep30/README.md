# Searches of 30 December 2026

Exhaustive checks of graph conjectures from December 2026 arXiv papers. Each program reads graph6 from `nauty-geng` on
standard input, for example `nauty-geng -cq 10 | ./tough`. Build with `g++ -O3 -march=native -o tough tough.cpp`; every
program includes `g6.h`. The results are in `research/erdos/LOG.md`, entry of 30 December, 18:00 UTC.

| File | Conjecture | What it prints |
|---|---|---|
| `tough.cpp` | Kriesell and generalized Kriesell (arXiv 2612.38255, Conjectures A and B) | minimally t-tough graphs with minimum degree other than ceil(2t) |
| `tough_check.py` | same | independent brute-force check of a graph6 list (exact fractions) |
| `kriesell_hits.g6` | same | the 48 graphs found by `tough.cpp`, all confirmed by `tough_check.py` |
| `bisect.cpp` | arXiv 2612.27709, Question 8.7 | regular graphs with no bisection where every vertex has at least floor((d-1)/2) neighbours across |
| `qbis.cpp` | arXiv 2612.24444, Conjecture 1.6 | cubic graphs with no 2-quasi-bisection |
| `wve.cpp` | arXiv 2612.08962, Conjecture 5.5 | well-ve-covered graphs of the girth given as argument |
| `mostar.cpp` | arXiv 2612.45132, Conjecture 1.1 | the largest Mostar index and its maximisers |
| `pmat.cpp` | arXiv 2612.43547, Conjecture 1.2 | 3-connected cubic graphs with more than L_n + 2 perfect matchings, and the equality graphs |
| `trees.cpp` | arXiv 2612.35997, Conjecture 2 | graphs with fewer than n (d)_t copies of a tree with t <= 6 edges, and the smallest ratio |
