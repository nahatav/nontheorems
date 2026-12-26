# A counterexample to a conjecture of Jia and Song on remoteness and the second distance eigenvalue

<p align="center">Valmik Nahata<br><sub>December 2026</sub></p>

*Abstract.* Conjecture 3.8 of Jia and Song [1] gives a lower bound for the remoteness plus the second largest distance
eigenvalue of a connected graph. We show by an exact computation that the bowtie, two triangles sharing a vertex,
violates it, and that a family of graphs violates it by an amount tending to 1/6. The bowtie is the smallest
counterexample.

## 1. The conjecture

Let $`G`$ be a connected graph on $`n`$ vertices with distance matrix $`D`$. Its remoteness $`\rho(G)`$ is the largest
average distance from a vertex to the other vertices, and $`\partial_2(G)`$ is the second largest eigenvalue of
$`D`$. Conjecture 3.8 of [1], listed as open in the 2023 survey [2], states that if $`n \ge 4`$ and $`G`$ is neither
$`K_n`$ nor $`K_n - e`$, then

```math
\rho(G) + \partial_2(G) \;\ge\; \frac{n}{n-1} + \frac{n-1-\sqrt{(n-1)^2+8}}{2} \qquad\qquad (1)
```

with equality only for $`K_n`$ minus two disjoint edges.

## 2. The counterexample

<p align="center">
  <img src="figures/jia-song-bowtie.png" width="300" alt="The bowtie: two triangles sharing one vertex">
  <br>
  <sub>Figure 1. The bowtie B: two triangles sharing the vertex 0.</sub>
</p>

**Proposition 1.** *The bowtie* $`B`$ *of Figure 1 satisfies*

```math
\rho(B) + \partial_2(B) - \left(\frac{5}{4} + \frac{4-\sqrt{24}}{2}\right) \;=\; \frac34 + \sqrt6 - \frac{\sqrt{41}}{2} \;<\; 0,
```

*so it violates (1) with* $`n = 5`$*.*

*Proof.* Label the triangles 0–1–2 and 0–3–4. The vertex 0 is at distance 1 from every other vertex, and each other
vertex is at distance 1 from its two triangle neighbours and 2 from the remaining two. So the transmissions are 4 at
the vertex 0 and 6 elsewhere, and $`\rho(B) = 6/4 = 3/2`$.

For the spectrum of $`D`$, the vectors $`(0, 1, -1, 0, 0)`$ and $`(0, 0, 0, 1, -1)`$ are eigenvectors with eigenvalue
$`-1`$, and $`(0, 1, 1, -1, -1)`$ is one with eigenvalue $`-3`$. On vectors that are constant on $`\{1, 2, 3, 4\}`$, the
matrix acts as $`\left(\begin{smallmatrix} 0 & 4 \\ 1 & 5 \end{smallmatrix}\right)`$, whose eigenvalues are the roots
$`\tfrac{5 \pm \sqrt{41}}{2}`$ of $`x^2 - 5x - 4`$. Since $`\tfrac{5 - \sqrt{41}}{2} \approx -0.70`$ lies above
$`-1`$, it is the second largest eigenvalue, and

```math
\rho(B) + \partial_2(B) = \frac32 + \frac{5-\sqrt{41}}{2} = 4 - \frac{\sqrt{41}}{2}.
```

The right-hand side of (1) at $`n = 5`$ is $`\tfrac54 + \tfrac{4 - \sqrt{24}}{2} = \tfrac{13}{4} - \sqrt6`$, so (1)
would say $`\tfrac34 + \sqrt6 \ge \tfrac{\sqrt{41}}{2}`$. Both sides are positive. Squaring gives
$`\tfrac{105}{16} + \tfrac32\sqrt6 \ge \tfrac{41}{4}`$, that is $`\sqrt6 \ge \tfrac{59}{24}`$, or $`6 \ge \tfrac{3481}{576}`$.
This is false, since $`6 \cdot 576 = 3456 < 3481`$. $`\blacksquare`$

Numerically the left-hand side of (1) is 0.7984 and the right-hand side 0.8005, a difference of $`-0.0021`$. No graph
on four vertices violates (1), so the bowtie is the smallest counterexample.

## 3. Further counterexamples

Join one vertex to two disjoint copies of $`K_k`$; the bowtie is the case $`k = 2`$. Then $`\rho = \tfrac32`$ and
$`\partial_2 = \tfrac{(3k-1) - \sqrt{9k^2+2k+1}}{2} \to -\tfrac23`$, so the left-hand side of (1) tends to
$`\tfrac56`$ while the right-hand side tends to 1. Joining one vertex to $`K_k`$ and $`K_{k+1}`$ also violates (1) for
every $`k \ge 4`$ we checked. An exhaustive search of all connected graphs on 4 to 10 vertices finds exactly one
counterexample at each of $`n = 5, 7, 9, 10`$, all of these two shapes, and none at $`n = 4, 6, 8`$.

## 4. Discussion

The graph $`K_n - e`$ meets the right-hand side of (1) exactly, while $`K_n`$ minus two disjoint edges lies strictly
above it. So the stated equality case does not match the formula, and the authors may have meant a different bound.
The graphs above also lie below $`\tfrac{n}{n-1}`$, the value of the left-hand side at $`K_n`$ minus two disjoint
edges, so they violate that reading too.

## Appendix A. Verification

The script below needs only Python and numpy. It prints the distance eigenvalues of the bowtie, $`\rho`$, the two sides
of (1) and their difference.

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

The repository's check repeats everything in exact arithmetic: the closed forms for both families, and real-root counts
of characteristic polynomials for the search.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_jia_song.py
```

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. H. Jia and H. Song, J. Inequal. Appl. 2018:69, Conjecture 3.8,
   [doi:10.1186/s13660-018-1663-5](https://doi.org/10.1186/s13660-018-1663-5).
2. *Proximity and remoteness in graphs: a survey*, [arXiv 2310.12777](https://arxiv.org/abs/2310.12777) (2023).

## How to cite this note

```bibtex
@misc{nahata2026jiasong,
  author       = {Nahata, Valmik},
  title        = {A counterexample to a conjecture of {Jia} and {Song} on remoteness and the second distance eigenvalue},
  year         = {2026},
  howpublished = {\url{https://github.com/nahatav/nontheorems/blob/main/notes/jia-song.md}},
  note         = {Not yet peer reviewed}
}
```

<sub>Not yet peer reviewed.</sub>
