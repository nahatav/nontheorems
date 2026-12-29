# Unimodal intervals of graphs

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | Every interval of the poset of graphs under induced containment, and of its subposet of connected graphs, has a unimodal rank sequence. |
| **Source** | [arXiv 1806.01821, Conjecture 5.2](https://arxiv.org/abs/1806.01821) |
| **Finding** | Counterexample for connected graphs at 7 vertices; for all graphs, the smallest has 8. |
| **Novelty** | new |
| **Checked by** | Lean kernel (connected case); nauty and a second program |
| **Prior-work search** | 2026-12-28: arXiv, web, GitHub code, GitHub issues, hexagonmath. Found: Stanton 1987 and arXiv 2602.16355 settle the general case, not the connected case. D. Ireland (hexagonmath 2612.07619, 25 Dec 2026, one day after our v0.1.0) independently gives the same smallest counterexamples, 8 vertices and 7 for connected graphs, and traces the [K1, G] form of the question to Goldberg in the 1960s (Vizing 1968). |
| **Review** | ⏳ Pending |
| **Objects** | `FEhf?`, `G?zVf_` |

## Check it

```bash
python -m nontheorems verify arxiv-1806.01821-c5.2      # every step below
```

- `python verify/recheck_poset_canon.py` prints a line matching `FEhf\? connected \[1, 1, 1, 3, 2, 3, 1\] unimodal: False`
- `python verify/check_graph_poset.py FEhf?` prints a line matching `connected induced subgraph classes by order: \[1, 1, 1, 3, 2, 3, 1\]`
- `python verify/check_graph_poset.py G?zVf_` prints a line matching `all induced subgraph classes by order: \[1, 2, 3, 6, 5, 6, 2, 1\]`
- `python verify/check_lean.py verify/lean/Nontheorems/GraphPoset.lean` prints a line matching `checked by the Lean kernel`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#5-unimodal-intervals-in-the-poset-of-graphs); working notes: [problems/graph-poset-unimodal.md](../../problems/graph-poset-unimodal.md).
Search code: [`src/graphposet/unimodal.cpp`](../../src/graphposet/unimodal.cpp).
