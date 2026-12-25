# Conjecture 5.2, the poset of graphs ordered by induced containment

## Conjecture

J. P. Smith, *The poset of graphs ordered by induced containment*, J. Combin. Theory Ser. A (2019), arXiv 1806.01821.
Every interval in the poset of graphs, and in the poset of connected graphs, ordered by induced containment, has a
unimodal rank sequence.

## Counterexample

<img src="figures/smith-poset.png" width="380" alt="A 6-cycle with one vertex joined to every other cycle vertex">

A 6-cycle 0–3–1–5–2–4–0 with a seventh vertex, 6, joined to 0, 1 and 2. Edges 0–3, 0–4, 0–6, 1–3, 1–5, 1–6, 2–4, 2–5, 2–6.

Its connected induced subgraphs, counted up to isomorphism by number of vertices.

| vertices | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| subgraphs | 1 | 1 | 1 | 3 | 2 | 3 | 1 |

So in the poset of connected graphs, the interval from the one-vertex graph to this graph has rank sequence
1, 1, 1, 3, 2, 3, 1, which is not unimodal. No connected graph on 6 or fewer vertices gives such an interval.

<img src="figures/smith-poset-subgraphs.png" width="340" alt="The connected induced subgraphs by size">

## Checks

The counts were computed by two separate programs and are proved in Lean 4
([GraphPoset.lean](../lean/Nontheorems/GraphPoset.lean)). To rerun, `python verify/recheck_poset_canon.py`.

graph6 `FEhf?`
