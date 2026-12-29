# Largest eigenvalue of caterpillars

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For a uniform caterpillar C(n,k,l) of order n and diameter at least 6 there is a constant c < 2.2 with lambda_1 <= c n, where lambda_1 is the largest distance Laplacian eigenvalue. |
| **Source** | [A. S. Alali, K. Rani, S. A. Mir, J. Nisar, AIMS Math. 11(5) (2026) 15199-15214, Theorem 5.6](https://doi.org/10.3934/math.2026625) |
| **Finding** | A second theorem in the same paper fails: the largest eigenvalue is not at most 2.2n. For the 10-vertex comb it is at least 33, against 22. |
| **Novelty** | new |
| **Checked by** | Exact transmissions; 666 caterpillars |
| **Prior-work search** | 2026-12-29: web, arXiv, Zenodo, OpenAlex works citing Zhou-Wang-Chai, the preprints of Zhang, Eriksson, Barlas and Besevic, hexagonmath. Found: A. Kolumum Raja, hexagonmath 2612.10704 (29 Dec 2026, 00:10 UTC), refutes Theorems 3.2 and 5.6 independently, about 15 hours after our note |
| **Review** | ⏳ Pending |

## Check it

```bash
python -m nontheorems verify alali-caterpillar-thm5.6      # every step below
```

- `python verify/check_dl_brouwer.py` prints a line matching `OK: Theorem 5.6 of Alali et al. fails for the 10-vertex comb, for l = 6, and for long combs`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#11-the-largest-eigenvalue-of-a-uniform-caterpillar); working notes: [problems/distance-laplacian-brouwer.md](../../problems/distance-laplacian-brouwer.md).
