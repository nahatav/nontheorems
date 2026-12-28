# Distance signless Laplacian sums

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For a connected graph G that is not a path and k = 2..n, the sum of the k largest distance signless Laplacian eigenvalues is at most W(G) + C(k+2,3). |
| **Source** | [A. Alhevaz, M. Baghipur, H. A. Ganie, S. Pirzada, Linear Multilinear Algebra 69 (2021) 2423-2440; statement as quoted in Rev. Un. Mat. Argentina 69 (2026)](https://doi.org/10.1080/03081087.2019.1679074) |
| **Finding** | Fails from 6 vertices, for trees too: six graphs at 6 vertices, 231 at 9. |
| **Novelty** | already-known |
| **Checked by** | Exact root intervals; exhaustive search to 9 vertices |
| **Prior-work search** | 2026-12-28: web, arXiv, Zenodo, OpenAlex works citing Zhou-Wang-Chai, publisher abstract, Mushtaq-Pirzada-Khan 2026. Found: D. Barlas, Zenodo 10.5281/zenodo.24743869 (2 Dec 2026); I. Besevic, Zenodo 10.5281/zenodo.24984394 (8 Dec 2026) |
| **Review** | ⏳ Pending |

## Check it

```bash
python -m nontheorems verify distance-signless-laplacian-brouwer      # every step below
```

- `python verify/check_dl_brouwer.py` prints a line matching `OK: the distance signless Laplacian version fails for six 6-vertex graphs that are not paths`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#4-brouwer-type-bounds-for-the-distance-signless-laplacian); working notes: [problems/distance-laplacian-brouwer.md](../../problems/distance-laplacian-brouwer.md).
Search code: [`src/remoteness/dlb.c`](../../src/remoteness/dlb.c).
