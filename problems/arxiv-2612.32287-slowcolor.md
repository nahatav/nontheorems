# Slow coloring of Ferrers rook graphs (Mahoney–Rose IV, arXiv 2612.32287, Conjectures 3.10–3.12)

## Statement

The sum-color cost equals the chromatic sum for (3.10) rook graphs K_m □ K_n, n ≥ m; (3.11) H □ K_n for every
m-vertex H and n ≥ m, both equal to m·C(n+1, 2); (3.12) every Ferrers rook graph.

## What is known

### Status

Proved by others: alvinhhh/solved-conjectures, `verify/results/slow-coloring` (24 December 2026, Lean-verified, unrefereed),
which shows equality on every induced subgraph exactly for claw-free graphs. Not ours.

## What we checked

### Our check (consistent with that proof)

`src/slowcolor/sc.cpp` computes the game value exactly (dynamic programming
over sets of uncoloured vertices, with a subset-min transform for Painter's choice) and the chromatic sum.
- It reproduces s̊(K_n) = C(n+1, 2) and every case the paper proves, including the exceptional σ values.
- 3.11 holds for all 15 graphs H on 3 or 4 vertices (n = 3, 4).
- 3.12 holds for all 898 Ferrers boards with at most 16 cells.
