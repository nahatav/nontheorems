# A theorem on caterpillar trees

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | If C(n,k,l) is a uniform caterpillar (each internal spine vertex has exactly l pendant vertices) of order n and diameter at least six, then U_r <= W + C(r+2,3) for every 1 <= r <= n-1, where U_r is the sum of the r largest distance Laplacian eigenvalues and W the Wiener index. |
| **Source** | [A. S. Alali, K. Rani, S. A. Mir, J. Nisar, AIMS Math. 11(5) (2026) 15199-15214, Theorem 3.2](https://doi.org/10.3934/math.2026625) |
| **Finding** | A published theorem that fails: the 10-vertex comb has diameter 6 and breaks the bound, as do longer combs up to diameter 10. |
| **Novelty** | already-known |
| **Checked by** | Exact root intervals; every uniform caterpillar to 15 spine vertices |
| **Prior-work search** | 2026-12-28: web, arXiv, Zenodo, OpenAlex works citing Zhou-Wang-Chai, Mushtaq-Pirzada-Khan 2026, Huang 2026. Found: R. Zhang, Zenodo 10.5281/zenodo.24684122 (30 Nov 2026); D. Barlas, Zenodo 10.5281/zenodo.24743869 (2 Dec 2026) |
| **Review** | ✅ Confirmed by the authors |

## Check it

```bash
python -m nontheorems verify alali-caterpillar-theorem      # every step below
```

- `python verify/check_dl_brouwer.py` prints a line matching `OK: the inequality fails for P4 and for uniform caterpillars of diameter 6 to 10`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#3-a-brouwer-type-theorem-for-uniform-caterpillars); working notes: [problems/distance-laplacian-brouwer.md](../../problems/distance-laplacian-brouwer.md).
Search code: [`src/remoteness/dlb.c`](../../src/remoteness/dlb.c).
