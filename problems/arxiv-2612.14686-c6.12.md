# Divisor sum c(2^n) mod 4 is periodic (Sarmah–Kalita)

## Statement

### Source

arXiv 2612.14686 (Sarmah and Kalita), Conjecture 6.12. Found by following a reference from arXiv 2612.39719.

> For every n ≥ 2, c(2^n) ≡ 2, 1, 0, 1 (mod 4) according as n ≡ 2, 3, 0, 1 (mod 4), where
> c(N) = Σ_{k=1}^{⌊√(N−1)⌋} (−1)^k d(N − k²) and d is the number of divisors.

The authors show it would give the congruence M̄(2^{n+8}) ≡ M̄(2^n) (mod 32) for the overpartition missing-integer bias.

## What is known

Checked 28 December 2026: Proved by others in Lean on lefttosolve2/open-math-agents: PR 250700 (opened 10 December 2026, merged 23 December) and PR 357178 (merged 25 December), reviewed in issue 360174.

### Published evidence

"Verified computationally for all n ≤ 30."

### Prior work

25 December 2026: the source paper and arXiv 2612.30858, 2612.39719 (related, other conjectures).

## What we checked

| Range | Tool | Result |
|---|---|---|
| n ≤ 22 | `src/partitions/c2n_check.py` (sympy divisor_count, no sieve) | holds; values agree with the sieve |
| n ≤ 52 (k up to 6.7 × 10⁷, arguments up to 4.5 × 10¹⁵) | `src/partitions/c2n.cpp` (sieve with square roots of 2^n mod p) | holds |

Exact values, for example: c(2^50) = 4,285,124,218 and c(2^52) = 9,255,010,928.

## Result

Proved by others in Lean (lefttosolve2/open-math-agents, PRs 250700 and 357178); our check agrees for 2 ≤ n ≤ 52 (the authors checked n ≤ 30).
