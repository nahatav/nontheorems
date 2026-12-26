# Median eigenvalues under an average-degree bound (arXiv 2603.27434, Conjecture 6.4)

## Statement

For every real d ≥ 2, the median eigenvalues of any graph of average degree at most d are at most
√(d − 1) in absolute value. (The authors note that it fails for d in [1, 2), and that the maximum-degree version is now
proved for all but 64 values of d.) Found through the OpenConjecture dataset.

## What we checked

### Checks (25 Dec 2026)

`src/spectral/median_avgdeg.cpp`: all graphs, connected or not, up to 9 vertices, with d set to
the larger of 2 and the average degree. No violation, but many graphs meet the bound exactly. Disjoint unions are the
natural place to look, because the median of a union mixes the spectra of its parts: `src/spectral/median_mixtures.py`
tests every two-component union of connected graphs up to 8 vertices, with any multiplicities, by a 2 x 2 cone test.

### Unions, 25 December 2026

For the lower median of an N-vertex graph to be at most -t, at least N/2 eigenvalues must be
at most -t, and likewise on the upper side; for a union this count adds up over components. Over all connected graphs with
at most 8 vertices (12,112 graphs; isolated vertices only add eigenvalues 0) and every threshold t > 1 that occurs as an eigenvalue magnitude (40,921 values), no
graph has more than half its eigenvalues at or beyond t on either side, and none has exactly half while its average degree
is below 1 + t^2. So the conjecture holds for every graph whose components each have at most 8 vertices, with any number
of components. (Eigenvalues in floating point, with a 1e-7 tolerance at the thresholds.) Other work on the problem
(arXiv 2502.13139, 2608.09353) treats maximum degree, not this average-degree version.
