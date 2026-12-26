# Unimodal intervals in the poset of graphs

Conjecture 5.2 of Smith [1] fails for connected graphs: in the poset of connected graphs ordered by induced
containment, the interval below a graph on 7 vertices has rank sequence 1, 1, 1, 3, 2, 3, 1, which is not unimodal.

## Statement

The conjecture is Conjecture 5.2 of [1]. Order unlabelled graphs by induced containment. Every interval of this poset,
and of the subposet of connected graphs, has a unimodal rank sequence.

For all graphs the conjecture already fails by older work (Stanton 1987, and a 24-vertex example is noted in [2]). We
found no earlier counterexample for connected graphs.

## Counterexample

<p align="center">
  <img src="figures/smith-poset.png" width="380" alt="A 6-cycle with one vertex joined to every other cycle vertex">
  <br>
  <sub>Figure 1. A 6-cycle with one more vertex joined to every other vertex of the cycle.</sub>
</p>

Claim 1. Counted up to isomorphism by number of vertices, the connected induced subgraphs of the graph in Figure 1 are

```math
1,\; 1,\; 1,\; 3,\; 2,\; 3,\; 1 \qquad (1 \text{ to } 7 \text{ vertices}).
```

This is the rank sequence of the interval from the one-vertex graph to this graph, in the poset of connected graphs.
It drops from 3 to 2 and rises again to 3, so it is not unimodal. Figure 2 shows the subgraphs.

<p align="center">
  <img src="figures/smith-poset-subgraphs.png" width="340" alt="The connected induced subgraphs by size">
  <br>
  <sub>Figure 2. The connected induced subgraphs, one row per number of vertices; the dip at 5 vertices is in red.</sub>
</p>

## Further examples

This is the smallest example: no connected graph on 6 or fewer vertices gives such an interval. For all graphs, the
smallest examples have 8 vertices.

## How to check

The short script below needs Python and networkx. It lists the connected induced subgraphs up to isomorphism and
prints how many there are of each size.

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
([GraphPoset.lean](../lean/Nontheorems/GraphPoset.lean)).

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/recheck_poset_canon.py
```

<details><summary>Edge list and graph6</summary>

0–3, 0–4, 0–6, 1–3, 1–5, 1–6, 2–4, 2–5, 2–6

graph6 `FEhf?`
</details>

Not yet reviewed.

## References

1. J. P. Smith, *The poset of graphs ordered by induced containment*, J. Combin. Theory Ser. A (2019),
   [arXiv 1806.01821](https://arxiv.org/abs/1806.01821).
2. *An assortment of problems in permutation patterns: unimodality, equivalence, derangements, and sorting*,
   [arXiv 2602.16355](https://arxiv.org/abs/2602.16355) (2026).
