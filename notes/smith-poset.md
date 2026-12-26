# Unimodal intervals in the poset of graphs

## Statement

From J. P. Smith, *The poset of graphs ordered by induced containment*, J. Combin. Theory Ser. A (2019),
[arXiv 1806.01821](https://arxiv.org/abs/1806.01821), Conjecture 5.2. Order unlabelled graphs by induced containment.
Every interval of this poset, and of the subposet of connected graphs, has a unimodal rank sequence.

For all graphs the conjecture already fails by older work (Stanton 1987, and a 24-vertex example is noted in
[arXiv 2602.16355](https://arxiv.org/abs/2602.16355)). We found no earlier counterexample for connected graphs.

## Counterexample

<img src="figures/smith-poset.png" width="380" alt="A 6-cycle with one vertex joined to every other cycle vertex">

A 6-cycle with one more vertex joined to every other vertex of the cycle. Its connected induced subgraphs, counted up
to isomorphism by number of vertices:

| vertices | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| connected induced subgraphs | 1 | 1 | 1 | 3 | **2** | 3 | 1 |

- This is the rank sequence of the interval from the one-vertex graph to this graph, in the poset of connected graphs.
- It drops from 3 to 2 and rises again to 3, so it is not unimodal.

This is the smallest example: no connected graph on 6 or fewer vertices gives such an interval. For all graphs, the smallest examples
have 8 vertices.

<img src="figures/smith-poset-subgraphs.png" width="340" alt="The connected induced subgraphs by size">

## How to check

The counts are computed by two separate programs and proved in Lean 4
([GraphPoset.lean](../lean/Nontheorems/GraphPoset.lean)).

```
python verify/recheck_poset_canon.py
```

<details><summary>Edge list and graph6</summary>

0–3, 0–4, 0–6, 1–3, 1–5, 1–6, 2–4, 2–5, 2–6

graph6 `FEhf?`
</details>

Not yet reviewed.
