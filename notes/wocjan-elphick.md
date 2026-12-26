# Eigenvalues in the interval (−1, 0)

A graph on 12 vertices has 6 adjacency eigenvalues in $`(-1, 0)`$, more than the $`(n-1)/2 = 5.5`$ allowed by the
conjecture of Wocjan and Elphick [1], and it also breaks their companion bound. It is the smallest graph that does.

## Statement

The conjectures are from [1]. Every graph on $`n`$ vertices has at most $`(n-1)/2`$ adjacency eigenvalues in the
interval $`(-1, 0)`$. A companion conjecture in the same note says $`n^-(G) + n^-(\overline{G}) \le \tfrac32 (n-1)`$,
where $`n^-`$ counts negative eigenvalues and $`\overline{G}`$ is the complement.

The conjecture was withdrawn by the authors in 2019, after they found a circulant graph on 31 vertices with more.

## Counterexample

<p align="center">
  <img src="figures/wocjan-elphick.png" width="380" alt="The 12-vertex graph">
  <br>
  <sub>Figure 1. The graph on 12 vertices and 33 edges.</sub>
</p>

Claim 1. The graph in Figure 1 has characteristic polynomial

```math
(x^4 - 2x^3 - 20x^2 - 20x - 4)\,(x^4 + x^3 - 5x^2 - 5x - 1)^2 ,
```

6 eigenvalues in $`(-1, 0)`$, against $`(n-1)/2 = 5.5`$, and $`n^-(G) + n^-(\overline{G}) = 17`$, against $`16.5`$. So
it breaks both conjectures.

## Further examples

It is the smallest: no graph on 11 or fewer vertices breaks either bound. Smaller graphs are ruled out by an exhaustive
search up to 9 vertices and an interlacing argument for 10 and 11.

## How to check

The short script below needs only Python and numpy. It prints the eigenvalues, the number in $`(-1, 0)`$, and
$`n^-(G) + n^-(\overline{G})`$. No eigenvalue is within 0.1 of $`-1`$ or $`0`$, so floating point is safe here.

```python
import numpy as np
edges = [(0, 3), (0, 8), (0, 10), (0, 11), (1, 4), (1, 6), (1, 9), (1, 11), (2, 5), (2, 7), (2, 9), (2, 10),
         (3, 6), (3, 8), (3, 9), (3, 10), (3, 11), (4, 6), (4, 7), (4, 9), (4, 10), (4, 11), (5, 7), (5, 8),
         (5, 9), (5, 10), (5, 11), (6, 11), (7, 9), (8, 10), (9, 10), (9, 11), (10, 11)]
n = 12
A = np.zeros((n, n))
for u, v in edges: A[u, v] = A[v, u] = 1
ev = np.linalg.eigvalsh(A)
evc = np.linalg.eigvalsh(1 - np.eye(n) - A)                       # the complement
print(ev.round(4))
print(((ev > -1) & (ev < 0)).sum(), (n - 1) / 2)                  # 6 against 5.5
print((ev < 0).sum() + (evc < 0).sum(), 1.5 * (n - 1))            # 17 against 16.5
```

The repository's script makes both counts exact, by counting real roots of the characteristic polynomials of the graph
and its complement in rational arithmetic.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/recheck_inertia_charpoly.py
```

<details><summary>Eigenvalues, edge list and graph6</summary>

−2.7865, −2.3089 (×2), −0.8894, −0.6734 (×2), −0.2838 (×2), −0.2714, 2.2661 (×2), 5.9473

0–3, 0–8, 0–10, 0–11, 1–4, 1–6, 1–9, 1–11, 2–5, 2–7, 2–9, 2–10, 3–6, 3–8, 3–9, 3–10, 3–11, 4–6, 4–7, 4–9, 4–10, 4–11, 5–7, 5–8, 5–9, 5–10, 5–11, 6–11, 7–9, 8–10, 9–10, 9–11, 10–11

graph6 `KCOapYS^Txzr`
</details>

Not yet reviewed.

## References

1. P. Wocjan and C. Elphick, [arXiv 1709.04009](https://arxiv.org/abs/1709.04009) (2017; withdrawn 2019).
