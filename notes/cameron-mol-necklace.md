<h1 align="center">A 15-vertex graph in which every added edge lowers the mean subtree order</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by an exact computation, and every value again by separately written code. Authors' review: pending. We found no earlier publication of this result. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Cameron and Mol [1] conjectured that every connected graph that is not complete has a missing edge whose
addition raises the mean subtree order. J. Nistal [4] disproved this with the square of the 22-cycle (the 22-vertex antiprism). This note gives
a 4-regular counterexample on 15 vertices: three copies of $`K_5`$ minus an edge, joined in a ring. Its 7,831,428
subtrees have mean order $`17787633/1305238 \approx 13.6279`$, and each of its 75 missing edges lowers the mean, by at
least 0.0098. The counts are exact and were computed by two independent programs. The same rings of $`K_m`$ minus an
edge give counterexamples of every degree from 3 to 6, and an exhaustive search shows that no other 4-regular graph on
at most 15 vertices is a counterexample.

<p align="center">
  <img src="figures/cameron-mol-necklace.png" width="380" alt="Three copies of K5 minus an edge joined in a ring">
  <br>
  <sub>Figure 1. The graph <i>R</i>(5, 3). Each corner is <i>K</i><sub>5</sub> minus the edge between its two dark vertices, and the dark vertices of neighbouring corners are joined.</sub>
</p>

## 1. Introduction

A subtree of a graph $`G`$ is a subgraph that is a tree; a single vertex counts. Write $`N(G)`$ for the number of
subtrees of $`G`$ and $`S(G)`$ for the sum of their orders. The mean subtree order is $`\mu(G) = S(G)/N(G)`$. Chin,
Gordon, MacPhee and Vincent [2] asked whether adding any edge to a connected graph raises $`\mu`$. Cameron and Mol [1]
showed that it need not, and proposed the weaker statement below as their Conjecture 1.2. They proved it for trees.
Chen, Wei and Lian [3] later settled a different conjecture of [1], about adding several edges.

```math
\text{If } G \text{ is connected and not complete, then } \mu(G + uv) > \mu(G) \text{ for some nonadjacent } u, v. \qquad\qquad (1)
```

For $`m \ge 3`$ and $`k \ge 2`$, let $`R(m, k)`$ be the graph made from $`k`$ copies of $`K_m`$, where copy $`i`$ has
the edge between two of its vertices $`a_i`$ and $`b_i`$ removed, and $`b_i`$ is joined to $`a_{i+1}`$, indices taken
mod $`k`$. It is $`(m-1)`$-regular, with $`mk`$ vertices. In Figure 1 the copies of $`K_5`$ are $`\{5i, \dots, 5i+4\}`$
for $`i = 0, 1, 2`$, with $`a_i = 5i`$ and $`b_i = 5i + 1`$, so the ring edges are 1–5, 6–10 and 11–0.

**Proposition 1.** *The graph* $`R(5, 3)`$ *has* $`N = 7{,}831{,}428`$ *and* $`S = 106{,}725{,}798`$, *and*
$`\mu(R(5,3) + uv) < \mu(R(5,3))`$ *for every pair of nonadjacent vertices* $`u, v`$. *So* $`R(5, 3)`$ *violates (1).*

## 2. Proof of Proposition 1

By the matrix-tree theorem, the number of subtrees with vertex set $`X`$ is the number $`\tau(G[X])`$ of spanning
trees of the induced subgraph $`G[X]`$, a determinant of its reduced Laplacian. So

```math
N(G) = \sum_{X} \tau(G[X]), \qquad S(G) = \sum_{X} |X|\, \tau(G[X]), \qquad\qquad (2)
```

summed over the nonempty vertex sets $`X`$. Adding $`uv`$ changes only the terms with $`u, v \in X`$. The graph
$`R(5,3)`$ has 1296 automorphisms (the symmetric group on the three inner vertices of each copy, and the six
symmetries of the ring), and they split the 75 missing edges into the six orbits of Table 1. For one edge of each
orbit, (2) was evaluated in exact integer arithmetic, with Bareiss determinants. Adding $`uv`$ raises the mean exactly
when $`D = (S' - S)N - S(N' - N) > 0`$, where $`N', S'`$ are the counts for $`R(5,3) + uv`$; Table 1 shows that
$`D < 0`$ in every orbit.

A second program, written separately, counts $`N`$ and $`S`$ directly, with a dynamic program that adds the edges one
at a time and keeps track of how the chosen edges join the vertices still to be completed. It gives the same $`N`$ and
$`S`$, and $`D < 0`$ for each of the 75 missing edges. $`\blacksquare`$

