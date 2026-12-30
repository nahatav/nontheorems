<h1 align="center">The path attains two bounds of Aouchiche and Hansen said to be attained only by other graphs</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: pending. Others published part of this first, and the note credits them. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Aouchiche and Hansen conjectured an upper bound on the average eccentricity minus the remoteness of a
connected graph, attained only by the cycle [1], and that the path is the only graph maximising the second largest
distance Laplacian eigenvalue for $`n \ne 7`$ [2]. This note shows that for every odd $`n \ge 3`$ the first bound is
attained by the path, while the cycle falls short of it by $`(n-1)/(4n)`$, and that at $`n = 5`$ the spider
$`S(1, 1, 2)`$ ties the path, both with second largest distance Laplacian eigenvalue 10. At $`n = 4`$, the smallest
order the second conjecture covers, the star $`K_{1,3}`$ exceeds the path, 7 against 6, so there the inequality itself
fails. The proofs are short exact computations. Inequality (1) holds on every connected graph with at most 11 vertices,
and inequality (2) on every connected graph with 5 to 11 vertices. Yılmaz [4] had already proved
(1) for all connected graphs, with the path as the extremal graph for odd $`n`$.

<p align="center">
  <img src="figures/aouchiche-hansen.png" width="340" alt="The path on five vertices above the spider S(1,1,2)">
  <br>
  <sub>Figure 1. The path <i>P</i><sub>5</sub> (top) and the spider <i>S</i>(1, 1, 2) (bottom), a vertex (black) with two leaves and a path of length 2.</sub>
</p>

## 1. Introduction

Let $`G`$ be a connected graph on $`n`$ vertices with distance matrix $`D`$. The transmission $`\mathrm{Tr}(v)`$ of a
vertex is its row sum in $`D`$, the remoteness is $`\rho(G) = \max_v \mathrm{Tr}(v)/(n-1)`$, and
$`\overline{\mathrm{ecc}}(G)`$ is the average of the eccentricities of the vertices. Aouchiche and Hansen [1] (stated as
Conjecture 2 in [3], where it is proved for trees) conjectured that for $`n \ge 3`$

```math
\overline{\mathrm{ecc}}(G) - \rho(G) \;\le\;
\begin{cases} \dfrac{(3n+1)(n-1)}{4n} - \dfrac{n}{2}, & n \text{ odd},\\[2mm] \dfrac{n-1}{4} - \dfrac{1}{4n-4}, & n \text{ even}, \end{cases}
\qquad\qquad (1)
```

with equality if and only if $`G`$ is the cycle $`C_n`$.

The distance Laplacian of $`G`$ is $`\mathrm{diag}(\mathrm{Tr}) - D`$, with eigenvalues
$`\partial^L_1 \ge \partial^L_2 \ge \cdots \ge \partial^L_n = 0`$. Conjecture 5.3(b) of [2] states that for
$`n \ge 4`$ and $`n \ne 7`$

```math
\partial^L_2(G) \;\le\; \partial^L_2(P_n), \qquad\qquad (2)
```

with equality if and only if $`G`$ is the path $`P_n`$.

**Proposition 1.** *For every odd* $`n \ge 3`$, *the path* $`P_n`$ *attains equality in (1), and*
$`\overline{\mathrm{ecc}}(C_n) - \rho(C_n) = (n-3)/4`$, *which is smaller than the right-hand side of (1) by*
$`(n-1)/(4n)`$.

**Proposition 2.** *The spider* $`S(1, 1, 2)`$ *of Figure 1 satisfies* $`\partial^L_2(S(1,1,2)) = \partial^L_2(P_5) = 10`$.

**Proposition 3.** *The star* $`K_{1,3}`$ *satisfies* $`\partial^L_2(K_{1,3}) = 7 > 6 = \partial^L_2(P_4)`$, *so (2)
fails at* $`n = 4`$. *The cycle* $`C_4`$ *also has* $`\partial^L_2 = 6`$.

