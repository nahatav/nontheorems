# Remoteness and the second distance eigenvalue

Conjecture 3.8 of Jia and Song [1] fails for the bowtie, two triangles sharing a vertex: there
$`\rho + \partial_2 \approx 0.7984`$, below the bound of about 0.8005. It is the smallest counterexample.

## Statement

The conjecture is Conjecture 3.8 of [1], listed as open in the 2023 survey [2]. For a connected graph $`G`$ on
$`n \ge 4`$ vertices, other than $`K_n`$ and $`K_n - e`$,

```math
\rho + \partial_2 \;\ge\; \frac{n}{n-1} + \frac{n-1-\sqrt{(n-1)^2+8}}{2},
```

with equality only for $`K_n`$ minus two disjoint edges. Here $`\rho`$ is the remoteness, the largest average distance
from a vertex to the others, and $`\partial_2`$ is the second largest eigenvalue of the distance matrix.

## Counterexample

<p align="center">
  <img src="figures/jia-song-bowtie.png" width="300" alt="The bowtie: two triangles sharing one vertex">
  <br>
  <sub>Figure 1. The bowtie, two triangles sharing one vertex.</sub>
</p>

Claim 1. The bowtie has distance eigenvalues $`\tfrac{5 \pm \sqrt{41}}{2}`$, $`-1`$, $`-1`$ and $`-3`$, so
$`\partial_2 = \tfrac{5-\sqrt{41}}{2}`$, and remoteness $`\rho = \tfrac32`$ (a vertex of degree 2 is at distance 1 from
two vertices and 2 from the other two). With $`n = 5`$,

```math
\rho + \partial_2 - \left(\frac{n}{n-1} + \frac{n-1-\sqrt{(n-1)^2+8}}{2}\right) \;=\; \frac34 + \sqrt6 - \frac{\sqrt{41}}{2} \;\approx\; -0.0021 .
```

So it breaks the conjecture. No graph on 4 vertices fails.

## Further examples

Join one vertex to two disjoint copies of $`K_k`$. Then $`\rho = \tfrac32`$ and
$`\partial_2 = \tfrac{(3k-1) - \sqrt{9k^2+2k+1}}{2} \to -\tfrac23`$, so $`\rho + \partial_2 \to \tfrac56`$ while the
bound tends to 1. Joining one vertex to $`K_k`$ and $`K_{k+1}`$ fails for every $`k \ge 4`$ checked.

An exhaustive search of all connected graphs on 4 to 10 vertices finds exactly one failure at each of
$`n = 5, 7, 9, 10`$, all of this shape, and none at $`n = 4, 6, 8`$.

## Remarks

$`K_n - e`$ meets the printed bound exactly, and $`K_n`$ minus two disjoint edges lies above it. So the equality case
does not match the formula, and the authors may have meant a different bound. These graphs also lie below
$`\tfrac{n}{n-1}`$, the value at $`K_n`$ minus two disjoint edges, so they fail that reading too.

## How to check

The short script below needs only Python and numpy. It prints the distance eigenvalues of the bowtie, $`\rho`$,
$`\rho + \partial_2`$, the bound, and their difference.

```python
import numpy as np
n = 5
D = np.array([[0, 1, 1, 1, 1],          # vertex 0 is shared by the triangles 0-1-2 and 0-3-4
              [1, 0, 1, 2, 2],
              [1, 1, 0, 2, 2],
              [1, 2, 2, 0, 1],
              [1, 2, 2, 1, 0]])
ev = np.sort(np.linalg.eigvalsh(D))[::-1]
rho = D.sum(1).max() / (n - 1)                                     # remoteness, 3/2
bound = n / (n - 1) + (n - 1 - np.sqrt((n - 1) ** 2 + 8)) / 2
print(ev.round(4), rho, round(rho + ev[1], 4), round(bound, 4), round(rho + ev[1] - bound, 4))
```

The repository's script recomputes everything in exact arithmetic: closed forms for the families, and real-root counts
of characteristic polynomials.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_jia_song.py
```

Not yet reviewed.

## References

1. H. Jia and H. Song, J. Inequal. Appl. 2018:69, Conjecture 3.8,
   [doi:10.1186/s13660-018-1663-5](https://doi.org/10.1186/s13660-018-1663-5).
2. *Proximity and remoteness in graphs: a survey*, [arXiv 2310.12777](https://arxiv.org/abs/2310.12777) (2023).
