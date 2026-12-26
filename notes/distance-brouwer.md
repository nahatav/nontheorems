# Brouwer-type bounds for distance Laplacians

## Conjecture

From A. Alhevaz, M. Baghipur, H. A. Ganie and S. Pirzada, *Brouwer type conjecture for the eigenvalues of distance
signless Laplacian matrix of a graph*, Linear Multilinear Algebra 69 (2021) 2423–2440,
[doi:10.1080/03081087.2019.1679074](https://doi.org/10.1080/03081087.2019.1679074), as stated in U. Mushtaq,
S. Pirzada and S. Khan, Rev. Un. Mat. Argentina 69 (2026),
[doi:10.33044/revuma.5147](https://doi.org/10.33044/revuma.5147). If $`G`$ is a connected graph of order $`n`$ that
is not a path, then for $`k = 2, \dots, n`$

```math
M_k(G) \;\le\; W(G) + \binom{k+2}{3},
```

where $`M_k`$ is the sum of the $`k`$ largest eigenvalues of the distance signless Laplacian
$`\mathrm{diag}(\mathrm{Tr}) + D`$ ($`D`$ is the distance matrix and $`\mathrm{Tr}`$ its row sums) and $`W`$ is the
Wiener index, the sum of all distances.

## Counterexample

<img src="figures/distance-brouwer-tree.png" width="420" alt="A path on five vertices with one extra leaf at its second-to-last vertex">

A path on five vertices with one extra leaf at its second-to-last vertex: a tree on 6 vertices with diameter 4.

| | value |
|---|---|
| Wiener index $`W`$ | 32 |
| distance signless Laplacian eigenvalues | 22.80, 10.72, 10.00, 8.31, 7.11, 5.06 |
| $`M_3`$ | 43.52… |
| bound $`W + \binom{5}{3}`$ | 42 |

So $`M_3`$ exceeds the bound by 1.52. The bound holds at every other $`k`$ for this tree.

## How many

Among all connected graphs that are not paths:

| vertices | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| graphs that fail | 0 | 0 | 6 | 16 | 61 | 231 |

Two of the six on 6 vertices are trees. Every failure has diameter at least 4 and fails at a middle value of $`k`$,
never at $`k = n-1`$ or $`k = n`$, the cases the paper proves.

## The distance Laplacian version

The same papers state the analogue for the distance Laplacian $`\mathrm{diag}(\mathrm{Tr}) - D`$, due to Zhou, Wang and
Chai (Comput. Appl. Math. 2025): $`U_r(G) \le W(G) + \binom{r+2}{3}`$. As quoted there, it already fails for the path
$`P_4`$ at $`r = 2`$: the spectrum is $`0, 6, 7 \pm \sqrt5`$, so $`U_2 = 13 + \sqrt5 \approx 15.24`$, above
$`W + \binom{4}{3} = 14`$. We have not been able to read the 2025 paper, which may state conditions that exclude such
graphs, so we do not count this part as a result.

## Checks

The failures are proved, not estimated: the script computes integer characteristic polynomials exactly and isolates
every root in a rational interval. The counts come from a search of all connected graphs on up to 9 vertices.

```
python verify/check_dl_brouwer.py
```

<details><summary>The six 6-vertex graphs, in graph6</summary>

`E?qo` (the tree above), `ECR_` (tree), `ECZ_`, `ECZO`, `ECZG`, `EQj_`
</details>

Not yet reviewed.
