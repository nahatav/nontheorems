# Problems around polynomials (Shapiro and coauthors, arXiv 1503.05295)

## Statement

A 2015 list of conjectures on real polynomials. Status of the computable ones:

| Conjecture | Statement (short) | Status elsewhere | Here |
|---|---|---|---|
| 7 (Forsgård, Kostov, Shapiro) | every Descartes pair (pos, neg) with both positive is realizable | refuted at degree 11 by others | not ours |
| 8 (Forsgård, Shapiro) | for a_k > 0, real zeros ≤ corners of max_k(log a_k + kx + log C(n,k)) | open as far as we found | searched |
| 9 (Forsgård, Shapiro) | real zeros ≤ v(f), from the signs of (k+1)a_k² − k a_{k−1}a_{k+1} | open as far as we found | searched |
| 10 (Forsgård, Shapiro) | real zeros ≤ v(f), from the signs of a_k² − a_{k−1}a_{k+1} | open as far as we found | searched |
| 12 (Shapiro) | Hawaii-type inequality for even degree | resolved (arXiv 2510.08957) | not ours |

## What we checked

`src/forsgard/search.py`: random log-coefficients with hill climbing on (real zeros − bound), degrees 3 to
20, about 150 seconds per conjecture. Real zeros are counted as sign changes of f(−eᵗ) on a 6,000-point grid, with
terms scaled by the largest one. That count can only be too low, so it cannot report a false violation. Best found: 0
(equality) for all three. An earlier version that counted zeros with numpy's root finder reported a violation of
Conjecture 9 at degree 7. The exact recheck (`src/forsgard/exact.py`, rational coefficients, Sturm count) gave 1 zero
against a bound of 1. The coefficients spanned 16 orders of magnitude, where floating-point root finding is unreliable.

Unreviewed.
