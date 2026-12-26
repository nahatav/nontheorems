# Brouwer's Laplacian conjecture

## Statement

For every graph G with m edges and every k, the sum of the k largest Laplacian eigenvalues satisfies
$`S_k(G) \le m + \binom{k+1}{2}`$.

## What is known

Checked by computer for all graphs with at most 10 vertices (Brouwer) and at most 11 (cited in arXiv 2003.03447).
Proved for trees, unicyclic, bicyclic, threshold, regular and split graphs, for k = 1, 2, n−3, n−2, n−1, and for
k ≤ ⌊matching number / 2⌋ (arXiv 2609.12673). Equality holds exactly for threshold graphs with clique number k + 1, given
the conjecture itself (Cui and Chen, arXiv 2607.03388; the "full" form of Li and Guo, checked by them to 9 vertices).
Open in general.

## What we checked

Exhaustive search at 12 vertices (about 1.65 × 10^11 graphs) is out of reach, so `src/brouwer/anneal.c`
runs simulated annealing on edge flips for n = 12 to 30, maximising max_k (S_k − m − C(k+1, 2)). Starts alternate between
random graphs and perturbed threshold graphs, since a counterexample would most likely sit near the equality cases.
Eigenvalues: Householder reduction and QL; values checked against numpy. Any positive slack is only a candidate until
it is recomputed exactly.

| n | result |
|---|---|
| 6, 8, 10 (controls) | best slack 0 (equality graphs found), never positive |
| 12 | 2 hours, 46,783 runs, 8.6 × 10⁸ graphs evaluated: best slack exactly 0 (equality) |
| 13 | 2 hours, 49,912 runs, 9.2 × 10⁸ graphs evaluated: best slack 0 (equality) |
| 14 | 2 hours, 42,179 runs, 7.8 × 10⁸ graphs: best slack 0 |
| 16 | 2 hours, 31,029 runs, 5.8 × 10⁸ graphs: best slack 0 |
| 18 | 2 hours, 24,247 runs, 4.6 × 10⁸ graphs: best slack 0 |
| 20 | 2 hours, 19,047 runs, 3.6 × 10⁸ graphs: best slack 0 |
| 24 | 2 hours, 12,559 runs, 2.4 × 10⁸ graphs: best slack 0 |
| 30 | 2 hours, 8,252 runs, 1.6 × 10⁸ graphs: best slack 0 (an earlier run lost its summary to a buffer overflow, since fixed) |
| 40 | 2 hours, 4,191 runs, 8.2 × 10⁷ graphs: best slack 0 |

Heuristic search finding nothing is weak evidence; earlier reinforcement-learning attempts at this conjecture also found
no counterexample. Unreviewed.
