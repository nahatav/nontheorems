# Liu–Sun–Das: even-order minimizer of λ₂(G) + λ₂(Ḡ) (normalized Laplacian)

## Statement

### Source

P. Liu, S. Sun, K. C. Das, *A Sharp Nordhaus–Gaddum–type Lower Bound for the Normalized Algebraic Connectivity of
a Graph*, arXiv 2612.32121v1 (19 Dec 2026), Conjecture 5.1: for every s ≥ 1, the graph K₁ ∨ (K_s ∪ K_{s+1}) uniquely minimizes
λ₂(G) + λ₂(Ḡ) over all connected graphs of order n = 2s + 2. (λ₂ is the second smallest normalized Laplacian eigenvalue.)
The paper proves the odd-order case (minimum 2/(n − 1)). It reports no computer search.

## What is known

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
