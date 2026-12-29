# Remoteness plus the second distance eigenvalue (Jia and Song 2018, Conjecture 3.8)

## Statement

### Source

H. Jia and H. Song, *Remoteness and distance, distance (signless) Laplacian eigenvalues of a graph*,
J. Inequal. Appl. 2018:69, [doi:10.1186/s13660-018-1663-5](https://doi.org/10.1186/s13660-018-1663-5), Conjecture 3.8.
Repeated as Conjecture 1 in the 2023 survey [arXiv 2310.12777](https://arxiv.org/abs/2310.12777), which lists it as open.

For a connected graph G ≇ Kₙ, Kₙ − e on n ≥ 4 vertices with remoteness ρ (the largest average distance
from one vertex to the others) and second largest distance eigenvalue ∂₂,

ρ + ∂₂ ≥ n/(n − 1) + (n − 1 − √((n − 1)² + 8))/2,

with equality if and only if G ≅ Kₙ − 2e (two disjoint edges removed). We copied the formula from the journal's
MathML, so it is exactly as printed.

## What is known

### Prior work

Searched 25 December 2026 (web, arXiv; the survey and the papers citing the conjecture): nothing earlier.

Searched again 28 December 2026 (Zenodo): the conjecture had already been refuted. J. J. Gebendorfer
([doi:10.5281/zenodo.22062880](https://doi.org/10.5281/zenodo.22062880), 22 August 2026) gives the bowtie as the
smallest counterexample and the exact minimum for every n ≥ 9; D. Martin Venti
([doi:10.5281/zenodo.22661171](https://doi.org/10.5281/zenodo.22661171), 8 September 2026) gives the bowtie and the
same two families. The first refutation is theirs; we found the bowtie on 25 December 2026.

## What we checked

Two separate programs. `src/remoteness/js.c` (exhaustive search, BFS distances and Householder–QL
eigenvalues in C). `verify/check_jia_song.py` (networkx and numpy, then exact sympy: closed forms for both families
and real-root counts of the characteristic polynomials for the individual graphs). Unreviewed.

## Result

False, from 5 vertices on.
- n = 5: the bowtie (two triangles sharing a vertex). Its distance eigenvalues are (5 ± √41)/2, −1, −1, −3, so
  ∂₂ = (5 − √41)/2, and ρ = 3/2. The margin is 3/4 + √6 − √41/2 ≈ −0.00207. It is negative because, after squaring,
  this says 6 < 6.043.
- Odd n = 2k + 1: K₁ joined to two disjoint copies of Kₖ. ρ = 3/2 and ∂₂ = ((3k − 1) − √(9k² + 2k + 1))/2 → −2/3,
  so ρ + ∂₂ → 5/6, while the bound tends to 1. The margin is negative for every k ≥ 2 checked (to 1000) and tends to −1/6.
- Even n = 2k + 2 ≥ 10: K₁ joined to Kₖ and Kₖ₊₁ (checked exactly for k = 4 to 30).
- All connected graphs on 4 to 10 vertices (`src/remoteness/js.c`): these are the only violations, one at each of
  n = 5, 7, 9, 10. None at n = 4, 6, 8.

### The equality case does not fit the printed bound

Kₙ − e, which the conjecture excludes, meets the bound exactly,
and Kₙ − 2e lies strictly above it (ρ = n/(n − 1), ∂₂ = 0). So the printed bound may not be the one the authors meant.
The counterexamples also lie below n/(n − 1), the value of ρ + ∂₂ at Kₙ − 2e, so they break that reading too.