<p align="center"><sub>Table 1. The six orbits of missing edges of <i>R</i>(5, 3), with the counts after adding one edge.</sub></p>

<table align="center">
  <tr><th>edge</th><th>orbit size</th><th>the edge joins</th><th><i>N'</i></th><th><i>S'</i></th><th>mean</th></tr>
  <tr><td>0–1</td><td align="right">3</td><td>the two dark vertices of one copy</td><td align="right">12,745,860</td><td align="right">173,375,478</td><td align="right">13.6025</td></tr>
  <tr><td>0–5</td><td align="right">6</td><td>dark vertices of two copies, one on the edge between them</td><td align="right">17,833,164</td><td align="right">241,631,918</td><td align="right">13.5496</td></tr>
  <tr><td>0–6</td><td align="right">3</td><td>dark vertices of two copies, neither on the edge between them</td><td align="right">19,419,068</td><td align="right">262,522,208</td><td align="right">13.5188</td></tr>
  <tr><td>0–12</td><td align="right">18</td><td>a dark vertex and an inner vertex of the copy it is joined to</td><td align="right">16,836,516</td><td align="right">229,280,108</td><td align="right">13.6180</td></tr>
  <tr><td>0–7</td><td align="right">18</td><td>a dark vertex and an inner vertex of the other copy</td><td align="right">19,511,038</td><td align="right">264,487,800</td><td align="right">13.5558</td></tr>
  <tr><td>2–7</td><td align="right">27</td><td>inner vertices of two copies</td><td align="right">18,968,703</td><td align="right">258,171,332</td><td align="right">13.6104</td></tr>
</table>

The mean of $`R(5,3)`$ itself is $`106{,}725{,}798 / 7{,}831{,}428 \approx 13.6279`$, so every added edge lowers it,
by between 0.0099 (the edge 0–12) and 0.1091 (the edge 0–6).

## 3. Further counterexamples

The same computation was run for the rings $`R(m, k)`$, over every missing edge, with the dynamic program of
Section 2. Table 2 lists the results. The rings made of $`K_4`$ minus an edge are cubic and need five copies; the
others need three. With two copies none of these rings is a counterexample. In each counterexample the missing edge
closest to raising the mean joins a dark vertex to an inner vertex of the copy it is joined to, or, in $`R(6,3)`$ and
in $`R(7, k)`$, two inner vertices of neighbouring copies.

<p align="center"><sub>Table 2. Rings <i>R</i>(<i>m</i>, <i>k</i>) of <i>K<sub>m</sub></i> minus an edge. A ring is a counterexample when no missing edge raises the mean.</sub></p>

<table align="center">
  <tr><th><i>m</i></th><th>degree</th><th><i>k</i> tested</th><th>counterexample for</th><th>smallest order</th></tr>
  <tr><td align="right">4</td><td align="right">3</td><td>2 to 10</td><td><i>k</i> ≥ 5</td><td align="right">20</td></tr>
  <tr><td align="right">5</td><td align="right">4</td><td>2 to 8</td><td><i>k</i> ≥ 3</td><td align="right">15</td></tr>
  <tr><td align="right">6</td><td align="right">5</td><td>2 to 6</td><td><i>k</i> ≥ 3</td><td align="right">18</td></tr>
  <tr><td align="right">7</td><td align="right">6</td><td>2 to 5</td><td><i>k</i> ≥ 3</td><td align="right">21</td></tr>
</table>

Rings of mixed copies, $`K_{m_1}, \dots, K_{m_k}`$ each minus an edge, with $`3 \le m_i \le 8`$ and at most 16
vertices in all, were also checked: of the 68 such rings, $`R(5,3)`$ is the only counterexample.

The searches below found no counterexample. Every connected graph on at most 10 vertices (Schubr [5] checked up to
9). Every connected cubic graph on at most 18 vertices. Every connected 4-regular graph on at most 15 vertices: among
the 805,491 on 15 vertices, $`R(5,3)`$ is the only counterexample, so it is the smallest 4-regular one. Every circulant
graph on at most 21 vertices, and every vertex-transitive graph on at most 21 vertices, from the census of Royle and
Holt [6]. The squares of cycles $`C_n^2`$ are counterexamples for every $`n`$ from 22 to 70, which were all checked,
and not for $`n \le 21`$.

## 4. Discussion

$`R(5,3)`$ has 15 vertices, against 22 for the square of the 22-cycle [4]. Every graph on at most 10 vertices
satisfies (1), so the least order of a counterexample is between 11 and 15; the graphs on 11 to 14 vertices have not
been searched in full. Every counterexample found so far is a regular graph: the rings $`R(m, k)`$ and the squares of
cycles. Whether $`R(5, k)`$ and $`R(4, k)`$ are counterexamples for every larger $`k`$ is
open; the computations cover $`k \le 8`$ and $`k \le 10`$.

