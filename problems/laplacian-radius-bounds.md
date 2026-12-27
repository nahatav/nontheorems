# Upper bounds on the Laplacian spectral radius from local degrees: Bounds 44 and 46

## Statement

### Source

V. Brankov, P. Hansen and D. Stevanović, *Automated conjectures on upper bounds for the largest Laplacian
eigenvalue of graphs*, Linear Algebra Appl. 414 (2006), generated 68 candidate bounds of the form
μ(G) ≤ max f(d, m) over vertices or over edges, where μ is the largest Laplacian eigenvalue, d a degree and m the
average degree of the neighbours. Numbering as in [arXiv 2403.18429](https://arxiv.org/abs/2403.18429), Appendix B.

## What is known

### Status (web search, 25 December 2026)

| Bounds | Status | By |
|---|---|---|
| 30 bounds | refuted | Ghebleh, Al-Yakoob, Kanso and Stevanović, [arXiv 2403.18429](https://arxiv.org/abs/2403.18429) (reinforcement learning, subquartic graphs on 12 vertices) |
| 45, 48 | refuted | Taieb, Roucairol, Cazenave and Harutyunyan, LION 2025 (Monte Carlo search) |
| 1, 4–10, 12, 14, 16, 23, 25–27, 33–35, 37–39, 42 | proved | Damnjanović, Ha and Stevanović, [arXiv 2606.14550](https://arxiv.org/abs/2606.14550), Theorem 1.1 |
| 11, 13, 18–22, 24, 30, 40, 47, 56 | refuted | the same paper (equitable partitions) |
| **44, 46** | **open** | |

The two open bounds, with d_i, m_i the data at one end of an edge and d_j, m_j at the other:

- Bound 44: μ ≤ max over edges of 2 + √(2((d_i − 1)² + (d_j − 1)² + m_i m_j − d_i d_j)).
- Bound 46: μ ≤ max over edges of 2 + √(2(d_i² + d_j²) − 16 d_i d_j/(m_i + m_j) + 4).

## What we checked

1. *Every connected graph* (`src/laplacian/bhs.c`, all 68 bounds, exact eigenvalues; the eigenvalue is skipped when every
   bound is at least max(d_u + d_v), which is an upper bound for μ). These runs also test the 22 proofs of 2606.14550,
   since any failure of a proved bound would mean a wrong proof.

   | Graphs | Bounds 44 and 46 | The 22 proved bounds | Refuted bounds |
   |---|---|---|---|
   | all connected, to 9 vertices | hold | hold | hold (as in 2006) |
   | all 11,716,571 connected on 10 vertices | hold; smallest slack 0.0226 (44) and 0.0971 (46) | hold | 21 of them already fail |
   | all 1,006,700,565 connected on 11 vertices | hold; smallest slack 0.0461 (44) and 0.1228 (46) | hold | 24 of them fail |
   | all 6,800,637 connected on 12 vertices with maximum degree at most 4 | hold; smallest slack 0.0430 (44) and 0.0521 (46) | hold | 27 of them fail |

   At 10 vertices, bounds 29, 36, 41, 43, 49, 50, 52–55 and 57–67 fail, with margins from 0.0022 to over 0.2 (48
   graphs, rechecked with numpy). Since nothing fails at 9, these are the smallest counterexamples to those 21 bounds;
   the published ones have 12 or more vertices. Bounds 15, 31 and 68 fail first at 11 vertices. On the graphs with 12 vertices
   and maximum degree at most 4, where the 2024 paper's graph SQ* breaks 23 bounds, 27 bounds fail. Five of them, 2, 3,
   17, 28 and 32, hold on every graph with at most 11 vertices.
2. *Equitable partitions* (`src/laplacian/eqp.c`). If each vertex of class i has B[i][j] neighbours in class j, the
   largest eigenvalue of diag(d) − B is a Laplacian eigenvalue, so it is a lower bound for μ, while every bound depends only
   on the class data. When the pattern of B is a tree, suitable class sizes always exist, so this searches graphs of any
   size at once. As a control it rediscovers in seconds counterexamples to 30 of the refuted bounds, including 11, 40 and
   56 from 2606.14550 and 48 from Taieb et al.

| Partitions | Tried | Bound 44 | Bound 46 |
|---|---|---|---|
| 2 classes, entries ≤ 80 | 41,990,400 | holds | holds |
| 3 classes in a path, entries ≤ 16 | 321,978,368 | holds | holds |
| 3 classes in a triangle, entries ≤ 12 | 56,471,688 | holds (smallest margin 0.7%) | holds (3.4%) |
| 4 classes in a path, entries ≤ 8 | 1,719,926,784 | holds | holds |
| 4 classes in a star, entries ≤ 8 | 1,719,926,784 | holds | holds |
| 3 to 5 classes, entries up to 200, local search | | reaches equality only | reaches equality only |

None of the 22 proved bounds is violated in any run, a check on both the code and the proofs. In each case the bounds hold, with equality only for biregular bipartite quotients, where every bound in the list is
tight by construction (or, for the triangle, stay at least 0.7% below). The larger runs also rediscover 13, 17–22, 24,
30 and 45, so 43 of the 44 bounds refuted by 2026 come out of this search; only 47 does not.

3. *Annealing beyond the exhaustive range* (`src/laplacian/lanneal.c`): edge toggles on connected graphs, maximising
   (μ − bound)/μ. As a control it finds counterexamples to Bounds 36 and 54 at 12 vertices within 15 seconds. For Bounds
   44 and 46 at 16 vertices it reaches equality (biregular bipartite graphs) but never exceeds it. Ninety-minute runs on
   Colab, about 4 × 10⁸ evaluations per bound, reach equality at 14, 18, 20 and 24 vertices (and 30 for Bound 46) and never
   exceed it; at 30 and 40 vertices the best found stays below the bound.

### A note on Bound 48

As printed in the 2024 appendix, Bound 48 already fails for the path P₃: μ(P₃) = 3, while the
bound is 10/(2 + √2) ≈ 2.93. So the appendix may differ from the 2006 original there. It is refuted either way.
Unreviewed.
