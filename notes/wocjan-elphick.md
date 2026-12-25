# Eigenvalues in the interval (−1, 0)

## Conjecture

P. Wocjan and C. Elphick, arXiv 1709.04009. Every graph on $`n`$ vertices has at most $`(n-1)/2`$ adjacency
eigenvalues in the interval $`(-1, 0)`$. The authors withdrew this in 2019 after finding a circulant graph on 31
vertices with more.

## Smallest counterexample

<img src="figures/wocjan-elphick.png" width="380" alt="The 12-vertex graph">

This graph has 12 vertices and 33 edges, and characteristic polynomial

```math
(x^4 - 2x^3 - 20x^2 - 20x - 4)\,(x^4 + x^3 - 5x^2 - 5x - 1)^2 .
```

Six of its eigenvalues lie in $`(-1, 0)`$, while $`(n-1)/2 = 5.5`$. No graph on 11 or fewer vertices has more than
$`(n-1)/2`$, so 12 vertices is the smallest possible.
The same graph also breaks the companion bound in the note, $`n^-(G) + n^-(\overline{G}) \le \tfrac32 (n-1)`$, with
$`17 > 16.5`$, where $`n^-`$ counts negative eigenvalues and $`\overline{G}`$ is the complement.

## Checks

The count is exact, from the factored polynomial in rational arithmetic. Smaller graphs are ruled out by an exhaustive search up
to 9 vertices and an interlacing argument for 10 and 11. To rerun, `python verify/recheck_inertia_charpoly.py`.

<details><summary>Eigenvalues, edge list and graph6</summary>

−2.7865, −2.3089 (×2), −0.8894, −0.6734 (×2), −0.2838 (×2), −0.2714, 2.2661 (×2), 5.9473

0–3, 0–8, 0–10, 0–11, 1–4, 1–6, 1–9, 1–11, 2–5, 2–7, 2–9, 2–10, 3–6, 3–8, 3–9, 3–10, 3–11, 4–6, 4–7, 4–9, 4–10, 4–11, 5–7, 5–8, 5–9, 5–10, 5–11, 6–11, 7–9, 8–10, 9–10, 9–11, 10–11

graph6 `KCOapYS^Txzr`
</details>
