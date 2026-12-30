<h1 align="center">The star attains the bound of Theorem 3.2 of Lin, Das and Wu</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: pending. We found no earlier publication of this result. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Theorem 3.2 of Lin, Das and Wu [1] bounds the remoteness plus the least distance eigenvalue of a connected
graph by $`-(d^2 - d)/(2(n-1))`$, where $`d`$ is the diameter, with equality only for the complete graph. This note shows
that the star $`K_{1,n-1}`$ also attains the bound, for every $`n \ge 3`$: its remoteness plus least distance eigenvalue
is $`-1/(n-1)`$, which is the bound at $`d = 2`$. The proof is a short exact computation. A search of every connected
graph with at most 11 vertices finds no other graph attaining the bound, and no graph violating it.

<p align="center">
  <img src="figures/lin-das-wu-star.png" width="240" alt="The star with five leaves">
  <br>
  <sub>Figure 1. The star <i>K</i><sub>1,5</sub>, with its centre in black.</sub>
</p>

## 1. Introduction

Let $`G`$ be a connected graph on $`n`$ vertices with diameter $`d`$ and distance matrix $`D`$, with eigenvalues
$`\partial_1 \ge \cdots \ge \partial_n`$. The transmission $`\mathrm{Tr}(v)`$ of a vertex is its row sum in $`D`$, and
the remoteness is $`\rho(G) = \max_v \mathrm{Tr}(v)/(n-1)`$. Theorem 3.2 of [1] states that

```math
\rho(G) + \partial_n(G) \;\le\; -\frac{d^2 - d}{2(n-1)}, \qquad\qquad (1)
```

with equality if and only if $`G \cong K_n`$.

**Proposition 1.** *For every* $`n \ge 3`$, *the star* $`K_{1,n-1}`$ *attains equality in (1).*

## 2. Proof of Proposition 1

Let $`G = K_{1,n-1}`$, so $`d = 2`$ and the right-hand side of (1) is $`-1/(n-1)`$. A leaf is at distance 1 from the
centre and 2 from the other $`n - 2`$ leaves, so it has the largest transmission, $`2n - 3`$, and
$`\rho(G) = (2n-3)/(n-1)`$.

On the leaves, $`D`$ restricts to $`2(J - I)`$, where $`J`$ is the all-ones matrix. Every vector that vanishes at the
centre and sums to zero on the leaves is therefore an eigenvector for the eigenvalue $`-2`$, which has multiplicity
$`n - 2`$. The other two eigenvalues belong to vectors that are constant on the leaves, on which $`D`$ acts as
$`\left(\begin{smallmatrix} 0 & n-1 \\ 1 & 2(n-2) \end{smallmatrix}\right)`$. They are the roots
$`(n-2) \pm \sqrt{n^2 - 3n + 3}`$ of $`\lambda^2 - 2(n-2)\lambda - (n-1)`$. The smaller root exceeds $`-2`$, since
$`n > \sqrt{n^2 - 3n + 3}`$ for $`n > 1`$. So $`\partial_n(G) = -2`$, and

```math
\rho(G) + \partial_n(G) = \frac{2n-3}{n-1} - 2 = -\frac{1}{n-1}. \qquad \blacksquare
```

## 3. Searches

Over all connected graphs with at most 11 vertices (1,006,700,565 on 11 vertices), inequality (1) holds, and the graphs
attaining it are exactly $`K_n`$ and $`K_{1,n-1}`$. Theorems 1.1(i) and 3.6 of [1], checked in the same search, hold
with exactly the equality cases stated there.

## 4. Discussion

The star has diameter 2 for every $`n \ge 3`$, so the equality clause of Theorem 3.2 seems to need $`K_{1,n-1}`$ added.
Only the arXiv version of [1] was read; the published version may already include it.

## Appendix A. Verification

The script below needs Python with numpy and networkx. For $`n`$ from 3 to 10 it prints $`\rho + \partial_n`$ of the
star and the right-hand side of (1); the two columns agree.

```python
import numpy as np, networkx as nx
for n in range(3, 11):
    D = np.array(nx.floyd_warshall_numpy(nx.star_graph(n - 1)))
    rho = D.sum(1).max() / (n - 1); dn = np.linalg.eigvalsh(D).min(); d = 2
    print(n, round(rho + dn, 9), round(-(d * d - d) / (2 * (n - 1)), 9))
```

The repository's check repeats this in exact arithmetic for $`n`$ from 3 to 14.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_ldw_star.py
```

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. H. Lin, K. C. Das and B. Wu, *Remoteness and distance eigenvalues of a graph*, Discrete Appl. Math. **215** (2016),
   [doi:10.1016/j.dam.2016.07.018](https://doi.org/10.1016/j.dam.2016.07.018); preprint
   [arXiv:1507.07083](https://arxiv.org/abs/1507.07083).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
