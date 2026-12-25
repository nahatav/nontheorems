# Written on the Wall II, conjecture 425e

## Conjecture

For a connected graph G with n > 3 vertices, i(G) ≤ 4|T_min(G)| + |E(G[D])|.

i(G) is the independent domination number, T_min(G) is the set of vertices in the fewest triangles, and D is the set of
vertices v with N[u] ⊆ N[v] for some other vertex u.

## Counterexample

<img src="figures/wowii-425e.png" width="380" alt="The 12-vertex graph">

12 vertices and 27 edges. Edges 0–1, 1–9, 1–10, 1–11, 2–9, 2–10, 2–11, 3–6, 3–7, 3–8, 3–11, 4–6, 4–7, 4–8, 4–11, 5–6, 5–7, 5–8, 5–9, 5–10, 5–11, 6–10, 7–10, 8–9, 8–10, 8–11, 10–11.

- i(G) = 5, for example the set {0, 2, 3, 4, 5}
- T_min(G) = {0}, since vertex 0 is the only vertex in no triangle
- D = {1}, so G[D] has no edges
- 4|T_min(G)| + |E(G[D])| = 4

So i(G) = 5 > 4. No graph on 11 or fewer vertices is a counterexample.

K_{m,m,m} with one pendant vertex has i(G) = m while the right side stays 4, so the gap can be as large as you like.

## Checks

The values were found by exhaustive search, the 12-vertex case is proved in Lean 4
([Wowii425e.lean](../lean/Nontheorems/Wowii425e.lean)), and a SAT search rules out smaller graphs.
To rerun, `python verify/recheck_425e.py`.

graph6 `K_??ww[XJNNd`
