# Brouwer-type bounds for distance Laplacians

The Brouwer-type conjecture of Alhevaz, Baghipur, Ganie and Pirzada [1] for the distance signless Laplacian fails for
a tree on 6 vertices: its three largest eigenvalues sum to 43.52, above the bound of 42.

## Statement

The conjecture is from [1], as stated in [2]. If $`G`$ is a connected graph of order $`n`$ that is not a path, then
for $`k = 2, \dots, n`$

```math
M_k(G) \;\le\; W(G) + \binom{k+2}{3},
```

where $`M_k`$ is the sum of the $`k`$ largest eigenvalues of the distance signless Laplacian
$`\mathrm{diag}(\mathrm{Tr}) + D`$ ($`D`$ is the distance matrix and $`\mathrm{Tr}`$ the vector of its row sums) and
$`W`$ is the Wiener index, the sum of all distances.

## Counterexample

<p align="center">
  <img src="figures/distance-brouwer-tree.png" width="420" alt="A path on five vertices with one extra leaf at its second-to-last vertex">
  <br>
  <sub>Figure 1. A path on five vertices with one extra leaf at its second-to-last vertex.</sub>
</p>

Claim 1. The tree in Figure 1 has 6 vertices, diameter 4 and Wiener index 32, and to two decimals

```math
M_3 \approx 43.52 \;>\; 42 = W + \binom{5}{3}.
```

So it breaks the conjecture at $`k = 3`$. Its distance signless Laplacian eigenvalues are 22.80, 10.72, 10.00, 8.31,
7.11 and 5.06. The bound holds at every other $`k`$ for this tree.

## Further examples

<p align="center"><sub>Table 1. Connected graphs, other than paths, that break the bound.</sub></p>

<table align="center">
  <tr><th>vertices</th><td align="right">4</td><td align="right">5</td><td align="right">6</td><td align="right">7</td><td align="right">8</td><td align="right">9</td></tr>
  <tr><th>graphs that fail</th><td align="right">0</td><td align="right">0</td><td align="right">6</td><td align="right">16</td><td align="right">61</td><td align="right">231</td></tr>
</table>

Two of the six on 6 vertices are trees. Every failure has diameter at least 4 and fails at a middle value of $`k`$,
never at $`k = n-1`$ or $`k = n`$, the cases the paper proves.

## Remarks

The same papers state an analogue for the distance Laplacian $`\mathrm{diag}(\mathrm{Tr}) - D`$, due to Zhou, Wang
and Chai [3]: $`U_r(G) \le W(G) + \binom{r+2}{3}`$. As quoted, it already fails for the path $`P_4`$ at $`r = 2`$: the
spectrum is $`0, 6, 7 \pm \sqrt5`$, so $`U_2 = 13 + \sqrt5 \approx 15.24`$, above $`W + \binom{4}{3} = 14`$. We have
not been able to read [3], which may exclude such graphs, so this part is not counted as a result.

## How to check

The short script below needs only Python and numpy. It builds the tree, computes all distances, and prints $`M_k`$ and
the bound $`W + \binom{k+2}{3}`$ for every $`k`$.

```python
import numpy as np
from math import comb
edges = [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)]
n = 6
D = np.full((n, n), np.inf); np.fill_diagonal(D, 0)
for u, v in edges: D[u, v] = D[v, u] = 1
for k in range(n): D = np.minimum(D, D[:, [k]] + D[[k], :])     # all distances
W = D.sum() / 2                                                    # Wiener index, 32
ev = np.sort(np.linalg.eigvalsh(np.diag(D.sum(1)) + D))[::-1]      # distance signless Laplacian
for k in range(2, n + 1):
    print(k, round(ev[:k].sum(), 3), W + comb(k + 2, 3))
```

For a proof rather than a floating-point check, the repository's script computes each integer characteristic
polynomial exactly and isolates every root in a rational interval. The counts in Table 1 come from a search of all
connected graphs on up to 9 vertices.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_dl_brouwer.py
```

<details><summary>The six graphs on 6 vertices, in graph6</summary>

`E?qo` (the tree in Figure 1, edges 0–1, 1–2, 2–3, 3–4, 3–5), `ECR_` (tree), `ECZ_`, `ECZO`, `ECZG`, `EQj_`
</details>

Not yet reviewed.

## References

1. A. Alhevaz, M. Baghipur, H. A. Ganie and S. Pirzada, *Brouwer type conjecture for the eigenvalues of distance
   signless Laplacian matrix of a graph*, Linear Multilinear Algebra 69 (2021) 2423–2440,
   [doi:10.1080/03081087.2019.1679074](https://doi.org/10.1080/03081087.2019.1679074).
2. U. Mushtaq, S. Pirzada and S. Khan, Rev. Un. Mat. Argentina 69 (2026),
   [doi:10.33044/revuma.5147](https://doi.org/10.33044/revuma.5147).
3. Zhou, Wang and Chai, Comput. Appl. Math. (2025), as cited in [2].
