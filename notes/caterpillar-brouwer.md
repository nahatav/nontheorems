# A Brouwer-type inequality for uniform caterpillars

Theorem 3.2 of Alali, Rani, Mir and Nisar [1] fails for the comb on 10 vertices, the smallest uniform caterpillar
with $`\ell \ge 1`$ that it covers: the six largest distance Laplacian eigenvalues of the comb sum to 189.74, above
the bound of 181.

## Statement

A caterpillar is a tree that becomes a path, its spine, when the leaves are removed. It is uniform if every internal
vertex of the spine has exactly $`\ell`$ leaves. Theorem 3.2 of [1] says that a uniform caterpillar $`G`$ of order
$`n`$ and diameter at least six satisfies, for every $`1 \le r \le n-1`$,

```math
U_r(G) \;\le\; W(G) + \binom{r+2}{3},
```

where $`U_r`$ is the sum of the $`r`$ largest eigenvalues of the distance Laplacian $`\mathrm{diag}(\mathrm{Tr}) - D`$
[2] ($`D`$ is the distance matrix and $`\mathrm{Tr}`$ the vector of its row sums) and $`W`$ is the Wiener index, the
sum of all distances.

## Counterexample

<p align="center">
  <img src="figures/caterpillar-comb.png" width="460" alt="The comb on 10 vertices: a spine of five vertices with one leaf at each">
  <br>
  <sub>Figure 1. The comb on 10 vertices. Spine vertices are black, leaves blue.</sub>
</p>

Claim 1. The comb on 10 vertices, a path on five vertices with one leaf at each, is a uniform caterpillar with
$`\ell = 1`$, order 10 and diameter 6. Its Wiener index is 125, and $`U_r > W + \binom{r+2}{3}`$ for $`r = 5, 6, 7`$,
as Table 1 shows. So it breaks Theorem 3.2.

<p align="center"><sub>Table 1. The comb against the bound of Theorem 3.2.</sub></p>

| $`r`$ | $`U_r`$ | $`W + \binom{r+2}{3}`$ | gap |
|---:|---:|---:|---:|
| 5 | 162.57 | 160 | 2.57 |
| 6 | 189.74 | 181 | 8.74 |
| 7 | 211.57 | 209 | 2.57 |

The six largest eigenvalues are 41.50, 34.36, 31.04, 28.48, 27.20 and 27.16.

## Further examples

With one leaf per spine vertex, the theorem fails for spines of 5 to 9 vertices and holds from 10 on.

<p align="center"><sub>Table 2. Uniform caterpillars with one leaf per spine vertex that break Theorem 3.2.</sub></p>

| spine vertices | order $`n`$ | diameter | worst $`r`$ | gap |
|---:|---:|---:|---:|---:|
| 5 | 10 | 6 | 6 | 8.74 |
| 6 | 12 | 7 | 7 | 10.11 |
| 7 | 14 | 8 | 8 | 9.32 |
| 8 | 16 | 9 | 9 | 5.45 |
| 9 | 18 | 10 | 11 | 1.89 |

The definition leaves the two end vertices of the spine free. We tried every uniform caterpillar of diameter at least
six with $`\ell = 1`$ to 4, a spine of up to 15 vertices and up to 4 leaves at each end: 489 different trees. Of these,
16 fail, all with $`\ell = 1`$ and a spine of 5 to 9 vertices. If $`\ell = 0`$ is allowed, the caterpillar is a path,
and every path on 7 to 25 vertices fails, by a gap that grows with $`n`$. The full search record is on the
[problem page](../problems/distance-laplacian-brouwer.md).

## Remarks

The last step of the proof says "for sufficiently large n", so the argument covers only large caterpillars, while the
statement covers every diameter from six. The failures stop once the caterpillar grows (a spine of 10 or more
vertices, or two or more leaves per spine vertex), which fits that reading. A version for $`n`$ large enough, or for
$`\ell \ge 2`$, may well be true: we found no failure there.

## How to check

The short script below needs only Python and numpy. It builds the comb, computes all distances, and prints
$`U_r`$, the bound and the gap for $`r = 5, 6, 7`$.

```python
import numpy as np
edges = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]
n = 10
D = np.full((n, n), np.inf); np.fill_diagonal(D, 0)
for u, v in edges: D[u, v] = D[v, u] = 1
for k in range(n): D = np.minimum(D, D[:, [k]] + D[[k], :])     # all distances
W = D.sum() / 2                                                    # Wiener index, 125
ev = np.sort(np.linalg.eigvalsh(np.diag(D.sum(1)) - D))[::-1]      # distance Laplacian
for r in (5, 6, 7):
    bound = W + r * (r + 1) * (r + 2) / 6
    print(r, round(ev[:r].sum(), 3), bound, round(ev[:r].sum() - bound, 3))
```

For a proof rather than a floating-point check, the repository's script computes each integer characteristic
polynomial exactly, isolates every root in a rational interval, and compares the certified lower bound for $`U_r`$
with the bound:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_dl_brouwer.py
```

<details><summary>The comb as an edge list and in graph6</summary>

Spine 0–1, 1–2, 2–3, 3–4; leaves 0–5, 1–6, 2–7, 3–8, 4–9 (the labels in Figure 1). In graph6: `IhEA@?OA?`.
</details>

Not yet reviewed.

## References

1. A. S. Alali, K. Rani, S. A. Mir and J. Nisar, *On a spectral concentration in Brouwer-type conjecture for a uniform
   caterpillar graphs*, AIMS Mathematics 11(5) (2026) 15199–15214,
   [doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625).
2. M. Aouchiche and P. Hansen, *Two Laplacians for the distance matrix of a graph*, Linear Algebra Appl. 439 (2013)
   21–33.
