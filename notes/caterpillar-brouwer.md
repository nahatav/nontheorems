# A Brouwer-type inequality for uniform caterpillars

## Statement

From A. S. Alali, K. Rani, S. A. Mir and J. Nisar, *On a spectral concentration in Brouwer-type conjecture for a uniform
caterpillar graphs*, AIMS Mathematics 11(5) (2026) 15199–15214,
[doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625), Theorem 3.2.

A caterpillar is a tree that becomes a path, its spine, when the leaves are removed. It is uniform if every internal
vertex of the spine has exactly $`\ell`$ leaves. The theorem says that a uniform caterpillar $`G`$ of order $`n`$ and
diameter at least six satisfies, for every $`1 \le r \le n-1`$,

```math
U_r(G) \;\le\; W(G) + \binom{r+2}{3},
```

where $`U_r`$ is the sum of the $`r`$ largest eigenvalues of the distance Laplacian $`\mathrm{diag}(\mathrm{Tr}) - D`$
($`D`$ is the distance matrix and $`\mathrm{Tr}`$ the vector of row sums) and $`W`$ is the Wiener index, the sum of
all distances.

## Counterexample

<img src="figures/caterpillar-comb.png" width="460" alt="The comb on 10 vertices: a spine of five vertices with one leaf at each">

The comb on 10 vertices: a spine of five vertices with one leaf hanging from each. Every internal spine vertex has one
leaf, so it is a uniform caterpillar with $`\ell = 1`$, and the longest path (leaf, spine, leaf) has 6 edges.

| | value |
|---|---|
| Wiener index $`W`$ | 125 |
| six largest distance Laplacian eigenvalues | 41.50, 34.36, 31.04, 28.48, 27.20, 27.16 |
| $`U_6`$ | 189.735… |
| bound $`W + \binom{8}{3}`$ | 181 |

So $`U_6`$ exceeds the bound by 8.74. The bound also fails at $`r = 5`$ (by 2.57) and $`r = 7`$ (by 2.57), and the
theorem fails for the very first graph it covers.

## Further examples

With one leaf per spine vertex, the failures continue up to a spine of 9 vertices and then stop:

| spine vertices | order $`n`$ | diameter | worst $`r`$ | $`U_r - W - \binom{r+2}{3}`$ |
|---|---|---|---|---|
| 5 | 10 | 6 | 6 | 8.74 |
| 6 | 12 | 7 | 7 | 10.11 |
| 7 | 14 | 8 | 8 | 9.32 |
| 8 | 16 | 9 | 9 | 5.45 |
| 9 | 18 | 10 | 11 | 1.89 |

The definition leaves the two end vertices of the spine free. We tried every uniform caterpillar of diameter at least
six with $`\ell = 1`$ to 4, a spine of up to 15 vertices and up to 4 leaves at each end: 489 different trees. Of these,
16 fail, all with $`\ell = 1`$ and a spine of 5 to 9 vertices. Nothing fails with $`\ell = 2`$, 3 or 4, or with a
longer spine. If $`\ell = 0`$ is allowed, the caterpillar is a path, and every path on 7 to 25 vertices fails, by a
margin that grows with $`n`$.

## Remarks

The last step of the proof says "for sufficiently large n", so the argument only covers large caterpillars, while
the statement covers every diameter from six. The failures stop where $`n`$ grows (a spine of 10 or more vertices, or
two or more leaves per spine vertex), which fits that reading. A version that asks for $`n`$ large enough, or for
$`\ell \ge 2`$, may well be true: we found no failure there.

## How to check

The failures are proved, not estimated: the script computes each integer characteristic polynomial exactly, isolates
every root in a rational interval, and compares the certified lower bound for $`U_r`$ with the bound.

```
python verify/check_dl_brouwer.py
```

<details><summary>The comb as an edge list and in graph6</summary>

Spine 0–1, 1–2, 2–3, 3–4; leaves 0–5, 1–6, 2–7, 3–8, 4–9 (the labels in the picture). In graph6: `IhEA@?OA?`.
</details>

Not yet reviewed.
