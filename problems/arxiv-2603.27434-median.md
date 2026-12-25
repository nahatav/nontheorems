# Median eigenvalues under an average-degree bound (arXiv 2603.27434, Conjecture 6.4)

**Statement.** For every real d ≥ 2, the median eigenvalues of any graph of average degree at most d are at most
√(d − 1) in absolute value. (The authors note that it fails for d in [1, 2), and that the maximum-degree version is now
proved for all but 64 values of d.) Found through the OpenConjecture dataset.

**Checks (25 Dec 2026).** `src/spectral/median_avgdeg.cpp`: all graphs, connected or not, up to 9 vertices, with d set to
the larger of 2 and the average degree. No violation, but many graphs meet the bound exactly. Disjoint unions are the
natural place to look, because the median of a union mixes the spectra of its parts: `src/spectral/median_mixtures.py`
tests every two-component union of connected graphs up to 8 vertices, with any multiplicities, by a 2 x 2 cone test.
