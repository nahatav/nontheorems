# The poset of graphs ordered by induced containment, Conjecture 5.2

## Conjecture

J. P. Smith, *The poset of graphs ordered by induced containment*, J. Combin. Theory Ser. A (2019), arXiv 1806.01821.
Every interval of the poset of graphs, and of the poset of connected graphs, ordered by induced containment, has a
unimodal rank sequence.

## Counterexample

<img src="figures/smith-poset.png" width="380" alt="A 6-cycle with one vertex joined to every other cycle vertex">

A 6-cycle with one more vertex joined to every other vertex of the cycle. Its connected induced subgraphs, counted up
to isomorphism by number of vertices, are

| vertices | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| connected induced subgraphs | 1 | 1 | 1 | 3 | **2** | 3 | 1 |

so the interval from the one-vertex graph to this graph, in the poset of connected graphs, is not unimodal. No connected
graph on 6 or fewer vertices gives such an interval.

<img src="figures/smith-poset-subgraphs.png" width="340" alt="The connected induced subgraphs by size">

## Checks

The counts are computed by two separate programs and proved in Lean 4
([GraphPoset.lean](../lean/Nontheorems/GraphPoset.lean)). To rerun, `python verify/recheck_poset_canon.py`.

<details><summary>Edge list and graph6</summary>

0–3, 0–4, 0–6, 1–3, 1–5, 1–6, 2–4, 2–5, 2–6

graph6 `FEhf?`
</details>
