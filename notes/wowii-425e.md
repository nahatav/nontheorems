# Written on the Wall II, conjecture 425e

Conjecture 425e of Graffiti.pc [1] fails for a graph on 12 vertices: its independent domination number is 5, while the
right-hand side is 4. It is the smallest counterexample.

## Statement

The conjecture is 425e of *Written on the Wall II* [1], where it is listed as open. For every connected graph $`G`$ on
$`n > 3`$ vertices,

```math
i(G) \le 4\,\lvert T_{\min}(G)\rvert + \lvert E(G[D])\rvert,
```

where $`i(G)`$ is the independent domination number, $`T_{\min}(G)`$ is the set of vertices in the fewest triangles,
and $`D`$ is the set of vertices $`v`$ with $`N[u] \subseteq N[v]`$ for some vertex $`u \ne v`$.

## Counterexample

<p align="center">
  <img src="figures/wowii-425e.png" width="380" alt="The 12-vertex graph">
  <br>
  <sub>Figure 1. The graph on 12 vertices and 27 edges.</sub>
</p>

Claim 1. The graph in Figure 1 has $`T_{\min}(G) = \{0\}`$ and $`D = \{1\}`$, so the right-hand side is
$`4 \cdot 1 + 0 = 4`$, and

```math
i(G) = 5 \;>\; 4,
```

attained for example by $`\{0, 2, 3, 4, 5\}`$. So it breaks the conjecture. No graph on 11 or fewer vertices is a
counterexample.

## Further examples

The left side can exceed the right by as much as you like. Adding a pendant vertex to $`K_{m,m,m}`$ gives
$`i(G) = m`$, while the right-hand side stays 4, so the conjecture fails for every $`m \ge 5`$.

## How to check

The short script below needs only Python. It finds $`i(G)`$ by trying every vertex set, then computes $`T_{\min}`$,
$`D`$ and the right-hand side.

```python
import itertools
edges = [(0, 1), (1, 9), (1, 10), (1, 11), (2, 9), (2, 10), (2, 11), (3, 6), (3, 7), (3, 8), (3, 11), (4, 6),
         (4, 7), (4, 8), (4, 11), (5, 6), (5, 7), (5, 8), (5, 9), (5, 10), (5, 11), (6, 10), (7, 10), (8, 9),
         (8, 10), (8, 11), (10, 11)]
n = 12
N = {v: {v} for v in range(n)}                                    # closed neighbourhoods
for u, v in edges: N[u].add(v); N[v].add(u)
def independent_dominating(S):
    return all(v not in N[u] for u, v in itertools.combinations(S, 2)) and set().union(*(N[u] for u in S)) == set(range(n))
i = min(len(S) for r in range(1, n + 1) for S in itertools.combinations(range(n), r) if independent_dominating(S))
tri = [sum(1 for a, b in itertools.combinations(N[v] - {v}, 2) if b in N[a]) for v in range(n)]
T = [v for v in range(n) if tri[v] == min(tri)]
D = [v for v in range(n) if any(u != v and N[u] <= N[v] for u in range(n))]
ED = sum(1 for u, v in edges if u in D and v in D)
print(i, T, D, 4 * len(T) + ED)                                   # 5 [0] [1] 4
```

The values are also proved in Lean 4 ([Wowii425e.lean](../lean/Nontheorems/Wowii425e.lean)), and a SAT search rules
out every smaller graph.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/recheck_425e.py
```

<details><summary>Edge list and graph6</summary>

0–1, 1–9, 1–10, 1–11, 2–9, 2–10, 2–11, 3–6, 3–7, 3–8, 3–11, 4–6, 4–7, 4–8, 4–11, 5–6, 5–7, 5–8, 5–9, 5–10, 5–11, 6–10, 7–10, 8–9, 8–10, 8–11, 10–11

graph6 `K_??ww[XJNNd`
</details>

Not yet reviewed.

## References

1. E. DeLaViña, *Written on the Wall II* (conjectures of Graffiti.pc), conjecture 425e.
