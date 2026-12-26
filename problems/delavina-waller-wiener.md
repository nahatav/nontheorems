# The DeLaViña–Waller conjecture on Wiener index and diameter

## Statement

E. DeLaViña and B. Waller, 2008, Conjecture 7; restated in the survey by Knor, Škrekovski and Tepeh, by
Hua (Bull. Aust. Math. Soc. 2018) and by Pandey and Ravi, [arXiv 2605.24855](https://arxiv.org/abs/2605.24855),
Conjecture 1.1. If G is a connected graph with diameter d ≥ 3 on n = 2d + 1 vertices, then
W(G) ≤ W(C_{2d+1}) = n(n² − 1)/8, where W is the sum of all distances.

## What is known

### Status

Open for 18 years. Proved for 2-connected graphs (Hua 2018) and for graphs with 0, 1, 2, 3 or n − 4 cut vertices
(Pandey and Ravi 2026). So a counterexample needs between 4 and n − 5 cut vertices. No computer check of it was found
(web search, 25 December 2026).

## What we checked

### Exhaustive checks (`src/wiener/dw.c`, breadth-first search, exact integers)

| n | graphs checked | largest W with diameter (n − 1)/2 | W(C_n) |
|---|---|---|---|
| 7 | all connected | 42, by C₇ and the double star S(2, 3) | 42 |
| 9 | all connected | 90, by C₉ and one tree (H?AB?qB) | 90 |
| 11 | all 1,006,700,565 connected | 165, by C₁₁ only | 165 |
| 13 | connected, at most 20 edges | 273, by C₁₃ only; next 270 (a tree) | 273 |
| 15 | connected, at most 15 edges | 420, by C₁₅ only | 420 |

At n = 7 and 9 a tree ties the cycle, so the bound is sharp there for graphs with cut vertices too. Among trees (all trees,
`nauty-gentreeg`) the best falls short of the cycle by 0, 0, 5, 3, 14, 14, 33 and 31 for n = 7, 9, …, 21. So trees
alone cannot give a counterexample in this range, and the shortfall grows. The closest case is n = 13. For fixed n the largest W
drops as edges are added (at n = 13: 273 with at most 14 edges, 267 with 15–16, 257 with 17–18, 253 with 19–20).

### Local search

`src/wiener/dwanneal.c`: annealing over edge toggles that keep the graph connected with diameter exactly
d, from random trees of diameter d. In 20-second tests it finds the ties at n = 7 and 9 and nothing above the bound up to
n = 21. 30-minute runs at n = 13, 15 and 17 found nothing better than the best tree (differences −3, −14, −14). Longer runs at 19 to 41
vertices also stay below the bound, by more as n grows: differences −33 (n = 19), −47 (21), −72 (23), −144 (25), −187 (27),
−324 (31), −462 (33), −579 (35) and −1060 (41). Unreviewed.
