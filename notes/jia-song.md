# Remoteness and the second distance eigenvalue

## Statement

From H. Jia and H. Song, J. Inequal. Appl. 2018:69, Conjecture 3.8
([doi:10.1186/s13660-018-1663-5](https://doi.org/10.1186/s13660-018-1663-5)), listed as open in the 2023 survey
[arXiv 2310.12777](https://arxiv.org/abs/2310.12777). For a connected graph $`G`$ on $`n \ge 4`$ vertices, other than
$`K_n`$ and $`K_n - e`$,

```math
\rho + \partial_2 \;\ge\; \frac{n}{n-1} + \frac{n-1-\sqrt{(n-1)^2+8}}{2},
```

with equality only for $`K_n`$ minus two disjoint edges. Here $`\rho`$ is the remoteness, the largest average distance
from a vertex to the others, and $`\partial_2`$ is the second largest eigenvalue of the distance matrix.

## Counterexample

<img src="figures/jia-song-bowtie.png" width="300" alt="The bowtie: two triangles sharing one vertex">

The bowtie: two triangles sharing a vertex. It is the smallest counterexample; no graph on 4 vertices fails.

- Distance eigenvalues $`\tfrac{5 \pm \sqrt{41}}{2}`$, $`-1`$, $`-1`$, $`-3`$, so $`\partial_2 = \tfrac{5-\sqrt{41}}{2}`$.
- $`\rho = \tfrac32`$ (a vertex of degree 2 is at distance 1 from two vertices and 2 from the other two).
- $`\rho + \partial_2 - \text{bound} = \tfrac34 + \sqrt6 - \tfrac{\sqrt{41}}{2} \approx -0.0021`$.

## Further examples

Join one vertex to two disjoint copies of $`K_k`$. Then $`\rho = \tfrac32`$ and
$`\partial_2 = \tfrac{(3k-1) - \sqrt{9k^2+2k+1}}{2} \to -\tfrac23`$, so $`\rho + \partial_2 \to \tfrac56`$ while the
bound tends to 1. Joining one vertex to $`K_k`$ and $`K_{k+1}`$ fails for every $`k \ge 4`$ checked.

## Remarks

$`K_n - e`$ meets the printed bound exactly, and $`K_n`$ minus two disjoint edges lies
above it. So the equality case does not match the formula, and the authors may have meant a different bound. These
graphs also lie below $`\tfrac{n}{n-1}`$, the value at $`K_n`$ minus two disjoint edges, so they fail that reading too.

## How to check

An exhaustive search of all connected graphs on 4 to 10 vertices finds exactly one failure at each of
$`n = 5, 7, 9, 10`$, all of this shape, and none at $`n = 4, 6, 8`$. A second program recomputes everything with exact
arithmetic: closed forms for the families, and real-root counts of characteristic polynomials.

```
python verify/check_jia_song.py
```

Not yet reviewed.
