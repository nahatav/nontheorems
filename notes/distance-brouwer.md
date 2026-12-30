<h1 align="center">A six-vertex tree violating a Brouwer-type bound for the distance signless Laplacian</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: pending. Others published this first, and the note credits them. Earlier work last searched on 28 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Alhevaz, Baghipur, Ganie and Pirzada [1] conjectured that the sum of the $`k`$ largest eigenvalues of the
distance signless Laplacian of a connected graph, other than a path, is at most its Wiener index plus
$`\binom{k+2}{3}`$. A tree on 6 vertices violates this at $`k = 3`$: the sum exceeds 42.5, while the bound is 42. The
proof uses the factored characteristic polynomial and three sign changes. Exhaustive search finds 314 counterexamples
on 6 to 9 vertices and none on fewer. Barlas [4] and Besevic [5] refuted the conjecture before this note, Besevic
with the same tree.

<p align="center">
  <img src="figures/distance-brouwer-tree.png" width="420" alt="A path on five vertices with one extra leaf at its second-to-last vertex">
  <br>
  <sub>Figure 1. The tree <i>T</i>: a path on five vertices with one extra leaf at its second-to-last vertex.</sub>
</p>

## 1. Introduction

Let $`G`$ be a connected graph with distance matrix $`D`$, and let $`\mathrm{Tr}`$ be the vector of row sums of $`D`$,
the transmissions. The distance signless Laplacian of $`G`$ is $`Q = \mathrm{diag}(\mathrm{Tr}) + D`$. Write
$`M_k(G)`$ for the sum of its $`k`$ largest eigenvalues and $`W(G)`$ for the Wiener index, the sum of all distances
between pairs of vertices. The conjecture of [1], restated in [2], is that every connected graph $`G`$ of order $`n`$
that is not a path satisfies

```math
M_k(G) \;\le\; W(G) + \binom{k+2}{3} \quad \text{for } 2 \le k \le n. \qquad\qquad (1)
```

**Proposition 1.** *The tree* $`T`$ *of Figure 1 satisfies* $`M_3(T) > 42.5`$*, while* $`W(T) + \binom{5}{3} = 42`$*.
Hence* $`T`$ *violates (1) at* $`k = 3`$*.*

## 2. Proof of Proposition 1

Label the path 0–1–2–3–4 and the extra leaf 5, attached to 3. The transmissions are 14, 10, 8, 8, 12, 12, so
$`W(T) = 32`$ and $`\mathrm{tr}\, Q = 64`$. The characteristic polynomial of $`Q`$ is $`(x - 10)\, g(x)`$, where

```math
g(x) = x^5 - 54x^4 + 1068x^3 - 9900x^2 + 43528x - 73056 .
```

The factor $`x - 10`$ belongs to the eigenvector $`e_4 - e_5`$, which swaps sign under the reflection exchanging the
two leaves at 3. The matrix $`Q`$ is diagonally dominant with a positive diagonal, so all its eigenvalues are
non-negative, and $`M_3(T) = 64 - s`$, where $`s`$ is the sum of the three smallest eigenvalues.

Now $`g(0) = -73056`$, $`g(\tfrac{11}{2}) = \tfrac{5791}{32}`$, $`g(\tfrac{15}{2}) = -\tfrac{1197}{32}`$ and
$`g(\tfrac{17}{2}) = \tfrac{949}{32}`$, so $`g`$ has roots in $`(0, \tfrac{11}{2})`$, $`(\tfrac{11}{2}, \tfrac{15}{2})`$
and $`(\tfrac{15}{2}, \tfrac{17}{2})`$. These are three eigenvalues of $`Q`$ with sum less than
$`\tfrac{11}{2} + \tfrac{15}{2} + \tfrac{17}{2} = \tfrac{43}{2}`$, so $`s < \tfrac{43}{2}`$ and
$`M_3(T) > \tfrac{85}{2}`$. Finally $`W(T) + \binom{5}{3} = 32 + 10 = 42`$. $`\blacksquare`$

To two decimal places the eigenvalues of $`Q`$ are 22.80, 10.72, 10.00, 8.30, 7.11 and 5.06, so $`M_3(T) \approx 43.52`$.
The bound holds at every other $`k`$ for this tree.

## 3. Further counterexamples

An exhaustive search of all connected graphs on 4 to 9 vertices, other than paths, gives the counts in Table 1. Two of
the six graphs on 6 vertices are trees. Every counterexample found has diameter at least 4 and fails at a middle value
of $`k`$, never at $`k = n - 1`$ or $`k = n`$, the cases that [1] proves.