## Appendix A. Verification

The script below needs only Python, numpy and networkx and runs in about a minute. It evaluates (2) with
floating-point determinants rounded to integers, and prints the mean and the largest change made by adding one edge.

```python
import itertools, numpy as np, networkx as nx
G = nx.Graph()
for i in range(3):                                   # three copies of K_5 minus the edge {5i, 5i+1}
    G.add_edges_from(e for e in itertools.combinations(range(5 * i, 5 * i + 5), 2) if e != (5 * i, 5 * i + 1))
    G.add_edge(5 * i + 1, 5 * ((i + 1) % 3))         # joined in a ring: 1-5, 6-10, 11-0
A = nx.to_numpy_array(G, nodelist=range(15))

def trees(A, X):                                     # spanning trees of the subgraph induced by X (matrix-tree theorem)
    B = A[np.ix_(X, X)]; L = np.diag(B.sum(1)) - B
    return round(np.linalg.det(L[1:, 1:])) if len(X) > 1 else 1

def counts(A, sets):                                 # number of subtrees, and their total order
    t = [trees(A, list(X)) for X in sets]
    return sum(t), sum(c * len(X) for c, X in zip(t, sets))

N, S = counts(A, [X for r in range(1, 16) for X in itertools.combinations(range(15), r)])
print("mean subtree order", S / N)
best = -1
for x, y in nx.non_edges(G):                         # only vertex sets containing x and y change
    B = A.copy(); B[x, y] = B[y, x] = 1
    rest = [v for v in range(15) if v not in (x, y)]
    sets = [X + (x, y) for r in range(14) for X in itertools.combinations(rest, r)]
    (n0, s0), (n1, s1) = counts(A, sets), counts(B, sets)
    best = max(best, (S + s1 - s0) / (N + n1 - n0) - S / N)
print("largest change from adding one edge", best)  # negative: every added edge lowers the mean
```

It prints a mean of 13.62788 and a largest change of −0.00986. The repository's check repeats Section 2 in exact
integer arithmetic, by both methods:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_cameron_mol_necklace.py
python src/subtree/frontier.py 22 28
```

<details><summary>Edge list and graph6</summary>

The graph6 string:

```
N?`CQGoa``TOPSTOED?
```

Edges of $`R(5,3)`$, 30 in all: 0–2, 0–3, 0–4, 1–2, 1–3, 1–4, 2–3, 2–4, 3–4, 1–5, 5–7, 5–8, 5–9, 6–7, 6–8, 6–9, 7–8,
7–9, 8–9, 6–10, 10–12, 10–13, 10–14, 11–12, 11–13, 11–14, 12–13, 12–14, 13–14, 11–0.
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value for $`R(5,3)`$ and for
the rings with at most 21 vertices was recomputed with independent exact code; the larger rings of Table 2 and the squares
of cycles beyond 28 vertices were computed by the second program alone.

## References

1. B. Cameron and L. Mol, *On the mean subtree order of graphs under edge addition*, J. Graph Theory **96** (2021),
   no. 3, 403–413, [doi:10.1002/jgt.22621](https://doi.org/10.1002/jgt.22621).
2. A. J. Chin, G. Gordon, K. J. MacPhee and C. Vincent, *Subtrees of graphs*, J. Graph Theory **89** (2018), no. 4,
   413–438, [doi:10.1002/jgt.22359](https://doi.org/10.1002/jgt.22359).
3. X. Chen, G. Wei and H. Lian, *Solution to a conjecture on the mean subtree order of graphs under edge addition*,
   J. Graph Theory **104** (2023), no. 3, 645–658, [doi:10.1002/jgt.22993](https://doi.org/10.1002/jgt.22993).
4. J. Nistal, *A counterexample to the Cameron–Mol edge-addition conjecture*, preprint (2026),
   [github.com/n1stal/conjecture-lab](https://github.com/n1stal/conjecture-lab/tree/main/papers/cameron-mol-refutation).
5. S. Schubr, *The Cameron–Mol edge-addition conjecture and order comparisons for random subtrees*, preprint (2026),
   [doi:10.5281/zenodo.25640723](https://doi.org/10.5281/zenodo.25640723).
6. G. Royle and D. Holt, *Vertex-transitive graphs on fewer than 48 vertices*, data set (2020),
   [doi:10.5281/zenodo.4010122](https://doi.org/10.5281/zenodo.4010122).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
