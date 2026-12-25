# Eigenvalues in the interval (−1, 0)

## Question

P. Wocjan and C. Elphick, arXiv 1709.04009. Does every graph on n vertices have at most (n − 1)/2 adjacency eigenvalues
strictly between −1 and 0? Their note reports a 31-vertex graph with more.

## Graph

<img src="figures/wocjan-elphick.png" width="380" alt="The 12-vertex graph">

12 vertices and 33 edges. Edges 0–3, 0–8, 0–10, 0–11, 1–4, 1–6, 1–9, 1–11, 2–5, 2–7, 2–9, 2–10, 3–6, 3–8, 3–9, 3–10, 3–11, 4–6, 4–7, 4–9, 4–10, 4–11, 5–7, 5–8, 5–9, 5–10, 5–11, 6–11, 7–9, 8–10, 9–10, 9–11, 10–11.

Characteristic polynomial (x⁴ − 2x³ − 20x² − 20x − 4)(x⁴ + x³ − 5x² − 5x − 1)².

Eigenvalues, rounded, −2.7865, −2.3089 (twice), −0.8894, −0.6734 (twice), −0.2838 (twice), −0.2714, 2.2661 (twice),
5.9473.

Six eigenvalues lie in (−1, 0), more than (n − 1)/2 = 5.5. No graph on 11 or fewer vertices has more than (n − 1)/2.

## Checks

The count is exact, from the factored polynomial with Sturm sequences in rational arithmetic. Smaller orders are ruled
out by interlacing (deleting a vertex removes at most one eigenvalue from the interval) and an exhaustive check of all
274,668 graphs on 9 vertices and their one-vertex extensions. To rerun, `python verify/recheck_inertia_charpoly.py`.

graph6 `KCOapYS^Txzr`
