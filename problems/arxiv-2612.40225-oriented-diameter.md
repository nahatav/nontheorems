# Oriented diameter of Hamiltonian graphs with given minimum degree (arXiv 2612.40225, Section 6)

## Statement

"For every simple Hamiltonian graph G of order n and minimum degree δ, od(G) ≤ ⌊3n/(δ+1)⌋", where od(G)
is the least diameter of a strong orientation. Stated as a conjecture in Section 6 of arXiv 2612.40225 (December 2026).
The paper proves the cubic case (od ≤ ⌊3n/4⌋ for bridgeless cubic graphs, sharp for every even n) and the Hamiltonian
subcubic case (od ≤ ⌊(3n+h)/4⌋, h the number of degree-2 vertices). Its sharpness family, a cyclic chain of k copies of
K_{δ+1} minus an edge, has od = 3k − 1 against the bound 3k. The general bound 3n/(δ+1) + C is proved with C = 10^17
(Ai, Chen, Feng, arXiv 2611.03169). For δ = 2 the statement is trivial (orient the Hamilton cycle).

Prior-work search (25 December 2026; arXiv, web): no computation of small cases found.

## What we checked

`src/orientdiam/heur.c` reads every connected graph with δ ≥ 3 (nauty `geng -c -d3`) and looks for a strong orientation of
diameter at most B = ⌊3n/(δ+1)⌋, by local search from a DFS orientation. A graph it cannot settle, and that has no bridge
(a Hamiltonian graph has none), goes to `src/orientdiam/exact.py`: a SAT encoding of "distance at most D between every
ordered pair" solved by CaDiCaL, with each satisfying orientation decoded and its diameter recomputed by BFS, and a
Hamiltonicity test. Control: the SAT check gives od(Petersen) = 6, the known value.

| n | graphs with δ ≥ 3 | left by the heuristic | result |
|---|---|---|---|
| 4–8 | 2,762 | 1 (a bridge) | holds |
| 9 | 84,242 | 7 (each has a bridge) | holds |
| 10 | 5,203,110 | 1: `ICQRD_kQ_`, cubic and Hamiltonian, od = 7 = B (sharp, as the cubic theorem predicts) | holds |
| 11 | 577,076,528 | 1,170, each with a bridge (so not Hamiltonian) | holds |

Regular graphs, which include the paper's tight family:

| graphs | counts | left by the heuristic |
|---|---|---|
| 4-regular, n = 12, 13, 14, 15 | 1,544, 10,778, 88,168, 805,491 | none |
| 5-regular, n = 10, 12, 14 | 60, 7,848, 3,459,383 | 1 at n = 14, with a bridge |

So no counterexample with δ ≥ 3 on 11 or fewer vertices; Hamiltonicity was only needed for the graphs left open.

An earlier, independent program, `src/orient/odiam.py`, tests only Hamiltonian graphs and settles each with an exact SAT
check (an orientation with every directed distance at most B), optionally after a local-search prefilter. It covers every
connected graph with δ ≥ 3 to 9 vertices (84,242 at n = 9) and the 1,249,972 with δ ≥ 4 at 10 vertices, with and without
the prefilter, and agrees. Its own controls: od(K₄) = 3, od(K₅) = 2, od(C₆) = 5, od(Petersen) = 6, od(K₃,₃) = 3.

### Larger structured graphs

`src/orientdiam/families.py` computes the exact oriented diameter (the same SAT encoding, every answer rechecked by BFS)
of two chain families up to 26 vertices, with minimum degree d = 3, 4, 5. Cyclic chains are the paper's tight family:
k copies of K_{d+1} minus an edge, joined in a ring. Linear chains put k blocks of d+1 vertices in a row, joined by two
edges between neighbours, so a Hamilton cycle runs out along one side and back along the other. All are d-regular and
Hamiltonian.

| family | d = 3 | d = 4 | d = 5 |
|---|---|---|---|
| cyclic, od against B | 9/9, 12/12, 15/15 (k = 3, 4, 5) | 8/9, 11/12 (k = 3, 4) | 8/9, 11/12 (k = 3, 4) |
| linear, od against B | 6/6, 7/9, 9/12, 11/15, 13/18 (k = 2 to 6) | 5/6, 7/9, 9/12, 11/15 (k = 2 to 5) | 5/6, 7/9, 9/12 (k = 2 to 4) |

For d = 3 the cyclic chain meets the bound exactly, as the paper's cubic theorem allows; for d = 4 and 5 it falls one
short, as the paper says. Linear chains fall further short as k grows, about 2 per block against 3.

The tight graphs were then perturbed: every degree-preserving 2-switch (replace edges ab, cd by ac, bd) of the cyclic
chains with d = 4 (k = 3, 4) and d = 5 (k = 3, 4), 5,451 graphs in all. Every switch that pushes the oriented diameter
above B disconnects the graph (18 of them), and no switch reaches B. No counterexample.

