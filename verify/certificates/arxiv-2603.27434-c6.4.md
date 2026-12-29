# Median eigenvalues and average degree

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For every real d >= 2, the median eigenvalues of any graph of average degree at most d are at most sqrt(d-1) in absolute value. |
| **Source** | [arXiv arXiv 2603.27434, Conjecture 6.4](https://arxiv.org/abs/2603.27434) |
| **Finding** | Fails for the Petersen graph and the 4 x 4 rook's graph taken together: 26 vertices, average degree 63/13, lower median eigenvalue -2. Copies of the two give a family. Hu posted the same graph first, with a connected 16-vertex counterexample. |
| **Novelty** | already-known |
| **Checked by** | Exact characteristic polynomials; hand proof from the two spectra |
| **Prior-work search** | 2026-12-28: web, arXiv, GitHub code and issues, Zenodo. Found: K. Hu, Zenodo 10.5281/zenodo.25106438 (11 Dec 2026) |
| **Review** | ⏳ Pending |

## Check it

```bash
python -m nontheorems verify arxiv-2603.27434-c6.4      # every step below
```

- `python verify/check_median_union.py` prints a line matching `OK: Petersen \+ K4xK4 has average degree 63/13`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#10-median-eigenvalues-and-average-degree); working notes: [problems/arxiv-2603.27434-median.md](../../problems/arxiv-2603.27434-median.md).
Search code: [`src/spectral/median_avgdeg.cpp`](../../src/spectral/median_avgdeg.cpp), [`src/spectral/median_mixtures.py`](../../src/spectral/median_mixtures.py), [`src/structured/library.py`](../../src/structured/library.py), [`src/structured/screen.py`](../../src/structured/screen.py).