## 2. Proofs

*Proof of Proposition 1.* Write $`n = 2k + 1`$. In $`P_n`$, with vertices $`0, \dots, 2k`$, the vertex $`i`$ has
eccentricity $`\max(i, 2k - i)`$. The middle vertex has eccentricity $`k`$, and each value $`k + 1, \dots, 2k`$ occurs
twice, so the eccentricities sum to $`k + k(3k + 1) = 3k^2 + 2k`$. An end vertex has the largest transmission,
$`1 + 2 + \cdots + 2k = k(2k+1)`$, so $`\rho(P_n) = (2k+1)/2`$. Hence

```math
\overline{\mathrm{ecc}}(P_n) - \rho(P_n) = \frac{3k^2 + 2k}{2k+1} - \frac{2k+1}{2},
```

and the right-hand side of (1) at $`n = 2k + 1`$ is $`\frac{(6k+4)\,2k}{4(2k+1)} - \frac{2k+1}{2}`$, the same value. In
$`C_n`$ every vertex has eccentricity $`k`$ and transmission $`2(1 + \cdots + k) = k(k+1)`$, so
$`\rho(C_n) = (k+1)/2`$ and $`\overline{\mathrm{ecc}}(C_n) - \rho(C_n) = (k-1)/2 = (n-3)/4`$. The difference from the
bound is $`\frac{3k^2+2k}{2k+1} - \frac{3k}{2} = \frac{k}{2(2k+1)} = \frac{n-1}{4n} > 0`$. $`\blacksquare`$

*Proof of Proposition 2.* Label $`P_5`$ as $`0 - 1 - 2 - 3 - 4`$, and $`S(1,1,2)`$ with centre 0, leaves 1 and 2,
and the path $`0 - 3 - 4`$. Their distance Laplacians have characteristic polynomials

```math
x\,(x - 10)(x - 7)(x^2 - 23x + 122) \quad\text{and}\quad x\,(x - 10)(x - 6)(x^2 - 20x + 95).
```

The quadratic factors have roots $`(23 \pm \sqrt{41})/2 \approx 14.70, 8.30`$ and $`10 \pm \sqrt5 \approx 12.24, 7.76`$.
In both cases exactly one eigenvalue exceeds 10, so $`\partial^L_2 = 10`$ for both graphs. $`\blacksquare`$

*Proof of Proposition 3.* In $`K_{1,3}`$ the centre has transmission 3 and each leaf $`1 + 2 + 2 = 5`$. The distance
Laplacian has characteristic polynomial $`x(x - 4)(x - 7)^2`$: the vector that is 1 on one leaf, −1 on another and 0
elsewhere has eigenvalue $`5 + 2 = 7`$, and there are two independent such vectors. So
$`\partial^L_1 = \partial^L_2 = 7`$. For $`P_4`$ the polynomial is $`x(x - 6)(x^2 - 14x + 44)`$, with roots
$`7 \pm \sqrt5 \approx 9.24, 4.76`$, so $`\partial^L_2(P_4) = 6`$. For $`C_4`$ it is $`x(x - 4)(x - 6)^2`$.
$`\blacksquare`$

## 3. Searches

Over all connected graphs with at most 11 vertices (1,006,700,565 on 11 vertices), and all connected graphs with 11 to
16 vertices and at most $`n + 3`$ edges and with 17 and 18 vertices and at most $`n + 2`$ edges, inequality (1) holds and
exactly one graph attains it for each $`n`$: the cycle for even $`n`$ and the path for odd $`n`$. Over all connected
graphs with 5 to 11 vertices, inequality (2) holds, and the path is the only maximiser for $`n = 6`$ and for
$`8 \le n \le 11`$. At $`n = 5`$ it ties with $`S(1, 1, 2)`$. At $`n = 4`$ the star is the only maximiser, as in
Proposition 3. An earlier version of this note said that (2) holds from $`n = 4`$; the search output showed the star at
$`n = 4`$, and we misread it.

