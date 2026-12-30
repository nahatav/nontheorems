<h1 align="center">A cubic graph on 30 vertices with no connected 9-partition</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by an exact computation, and every value again by separately written code. Authors' review: pending. We found no earlier publication of this result. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* An $`s`$-partition of a graph splits its edge set into connected pieces of $`s`$ edges each. Barát,
Blázsik, Máčajová and Mazák [1] proved that for every $`s \ge 4`$ some simple cubic 2-edge-connected graph whose
number of edges is divisible by $`s`$ has no $`s`$-partition. For $`s = 9`$ their ring construction has at least 198
vertices. This note shows that a ring of three copies of their block $`B`$, a simple cubic 2-edge-connected graph with
30 vertices and 45 edges, has no 9-partition. The proof is an exhaustive computation, carried out by three separately
written programs. No such graph exists on 18 or fewer vertices.

<p align="center">
  <img src="figures/cubic-s-partitions.png" width="380" alt="Three blocks, each two copies of K4 minus an edge joined to two vertices u and v, arranged in a ring">
  <br>
  <sub>Figure 1. The graph <i>R</i><sub>3</sub>(<i>B</i>). Each block is two copies of <i>K</i><sub>4</sub> − <i>e</i> joined to the vertices <i>u</i> and <i>v</i> (black); <i>v</i> of each block is joined to <i>u</i> of the next.</sub>
</p>

## 1. Introduction

Let $`G`$ be a graph with $`m`$ edges and let $`s \ge 1`$. An $`s`$-partition of $`G`$ is a partition

```math
E(G) = E_1 \cup E_2 \cup \cdots \cup E_k \qquad\qquad (1)
```

in which every $`E_i`$ induces a connected subgraph and $`|E_i| = s`$ for all $`i`$, except that one part has
$`m \bmod s`$ edges when $`s`$ does not divide $`m`$. Jünger, Reinelt and Pulleyblank [2] conjectured that every
3-edge-connected graph has an $`s`$-partition for every $`s`$; in December 2026 C. Davis disproved this for every
$`s \ge 53868`$ [3], and it remains open for $`5 \le s < 53868`$. Theorem 1.2 of [1] shows that 2-edge-connectivity is not
enough, even for simple cubic graphs.

The block $`B`$ of [1] consists of two copies of $`K_4 - e`$ whose two vertices of degree 2 are joined in pairs to two
new vertices $`u`$ and $`v`$; it has 10 vertices and 14 edges. The graph $`G_4`$ of [1], which has no 4-partition, is a
ring of four copies of $`B`$, with $`v`$ of each copy joined to $`u`$ of the next. Let $`R_3(B)`$ be the same ring with
three copies (Figure 1).

**Proposition 1.** *The graph* $`R_3(B)`$ *is simple, cubic and 2-edge-connected, with 30 vertices and 45 edges, and it
has no 9-partition.*

## 2. Proof of Proposition 1

The first four properties are read off the construction: each vertex of a $`K_4 - e`$ copy has degree 3, as do $`u`$
and $`v`$, and the graph has $`3 \cdot 14 + 3 = 45`$ edges. Deleting any single edge leaves it connected, and the three
ring edges form a cycle of blocks, so no edge is a bridge.

A 9-partition of $`R_3(B)`$ is a choice of five edge sets, each inducing a connected subgraph with 9 edges, that cover
the 45 edges exactly once. The graph has exactly 25,692 connected 9-edge subgraphs. An exhaustive exact-cover search
over them finds no five that cover every edge exactly once. Three programs carry this out separately: one builds the
parts from the lowest uncovered edge and records failed states, one lists all connected 9-edge subgraphs and solves the
exact cover, and one rebuilds the graph from the description above and repeats the cover. All three find no
9-partition. The same programs find 3-partitions and 5-partitions of $`R_3(B)`$, and the first agrees with a brute-force search
over all set partitions on every connected graph with at most 7 vertices. $`\blacksquare`$

## 3. Searches

