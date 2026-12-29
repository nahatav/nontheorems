# Nordhaus–Gaddum bound for normalized algebraic connectivity (small n)

## Statement

### Source

Faught, Kempton and Knudson, Appl. Math. Comput. 480 (2024) 128920, Conjecture 1, as quoted in arXiv 2612.39064v1
(23 December 2026), which proves it for n ≥ 488. Found by `nontheorems scan`.

> Every graph G of order n ≥ 5 has max{λ₂(G), λ₂(Ḡ)} ≥ 2/(n−1).

λ₂ is the second smallest eigenvalue of the normalized Laplacian D^{-1/2}LD^{-1/2}, with the D^{-1/2} entry of an isolated
vertex set to 0 (so a disconnected graph has λ₂ = 0).

### Readings

One. The open range is 5 ≤ n ≤ 487.

## What is known

Checked 28 December 2026: Proved for every n ≥ 5 by X. Meng and Z. Zhang ([arXiv 2612.41195](https://arxiv.org/abs/2612.41195), 24 December 2026), who also find the first two extremal values and the graphs attaining them.

### Published evidence

Proved for n ≥ 488, with equality exactly for K₁ ∪ K_{s,s} and K₁ ∨ 2K_s (n = 2s+1). Lower bounds 1/(n−1) for all n.
We found no report of a computation for small n.

### Prior work

25 December 2026: the source paper only.

## What we checked

| Range | Tool | Result |
|---|---|---|
| all graphs, n = 5..9 | `src/spectral/ng_normlap.py` (numpy, batched) | holds; minimum of the max equals 2/(n−1) for odd n (K₁ ∪ K_{s,s}); for n = 6, 8 it is 0.4265, 0.2959 (K₁ ∪ K_{s,s+1}) |
| all graphs, n = 10 (12,005,168) | same | holds; minimum 0.227157 (bound 0.222222) |
| all graphs within two edge flips of K₁ ∪ K_{a,b} and K₁ ∨ (K_a ∪ K_b), n ≤ 13; one flip, n ≤ 13 | `src/spectral/ng_local.py` | holds; the seeds are the minima |
| annealing over graphs, n = 11, 13 | `graphcheck --optimise` | holds (best margins −0.09, −0.12: annealing from random graphs does not reach the extremal graphs) |

## Result

Proved by others for every n ≥ 5 (Meng and Zhang, arXiv 2612.41195). Our search agrees: the conjecture holds for
n ≤ 10 exhaustively, and the exhaustive minima equal the proved extremal family.
