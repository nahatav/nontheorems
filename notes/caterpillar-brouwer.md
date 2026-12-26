# A counterexample to a Brouwer-type theorem for uniform caterpillars

<sub>Valmik Nahata · nontheorems · December 2026 · checked by computer, not yet reviewed</sub>

> The comb on 10 vertices breaks Theorem 3.2 of Alali, Rani, Mir and Nisar (AIMS Mathematics, 2026): its six largest
> distance Laplacian eigenvalues sum to 189.735…, while the theorem bounds the sum by 181.

## Statement

A caterpillar is a tree that becomes a path, its spine, when the leaves are removed. It is uniform if every internal
vertex of the spine has exactly $`\ell`$ leaves. Theorem 3.2 of [1] says that a uniform caterpillar $`G`$ of order
$`n`$ and diameter at least six satisfies, for every $`1 \le r \le n-1`$,

```math
U_r(G) \;\le\; W(G) + \binom{r+2}{3},
```

where $`U_r`$ is the sum of the $`r`$ largest eigenvalues of the distance Laplacian [2] $`\mathrm{diag}(\mathrm{Tr}) - D`$
($`D`$ is the distance matrix and $`\mathrm{Tr}`$ the vector of its row sums) and $`W`$ is the Wiener index, the sum
of all distances. This is the distance Laplacian analogue of Brouwer's conjecture.

## Counterexample

<p align="center">
  <img src="figures/caterpillar-comb.png" width="520" alt="The comb on 10 vertices: a spine of five vertices with one leaf at each">
</p>
<p align="center"><sub>Figure 1. The comb on 10 vertices. Spine vertices in black, leaves in blue.</sub></p>

The comb has a spine of five vertices with one leaf at each. Every internal spine vertex has one leaf, so it is a
uniform caterpillar with $`\ell = 1`$, and its longest path (leaf, spine, leaf) has 6 edges, so its diameter is 6.
It is the smallest uniform caterpillar with $`\ell \ge 1`$ that the theorem covers.

<p align="center"><sub>Table 1. The comb against the bound at r = 6.</sub></p>

| quantity | value |
|---|---|
| Wiener index $`W`$ | 125 |
| six largest distance Laplacian eigenvalues | 41.50, 34.36, 31.04, 28.48, 27.20, 27.16 |
| $`U_6`$ | 189.735… |
| bound $`W + \binom{8}{3}`$ | 181 |
| excess | 8.74 |

The bound also fails at $`r = 5`$ and $`r = 7`$, each by 2.57.

## Further examples

<p align="center">
  <img src="figures/caterpillar-margin.png" width="640" alt="Largest excess over the bound against the number of spine vertices, for one leaf per spine vertex">
</p>
<p align="center"><sub>Figure 2. The largest excess over the bound, over all r, for caterpillars with one leaf on every
spine vertex. Red points break the theorem. With two leaves per spine vertex every value is below −22.</sub></p>

With one leaf per spine vertex the theorem fails for spines of 5 to 9 vertices and then holds:

<p align="center"><sub>Table 2. Caterpillars with one leaf per spine vertex that break the theorem.</sub></p>

| spine vertices | order $`n`$ | diameter | worst $`r`$ | excess |
|---|---|---|---|---|
| 5 | 10 | 6 | 6 | 8.74 |
| 6 | 12 | 7 | 7 | 10.11 |
| 7 | 14 | 8 | 8 | 9.32 |
| 8 | 16 | 9 | 9 | 5.45 |
| 9 | 18 | 10 | 11 | 1.89 |

The definition leaves the two end vertices of the spine free. We tried every uniform caterpillar of diameter at least
six with $`\ell = 1`$ to 4, a spine of up to 15 vertices and up to 4 leaves at each end: 489 different trees. Of these,
16 fail, all with $`\ell = 1`$ and a spine of 5 to 9 vertices. If $`\ell = 0`$ is allowed, the caterpillar is a path,
and every path on 7 to 25 vertices fails, by a margin that grows with $`n`$.

## Remarks

The last step of the proof in [1] says "for sufficiently large n", so the argument covers only large caterpillars,
while the statement covers every diameter from six. The failures stop once the caterpillar grows (a spine of 10 or
more vertices, or two or more leaves per spine vertex), which fits that reading. A version for $`n`$ large enough, or
for $`\ell \ge 2`$, may well be true: we found no failure there.

## How to check

The failures are proved, not estimated. The script computes each integer characteristic polynomial exactly, isolates
every root in a rational interval, and compares the certified lower bound for $`U_r`$ with the bound.

```
python verify/check_dl_brouwer.py
```

<details><summary>The comb as an edge list and in graph6</summary>

Spine 0–1, 1–2, 2–3, 3–4; leaves 0–5, 1–6, 2–7, 3–8, 4–9 (the labels in Figure 1). In graph6: `IhEA@?OA?`.
</details>

## References

1. A. S. Alali, K. Rani, S. A. Mir and J. Nisar, *On a spectral concentration in Brouwer-type conjecture for a uniform
   caterpillar graphs*, AIMS Mathematics 11(5) (2026) 15199–15214,
   [doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625).
2. M. Aouchiche and P. Hansen, *Two Laplacians for the distance matrix of a graph*, Linear Algebra Appl. 439 (2013)
   21–33.