For $`s = 9`$ to divide $`3n/2`$, the number of vertices $`n`$ must be a multiple of 6. Every 2-edge-connected cubic
graph with at most 18 vertices has an $`s`$-partition for every $`s \ge 4`$, so no smaller example exists below 24
vertices. A search of 24 vertices was started and stopped before it finished, so 24 vertices remain open. The table lists what was searched.

<p align="center"><sub>Table 1. Graphs searched, and those without an <i>s</i>-partition.</sub></p>

<table align="center">
  <tr><th>graphs</th><th>number</th><th><i>s</i></th><th>without an <i>s</i>-partition</th></tr>
  <tr><td>3-edge-connected, 5 to 10 vertices</td><td align="right">5,289,270</td><td>5 to <i>m</i> − 1</td><td align="right">0</td></tr>
  <tr><td>2-edge-connected cubic, 4 to 18 vertices</td><td align="right">44,327</td><td>4 to <i>m</i> − 1</td><td align="right">0</td></tr>
  <tr><td>rings of up to 8 two-terminal blocks, at most 42 vertices</td><td align="right">452,724</td><td><i>s</i> ≥ 4 dividing <i>m</i></td><td align="right">93</td></tr>
</table>

The 93 rings without an $`s`$-partition have $`s = 4`$ at 40 vertices and $`s = 9`$ at 30, 36 and 42 vertices. The four
rings found at 30 vertices are all isomorphic to $`R_3(B)`$.

## 4. Discussion

By our reading of the proof of Theorem 1.2 in [1], the ring $`R_s(B_t)`$ has $`s(14 + 8t)`$ vertices and the least
$`t`$ allowed for $`s = 9`$ is $`t = 1`$, which gives 198 vertices. The paper makes no claim about the smallest examples.
If a search of 24 vertices finds nothing, then 30 is the least number of vertices of a cubic 2-edge-connected graph
without a 9-partition. No counterexample to the conjecture of [2] was found.

## Appendix A. Verification

The script below needs Python and networkx. It builds $`R_3(B)`$ and prints its numbers of vertices and edges, its
degrees and its edge connectivity: `30 45 {3} 2`.

```python
import networkx as nx
G = nx.Graph()
for i in range(3):                      # three copies of the block B, at offsets 0, 10, 20
    o = 10 * i
    for a, b in [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:   # two copies of K4 - e on 0-3 and 4-7
        G.add_edge(o + a, o + b); G.add_edge(o + 4 + a, o + 4 + b)
    G.add_edges_from([(o + 8, o), (o + 8, o + 4), (o + 9, o + 1), (o + 9, o + 5)])   # u = o + 8, v = o + 9
    G.add_edge(o + 9, (o + 18) % 30)    # v of this block to u of the next
print(G.number_of_nodes(), G.number_of_edges(), {d for _, d in G.degree()}, nx.edge_connectivity(G))
```

The repository's check rebuilds the graph, lists its connected 9-edge subgraphs and runs the exact cover, in about two
minutes.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_spartition.py ']^??W]GP?????B?B_??????K??w?p??G_?????????@_??F????????????W???F???W_?_?P?' 3 5 9
```

<details><summary>graph6</summary>

```
]^??W]GP?????B?B_??????K??w?p??G_?????????@_??F????????????W???F???W_?_?P?
```
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code.

## References

1. J. Barát, Z. L. Blázsik, E. Máčajová and J. Mazák, *Simple cubic graphs without connected s-partitions*, preprint
   (2026), [arXiv:2612.40746](https://arxiv.org/abs/2612.40746).
2. M. Jünger, G. Reinelt and W. R. Pulleyblank, *On partitioning the edges of graphs into connected subgraphs*,
   J. Graph Theory **9** (1985), 539–549.
3. C. Davis, *The Jünger–Reinelt–Pulleyblank conjecture on connected edge partitions* (27 December 2026),
   github.com/1337isnot1337/solved-conjectures, results/connected-edge-partitions, with a Lean proof.

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
