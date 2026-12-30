# Spectral gap of caterpillars

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | Let G be a uniform caterpillar graph on n vertices with diameter diam(G) >= 6. Then the spectral gap satisfies lambda_1 - lambda_2 = O(lambda_1 / n^2) as n -> infinity; equivalently, lambda_2 / lambda_1 -> 1 as n -> infinity (distance Laplacian eigenvalues). |
| **Source** | [A. S. Alali, K. Rani, S. A. Mir, J. Nisar, AIMS Math. 11(5) (2026) 15199-15214, Theorem 5.8](https://doi.org/10.3934/math.2026625) |
| **Finding** | A third theorem in the same paper claims lambda_2/lambda_1 -> 1 as n grows; in fact lambda_2/lambda_1 < 95/98 for every uniform caterpillar P_m o K_l^c of diameter at least 6. |
| **Novelty** | new |
| **Checked by** | Hand proof; symbolic check and exact Sturm-sequence check |
| **Prior-work search** | 2026-12-30: arXiv, Zenodo, GitHub code, the source, the preprints of Zhang (v4), Barlas (v3), Eriksson and Kolumum Raja. Found: nothing on Theorem 5.8: Zhang and Barlas treat Theorem 3.2, Kolumum Raja (hexagonmath 2612.10704) Theorems 3.2 and 5.6, Eriksson neither |
| **Review** | ➖ Not contacted |

## Check it

```bash
python -m nontheorems verify alali-caterpillar-thm5.8      # every step below
```

- `python verify/recheck_caterpillar_58.py` prints a line matching `OK: Theorem 5.8 of Alali et al. is refuted`
- `python verify/check_dl_brouwer.py` prints a line matching `OK: Theorem 5.8 of Alali et al. fails`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#14-spectral-gap-of-a-uniform-caterpillar); working notes: [problems/distance-laplacian-brouwer.md](../../problems/distance-laplacian-brouwer.md).
