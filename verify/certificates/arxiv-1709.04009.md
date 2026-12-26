# Eigenvalues between −1 and 0

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | A graph on n vertices has at most (n-1)/2 eigenvalues in (-1, 0); also n^-(G) + n^-(complement) <= 3(n-1)/2. |
| **Source** | [arXiv 1709.04009](https://arxiv.org/abs/1709.04009) |
| **Finding** | Smaller counterexample, with 12 vertices, the smallest possible (the authors' had 31). |
| **Novelty** | smallest-known |
| **Checked by** | Exact rational inertia; factored characteristic polynomial |
| **Prior-work search** | 2026-12-24: arXiv, web, GitHub code. Nothing earlier found |
| **Expert review** | Not yet reviewed |
| **Objects** | `KCOapYS^Txzr` |

## Check it

```bash
python -m nontheorems verify arxiv-1709.04009      # every step below
```

- `python verify/recheck_inertia_charpoly.py` prints a line matching `eigenvalues in \(-1,0\): 6 > 5.5: True`
- `python verify/check_inertia_small.py KCOapYS^Txzr` prints a line matching `violated True`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#2-eigenvalues-in-the-interval--1-0); working notes: [problems/inertia-interval.md](../../problems/inertia-interval.md).
