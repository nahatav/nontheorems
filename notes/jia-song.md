<h1 align="center">The bowtie is a counterexample to a conjecture of Jia and Song on remoteness and distance eigenvalues</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: pending. Others published this first, and the note credits them. Earlier work last searched on 28 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Conjecture 3.8 of Jia and Song [1] gives a lower bound for the remoteness plus the second largest distance
eigenvalue of a connected graph. For the bowtie, two triangles sharing a vertex, this sum is
$`4 - \sqrt{41}/2 \approx 0.7984`$, while the conjectured bound is $`13/4 - \sqrt6 \approx 0.8005`$. The proof is a
short exact computation. The bowtie is the smallest counterexample, and it belongs to an infinite family that violates
the bound by an amount tending to $`1/6`$. The bowtie and this family had already been posted as counterexamples by
Gebendorfer [3] on 22 August 2026 and by Martin Venti [4] on 8 September 2026, so the first refutation is theirs.

<p align="center">
  <img src="figures/jia-song-bowtie.png" width="300" alt="The bowtie: two triangles sharing one vertex">
  <br>
  <sub>Figure 1. The bowtie <i>B</i>: two triangles sharing the vertex 0.</sub>
</p>

## 1. Introduction

Let $`G`$ be a connected graph on $`n`$ vertices with distance matrix $`D`$. The transmission of a vertex is its row
sum in $`D`$. The remoteness $`\rho(G)`$ is the largest transmission divided by $`n - 1`$, that is, the largest
average distance from a vertex to the others, and $`\partial_2(G)`$ is the second largest eigenvalue of $`D`$.
Conjecture 3.8 of [1], listed as open in the 2023 survey [2], states that if $`n \ge 4`$ and $`G`$ is neither $`K_n`$
nor $`K_n - e`$, then

```math
\rho(G) + \partial_2(G) \;\ge\; \frac{n}{n-1} + \frac{n-1-\sqrt{(n-1)^2+8}}{2}, \qquad\qquad (1)
```

with equality only for $`K_n`$ minus two disjoint edges.

**Proposition 1.** *The bowtie* $`B`$ *of Figure 1 satisfies*

```math
\rho(B) + \partial_2(B) \;=\; 4 - \frac{\sqrt{41}}{2} \;<\; \frac{13}{4} - \sqrt6,
```

*and the right-hand side is the value of (1) at* $`n = 5`$*. Hence* $`B`$ *violates (1).*

## 2. Proof of Proposition 1

Label the triangles 0–1–2 and 0–3–4. The vertex 0 is at distance 1 from every other vertex, and each other vertex is
at distance 1 from its two neighbors and 2 from the remaining two vertices. So the transmissions are 4 at the vertex 0
and 6 elsewhere, and $`\rho(B) = 6/4 = 3/2`$.

For the spectrum of $`D`$, the vectors $`(0, 1, -1, 0, 0)`$ and $`(0, 0, 0, 1, -1)`$ are eigenvectors with eigenvalue
$`-1`$, and $`(0, 1, 1, -1, -1)`$ is one with eigenvalue $`-3`$. On vectors that are constant on $`\{1, 2, 3, 4\}`$, the
matrix acts as $`\left(\begin{smallmatrix} 0 & 4 \\ 1 & 5 \end{smallmatrix}\right)`$, whose eigenvalues are the roots
$`\tfrac{5 \pm \sqrt{41}}{2}`$ of $`x^2 - 5x - 4`$. Since $`\tfrac{5 - \sqrt{41}}{2} \approx -0.70`$ lies above
$`-1`$, it is the second largest eigenvalue, and

```math
\rho(B) + \partial_2(B) = \frac32 + \frac{5-\sqrt{41}}{2} = 4 - \frac{\sqrt{41}}{2}.
```