## 4. Discussion

For odd $`n`$ the right-hand side of (1) is exactly the value at $`P_n`$, so the equality clause of (1) appears to name
the wrong extremal graph for odd $`n`$; for even $`n`$ it is correct in the range searched. The tie in Proposition 2
affects only the uniqueness part of Conjecture 5.3(b), at one value of $`n`$. Proposition 3 is a failure of the
inequality, but only at $`n = 4`$. We quote the range $`n \ge 4`$ from the preprint [2] and could not read the journal
version; the range may be a misprint for $`n \ge 5`$.

Yılmaz [4] proved (1) for every connected graph on 30 November 2026, with a proof checked in Lean, and showed that
equality holds only for the cycle when $`n`$ is even and only for the path when $`n`$ is odd. He notes that this agrees
with the original AutoGraphiX formulation, and that later restatements, such as [3], name the cycle for every $`n`$.
So Proposition 1 was known before this note; we found his preprint on 28 December 2026. The observations on (2) are,
as far as we know, new.

## Appendix A. Verification

The script below needs Python with numpy, networkx and sympy. For odd $`n`$ from 5 to 11 it prints the right-hand side
of (1) and the values at $`P_n`$ and $`C_n`$; then $`\partial^L_2`$ of $`P_5`$ and $`S(1,1,2)`$ and the two factored
characteristic polynomials, then the same for $`K_{1,3}`$, $`P_4`$ and $`C_4`$.

```python
import numpy as np, networkx as nx, sympy as sp
def ecc_minus_rho(G):
    D = np.array(nx.floyd_warshall_numpy(G)); n = len(D)
    return D.max(1).mean() - D.sum(1).max() / (n - 1)
for n in range(5, 12, 2):
    bound = (3 * n + 1) * (n - 1) / (4 * n) - n / 2
    print(n, round(bound, 6), round(ecc_minus_rho(nx.path_graph(n)), 6), round(ecc_minus_rho(nx.cycle_graph(n)), 6))
spider = nx.Graph([(0, 1), (0, 2), (0, 3), (3, 4)])   # S(1,1,2): centre 0, leaves 1 and 2, path 0-3-4
x = sp.symbols("x")
for g in (nx.path_graph(5), spider):
    D = sp.Matrix(nx.floyd_warshall_numpy(g).astype(int).tolist())
    L = sp.diag(*[sum(D.row(i)) for i in range(5)]) - D
    print(sorted(L.eigenvals(), key=float, reverse=True)[1], sp.factor(L.charpoly(x).as_expr()))
for g in (nx.star_graph(3), nx.path_graph(4), nx.cycle_graph(4)):
    D = sp.Matrix(nx.floyd_warshall_numpy(g).astype(int).tolist())
    L = sp.diag(*[sum(D.row(i)) for i in range(4)]) - D
    ev = [e for e, k in L.eigenvals().items() for _ in range(k)]
    print(sorted(ev, key=float, reverse=True)[1], sp.factor(L.charpoly(x).as_expr()))
```

The repository's exact check of Propositions 2 and 3:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_ah_dl2.py
```

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proofs above use only arithmetic that can be checked by hand.

## References

1. M. Aouchiche and P. Hansen, *Proximity and remoteness in graphs: results and conjectures*, Networks **58** (2011),
   95–102.
2. M. Aouchiche and P. Hansen, *Two Laplacians for the distance matrix of a graph*, Linear Algebra Appl. **439**
   (2013), 21–33.
3. J. Sedlar, *Remoteness, proximity and few other distance invariants in graphs*, Filomat **27** (2013),
   [arXiv:1204.1184](https://arxiv.org/abs/1204.1184).
4. B. Yılmaz, *A proof of the Aouchiche–Hansen conjecture on average eccentricity and remoteness*, preprint, Zenodo,
   30 November 2026, [doi:10.5281/zenodo.24682094](https://doi.org/10.5281/zenodo.24682094).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
