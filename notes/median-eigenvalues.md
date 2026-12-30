<h1 align="center">A 26-vertex counterexample to a conjecture of Acharya, Jiang and Zhang on median eigenvalues and average degree</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: pending. Others published this first, and the note credits them. Earlier work last searched on 28 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Acharya, Jiang and Zhang conjectured that for every real $`d \ge 2`$, the median eigenvalues of a graph of
average degree at most $`d`$ are at most $`\sqrt{d-1}`$ in absolute value [1, Conjecture 6.4]. The disjoint union of
the Petersen graph and the $`4 \times 4`$ rook's graph has 26 vertices, average degree $`63/13 \approx 4.846`$ and lower
median eigenvalue $`-2`$, while $`\sqrt{63/13 - 1} = \sqrt{50/13} \approx 1.961`$. So the conjecture fails for every
$`d`$ with $`63/13 \le d < 5`$. The proof uses only the two well-known spectra. Unions of copies of the two graphs give
an infinite family. At $`d = 5`$ the graph meets the bound of Theorem 1.3 of [1] exactly. The same graph had already been posted as a
counterexample by Hu [3] on 11 December 2026, with a connected counterexample on 16 vertices, so the first refutation
is his.

<p align="center">
  <img src="figures/median-eigenvalues.png" width="560" alt="The Petersen graph next to the 4 by 4 rook's graph, the two components of one graph">
  <br>
  <sub>Figure 1. The graph <i>G</i>, with two components: the Petersen graph (left) and the rook's graph <i>K</i><sub>4</sub> □ <i>K</i><sub>4</sub> (right), in which two cells are adjacent when they share a row or a column.</sub>
</p>

## 1. Introduction

Let $`G`$ be a simple graph on $`n`$ vertices, not necessarily connected, with adjacency eigenvalues
$`\lambda_1 \ge \lambda_2 \ge \cdots \ge \lambda_n`$. Following [1], the median eigenvalues of $`G`$ are $`\lambda_h`$
and $`\lambda_\ell`$, where $`h = \lfloor (n+1)/2 \rfloor`$ and $`\ell = \lceil (n+1)/2 \rceil`$; for even $`n`$ these
are $`\lambda_{n/2}`$ and $`\lambda_{n/2+1}`$. The average degree of $`G`$ is $`2|E(G)|/n`$.

Mohar [2] proved that the median eigenvalues of a graph of maximum degree $`d`$ are at most $`\sqrt d`$ in absolute
value, and conjectured that $`\sqrt d`$ can be replaced by $`\sqrt{d-1}`$. Acharya, Jiang and Zhang [1] proved this for the
upper median for every $`d \ge 3`$, and for the lower median in several cases, among them every $`d`$ for which $`d - 1`$
is a perfect square, where their Theorem 1.3 already allows average degree. They then stated [1, Conjecture 6.4]: for
every real $`d \ge 2`$, if $`G`$ has average degree at most $`d`$, then

```math
\lvert \lambda_h(G) \rvert \le \sqrt{d-1} \quad\text{and}\quad \lvert \lambda_\ell(G) \rvert \le \sqrt{d-1}. \qquad\qquad (1)
```

They note that (1) fails for $`d`$ in $`[1, 2)`$, with a disjoint union of triangles and edges as the example, so
disconnected graphs are within the scope of the conjecture.

Let $`P`$ be the Petersen graph and $`R = K_4 \,\square\, K_4`$ the $`4 \times 4`$ rook's graph, and let $`G = P \cup R`$
be their disjoint union (Figure 1).

**Proposition 1.** *The graph* $`G`$ *has* $`26`$ *vertices, average degree* $`63/13`$ *and*
$`\lambda_{14}(G) = -2`$*. Hence* $`G`$ *violates (1) for every* $`d`$ *with* $`63/13 \le d < 5`$.

## 2. Proof of Proposition 1

The Petersen graph is 3-regular on 10 vertices, with 15 edges, and its spectrum is $`3, 1^{5}, (-2)^{4}`$: it is
strongly regular with parameters $`(10, 3, 0, 1)`$, so $`A^2 + A - 2I = J`$, and on vectors orthogonal to the all-ones
vector the eigenvalues are the roots 1 and $`-2`$ of $`x^2 + x - 2`$; the multiplicities follow from the trace,
$`3 + 5 \cdot 1 + 4 \cdot (-2) = 0`$.

The eigenvalues of a Cartesian product are the sums of eigenvalues of the factors. $`K_4`$ has spectrum
$`3, (-1)^{3}`$, so $`R`$ has spectrum $`6, 2^{6}, (-2)^{9}`$: $`3 + 3`$ once, $`3 - 1`$ six times and $`-1 - 1`$ nine
times. It is 6-regular on 16 vertices, with 48 edges.

So $`G`$ has $`n = 26`$ vertices, $`15 + 48 = 63`$ edges, average degree $`126/26 = 63/13`$, and characteristic
polynomial

```math
(x - 6)(x - 3)(x - 2)^{6}(x - 1)^{5}(x + 2)^{13}.
```

With $`n = 26`$ we have $`h = 13`$ and $`\ell = 14`$. Exactly 13 eigenvalues equal $`-2`$ and the other 13 are positive,
so $`\lambda_{13} = 1`$ and $`\lambda_{14} = -2`$. Now let $`63/13 \le d < 5`$. Then $`G`$ has average degree at most
$`d`$, and $`\lvert \lambda_{14} \rvert^2 = 4 > d - 1`$, so (1) fails. For $`d = 63/13`$ itself, (1) asks for
$`4 \le 50/13`$, and $`50 < 52`$. $`\blacksquare`$

