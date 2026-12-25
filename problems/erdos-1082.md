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

**Small cases.** A counterexample with k distances needs more than 2k + 1 points. The largest planar k-distance sets
have 5, 7, 9, 12, 13 points for k = 2, …, 6, so the only small sizes left are 12-point 5-distance sets. These are
classified in the literature, and none is in general position as far as we know (not yet checked).

Status: open, no counterexample found. Unreviewed.
