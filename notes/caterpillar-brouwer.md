# A Brouwer-type inequality for uniform caterpillars

## Theorem

From A. S. Alali, K. Rani, S. A. Mir and J. Nisar, *On a spectral concentration in Brouwer-type conjecture for a uniform
caterpillar graphs*, AIMS Mathematics 11(5) (2026) 15199–15214,
[doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625), Theorem 3.2. Let $`C(n,k,\ell)`$ be a uniform
caterpillar (every internal vertex of the spine has exactly $`\ell`$ pendant vertices) of order $`n`$ and diameter at
least six. Then for every $`1 \le r \le n-1`$,

```math
U_r\bigl(C(n,k,\ell)\bigr) \;\le\; W\bigl(C(n,k,\ell)\bigr) + \binom{r+2}{3},
```

where $`U_r`$ is the sum of the $`r`$ largest eigenvalues of the distance Laplacian $`\operatorname{diag}(\mathrm{Tr}) - D`$
and $`W`$ is the Wiener index.

## Counterexample

The comb on 10 vertices: a path $`v_0 v_1 v_2 v_3 v_4`$ with one pendant vertex at each $`v_i`$. It is a uniform
caterpillar with $`\ell = 1`$, and its diameter is 6.

- $`W = 125`$, so the right-hand side at $`r = 6`$ is $`125 + \binom{8}{3} = 181`$.
- $`U_6 > 189.7`$, so the inequality fails by more than 8.7.

**More.** Combs with 6, 7, 8 and 9 spine vertices (diameters 7 to 10) also fail, by more than 10.1, 9.3, 5.4 and 1.8.
The ends of the spine may carry any number of leaves under the definition, and with $`\ell = 1`$ every spine of 5 to 9
vertices gives failures for some numbers of end leaves between 1 and 3. No uniform caterpillar fails with
$`\ell = 2, 3, 4`$, or with a spine of 10 to 15 vertices (end leaves 1 to 4 checked). The proof ends with "for sufficiently
large n", and the statement may have meant that. If $`\ell = 0`$ is allowed, the caterpillar is a path, and every path on
7 to 17 vertices fails.

## Checks

Exact: integer characteristic polynomials and rational intervals around every root, so each failure is proved, not
estimated.

```
python verify/check_dl_brouwer.py
```

<details><summary>The comb as an edge list and in graph6</summary>

Edges 0–1, 1–2, 2–3, 3–4 (spine) and 0–5, 1–6, 2–7, 3–8, 4–9 (pendants). In graph6: `IhEA@?OA?`.
</details>

Not yet reviewed.
