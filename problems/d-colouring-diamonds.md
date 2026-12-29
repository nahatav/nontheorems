# D-colourings: proper edge colourings with rainbow diamonds

## Statement

A *D-colouring* of a graph is a proper edge colouring in which every diamond (K₄ minus an edge) gets
five distinct colours; χ'_D(G) is the least number of colours. Conjecture 1.4 of
[arXiv 2606.06831](https://arxiv.org/abs/2606.06831) (open in google-deepmind/formal-conjectures) says that
χ'_D(G) ≤ C(Δ + 1, 2) = Δ²/2 + Δ/2 for every graph of maximum degree Δ. K_{Δ+1} attains the bound. The paper proves
the conjecture for Δ ≤ 5 and proves χ'_D ≤ 9Δ²/16 + Δ/2 in general. Checked 28 December 2026: Δ = 6 has since been
proved in Lean (Palomar PALOMAR-2026-12-07-000038, December 2026), so Δ = 7 is the first open case.

## What we checked

Two edges must get different colours exactly when they share a vertex, or they are disjoint and at
least 3 of the 4 pairs between their ends are edges (then they are opposite edges of a diamond). So χ'_D is the
chromatic number of this conflict graph on E(G). `src/colouring/dcol.c` decides by DSatur backtracking whether
C(Δ + 1, 2) colours suffice, and whether one fewer does. Graphs with at most C(Δ + 1, 2) edges colour trivially and are
skipped. A disconnected graph colours component by component, so connected graphs suffice.

Controls: `dcol exact` gives χ'_D(K_{Δ+1}) = 6, 10, 15, 21, 28 for Δ = 3, …, 7, and C₅ needs 3 = C(3, 2) colours.
`verify/check_d_colouring.py` (diamonds listed explicitly as subgraphs, then plain backtracking) recomputes χ'_D
and agrees on all 995 connected graphs to 7 vertices and all 11,117 on 8 vertices.

| n | connected graphs | with m > C(Δ+1, 2), Δ ≥ 6 | needing more than C(Δ+1, 2) |
|---|---|---|---|
| ≤ 8 | 12,112 | 19 | none |
| 9 | 261,080 | 8,784 | none |
| 10 | 11,716,571 | 1,801,243 | none |
| 11 | 1,006,700,565 | 243,888,862 | none |

The 11-vertex run was split into 8 parts. Apart from K_{Δ+1} and odd cycles, no graph needed exactly C(Δ + 1, 2) colours. Unreviewed.
