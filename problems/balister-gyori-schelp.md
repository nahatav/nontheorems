# Balister–Győri–Schelp conjecture: perfect matchings with prescribed differences

## Statement

Let N = 2^(s−1) and let v₁, …, v_N be nonzero vectors of 𝔽₂^s, not necessarily distinct, with
v₁ + ⋯ + v_N = 0. Then 𝔽₂^s splits into N pairs {xᵢ, yᵢ} with xᵢ + yᵢ = vᵢ (P. N. Balister, E. Győri and R. H. Schelp,
Eur. J. Combin. 32 (2011); listed as open in google-deepmind/formal-conjectures when we took it up). It would settle the functional batch code
conjecture FB(s, 2^(s−1)) = 2^s − 1.

## What is known

Checked 28 December 2026: Claimed proved in full by A. L. Zabokritskiy ([arXiv 2611.32557](https://arxiv.org/abs/2611.32557), 24 November 2026), not yet refereed.

As summarised in [arXiv 2607.08630](https://arxiv.org/abs/2607.08630), Theorem 2.4: s ≤ 5; all requests
equal; all requests outside one hyperplane; the majority family; and, by Kovács, at most s − 2 log₂ s − 1 distinct
requests. The last bound is below 1 for s = 6 and 7, so it says nothing there.

## What we checked

`src/bgs/bgs.c` tries every request multiset with exactly t distinct values. A t-set of vectors spans
at most t dimensions, so up to GL(s, 2) it lies in 𝔽₂^t: the program takes every t-subset of 𝔽₂^t ∖ {0}, skips the
proved hyperplane case, and tries every multiplicity vector with the right sum and zero total. Each instance is
solved by backtracking (most constrained element first). Every matching found is re-verified against the request
multiset. Controls: every case with s ≤ 5 and t ≤ 5 (2,529,135 instances at s = 5, t = 5) is solved.

| s | t (distinct requests) | instances (outside the hyperplane case) | without a matching |
|---|---|---|---|
| 6 | 3 | 735 | none |
| 6 | 4 | 191,100 | none |
| 6 | 5 | 90,388,095 | none |
| 7 | 3 | 3,255 | none |
| 7 | 4 | 1,887,900 | none |
| 8 | 3 | 13,671 | none |
| 8 | 4 | 16,678,620 | none |

### Up to symmetry

Two request sets in the same GL(s, 2)-orbit give equivalent instances (with the multiplicities
carried along), so it is enough to try one representative per orbit. `src/bgs/orbits.py` lists them: a set of rank r
is written in every ordered basis drawn from it, and the least sorted coordinate tuple is its canonical form; orbits of
t-sets are grown from orbits of (t − 1)-sets. Its counts are right where they are easy to check by hand (3 orbits of
4-sets in 𝔽₂⁴: independent, a Fano line plus a point, a line complement), and on t = 4, 5 the orbit run agrees with the
full enumeration above.

| s | t | orbits (outside the hyperplane case) | instances | without a matching |
|---|---|---|---|---|
| 6 | 5 | 3 | 6,475 | none |
| 6 | 6 | 6 | 57,526 | none |
| 6 | 7 | 14 | 398,034 | none |
| 6 | 8 | 27 | 2,052,245 | none |
| 7 | 4 | 1 | 4,495 | none |
| 7 | 5 | 3 | 135,315 | none |
| 7 | 6 | 6 | 2,484,402 | none |
| 7 | 7 | 14 | 38,709,142 | none |

So at s = 6 every request list with at most 8 distinct values has a matching, and at s = 7 every list with at most 7.
Unreviewed.
