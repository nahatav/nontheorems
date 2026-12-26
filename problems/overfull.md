# Overfull conjecture (Chetwynd and Hilton, 1986)

## Statement

A graph G with Δ(G) > n/3 is Class 2 (needs Δ + 1 edge colours) only if it has an overfull subgraph H with
Δ(H) = Δ(G), meaning |V(H)| is odd and |E(H)| > Δ(H)(|V(H)| − 1)/2. Open. Proved for Δ ≥ n − 3 (Chetwynd and Hilton),
for large minimum degree and even order (Plantholt), and for Δ ≥ (1 − ε)n with n large (Shan, arXiv 2308.16808). The
Petersen graph with one vertex removed shows the bound n/3 cannot be lowered. We found no published exhaustive check of
small graphs.

## What we checked

`src/overfull/of.c`: for each graph with Δ > n/3, look for an overfull induced subgraph with the same Δ
on an odd vertex set. If there is none, the graph must be Class 1: exact DSATUR edge colouring with Δ colours (the
edges at one maximum-degree vertex pre-coloured), each colouring verified. Control: with the threshold relaxed to
Δ ≥ n/3, the Petersen graph minus a vertex is reported as a counterexample, as it should be.

| n | connected graphs with Δ > n/3 | with an overfull subgraph | Δ-colourable | counterexamples |
|---|---|---|---|---|
| ≤ 8 | 12,103 | 105 | 11,998 | 0 |
| 9 | 260,549 | 899 | 259,650 | 0 |
| 10 | 11,714,838 | 3,947 | 11,710,891 | 0 |
| 11 | 1,006,695,041 | 274,124 | 1,006,420,917 | 0 |

At 11 vertices this covers all 1,006,700,565 connected graphs, in 8 parts. Unreviewed.
