<h1 align="center">A seven-vertex counterexample to Smith's unimodality conjecture for connected graphs</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by the Lean proof assistant and a proof that can be checked by hand, and every value again by separately written code. Authors' review: pending. We found no earlier publication of this result. Earlier work last searched on 28 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Conjecture 5.2 of Smith [1] states that every interval in the poset of graphs ordered by induced
containment, and in its subposet of connected graphs, has a unimodal rank sequence. For all graphs this was already
known to fail. We show that it fails for connected graphs too: below a graph on 7 vertices, the interval has rank
sequence 1, 1, 1, 3, 2, 3, 1. The proof is a short count using the symmetry of the graph, and no smaller connected
graph gives a counterexample.

<p align="center">
  <img src="figures/smith-poset.png" width="380" alt="A 6-cycle with one vertex joined to every other cycle vertex">
  <br>
  <sub>Figure 1. The graph <i>G</i>: a 6-cycle with one more vertex joined to every other vertex of the cycle.</sub>
</p>

## 1. Introduction

Order the unlabelled graphs by induced containment: $`H \le G`$ if $`H`$ is isomorphic to an induced subgraph of
$`G`$. The rank of a graph is its number of vertices. Conjecture 5.2 of [1] states that every interval of this poset,
and of its subposet of connected graphs, has a unimodal rank sequence. For the full poset the answer was already known in effect:
Stanton found non-unimodal examples for the analogous question on partitions in 1987, and the survey [2] notes that
the disjoint union $`K_8 + K_8 + K_4 + K_4`$ is a counterexample. A disjoint union of cliques is not connected, and we
know of no earlier counterexample for connected graphs. D. Ireland [3] found the same smallest counterexamples
independently, one day after this note first appeared.

In the connected poset the interval $`[K_1, G]`$ consists of the connected induced subgraphs of $`G`$ up to
isomorphism, so its rank sequence counts them by number of vertices.

**Proposition 1.** *For the graph* $`G`$ *of Figure 1, the interval* $`[K_1, G]`$ *in the poset of connected graphs
has rank sequence*

```math
1,\; 1,\; 1,\; 3,\; 2,\; 3,\; 1 \qquad (1 \text{ to } 7 \text{ vertices}),
```

*which is not unimodal.*

## 2. Proof of Proposition 1

Label the vertices as in the data below: the hub 6 is joined to 0, 1 and 2, and the vertices 3, 4 and 5 subdivide the
pairs $`\{0, 1\}`$, $`\{0, 2\}`$ and $`\{1, 2\}`$. Equivalently, $`G`$ is $`K_4`$ with the three edges of one triangle
subdivided. Every permutation of $`\{0, 1, 2\}`$, together with the matching permutation of $`\{3, 4, 5\}`$, is an
automorphism. The graph is bipartite, with parts $`\{0, 1, 2\}`$ and $`\{3, 4, 5, 6\}`$, so all its induced subgraphs
are triangle-free.

With at most 3 vertices the only connected triangle-free graphs are $`K_1`$, $`K_2`$ and the path $`P_3`$, and each
occurs. With 4 vertices the connected triangle-free graphs are $`P_4`$, the claw $`K_{1,3}`$ and the cycle $`C_4`$, and
they occur on $`\{4, 0, 3, 1\}`$, $`\{6, 0, 1, 2\}`$ and $`\{0, 3, 1, 6\}`$. This gives 1, 1, 1, 3.

For 6 vertices, delete one vertex. Up to symmetry there are three choices. Deleting 6 leaves the cycle $`C_6`$;
deleting 0 leaves a 4-cycle with a pendant vertex at each of two opposite vertices; deleting 3 leaves a graph with 7 edges. These are
connected and pairwise non-isomorphic, so the count is 3.

For 5 vertices, delete two. The 21 pairs fall into six orbits under the symmetry: $`\{6, 0\}`$, $`\{6, 3\}`$,
$`\{0, 1\}`$, $`\{3, 4\}`$, an adjacent pair $`\{0, 3\}`$ and a non-adjacent pair $`\{0, 5\}`$. Deleting $`\{0, 1\}`$
isolates the vertex 3. Deleting $`\{6, 0\}`$, $`\{6, 3\}`$ or $`\{0, 5\}`$ leaves the path $`P_5`$, and deleting
$`\{3, 4\}`$ or $`\{0, 3\}`$ leaves a 4-cycle with a pendant vertex. So the count is 2, and with $`G`$ itself the
sequence is 1, 1, 1, 3, 2, 3, 1. It decreases from 3 to 2 and then increases to 3, so it is not unimodal.
$`\blacksquare`$

<p align="center">
  <img src="figures/smith-poset-subgraphs.png" width="340" alt="The connected induced subgraphs by size">
  <br>
  <sub>Figure 2. The connected induced subgraphs of <i>G</i>, one row per number of vertices; the dip at 5 vertices is in red.</sub>
</p>

## 3. Minimality

An exhaustive check of every interval $`[H, G]`$ shows that no connected graph on 6 or fewer vertices gives a
non-unimodal interval in the connected poset. The same graph also gives non-unimodal intervals $`[K_2, G]`$ and
$`[P_3, G]`$. For the poset of all graphs, the smallest counterexamples have 8 vertices; one is the graph with graph6
code `G?zVf_`, whose induced subgraphs number 1, 2, 3, 6, 5, 6, 2, 1 by order.

## Appendix A. Verification

The script below needs Python and networkx. It lists the connected induced subgraphs up to isomorphism and prints how
many there are of each size.

```python
import itertools, networkx as nx
G = nx.Graph([(0, 3), (0, 4), (0, 6), (1, 3), (1, 5), (1, 6), (2, 4), (2, 5), (2, 6)])
counts = []
for size in range(1, 8):
    kinds = []                                       # connected induced subgraphs, up to isomorphism
    for S in itertools.combinations(G, size):
        H = G.subgraph(S)
        if nx.is_connected(H) and not any(nx.is_isomorphic(H, K) for K in kinds):
            kinds.append(H)
    counts.append(len(kinds))
print(counts)                                        # [1, 1, 1, 3, 2, 3, 1]
```

The counts are also computed by two separate programs in the repository and proved in Lean 4
([GraphPoset.lean](../verify/lean/Nontheorems/GraphPoset.lean)).

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/recheck_poset_canon.py
```

<details><summary>Edge list and graph6</summary>

0–3, 0–4, 0–6, 1–3, 1–5, 1–6, 2–4, 2–5, 2–6

graph6 `FEhf?`
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. J. P. Smith, *The poset of graphs ordered by induced containment*, J. Combin. Theory Ser. A **168** (2019),
   348–373, [doi:10.1016/j.jcta.2019.06.009](https://doi.org/10.1016/j.jcta.2019.06.009).
2. V. Vatter, *An assortment of problems in permutation patterns: unimodality, equivalence, derangements, and
   sorting*, Discrete Math. Theor. Comput. Sci. **28** (2026), no. 1,
   [doi:10.46298/dmtcs.17543](https://doi.org/10.46298/dmtcs.17543).
3. D. Ireland, preprint, hexagonmath.org/abs/2612.07619 (25 December 2026).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
