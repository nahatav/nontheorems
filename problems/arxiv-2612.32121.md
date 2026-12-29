# Liu–Sun–Das: even-order minimizer of λ₂(G) + λ₂(Ḡ) (normalized Laplacian)

## Statement

### Source

P. Liu, S. Sun, K. C. Das, *A Sharp Nordhaus–Gaddum–type Lower Bound for the Normalized Algebraic Connectivity of
a Graph*, arXiv 2612.32121v1 (19 Dec 2026), Conjecture 5.1: for every s ≥ 1, the graph K₁ ∨ (K_s ∪ K_{s+1}) uniquely minimizes
λ₂(G) + λ₂(Ḡ) over all connected graphs of order n = 2s + 2. (λ₂ is the second smallest normalized Laplacian eigenvalue.)
The paper proves the odd-order case (minimum 2/(n − 1)). It reports no computer search.

## What is known

Checked 28 December 2026: Proved by X. Meng and Z. Zhang ([arXiv 2612.41195](https://arxiv.org/abs/2612.41195), 24 December 2026): for even n ≥ 4, K1 ∨ (K_s ∪ K_{s+1}) is the unique minimiser among connected graphs.

### Prior work

`priorwork` (arXiv, OEIS, GitHub code and issues), 25 Dec 2026: nothing. Related: arXiv 2612.39064 (our FKK
notes) cites this paper.

## What we checked

`src/spectral/ng_sum.py`, all connected graphs from `geng -c` (floating point; any candidate would need exact confirmation).

| n | connected graphs | minimum | attained by |
|---|---|---|---|
| 4 | 6 | 0.7712864461 | only the conjectured graph |
| 6 | 112 | 0.4264852943 | only the conjectured graph |
| 8 | 11,117 | 0.2959008649 | only the conjectured graph |
| 10 | 11,716,571 | 0.2271574323 | only the conjectured graph |

These minima equal the even-order minima of max{λ₂(G), λ₂(Ḡ)} found in the FKK search, at the same graphs.

### Larger even orders, 12 to 20

`src/spectral/ng_sum_structured.py` (floating point). Three searches, none below the conjectured graph:

| n | conjectured value | best join K_t ∨ (union of cliques) | best of the one- and two-edge changes | annealing, 12 runs of 40,000 steps |
|---|---|---|---|---|
| 12 | 0.1845722420 | 0.2000000000 | 0.1890655715 (2,211 graphs) | reaches the conjectured value, never below |
| 14 | 0.1555365324 | 0.1666666667 | 0.1583570241 (4,186) | same |
| 16 | 0.1344443562 | 0.1428571429 | 0.1363327719 (7,260) | same |
| 18 | 0.1184159569 | 0.1247620122 | 0.1197430244 (11,781) | best 0.1184159569, at the complement of the conjectured graph |
| 20 | 0.1058171575 | 0.1103611774 | 0.1067856446 (18,145) | not run |

The joins cover every t and every partition of the other n − t vertices into at least two cliques. The edge changes are
every connected graph one or two edge flips away from K₁ ∨ (K_s ∪ K_{s+1}); none ties with it, so it is a strict local
minimum there. Annealing started half the runs from random graphs and half from perturbed copies of the conjectured
graph; when it ends at the minimum value it is at the conjectured graph or its complement, which gives the same sum.

