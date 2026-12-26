# Oriented diameter of Hamiltonian graphs with minimum degree delta

## Statement

### Source

arXiv 2612.40225v1 (Chang, Dankelmann, Mafunda, Zhang, 24 December 2026), Section 6, the unnumbered final Conjecture.
Found by `python -m nontheorems scan` on the 200 newest math.CO papers.

> For every simple Hamiltonian graph G of order n and minimum degree δ, od(G) ≤ ⌊3n/(δ+1)⌋.

od(G) is the least diameter of a strong orientation of G.

### Readings

One. "Hamiltonian" implies 2-edge-connected, so a strong orientation exists (Robbins).

## What is known

### Published evidence

The paper proves the cubic case (Theorem 1.1, ⌊3n/4⌋, tight) and the Hamiltonian subcubic case
(Theorem 1.2, ⌊(3n+h)/4⌋). For δ ≥ 4 a cyclic chain of copies of K_{δ+1} minus an edge has od 3k − 1 with n = k(δ+1),
so the bound would be tight up to one. No computation is reported for δ ≥ 4 or for non-cubic graphs with δ = 3.
The known general bound for bridgeless graphs is 3n/(δ+1) + C (Ai, Chen and Feng, with C = 10^17).

### Prior work

25 December 2026: arXiv API, OEIS and GitHub (code and issues) via `nontheorems priorwork`; nothing.

## What we checked

### Attempts

The bound is ≥ n − 1 when δ ≤ 2, and every strong digraph has diameter ≤ n − 1, so only δ ≥ 3 matters. The least slack
is at small n, where the floor and the "+C" of the general theorem matter most (K4: od 3, bound 3).

| Range | Tool | Result |
|---|---|---|
| all connected graphs with δ ≥ 3, n ≤ 9 (84,242 at n = 9), Hamiltonian ones tested | `src/orient/odiam.py` (exact SAT: an orientation with all directed distances ≤ B) | holds |
| same, rerun with a local-search prefilter (SAT only when the search fails) | same | holds; agrees |
| n = 10, δ ≥ 4 (1,249,972 graphs) | same | holds |
| n = 11, δ ≥ 6 (868,311 graphs) | same | queued |

Checks of the tool: od(K4) = 3, od(K5) = 2, od(C6) = 5, od(Petersen) = 6, od(K3,3) = 3, all known values.

## Result

Open; holds for n ≤ 9.
