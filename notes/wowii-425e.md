# Written on the Wall II, conjecture 425e

**The statement.** For a connected graph G on n > 3 vertices,

  i(G) ≤ 4·|T_min(G)| + |E(G[D])|,

where i(G) is the independent domination number, T_min(G) is the set of vertices that lie in the fewest triangles, and
D is the set of vertices v for which N[u] ⊆ N[v] for some other vertex u. (Written on the Wall II, no. 425e, 8 December 2010.)

## The graph

<img src="figures/wowii-425e.png" width="380" alt="The 12-vertex graph">

12 vertices, 27 edges: 0–1, 1–9, 1–10, 1–11, 2–9, 2–10, 2–11, 3–6, 3–7, 3–8, 3–11, 4–6, 4–7, 4–8, 4–11, 5–6, 5–7, 5–8, 5–9, 5–10, 5–11, 6–10, 7–10, 8–9, 8–10, 8–11, 10–11.

- **T_min(G) = {0}.** Vertex 0 (red) has degree 1, so it is the only vertex in no triangle.
- **D = {1}.** N[0] = {0, 1} ⊆ N[1], and no other closed neighbourhood is contained in another, so G[D] has no edges.
- **Right-hand side:** 4·1 + 0 = 4.
- **i(G) = 5.** For example {0, 2, 3, 4, 5} is independent and dominating, and no independent dominating set has 4 vertices
  (checked by exhaustive search over all vertex sets).

## A family

Take the complete tripartite graph K_{m,m,m} and attach one pendant vertex to a vertex x. The pendant vertex is the
only vertex in no triangle and x is the only vertex in D, so the right-hand side is 4, while i(G) = m. For m ≥ 5 the
left side is larger. Smaller graphs: no graph on 11 or fewer vertices has this property (SAT search, cross-checked by
brute force on small orders).

If |T_min(G)| is read as the smallest number of triangles at a vertex instead, the right-hand side is 0 and the same
graphs give the same conclusion.

## How it was checked

- An exhaustive check of i(G), T_min(G) and D for the 12-vertex graph, under both readings of T_min.
- A formal proof of the 12-vertex case in the Lean 4 proof assistant (file
  [lean/Nontheorems/Wowii425e.lean](../lean/Nontheorems/Wowii425e.lean)), checked by the Lean kernel.

To rerun the check: `python verify/recheck_425e.py` in this repository (Python 3 with networkx).

The graph in graph6 format, for use in software: `K_??ww[XJNNd`.