At $`n = 5`$ the right-hand side of (1) is $`\tfrac54 + \tfrac{4 - \sqrt{24}}{2} = \tfrac{13}{4} - \sqrt6`$, so (1)
would say $`\tfrac34 + \sqrt6 \ge \tfrac{\sqrt{41}}{2}`$. Both sides are positive. Squaring gives
$`\tfrac{105}{16} + \tfrac32\sqrt6 \ge \tfrac{41}{4}`$, that is $`\sqrt6 \ge \tfrac{59}{24}`$, or $`6 \ge \tfrac{3481}{576}`$.
This is false, since $`6 \cdot 576 = 3456 < 3481`$. $`\blacksquare`$

Numerically the left-hand side of (1) is 0.7984 and the right-hand side is 0.8005, a difference of $`-0.0021`$. No graph
on four vertices violates (1), so the bowtie is the smallest counterexample.

## 3. Further counterexamples

Join one vertex to two disjoint copies of $`K_k`$; the bowtie is the case $`k = 2`$. Then $`\rho = \tfrac32`$ and
$`\partial_2 = \tfrac{(3k-1) - \sqrt{9k^2+2k+1}}{2} \to -\tfrac23`$, so the left-hand side of (1) tends to
$`\tfrac56`$ while the right-hand side tends to 1. Joining one vertex to $`K_k`$ and $`K_{k+1}`$ also violates (1) for
every $`k \ge 4`$ we checked. An exhaustive search of all connected graphs on 4 to 10 vertices finds exactly one
counterexample for each of $`n = 5, 7, 9, 10`$, each of one of these two shapes, and none for $`n = 4, 6, 8`$.

## 4. Discussion

The graph $`K_n - e`$ attains the right-hand side of (1) exactly, while $`K_n`$ minus two disjoint edges lies strictly
above it. So the stated equality case does not match the formula, and the authors may have intended a different
bound. The graphs above also lie below $`\tfrac{n}{n-1}`$, the value of the left-hand side at $`K_n`$ minus two
disjoint edges, so they violate that reading too.

The conjecture had been refuted before this note. Gebendorfer [3] gives the bowtie as the smallest counterexample,
shows that (1) fails for $`n = 5, 7`$ and every $`n \ge 9`$, and determines the exact minimum of
$`\rho + \partial_2`$ for every $`n \ge 9`$, attained only by one vertex joined to
$`K_{\lfloor (n-1)/2 \rfloor}`$ and $`K_{\lceil (n-1)/2 \rceil}`$. Martin Venti [4] gives the bowtie and the same
two families, and also shows that the graph named in the equality case never attains it. Our exhaustive search, which
finds counterexamples for $`n = 5, 7, 9, 10`$ and none for $`n = 4, 6, 8`$, agrees with both. We found these preprints
on 28 December 2026, after this note was written.

## Appendix A. Verification

The script below needs only Python and numpy. It prints the distance eigenvalues of the bowtie, $`\rho(B)`$, the two
sides of (1) and their difference.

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

1. H. Jia and H. Song, *Remoteness and distance, distance (signless) Laplacian eigenvalues of a graph*, J. Inequal.
   Appl. **2018** (2018), Paper No. 69, [doi:10.1186/s13660-018-1663-5](https://doi.org/10.1186/s13660-018-1663-5).
2. M. Aouchiche and B. A. Rather, *Proximity and remoteness in graphs: a survey*, preprint (2023),
   [arXiv:2310.12777](https://arxiv.org/abs/2310.12777).
3. J. J. Gebendorfer, *Remoteness plus the second distance eigenvalue: counterexamples and an exact extremal theorem*,
   preprint (2026), [doi:10.5281/zenodo.22062880](https://doi.org/10.5281/zenodo.22062880).
4. D. Martin Venti, *A counterexample to a conjecture of Jia and Song on remoteness and the second largest distance
   eigenvalue*, preprint (2026), [doi:10.5281/zenodo.22661171](https://doi.org/10.5281/zenodo.22661171).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