<p align="center"><sub>Table 1. Connected graphs, other than paths, that violate (1).</sub></p>

<table align="center">
  <tr><th>vertices</th><td align="right">4</td><td align="right">5</td><td align="right">6</td><td align="right">7</td><td align="right">8</td><td align="right">9</td></tr>
  <tr><th>counterexamples</th><td align="right">0</td><td align="right">0</td><td align="right">6</td><td align="right">16</td><td align="right">61</td><td align="right">231</td></tr>
</table>

## 4. Discussion

The same papers state an analogue for the distance Laplacian $`\mathrm{diag}(\mathrm{Tr}) - D`$, due to Zhou, Wang
and Chai [3]: $`U_r(G) \le W(G) + \binom{r+2}{3}`$, where $`U_r`$ is the sum of the $`r`$ largest eigenvalues. As
quoted in [2], it already fails for the path $`P_4`$ at $`r = 2`$: the spectrum is $`0, 6, 7 \pm \sqrt5`$, so
$`U_2 = 13 + \sqrt5 \approx 15.24`$, above $`W + \binom{4}{3} = 14`$. We have not been able to read [3], which may
exclude such graphs, so we do not count this as a result. Huang [6] had already found $`K_{1,3}`$ and
$`K_{1,4}`$, and several preprints since show that every path on at least four vertices fails [4, 5, 7].

Barlas [4] (2 December 2026) gave caterpillars violating the conjecture of [1], and Besevic [5] (8 December 2026)
gave the tree $`T`$ itself, with $`M_3(T) \ge 214/5 > 42`$. Both preprints appeared before this note, so the first
refutation is theirs. We found them on 28 December 2026. The counts in Table 1, and the fact that no graph on five or
fewer vertices fails, are not in either preprint as far as we can tell.

## Appendix A. Verification

The script below needs only Python and numpy. It builds the tree, computes all distances, and prints $`M_k(T)`$ and
the bound $`W(T) + \binom{k+2}{3}`$ for every $`k`$.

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

The repository's script computes each integer characteristic polynomial exactly and isolates every root in a rational
interval. The counts in Table 1 come from a search of all connected graphs on up to 9 vertices.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_dl_brouwer.py
```

<details><summary>The six counterexamples on 6 vertices, in graph6</summary>

`E?qo` (the tree of Figure 1, edges 0–1, 1–2, 2–3, 3–4, 3–5), `ECR_` (tree), `ECZ_`, `ECZO`, `ECZG`, `EQj_`
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. A. Alhevaz, M. Baghipur, H. A. Ganie, and S. Pirzada, *Brouwer type conjecture for the eigenvalues of distance
   signless Laplacian matrix of a graph*, Linear Multilinear Algebra **69** (2021), no. 13, 2423–2440,
   [doi:10.1080/03081087.2019.1679074](https://doi.org/10.1080/03081087.2019.1679074).
2. U. Mushtaq, S. Pirzada, and S. Khan, *On the sum of the eigenvalues of the distance Laplacian matrix of graphs
   with diameter three and four*, Rev. Un. Mat. Argentina **69** (2026), 193–202,
   [doi:10.33044/revuma.5147](https://doi.org/10.33044/revuma.5147).
3. Y. Zhou, L. Wang, and Y. Chai, *Brouwer type conjecture for the eigenvalues of distance Laplacian matrix of a
   graph*, Comput. Appl. Math. **44** (2025), no. 3, Paper No. 138,
   [doi:10.1007/s40314-025-03095-0](https://doi.org/10.1007/s40314-025-03095-0).
4. D. Barlas, *Asymptotic thresholds for Brouwer-type inequalities of the distance Laplacian and distance signless
   Laplacian*, preprint, Zenodo, 2 December 2026,
   [doi:10.5281/zenodo.24743869](https://doi.org/10.5281/zenodo.24743869).
5. I. Besevic, *Infinite-family refutation and cubic divergence for the distance Laplacian analog of Brouwer's
   conjecture*, preprint, Zenodo, 8 December 2026,
   [doi:10.5281/zenodo.24984394](https://doi.org/10.5281/zenodo.24984394).
6. S. Huang, *On a distance Laplacian analog of Brouwer's conjecture for several classes of graphs*, preprint,
   [arXiv:2606.06945](https://arxiv.org/abs/2606.06945) (2026).
7. R. Zhang, *Disproof and asymptotic analysis of a distance Laplacian analog of Brouwer's conjecture*, preprint,
   Zenodo, 30 November 2026, [doi:10.5281/zenodo.24684122](https://doi.org/10.5281/zenodo.24684122).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