Numerically, $`\sqrt{50/13} \approx 1.9612`$, so the lower median exceeds the bound by about 0.039 in absolute value.

## 3. Further counterexamples

Let $`G_{a,b}`$ be the disjoint union of $`a`$ copies of $`P`$ and $`b`$ copies of $`R`$. It has $`10a + 16b`$ vertices,
an even number, average degree $`(30a + 96b)/(10a + 16b)`$, and $`4a + 9b`$ eigenvalues equal to $`-2`$, all others
positive. Its lower median is $`-2`$ exactly when $`4a + 9b \ge 5a + 8b`$, that is $`b \ge a`$, and its average degree is
below 5 exactly when $`b < 5a/4`$. So $`G_{a,b}`$ violates (1), with $`d`$ equal to its average degree, whenever
$`a \le b < 5a/4`$; in particular every $`G_{a,a}`$ does, with average degree $`63/13`$.

Neither component works alone: $`P`$ has only 4 of its 10 eigenvalues at $`-2`$, and $`R`$ has 9 of 16 but average
degree 6, which allows $`\sqrt5 > 2`$. The union works because $`P`$ lowers the average degree more than it lowers the
share of eigenvalues at $`-2`$.

The conjecture holds on every graph with at most 9 vertices, and on every graph whose components each have at most
8 vertices. We found $`G`$ by testing unions of components from a library of 124,240 structured graphs, including all
graphs in the House of Graphs collection with up to 18 vertices. Among unions of up to three copies each of two
connected graphs from that library with at most 20 vertices, none with fewer than 26 vertices has lower median at most
$`-2`$ and average degree below 5. The connected counterexample of Hu [3], below, has only 16 vertices, so 26 is not
the smallest order.

## 4. Discussion

At $`d = 5`$, where $`d - 1`$ is a perfect square, Theorem 1.3 of [1] gives $`\lambda_\ell \ge -2`$ for every graph of
average degree at most 5. The incidence graph of the projective plane of order 4, which is 5-regular, attains it;
$`G`$ attains it with average degree only $`63/13`$. So the conclusion of the theorem does not carry over to average
degrees just below 5: there the bound $`-\sqrt{d-1}`$ is above $`-2`$, and $`G`$ goes below it.

The counterexample is disconnected. Joining the two components by any one of the 160 possible edges moves the lower
median to about $`-1.597`$, and the two-edge joins we tried do no better; we found no connected counterexample. None of
the unions we tested violates the upper half of (1), which is consistent with the theorem of [1] for maximum degree.

The conjecture had been refuted before this note. Hu [3] gives the same union $`P \cup R`$ on the same range of
$`d`$, and also a connected graph on 16 vertices with 39 edges, built from roots of $`E_8`$, with average degree
$`39/8`$ and lower median eigenvalue $`-2`$; since $`\sqrt{39/8 - 1} < 2`$, it violates (1) for every $`d`$ with
$`39/8 \le d < 5`$. We checked his graph from its characteristic polynomial,
$`(x-5)(x-3)(x-2)^2(x-1)^4(x+2)^8`$. So (1) fails for connected graphs too. The same preprint also claims a proof of
Mohar's conjecture for maximum degree. We found it on 28 December 2026, after this note was written.

## Appendix A. Verification

The script below needs Python with numpy and networkx. It builds $`G`$ and prints its eigenvalues, average degree,
median eigenvalues and the bound of (1).

```python
import numpy as np, networkx as nx
P = nx.petersen_graph()
R = nx.cartesian_product(nx.complete_graph(4), nx.complete_graph(4))   # the 4 x 4 rook's graph
G = nx.disjoint_union(P, nx.convert_node_labels_to_integers(R))
n, m = G.number_of_nodes(), G.number_of_edges()
ev = np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))[::-1].round(6)
h, l = (n + 1) // 2, (n + 2) // 2
d = 2 * m / n
print(n, m, d, ev)
print("median eigenvalues", ev[h - 1], ev[l - 1], "bound", np.sqrt(d - 1))
```

The repository's exact check computes both characteristic polynomials in exact arithmetic and checks the family
$`G_{a,b}`$ for $`a < 30`$:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_median_union.py
```

<details><summary>Edge lists and graph6</summary>

Vertices 0 to 9 form the Petersen graph: the outer cycle 0–1–2–3–4–0, the spokes 0–5, 1–6, 2–7, 3–8, 4–9, and the
inner cycle 5–7–9–6–8–5. Vertex $`10 + 4i + j`$, for $`0 \le i, j \le 3`$, is the cell $`(i, j)`$ of the rook's graph,
adjacent to every other cell in its row or column.

graph6: `YheA@GUAo??@?B?B_@??H??k?@w?P??Gc?AJ??Pw?PC??aH??aJ??PF_`
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. H. Acharya, Z. Jiang and S. Zhang, *Bounds on median eigenvalues of graphs of bounded degree*, preprint (2026),
   [arXiv:2603.27434](https://arxiv.org/abs/2603.27434).
2. B. Mohar, *Median eigenvalues and the HOMO–LUMO index of graphs*, J. Combin. Theory Ser. B **112** (2015), 78–92,
   [doi:10.1016/j.jctb.2014.12.001](https://doi.org/10.1016/j.jctb.2014.12.001).
3. K. Hu, *Resolution of Mohar's median eigenvalue conjecture, disproof of the average-degree variant, and quantitative
   spectral gaps*, preprint (2026), [doi:10.5281/zenodo.25106438](https://doi.org/10.5281/zenodo.25106438).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
