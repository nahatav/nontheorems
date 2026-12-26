# Grünbaum's conjecture on longest cycles and paths

## Statement

B. Grünbaum, 1974; as in [arXiv 2602.19669](https://arxiv.org/abs/2602.19669) and
google-deepmind/formal-conjectures, `Arxiv/2602.19669`, open. Let Γ(n; k) be the graphs on n vertices whose longest
cycle has n − k vertices and in which every induced subgraph on n − k vertices is Hamiltonian. Let Π(n; k) be the same
with longest paths and "traceable". For k = 1 these are the hypohamiltonian and hypotraceable graphs, which exist.
Grünbaum conjectured that both classes are empty for all n > k ≥ 2.

## What is known

M. Kashima, K. Ozeki and L. Zhang prove Γ(n; k) empty for n < k² + 2k + 3 and Π(n; k) empty for
n < k² + 2k + 2. For k = 2 the first open orders are therefore n = 11 (cycles) and n = 10 (paths).

## What we checked

`src/longpath/grunbaum.c` first looks, by backtracking, for a cycle (path) with more than n − k vertices,
then tests every induced subgraph on n − k vertices. A member needs minimum degree at least k + 2 (cycles) or k + 1
(paths), so only those graphs are generated. Control: with k = 1 on all graphs with 10 vertices and minimum degree 3, it
finds exactly one graph, the Petersen graph, the only hypohamiltonian graph on 10 vertices.

| class | n | graphs tested | longest cycle/path ≤ n − k | members |
|---|---|---|---|---|
| Π(n; 2) | 7–9 | 86,981 (minimum degree ≥ 3) | 4 | none |
| Π(n; 2) | **10** (first open order) | 5,203,110 (minimum degree ≥ 3) | 29 | **none** |
| Γ(n; 2) | **11** (first open order) | 187,095,836 (connected, minimum degree ≥ 4) | 283 | **none** |
| Π(n; 2) | 11 | 577,076,528 (connected, minimum degree ≥ 3) | 1,396 | none |
| Γ(n; 2) | 12 | 48,211,095,992 (connected, minimum degree ≥ 4) | 14,563 | none |

So Π(10; 2), Γ(11; 2) and Π(11; 2) are empty: both versions hold at their first open order for k = 2, and the path
version at the next, and so is Γ(12; 2). The 12-vertex run was split into 16 parts by `geng`'s res/mod option
and took about 16 hours of cloud time.
Unreviewed.
