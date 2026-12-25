# The poset of connected graphs: Conjecture 5.2

**The statement.** J. P. Smith, *The poset of graphs ordered by induced containment* (J. Combin. Theory Ser. A, 2019;
arXiv 1806.01821), Conjecture 5.2: every interval of the poset of graphs, and of the poset of connected graphs, ordered by
induced containment, has a unimodal rank sequence.

## The graph

<img src="figures/smith-poset.png" width="380" alt="A 6-cycle with one vertex joined to every other cycle vertex">

A 6-cycle 0–3–1–5–2–4–0 with a seventh vertex, 6, joined to 0, 1 and 2. Edges: 0–3, 0–4, 0–6, 1–3, 1–5, 1–6, 2–4, 2–5, 2–6.

## Its connected induced subgraphs

Counted up to isomorphism, by number of vertices:

| vertices | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| connected induced subgraphs | 1 | 1 | 1 | 3 | 2 | 3 | 1 |

So the interval from the one-vertex graph to this graph, in the poset of connected graphs, has rank sequence
1, 1, 1, 3, 2, 3, 1. All of them are drawn below.

<img src="figures/smith-poset-subgraphs.png" width="340" alt="The connected induced subgraphs by size">

No connected graph on 6 or fewer vertices gives a non-unimodal interval of this kind (checked by exhaustive search).

## How it was checked

- The subgraph counts were computed twice, with nauty's canonical labelling and with separately written isomorphism code.
- The counts are also proved in the Lean 4 proof assistant (file [lean/Nontheorems/GraphPoset.lean](../lean/Nontheorems/GraphPoset.lean)),
  checked by the Lean kernel.

To rerun the check: `python verify/recheck_poset_canon.py` in this repository (Python 3).

The graph in graph6 format, for use in software: `FEhf?`.
