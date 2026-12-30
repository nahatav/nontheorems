<h1 align="center">A twelve-vertex counterexample to the conjectures of Wocjan and Elphick on eigenvalues in (−1, 0)</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand and an exact computation, and every value again by separately written code. Authors' review: pending. Others published part of this first, and the note credits them. Earlier work last searched on 24 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Wocjan and Elphick [1] conjectured that a graph on $`n`$ vertices has at most $`(n-1)/2`$ adjacency
eigenvalues in the open interval $`(-1, 0)`$, and stated a companion bound for the negative eigenvalues of a graph and
its complement. They withdrew the note after finding a circulant counterexample on 31 vertices. We give a graph on
12 vertices that violates both bounds, with 6 eigenvalues in $`(-1, 0)`$ against 5.5, and show that no smaller graph
does. The proof needs only the factored characteristic polynomial and Descartes' rule of signs.

<p align="center">
  <img src="figures/wocjan-elphick.png" width="380" alt="The 12-vertex graph">
  <br>
  <sub>Figure 1. The graph <i>G</i> on 12 vertices and 33 edges.</sub>
</p>

## 1. Introduction

For a graph $`G`$ on $`n`$ vertices, write $`m(G)`$ for the number of eigenvalues of its adjacency matrix, counted with
multiplicity, that lie in $`(-1, 0)`$, and $`n^-(G)`$ for the number of negative eigenvalues. Let $`\overline{G}`$ be
the complement of $`G`$. The note [1] conjectures that every graph satisfies

```math
m(G) \;\le\; \frac{n-1}{2} \qquad\qquad (1)
```

and, as a companion statement,

```math
n^-(G) + n^-(\overline{G}) \;\le\; \frac32\,(n-1). \qquad\qquad (2)
```

**Proposition 1.** *The graph* $`G`$ *of Figure 1 has* $`n = 12`$*,* $`m(G) = 6 > 5.5`$ *and*
$`n^-(G) + n^-(\overline{G}) = 17 > 16.5`$*. Hence* $`G`$ *violates both (1) and (2).*

## 2. Proof of Proposition 1

The characteristic polynomials of $`G`$ and $`\overline{G}`$ factor over the integers as

```math
\begin{aligned}
\chi_G(x) &= p(x)\, q(x)^2, & p(x) &= x^4 - 2x^3 - 20x^2 - 20x - 4, & q(x) &= x^4 + x^3 - 5x^2 - 5x - 1,\\
\chi_{\overline{G}}(x) &= r(x)\, s(x)^2, & r(x) &= x^4 - 6x^3 - 2x^2 + 14x + 5, & s(x) &= x^4 + 3x^3 - 2x^2 - 4x - 1.
\end{aligned}
```

Every factor has only real roots, since it divides the characteristic polynomial of a symmetric matrix, and none has
the root 0. For such a polynomial $`f`$, Descartes' rule of signs is exact: the number of negative roots of $`f`$
equals the number of sign changes in the coefficients of $`f(-x)`$. These are $`+ + - + -`$ for $`p(-x)`$,
$`+ - - + -`$ for $`q(-x)`$, $`+ + - - +`$ for $`r(-x)`$ and $`+ - - + -`$ for $`s(-x)`$, with 3, 3, 2 and 3 changes.
Hence

```math
n^-(G) + n^-(\overline{G}) = (3 + 2\cdot 3) + (2 + 2 \cdot 3) = 17 > 16.5 .
```

For (1), we have $`p(-1) = -1`$, $`p(-\tfrac12) = \tfrac{21}{16}`$ and $`p(0) = -4`$, so $`p`$ has a root in each of
$`(-1, -\tfrac12)`$ and $`(-\tfrac12, 0)`$. Likewise $`q(-1) = -1`$, $`q(-\tfrac12) = \tfrac{3}{16}`$ and $`q(0) = -1`$,
so $`q`$ has a root in each of the same intervals. Since $`p(-1)`$ and $`p(0)`$ have the same sign, $`p`$ has an even
number of roots in $`(-1, 0)`$; it has three negative roots and at least two in that interval, so exactly two. The same
holds for $`q`$, whose roots count twice in $`\chi_G`$. Hence $`m(G) = 2 + 2 \cdot 2 = 6`$. $`\blacksquare`$

To four decimal places the eigenvalues of $`G`$ in $`(-1, 0)`$ are $`-0.8894`$, $`-0.6734`$ (twice), $`-0.2838`$ (twice)
and $`-0.2714`$.

## 3. Minimality

No graph on 11 or fewer vertices violates (1) or (2). By interlacing, deleting a vertex lowers $`m`$ and each of
$`n^-(G)`$, $`n^-(\overline{G})`$ by at most one. So a counterexample on 11 vertices would have all its 10-vertex
induced subgraphs violating the bound at order 10, and a counterexample on 10 vertices would have all its 9-vertex
induced subgraphs with $`m \ge 4`$, or with $`n^-(G) + n^-(\overline{G}) \ge 12`$. An exhaustive search of the
274,668 graphs on 9 vertices finds 6 that reach $`m = 4`$ and 7 that reach the sum 12, and none of their one-vertex
extensions violates either bound. Graphs on at most 8 vertices were searched directly.

## 4. Discussion

The counterexample that led the authors to withdraw [1] is a circulant on 31 vertices. The graph above has 12
vertices, which by Section 3 is the smallest possible, and the same graph violates both (1) and (2). Its spectrum has
two eigenvalues of multiplicity two in $`(-1, 0)`$, coming from the squared factor $`q`$. The repeated factor comes from the
automorphism group of $`G`$, which is cyclic of order 3: its two non-trivial characters give the same eigenvalues.

## Appendix A. Verification

The script below needs only Python and numpy. It prints the eigenvalues, the number in $`(-1, 0)`$, and
$`n^-(G) + n^-(\overline{G})`$. No eigenvalue lies within 0.1 of $`-1`$ or $`0`$, so floating point is safe here.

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

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. P. Wocjan and C. Elphick, *Conjectured bound for the distribution of eigenvalues of a graph*, preprint (2017),
   [arXiv:1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by the authors in 2019.

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
