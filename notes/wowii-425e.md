# Written on the Wall II, conjecture 425e

## Statement

From Graffiti.pc, *Written on the Wall II*, maintained by E. DeLaViña, conjecture 425e. For every connected graph
$`G`$ on $`n > 3`$ vertices,

```math
i(G) \le 4\,\lvert T_{\min}(G)\rvert + \lvert E(G[D])\rvert,
```

where $`i(G)`$ is the independent domination number, $`T_{\min}(G)`$ is the set of vertices in the fewest triangles,
and $`D`$ is the set of vertices $`v`$ with $`N[u] \subseteq N[v]`$ for some vertex $`u \ne v`$.

The conjecture is listed as open.

## Counterexample

<img src="figures/wowii-425e.png" width="380" alt="The 12-vertex graph">

A graph with 12 vertices and 27 edges.

- $`i(G) = 5`$, for example with $`\{0, 2, 3, 4, 5\}`$.
- $`T_{\min}(G) = \{0\}`$ and $`D = \{1\}`$, so the right-hand side is $`4 \cdot 1 + 0 = 4`$.

It is the smallest: no graph on 11 or fewer vertices is a counterexample.

## Further examples

The gap can be made as large as you like: adding a pendant vertex to $`K_{m,m,m}`$ gives $`i(G) = m`$, while the
right-hand side stays 4.

## How to check

The values for the 12-vertex graph are proved in Lean 4 ([Wowii425e.lean](../lean/Nontheorems/Wowii425e.lean)), and a
SAT search rules out every smaller graph.

```
python verify/recheck_425e.py
```

<details><summary>Edge list and graph6</summary>

0–1, 1–9, 1–10, 1–11, 2–9, 2–10, 2–11, 3–6, 3–7, 3–8, 3–11, 4–6, 4–7, 4–8, 4–11, 5–6, 5–7, 5–8, 5–9, 5–10, 5–11, 6–10, 7–10, 8–9, 8–10, 8–11, 10–11

graph6 `K_??ww[XJNNd`
</details>

Not yet reviewed.
