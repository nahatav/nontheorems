# Brouwer-type bounds for distance Laplacians

## Conjecture

From A. Alhevaz, M. Baghipur, H. A. Ganie and S. Pirzada, *Brouwer type conjecture for the eigenvalues of distance
signless Laplacian matrix of a graph*, Linear Multilinear Algebra 69 (2021) 2423–2440,
[doi:10.1080/03081087.2019.1679074](https://doi.org/10.1080/03081087.2019.1679074). As stated in U. Mushtaq, S. Pirzada
and S. Khan, Rev. Un. Mat. Argentina 69 (2026), [doi:10.33044/revuma.5147](https://doi.org/10.33044/revuma.5147): if
$`G`$ is a connected graph of order $`n`$ that is not a path, then for $`k = 2, \dots, n`$

```math
M_k(G) \;\le\; W(G) + \binom{k+2}{3},
```

where $`M_k`$ is the sum of the $`k`$ largest eigenvalues of the distance signless Laplacian
$`\operatorname{diag}(\mathrm{Tr}) + D`$ and $`W`$ is the Wiener index.

## Counterexample

Take a path on 5 vertices and add one leaf at its second-to-last vertex (a tree on 6 vertices, diameter 4). Then
$`W = 32`$, so the bound at $`k = 3`$ is $`32 + 10 = 42`$, but $`M_3 > 43.5`$.

**How many.** Every connected graph that is not a path: none fails on 4 or 5 vertices; 6 fail on 6 vertices (2 of them
trees), 16 on 7, 61 on 8 and 231 on 9. All have diameter at least 4 and fail at a middle $`k`$, never at
$`k = n-1`$ or $`n`$, which the paper proves.

## The distance Laplacian version

The same papers state the analogue for the distance Laplacian $`\operatorname{diag}(\mathrm{Tr}) - D`$, due to Zhou,
Wang and Chai (Comput. Appl. Math. 2025): $`U_r(G) \le W(G) + \binom{r+2}{3}`$. As quoted there, the path $`P_4`$
fails at $`r = 2`$. Its distance Laplacian spectrum is $`0, 6, 7 \pm \sqrt5`$, so $`U_2 = 13 + \sqrt5 > 10 + 4`$.
We have not read the 2025 paper itself, which may state conditions that exclude such graphs.

## Checks

Exact: integer characteristic polynomials and rational intervals around every root. The counts come from a search of
all connected graphs with up to 9 vertices.

```
python verify/check_dl_brouwer.py
```

<details><summary>The six 6-vertex graphs, in graph6</summary>

`E?qo` (the tree above), `ECR_` (tree), `ECZ_`, `ECZO`, `ECZG`, `EQj_`
</details>

Not yet reviewed.
