# Eigenvalues in the interval (-1, 0)

**The question.** P. Wocjan and C. Elphick, arXiv 1709.04009, asked whether a graph on n vertices has at most (n − 1)/2
adjacency eigenvalues strictly between −1 and 0. Their note reports a 31-vertex graph with more.

## The graph

<img src="figures/wocjan-elphick.png" width="380" alt="The 12-vertex graph">

12 vertices, 33 edges: 0–3, 0–8, 0–10, 0–11, 1–4, 1–6, 1–9, 1–11, 2–5, 2–7, 2–9, 2–10, 3–6, 3–8, 3–9, 3–10, 3–11, 4–6, 4–7, 4–9, 4–10, 4–11, 5–7, 5–8, 5–9, 5–10, 5–11, 6–11, 7–9, 8–10, 9–10, 9–11, 10–11.

Its characteristic polynomial factors over the integers as

  (x⁴ − 2x³ − 20x² − 20x − 4) · (x⁴ + x³ − 5x² − 5x − 1)²,

and its eigenvalues are approximately

  −2.7865, −2.3089 (twice), −0.8894, −0.6734 (twice), −0.2838 (twice), −0.2714, 2.2661 (twice), 5.9473.

Six of them lie in (−1, 0), while (n − 1)/2 = 5.5.

No graph on 11 or fewer vertices has more than (n − 1)/2 eigenvalues in (−1, 0). By interlacing, deleting a vertex removes
at most one eigenvalue from (−1, 0), so such a graph on 11 vertices would contain one on 10 vertices, and one on 10
vertices would need every 9-vertex induced subgraph to have at least 4. Among all 274,668 graphs on 9 vertices exactly 6
have 4, and none of the 512 ways of adding a vertex to any of them gives 5.

## How it was checked

The count is exact, not numerical: the number of eigenvalues in (−1, 0) is read off the factorisation above by Sturm
sequences in rational arithmetic, counting each factor with its multiplicity.

To rerun the check: `python verify/recheck_inertia_charpoly.py` in this repository (Python 3 with sympy and networkx).

The graph in graph6 format, for use in software: `KCOapYS^Txzr`.
