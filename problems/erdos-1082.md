# Erdős Problem 1082 (Szemerédi's conjecture on distinct distances)

**Statement** ([erdosproblems.com/1082](https://www.erdosproblems.com/1082)). n points in the plane with no three on a line
determine at least ⌊n/2⌋ distinct distances. The regular n-gon attains the bound. Szemerédi proved n/3; arXiv 2611.25148
improves this to ⌊n/3⌋ + 1. The stronger form (one point sees ⌊n/2⌋ distances) is false: an 8-point construction of
Harborth, and a 42-point one posted on the forum. **Those refutations are not ours.** The main question is open.

**What we tried.**
- Points on one circle cannot beat the bound: for vertices A of a regular N-gon, the distances correspond to ±(A − A), and
  |A − A| ≥ |A| gives at least ⌈(n − 1)/2⌉ = ⌊n/2⌋ distances.
  The same argument does not cover unequally spaced points on a circle; we have not searched those.
- Two concentric regular m-gons (rotated by 0 or π/m, with or without the centre), radius ratio taken from every value
  that makes one distance coincide with another (`src/erdos1082/concentric.py`), m = 3 to 16: only m = 3 and 4 reach the
  bound with equality; from m = 5 on every such set is above it. One coincidence is far too few.

**Small cases (from published classifications, not new).** With k distances a counterexample needs n ≥ 2k + 2 points.
The largest planar k-distance sets have 5, 7, 9, 12 and 13 points for k = 2, …, 6 (Erdős and Fishburn; Shinohara; Wei,
[EJC 2012](https://www.combinatorics.org/ojs/index.php/eljc/article/view/2917)). So k ≤ 6 leaves only the 12-point
5-distance set, which is unique up to similarity and lies in the triangular lattice. `src/erdos1082/lattice_check.py`
finds every 12-point subset of the lattice (within squared distance 16 of a point) using only 5 of the 9 smallest
distances: each one has three collinear points, so the extremal set is not in general position. Hence a
counterexample needs at least 7 distances and at least 16 points. The size of the largest 7-distance set is not known.

Status: open, no counterexample found. Unreviewed.
